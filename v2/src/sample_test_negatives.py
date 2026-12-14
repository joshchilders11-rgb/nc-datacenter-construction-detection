"""Draw the test-set negatives: 2 random matched parcels per test positive
(v2/MEMO.md Section 4), with the version 1 rules and code and a new seed.

Usage: python v2/src/sample_test_negatives.py [--site ID ...]

Kept away (600 m) from every development site parcel, every development random
parcel, every test positive and every parcel already drawn. Parcels whose
identifier is in a county data-center inventory are skipped. The land-cover
window read for each candidate is the only imagery read here; its bytes are
added to v2/results/budget.json.
"""

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import geopandas as gpd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2paths as vp  # noqa: E402
import imagery  # noqa: E402
import parcel_layers as pl  # noqa: E402
import random_parcels as rp  # noqa: E402
import sample_random_parcels as srp  # noqa: E402

SEED = 20261214
N_PER_SITE = 2
INVENTORY_PINS = vp.SEARCH / "inventory_pins.json"   # {"VA|Loudoun": [...], ...}


def skip_inventory(candidates, inventory, counters):
    """Drop candidates whose parcel identifier is in a county data-center inventory."""
    for c in candidates:
        if str(c["id"]) in inventory:
            counters["skipped_inventory"] += 1
            continue
        yield c


def read_rows():
    with open(vp.TEST_SITES, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def keep_away_geoms(epsg, state, rows, record, this_site):
    """Development parcels (sites and random), test positives, and negatives already drawn."""
    out = []
    for folder in (vp.DEV_PARCELS / state.lower(), vp.DEV_PARCELS / "random"):
        for p in sorted(folder.glob("*.geojson")):
            out.append(gpd.read_file(p).to_crs(epsg).geometry.union_all())
    for r in rows:
        p = vp.TEST_PARCELS / r["state"].lower() / f"{r['site_id']}.geojson"
        if r["state"] == state and p.exists():
            out.append(gpd.read_file(p).to_crs(epsg).geometry.union_all())
    for sid, rec in record["sites"].items():
        if sid != this_site:
            for a in rec.get("accepted", []):
                p = vp.TEST_PARCELS / "random" / f"{a['random_id']}.geojson"
                if p.exists():
                    out.append(gpd.read_file(p).to_crs(epsg).geometry.union_all())
    return out


def add_budget(step, n_bytes):
    vp.BUDGET.parent.mkdir(parents=True, exist_ok=True)
    b = json.loads(vp.BUDGET.read_text()) if vp.BUDGET.exists() else {"ask_before_bytes": 30_000_000_000, "total_bytes": 0, "steps": []}
    b["steps"].append({"step": step, "bytes": int(n_bytes), "at": dt.datetime.now().isoformat(timespec="seconds")})
    b["total_bytes"] = sum(s["bytes"] for s in b["steps"])
    vp.BUDGET.write_text(json.dumps(b, indent=1))
    return b["total_bytes"]


def run_site(row, rows, cat, record, inventory):
    sid = row["site_id"]
    key = (row["state"], row["county"])
    if key not in pl.LAYERS:
        return {"site_id": sid, "status": "no layer registered for this county", "state": key[0], "county": key[1]}
    layer = pl.LAYERS[key]
    fetcher = pl.Fetcher()
    site_gdf = gpd.read_file(vp.TEST_PARCELS / row["state"].lower() / f"{sid}.geojson")
    epsg, site, site_class, site_area_ha, lulc_year = srp.site_class_and_area(row, {sid: site_gdf}, cat)
    ids = srp.county_ids(layer, key, fetcher)
    order = rp.seeded_order(ids["ids"], SEED)
    others = keep_away_geoms(epsg, row["state"], rows, record, sid)
    counters = {"examined": 0, "null_acreage": 0, "passed_acreage_screen": 0, "land_cover_reads": 0, "skipped_inventory": 0}
    stream = srp.candidate_stream(layer, order, epsg, fetcher, cat, lulc_year, site_area_ha, counters)
    accepted, rejected = rp.select(skip_inventory(stream, inventory.get(f"{key[0]}|{key[1]}", set()), counters),
                                   site_area_ha, site_class, others, n=N_PER_SITE)
    out_dir = vp.TEST_PARCELS / "random"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for a in accepted:
        rid = f"{sid}_n{a['k']}"
        gpd.GeoDataFrame([{"random_id": rid, "control_site": sid, "parcel_id": a["id"], "oid": a["oid"], "county_acres": a["county_acres"]}],
                         geometry=[a["geom4326"]], crs=4326).to_file(out_dir / f"{rid}.geojson", driver="GeoJSON")
        out.append({"random_id": rid, "parcel_id": a["id"], "oid": a["oid"], "county_acres": a["county_acres"],
                    "area_ha": round(a["area_ha"], 3), "lulc_class": a["lulc_class"],
                    "centroid_lonlat": [round(c, 5) for c in a["geom4326"].centroid.coords[0]]})
    reasons = {}
    for r in rejected:
        reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
    return {"site_id": sid, "status": "ok" if len(accepted) == N_PER_SITE else f"shortfall: {len(accepted)} of {N_PER_SITE}",
            "state": key[0], "county": key[1], "layer": layer["url"], "ids_in_layer": ids["count"], "ids_fetched": ids["fetched"],
            "seed": SEED, "site_area_ha": round(site_area_ha, 3), "site_lulc_class": site_class, "lulc_year": lulc_year, "epsg": epsg,
            "counters": counters, "rejected_by_reason": reasons, "accepted": out,
            "layer_bytes": fetcher.bytes, "layer_requests": fetcher.requests, "finished": dt.datetime.now().isoformat(timespec="seconds")}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    a = ap.parse_args(argv)
    rows = read_rows()
    inventory = {k: set(v) for k, v in json.loads(INVENTORY_PINS.read_text()).items()}
    record = json.loads(vp.TEST_RANDOM.read_text()) if vp.TEST_RANDOM.exists() else {"rules": None, "sites": {}}
    record["rules"] = {"n_per_site": N_PER_SITE, "seed": SEED, "area_factor": rp.AREA_FACTOR, "acreage_screen_factors": list(rp.PREFILTER_FACTORS),
                       "min_distance_m": rp.MIN_DISTANCE_M,
                       "land_cover": "io-lulc-annual-v02 dominant class, year before the event, nodata ignored",
                       "kept_away_from": "development site parcels, development random parcels, test positives, negatives already drawn",
                       "skipped": "parcels in a county data-center inventory",
                       "order": "test positives in table order; candidates in the seeded permutation of the layer's object ids",
                       "halves": "none; every accepted parcel is a test negative"}
    cat = imagery.open_catalog()
    for r in rows:
        sid = r["site_id"]
        if a.site and sid not in a.site:
            continue
        if record["sites"].get(sid, {}).get("status") == "ok":
            print(f"{sid}: done already", flush=True)
            continue
        b0 = imagery.received_bytes()
        res = run_site(r, rows, cat, record, inventory)
        res["land_cover_bytes"] = imagery.received_bytes() - b0
        record["sites"][sid] = res
        vp.TEST_RANDOM.write_text(json.dumps(record, indent=1))
        total = add_budget(f"test negatives land cover: {sid}", res["land_cover_bytes"])
        print(f"{sid}: {res['status']}; examined {res.get('counters', {}).get('examined')}, rejected {res.get('rejected_by_reason')}, "
              f"land cover {res['land_cover_bytes'] / 1e6:.1f} MB; v2 total {total / 1e9:.3f} GB", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
