"""Cleared area from pre- and post-break growing-season composites (memo
Section 6, "Cleared area from a post-clearing classification"), and the
pixel thresholds from the calibration parcels (Section 7).

Usage:
  python src/area_step.py --calibrate        # pixel thresholds -> data/thresholds.json ("pixel")
  python src/area_step.py [--site ID ...]    # cleared area for every yes/uncertain result

Pre composite: the last full growing season (May to September) that ends
before the break window starts. Post composite: the first full growing season
that starts after the window ends. Each is the per-pixel median over up to six
of the site's kept days in that season, best valid share first, read again
from the catalog (nothing was cached). If a season has fewer than three usable
days the area is reported as not computable and the reason is written.
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagery  # noqa: E402
from area import cleared_hectares, cleared_mask  # noqa: E402
from detect_core import jsonable, site_result_files  # noqa: E402
from run_series import BUDGET_STOP_BYTES, budget_total, load_all_parcels, load_sites, random_rows, site_geometry  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
SERIES = PROJECT / "outputs" / "series"
RESULTS = PROJECT / "outputs" / "results"
THRESHOLDS = PROJECT / "data" / "thresholds.json"
COMPOSITES = PROJECT / "outputs" / "composites"
SEASON = (5, 9)
MIN_DAYS = 3
MAX_DAYS = 4
PIXEL_PERCENTILES = (95, 90, 97.5)
MAX_TRIED = 12  # SCL-only gate reads per season, at most


def season_bounds(year):
    return dt.date(year, SEASON[0], 1), dt.date(year, SEASON[1], 30)


def pre_post_seasons(window_start, window_end):
    """Years of the last full season before window_start and the first after window_end."""
    pre = window_start.year if window_start > season_bounds(window_start.year)[1] else window_start.year - 1
    post = window_end.year if window_end < season_bounds(window_end.year)[0] else window_end.year + 1
    return pre, post


SITE_VALID_MIN = 0.8


def season_days(year, cat, gbox, site_mask, max_days=MAX_DAYS, max_tried=MAX_TRIED):
    """Candidate days for one growing season, found in the catalog directly (the
    season may lie outside the site's series window), gated on the SCL band
    only: at least SITE_VALID_MIN of the analysis polygon valid. Days are tried
    in order of item cloud cover and the search stops once max_days pass."""
    lo, hi = season_bounds(year)
    found = imagery.s2_search(cat, gbox, lo, hi, max_cloud=60)
    ordered = sorted(found.items(), key=lambda di: np.mean([i.properties["eo:cloud_cover"] for i in di[1]]))
    out, tried = [], 0
    for day, items in ordered:
        if tried >= max_tried:
            break
        tried += 1  # a failed read still counts against the cap
        try:
            valid, site_share, _ = imagery.s2_gate(items, gbox, site_mask, site_mask)
        except Exception:
            continue
        if site_share >= SITE_VALID_MIN:
            out.append((day, items))
        if len(out) >= max_days:
            break
    return out, tried


def composites_for(site_id, row, parcels, cat, window):
    """Pre and post composites for one site. Bytes are measured machine-wide
    around the whole function (gate reads included) and written to a
    <site>__area manifest even when a read fails, so the Section 8 budget sees
    every byte this step pulls."""
    b_start = imagery.received_bytes()
    out = {"window": window}
    comps = {}
    site_mask = None
    try:
        epsg, site, poly, ring = site_geometry(row, parcels)
        gbox = imagery.aligned_geobox(poly.bounds, epsg)  # the analysis polygon only: smaller window than the series read
        site_mask = imagery.rasterize(poly, gbox)
        ws = dt.date.fromisoformat(window[0])
        we = dt.date.fromisoformat(window[1])
        pre_y, post_y = pre_post_seasons(ws, we)
        offsets = imagery.OffsetCache()
        out.update({"pre_season": pre_y, "post_season": post_y, "geobox_shape": list(gbox.shape)})
        for tag, year in (("pre", pre_y), ("post", post_y)):
            if dt.date(year, SEASON[1], 30) > dt.date.today():
                out[f"{tag}_days"] = 0
                out[f"{tag}_note"] = f"the {year} growing season has not ended yet"
                comps[tag] = None
                continue
            days, tried = season_days(year, cat, gbox, site_mask)
            out[f"{tag}_days_tried"] = tried
            if len(days) < MIN_DAYS:
                out[f"{tag}_days"] = len(days)
                out[f"{tag}_note"] = f"fewer than {MIN_DAYS} usable days in the {year} growing season"
                comps[tag] = None
                continue
            ndvi, bsi, used, _ = imagery.season_composite(cat, gbox, days, offsets, MAX_DAYS)
            out[f"{tag}_days"] = used
            out[f"{tag}_dates"] = [d.isoformat() for d, _ in days[:used]]
            comps[tag] = (ndvi, bsi)
    finally:
        total = max(0, int(imagery.received_bytes() - b_start))
        out["bytes"] = total
        out["bytes_method"] = "machine-wide"
        write_area_manifest(site_id, total, window)
    return out, comps, site_mask


def write_area_manifest(site_id, delta_bytes, window):
    """Add this run's bytes to the site's __area manifest (reruns with --force
    must not erase earlier usage from the budget)."""
    p = SERIES / f"{site_id}__area_manifest.json"
    prev = json.loads(p.read_text()) if p.exists() else {}
    p.write_text(json.dumps(
        {"site_id": f"{site_id}__area", "kind": "area_step composites",
         "bytes_total": int(prev.get("bytes_total") or 0) + int(delta_bytes), "runs": int(prev.get("runs") or 0) + 1,
         "last_run_bytes": int(delta_bytes), "bytes_method": "machine-wide", "window": window,
         "finished": dt.datetime.now().isoformat(timespec="seconds")}, indent=1))


def pixel_deltas(comps, site_mask):
    (n0, b0), (n1, b1) = comps["pre"], comps["post"]
    dn = (n1 - n0)[site_mask]
    db = (b1 - b0)[site_mask]
    ok = ~(np.isnan(dn) | np.isnan(db))
    return dn[ok], db[ok]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    th = json.loads(THRESHOLDS.read_text())
    rows = load_sites()
    rand = random_rows(rows)
    parcels = load_all_parcels(rows + rand)
    by_id = {r["site_id"]: r for r in rows + rand}
    cat = imagery.open_catalog()
    COMPOSITES.mkdir(parents=True, exist_ok=True)

    if a.calibrate:
        if th.get("pixel"):
            print("pixel thresholds already frozen", file=sys.stderr)
            return 1
        rec = json.loads((PROJECT / "data" / "random_parcels.json").read_text())
        cal = [x["random_id"] for s in rec["sites"].values() for x in s.get("accepted", []) if x["half"] == "calibration"]
        dn_all, db_all, used, skipped = [], [], [], []
        for rid in cal:
            rp = RESULTS / f"{rid}.json"
            if not rp.exists():
                skipped.append({"random_id": rid, "why": "no detection result"})
                continue
            res = json.loads(rp.read_text())
            # the parcel's own fitted NDVI break window anchors its pre and post seasons
            win = res.get("ndvi_window") or res.get("window")
            if not win:
                skipped.append({"random_id": rid, "why": "no fitted window"})
                continue
            if budget_total() > BUDGET_STOP_BYTES:
                skipped.append({"random_id": rid, "why": "streamed-read budget reached (memo Section 8)"})
                continue
            info, comps, mask = composites_for(rid, by_id[rid], parcels, cat, win)
            if comps.get("pre") is None or comps.get("post") is None:
                skipped.append({"random_id": rid, "why": info.get("pre_note") or info.get("post_note")})
                continue
            dn, db = pixel_deltas(comps, mask)
            dn_all.append(dn)
            db_all.append(db)
            used.append({"random_id": rid, "pixels": int(dn.size), "pre_season": info["pre_season"], "post_season": info["post_season"], "bytes": info["bytes"]})
            print(f"{rid}: {dn.size} pixels, seasons {info['pre_season']}->{info['post_season']}, {info['bytes'] / 1e6:.0f} MB", flush=True)
        dn_all = np.concatenate(dn_all) if dn_all else np.array([])
        db_all = np.concatenate(db_all) if db_all else np.array([])
        th["pixel"] = {"frozen": dt.datetime.now().isoformat(timespec="seconds"),
                       "rule": "memo Section 7: pixel thresholds = percentile of per-pixel NDVI drop and BSI rise between the pre and post "
                               "growing-season composites of the calibration parcels, pooled over pixels",
                       "n_parcels": len(used), "n_pixels": int(dn_all.size), "parcels": used, "skipped": skipped,
                       "thresholds": {str(p): {"ndvi_drop": float(np.percentile(-dn_all, p)), "bsi_rise": float(np.percentile(db_all, p))}
                                      for p in PIXEL_PERCENTILES} if dn_all.size else None,
                       "operating_percentile": "95"}
        THRESHOLDS.write_text(json.dumps(jsonable(th), indent=1))
        print(json.dumps(th["pixel"]["thresholds"], indent=1))
        return 0

    if not th.get("pixel") or not th["pixel"].get("thresholds"):
        print("pixel thresholds not frozen; run --calibrate first", file=sys.stderr)
        return 1
    pt = th["pixel"]["thresholds"][th["pixel"]["operating_percentile"]]
    for rp in site_result_files(RESULTS):
        res = json.loads(rp.read_text())
        sid = res["site_id"]
        if a.site and sid not in a.site:
            continue
        if res.get("cleared") not in ("yes", "uncertain"):
            continue
        if res.get("area") and not a.force:
            continue
        win = res.get("break_window") or res.get("ndvi_window")
        if not win:
            res["area"] = {"note": "no break window to anchor the composites"}
        elif budget_total() > BUDGET_STOP_BYTES:
            res["area"] = {"note": "not computed: streamed-read budget reached (memo Section 8)"}
        else:
            info, comps, mask = composites_for(sid, by_id[sid], parcels, cat, win)
            if comps.get("pre") is None or comps.get("post") is None:
                info["note"] = info.get("pre_note") or info.get("post_note")
                res["area"] = info
                res["cleared_ha"] = None
            else:
                (n0, b0), (n1, b1) = comps["pre"], comps["post"]
                m = cleared_mask(n0, n1, b0, b1, pt["ndvi_drop"], pt["bsi_rise"], inside=mask)
                info["cleared_ha"] = cleared_hectares(m)
                info["polygon_ha"] = float(mask.sum()) * 0.01
                info["pixel_thresholds"] = pt
                info["sensitivity_ha"] = {p: cleared_hectares(cleared_mask(n0, n1, b0, b1, v["ndvi_drop"], v["bsi_rise"], inside=mask))
                                          for p, v in th["pixel"]["thresholds"].items()}
                np.savez_compressed(COMPOSITES / f"{sid}.npz", ndvi_pre=n0, ndvi_post=n1, bsi_pre=b0, bsi_post=b1, cleared=m, site=mask)
                res["area"] = info
                res["cleared_ha"] = info["cleared_ha"]
        rp.write_text(json.dumps(jsonable(res), indent=1))
        print(f"{sid}: cleared {res.get('cleared_ha')} ha of {res.get('area', {}).get('polygon_ha')} ({res.get('area', {}).get('note', '')})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
