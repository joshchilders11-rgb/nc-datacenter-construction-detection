"""Build the Sentinel-2 and Sentinel-1 series for one site or a set of sites.

Usage (from the project folder, with the portfolio venv):
  python src/run_series.py --site microsoft_arcola_business_park
  python src/run_series.py --roles positive_control negative_control
  python src/run_series.py --roles announced watch --states NC

Plans (decision of 2026-12-04, memo Section 8):
  all       controls: every solar day in the 18-months-before to 12-months-after
            window that passes the SCL gate (at least half of the site and half
            of the ring valid), plus Sentinel-1 RTC for one orbit direction.
  monthly   announced and watch sites: 2017-01-01 to today; per calendar month
            the clearest day (lowest item cloud cover) that passes the gate, up
            to three days tried; no Sentinel-1.
Outputs per site under outputs/series/: <site>_s2.csv, <site>_s1.csv,
<site>_manifest.json (geometry, window, plan, items, baselines, offsets,
bytes received, seconds). No raster is cached; only the series are kept.
"""

import argparse
import csv
import datetime as dt
import json
import sys
import time
from pathlib import Path

import geopandas as gpd
import numpy as np
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagery  # noqa: E402
from geometry import analysis_polygon, control_ring, local_utm_epsg  # noqa: E402
from s2_harmonize import assert_harmonized  # noqa: E402
from series_core import CONTROL_ROLES, event_period, time_window  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
SITES = PROJECT / "data" / "sites.csv"
PARCELS = PROJECT / "data" / "raw" / "parcels"
RANDOM_RECORD = PROJECT / "data" / "random_parcels.json"
OUT = PROJECT / "outputs" / "series"
BUDGET = OUT / "budget.json"
BUDGET_STOP_BYTES = 38 * 1024**3  # stop below the 40 GB streamed-read ceiling
MONTHLY_ATTEMPTS = 3
MIN_RING_PIXELS = 100  # one hectare of usable ring; below this there is no series to build


def load_sites():
    with open(SITES, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parcel_path(site_id, state):
    p = PARCELS / state.lower() / f"{site_id}.geojson"
    if not p.exists():
        p = PARCELS / "random" / f"{site_id}.geojson"
    return p if p.exists() else None


def random_rows(rows):
    """Pseudo site rows for the random matched parcels in data/random_parcels.json:
    role random_control, the control site's state, county and dates, so that the
    time window and land-cover year are the control's."""
    if not RANDOM_RECORD.exists():
        return []
    by_id = {r["site_id"]: r for r in rows}
    out = []
    for sid, rec in json.loads(RANDOM_RECORD.read_text())["sites"].items():
        for a in rec.get("accepted", []):
            base = by_id[sid]
            out.append({**base, "site_id": a["random_id"], "role": "random_control", "analyzable": "yes",
                        "name": f"random parcel {a['k'] if 'k' in a else a['random_id'][-1]} for {sid}",
                        "notes": f"random matched parcel; control {sid}; {a['half']} half"})
    return out


def load_all_parcels(rows):
    out = {}
    for r in rows:
        p = parcel_path(r["site_id"], r["state"])
        if p:
            out[r["site_id"]] = gpd.read_file(p)
    return out


READ_RULE = "one tile per solar day where one tile covers the window; else all tiles mosaicked"


def run_metadata():
    """Recorded in every manifest so reruns can be told apart from the first pass."""
    import subprocess
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=PROJECT, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        commit = "unknown"
    return {"read_rule": READ_RULE, "code_commit": commit}


def bytes_record(p_start, p_end, machine):
    """bytes_total for a manifest: the per-process nettop delta when nettop answered on
    both sides and saw traffic, else the machine-wide psutil delta (an upper bound),
    clamped at zero and labelled when the counter went backwards."""
    rec = {"bytes_machine_wide": int(machine)}
    if p_start is not None and p_end is not None and p_end > p_start:
        rec["bytes_total"] = int(p_end - p_start)
        rec["bytes_method"] = "nettop, this process only"
    elif machine < 0:
        rec["bytes_total"] = 0
        rec["bytes_method"] = "psutil, machine-wide counter went negative; recorded as 0"
    else:
        rec["bytes_total"] = int(machine)
        rec["bytes_method"] = "psutil, machine-wide (upper bound)"
    return rec


def budget_total():
    """Sum of bytes_total over every site manifest. Manifests are the record, so
    several runner processes can share the folder without a write race."""
    return sum(max(0, int(json.loads(p.read_text()).get("bytes_total", 0) or 0)) for p in OUT.glob("*_manifest.json"))


def budget_add(site_id, rec):
    """Convenience summary rebuilt from the manifests (not the source of truth)."""
    data = {}
    for p in sorted(OUT.glob("*_manifest.json")):
        m = json.loads(p.read_text())
        data[m["site_id"]] = {"bytes_total": m.get("bytes_total"), "seconds": m.get("seconds_total"),
                              "plan": m.get("plan"), "finished": m.get("finished")}
    data["_total_bytes"] = sum(v["bytes_total"] or 0 for k, v in data.items() if not k.startswith("_"))
    BUDGET.write_text(json.dumps(data, indent=1))


def site_geometry(row, parcels):
    gdf = parcels[row["site_id"]]
    lon, lat = gdf.geometry.union_all().centroid.coords[0]
    epsg = local_utm_epsg(lon, lat)
    site = gdf.to_crs(epsg).geometry.union_all()
    others = [g.to_crs(epsg).geometry.union_all() for sid, g in parcels.items() if sid != row["site_id"]]
    others = [o for o in others if o.distance(site) < 600]
    poly = analysis_polygon(site)
    ring = control_ring(site, others)
    return epsg, site, poly, ring


def group_key(d, plan):
    """Calendar bucket of a solar day for the clearest-day plans."""
    if plan == "monthly":
        return (d.year, d.month)
    if plan == "quarterly":
        return (d.year, (d.month - 1) // 3)
    raise ValueError(f"unknown plan {plan!r}")


def plan_for(row):
    return "all" if row["role"] in ("positive_control", "negative_control") else "monthly"


def lulc_year_for(row):
    ev = event_period(row) if row["role"] in CONTROL_ROLES else None
    return (ev[0].year - 1) if ev else 2017


def run_site(row, parcels, cat, do_s1=True, plan=None):
    sid = row["site_id"]
    t_start = time.time()
    b_start = imagery.received_bytes()
    p_start = imagery.process_received_bytes()
    plan = plan or plan_for(row)
    epsg, site, poly, ring = site_geometry(row, parcels)
    gbox = imagery.aligned_geobox(ring.bounds, epsg)
    site_mask = imagery.rasterize(poly, gbox)
    ring_mask = imagery.rasterize(ring, gbox)
    keep, lulc_year, lulc_items = imagery.lulc_keep_mask(cat, gbox, lulc_year_for(row))
    ring_mask_lc = ring_mask & keep
    start, end = time_window(row)
    log = {"site_id": sid, "plan": plan, **run_metadata(), "epsg": epsg, "window": [start.isoformat(), end.isoformat()],
           "geobox_shape": list(gbox.shape), "site_pixels": int(site_mask.sum()), "ring_pixels": int(ring_mask.sum()),
           "ring_pixels_after_landcover": int(ring_mask_lc.sum()), "lulc_year": lulc_year, "lulc_items": lulc_items,
           "site_area_ha": site.area / 1e4, "analysis_polygon_ha": poly.area / 1e4, "ring_area_ha": ring.area / 1e4,
           "parcel_file": str(parcel_path(sid, row["state"]).relative_to(PROJECT))}
    if ring_mask_lc.sum() < 0.2 * ring_mask.sum():
        log["ring_note"] = "fewer than 20 percent of ring pixels survive the land-cover rule"
    if ring_mask_lc.sum() < MIN_RING_PIXELS:
        # no usable ring means no site-minus-ring series; say so and read nothing
        log.update(status="ring empty after the land-cover rule", bytes_total=0, seconds_total=round(time.time() - t_start, 1),
                   finished=dt.datetime.now().isoformat(timespec="seconds"), s2={"days_read": 0, "days_kept": 0, "baselines": [], "bytes": 0})
        (OUT / f"{sid}_manifest.json").write_text(json.dumps(log, indent=1, default=str))
        budget_add(sid, log)
        return log

    # ---- Sentinel-2
    days = imagery.s2_search(cat, gbox, start, end)
    offsets = imagery.OffsetCache()
    s2_rows = []
    if plan == "all":
        candidates = list(days.items())
    else:
        by_month = {}
        for d, items in days.items():
            key = group_key(d, plan)
            by_month.setdefault(key, []).append((d, items))
        candidates = []
        for key in sorted(by_month):
            ordered = sorted(by_month[key], key=lambda di: np.mean([i.properties["eo:cloud_cover"] for i in di[1]]))
            candidates.append(ordered[:MONTHLY_ATTEMPTS])
    def observe(d, items):
        try:
            return imagery.s2_observation(items, gbox, site_mask, ring_mask_lc, offsets)
        except Exception as e:  # a failed read is recorded, not hidden
            return {"date": d.isoformat(), "item_ids": ";".join(i.id for i in items), "n_items": len(items), "kept": False,
                    "error": str(e)[:200], "baseline": items[0].properties.get("s2:processing_baseline"), "offset_applied": None}
    if plan == "all":
        for d, items in candidates:
            s2_rows.append(observe(d, items))
    else:
        for month_days in candidates:
            for d, items in month_days:
                rec = observe(d, items)
                s2_rows.append(rec)
                if rec.get("kept"):
                    break
    kept = [r for r in s2_rows if r.get("kept")]
    assert_harmonized([{"datetime": dt.datetime.fromisoformat(r["date"]), "baseline": r["baseline"], "offset_applied": r["offset_applied"]} for r in kept])
    log["s2"] = {"solar_days_in_window": len(days), "days_read": len(s2_rows), "days_kept": len(kept),
                 "baselines": sorted({r["baseline"] for r in kept if r.get("baseline")}),
                 "offsets_by_baseline": {k: v[0].get("B04", 0) for k, v in offsets.by_baseline.items()},
                 "metadata_reads": offsets.reads, "errors": sum(1 for r in s2_rows if r.get("error")),
                 "bytes": int(sum(r.get("bytes", 0) for r in s2_rows))}
    _write_csv(OUT / f"{sid}_s2.csv", s2_rows)

    # ---- Sentinel-1 (controls only)
    if do_s1 and plan == "all":
        s1_days = imagery.s1_search(cat, gbox, start, end)
        states = {}
        for d, items in s1_days.items():
            states.setdefault(items[0].properties["sat:orbit_state"], []).append((d, items))
        if states:
            chosen = max(states, key=lambda k: len(states[k]))
            s1_rows = []
            for d, items in states[chosen]:
                try:
                    s1_rows.append(imagery.s1_observation(items, gbox, site_mask, ring_mask_lc))
                except Exception as e:
                    s1_rows.append({"date": d.isoformat(), "item_ids": ";".join(i.id for i in items), "error": str(e)[:200]})
            _write_csv(OUT / f"{sid}_s1.csv", s1_rows)
            log["s1"] = {"orbit_state": chosen, "days_by_state": {k: len(v) for k, v in states.items()},
                         "days_read": len(s1_rows), "errors": sum(1 for r in s1_rows if r.get("error")),
                         "bytes": int(sum(r.get("bytes", 0) for r in s1_rows))}
        else:
            log["s1"] = {"days_by_state": {}, "note": "no Sentinel-1 RTC items in the window"}

    p_end = imagery.process_received_bytes()
    log.update(bytes_record(p_start, p_end, int(imagery.received_bytes() - b_start)))
    log["seconds_total"] = round(time.time() - t_start, 1)
    log["finished"] = dt.datetime.now().isoformat(timespec="seconds")
    (OUT / f"{sid}_manifest.json").write_text(json.dumps(log, indent=1, default=str))
    budget_add(sid, {"bytes_total": log["bytes_total"], "seconds": log["seconds_total"], "plan": plan, "finished": log["finished"]})
    return log


def _write_csv(path, rows):
    if not rows:
        path.write_text("")
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    ap.add_argument("--roles", nargs="*", default=[])
    ap.add_argument("--states", nargs="*", default=[])
    ap.add_argument("--plan", choices=["all", "monthly", "quarterly"], default=None)
    ap.add_argument("--no-s1", action="store_true")
    ap.add_argument("--force", action="store_true", help="rerun sites that already have a manifest")
    ap.add_argument("--random", action="store_true", help="run the random matched parcels instead of the site table")
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = load_sites()
    rand = random_rows(rows)
    parcels = load_all_parcels(rows + rand)
    if a.random:
        rows = rand
    todo = [r for r in rows if r["analyzable"] == "yes"
            and (not a.site or r["site_id"] in a.site)
            and (not a.roles or r["role"] in a.roles)
            and (not a.states or r["state"] in a.states)]
    cat = imagery.open_catalog()
    for r in todo:
        sid = r["site_id"]
        if sid not in parcels:
            print(f"{sid}: no parcel geometry; skipped", flush=True)
            continue
        if (OUT / f"{sid}_manifest.json").exists() and not a.force:
            print(f"{sid}: manifest exists; skipped (use --force)", flush=True)
            continue
        if budget_total() > BUDGET_STOP_BYTES:
            print(f"budget stop: {budget_total() / 1024**3:.1f} GiB received so far", flush=True)
            return 2
        print(f"{sid}: start {dt.datetime.now():%H:%M:%S} plan={a.plan or plan_for(r)}", flush=True)
        log = run_site(r, parcels, cat, do_s1=not a.no_s1, plan=a.plan)
        s2 = log["s2"]
        print(f"{sid}: done in {log['seconds_total']}s, {log['bytes_total'] / 1e6:.0f} MB; S2 {s2['days_kept']}/{s2['days_read']} days kept"
              f" (baselines {s2['baselines']}); S1 {log.get('s1', {}).get('days_read', 0)} days; total so far {budget_total() / 1e9:.2f} GB", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
