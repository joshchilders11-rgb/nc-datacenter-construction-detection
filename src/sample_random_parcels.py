"""Draw four random matched parcels per control site (memo Sections 3 and 8).

Usage: python src/sample_random_parcels.py [--site ID ...] [--n 4]

For each positive or negative control with parcel geometry: list the county
layer's object ids once (cached under data/raw/parcels/random/ids/), walk them
in the seeded order from random_parcels.SEED, screen on the county acreage
field, fetch geometry for the survivors, and accept the first four that pass
the exact area, distance and land-cover tests. Accepted polygons go to
data/raw/parcels/random/<site>_r<k>.geojson (ignored by git, like every other
parcel file). The committed record is data/random_parcels.json: per site the
layer, seed, counts examined and rejected by reason, and for each accepted
parcel its identifier, county acreage, polygon area, land-cover class and
calibration or evaluation half. No owner fields are requested or stored.
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import geopandas as gpd
from shapely.geometry import shape, mapping

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagery  # noqa: E402
import parcel_layers as pl  # noqa: E402
from geometry import local_utm_epsg  # noqa: E402
from random_parcels import N_PER_SITE, SEED, dominant_class, prefilter_acres, seeded_order, select  # noqa: E402
from run_series import PARCELS, PROJECT, load_all_parcels, load_sites, lulc_year_for, parcel_path  # noqa: E402

RANDOM_DIR = PARCELS / "random"
IDS_DIR = RANDOM_DIR / "ids"
RECORD = PROJECT / "data" / "random_parcels.json"
ATTR_BATCH = 2000
MAX_EXAMINED = 120000


def county_ids(layer, key, fetcher):
    IDS_DIR.mkdir(parents=True, exist_ok=True)
    p = IDS_DIR / f"{key[0]}_{key[1].replace(' ', '_')}.json"
    if p.exists():
        return json.loads(p.read_text())
    ids = pl.fetch_ids(layer, fetcher)
    p.write_text(json.dumps({"fetched": dt.datetime.now().isoformat(timespec="seconds"), "count": len(ids), "ids": ids}))
    return json.loads(p.read_text())


def site_class_and_area(row, parcels, cat):
    gdf = parcels[row["site_id"]]
    lon, lat = gdf.geometry.union_all().centroid.coords[0]
    epsg = local_utm_epsg(lon, lat)
    site = gdf.to_crs(epsg).geometry.union_all()
    gbox = imagery.aligned_geobox(site.bounds, epsg)
    data, year, _ = imagery.lulc_data(cat, gbox, lulc_year_for(row))
    mask = imagery.rasterize(site, gbox)
    return epsg, site, dominant_class(data, mask), site.area / 1e4, year


def candidate_stream(layer, ids_order, epsg, fetcher, cat, lulc_year, site_area_ha, counters):
    """Yield candidate dicts lazily: attributes in batches, geometry only for parcels
    that pass the acreage screen, land cover only when select() asks for it."""
    for i in range(0, min(len(ids_order), MAX_EXAMINED), ATTR_BATCH):
        batch = ids_order[i:i + ATTR_BATCH]
        attrs = pl.fetch_attributes(layer, batch, fetcher)
        counters["examined"] += len(attrs)
        counters["null_acreage"] += sum(1 for a in attrs if a["county_acres"] is None)
        keep = prefilter_acres(attrs, site_area_ha)
        counters["passed_acreage_screen"] += len(keep)
        if not keep:
            continue
        feats = pl.fetch_geometry(layer, [a["oid"] for a in keep], fetcher)
        by_oid = {a["oid"]: a for a in keep}
        for f in feats:
            oid = f["properties"][layer["oid"]]
            geom4326 = shape(f["geometry"])
            geom = gpd.GeoSeries([geom4326], crs=4326).to_crs(epsg).iloc[0]

            def lulc_class(g=geom):
                gbox = imagery.aligned_geobox(g.bounds, epsg)
                data, _, _ = imagery.lulc_data(cat, gbox, lulc_year)
                counters["land_cover_reads"] += 1
                return dominant_class(data, imagery.rasterize(g, gbox))

            yield {"id": str(by_oid[oid]["pid"]), "oid": oid, "county_acres": by_oid[oid]["county_acres"],
                   "geom": geom, "geom4326": geom4326, "lulc_class": lulc_class}


def run_site(row, parcels, cat, n, record):
    sid = row["site_id"]
    key = (row["state"], row["county"])
    if key not in pl.LAYERS:
        return {"site_id": sid, "status": "no layer registered for this county", "county": key[1]}
    layer = pl.LAYERS[key]
    fetcher = pl.Fetcher()
    epsg, site, site_class, site_area_ha, lulc_year = site_class_and_area(row, parcels, cat)
    ids = county_ids(layer, key, fetcher)
    order = seeded_order(ids["ids"], SEED)
    # keep away from every site-table parcel in the same state (all within this UTM zone or near it)
    others = [g.to_crs(epsg).geometry.union_all() for s, g in parcels.items()
              if load_sites_by_id()[s]["state"] == row["state"]]
    # parcels already drawn for other control sites in the same state count as taken:
    # the same seeded order would otherwise hand two similar-sized sites the same parcels
    for other_sid, rec in record["sites"].items():
        if other_sid != sid and rec.get("state") == row["state"]:
            for a in rec.get("accepted", []):
                f = RANDOM_DIR / f"{a['random_id']}.geojson"
                if f.exists():
                    others.append(gpd.read_file(f).to_crs(epsg).geometry.union_all())
    counters = {"examined": 0, "null_acreage": 0, "passed_acreage_screen": 0, "land_cover_reads": 0}
    accepted, rejected = select(candidate_stream(layer, order, epsg, fetcher, cat, lulc_year, site_area_ha, counters),
                                site_area_ha, site_class, others, n=n)
    RANDOM_DIR.mkdir(parents=True, exist_ok=True)
    out_accepted = []
    for a in accepted:
        rid = f"{sid}_r{a['k']}"
        gpd.GeoDataFrame([{"random_id": rid, "control_site": sid, "parcel_id": a["id"], "oid": a["oid"],
                           "county_acres": a["county_acres"], "half": a["half"]}],
                         geometry=[a["geom4326"]], crs=4326).to_file(RANDOM_DIR / f"{rid}.geojson", driver="GeoJSON")
        out_accepted.append({"random_id": rid, "parcel_id": a["id"], "oid": a["oid"], "county_acres": a["county_acres"],
                             "area_ha": round(a["area_ha"], 3), "lulc_class": a["lulc_class"], "half": a["half"],
                             "centroid_lonlat": [round(c, 5) for c in a["geom4326"].centroid.coords[0]]})
    reasons = {}
    for r in rejected:
        reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
    return {"site_id": sid, "status": "ok" if len(accepted) == n else f"shortfall: {len(accepted)} of {n}",
            "state": key[0], "county": key[1], "layer": layer["url"], "where": layer["where"],
            "ids_in_layer": ids["count"], "ids_fetched": ids["fetched"], "seed": SEED,
            "site_area_ha": round(site_area_ha, 3), "site_lulc_class": site_class, "lulc_year": lulc_year, "epsg": epsg,
            "counters": counters, "rejected_by_reason": reasons, "accepted": out_accepted,
            "bytes": fetcher.bytes, "requests": fetcher.requests, "finished": dt.datetime.now().isoformat(timespec="seconds")}


_SITES = None


def load_sites_by_id():
    global _SITES
    if _SITES is None:
        _SITES = {r["site_id"]: r for r in load_sites()}
    return _SITES


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    ap.add_argument("--n", type=int, default=N_PER_SITE)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    rows = load_sites()
    parcels = load_all_parcels(rows)
    record = json.loads(RECORD.read_text()) if RECORD.exists() else {"rules": None, "sites": {}}
    record["rules"] = {"n_per_site": a.n, "seed": SEED, "area_factor": 2.0, "acreage_screen_factors": [0.4, 2.5],
                       "min_distance_m": 600, "land_cover": "io-lulc-annual-v02 dominant class, year before the event, nodata ignored",
                       "halves": "first two accepted = calibration, next two = evaluation",
                       "no_reuse": "a parcel drawn for one control site is excluded (with the 600 m rule) for later sites in the same state; sites are processed in site-table order",
                       "max_ids_examined_per_site": MAX_EXAMINED}
    cat = imagery.open_catalog()
    for r in rows:
        sid = r["site_id"]
        if r["role"] not in ("positive_control", "negative_control") or (a.site and sid not in a.site):
            continue
        if sid not in parcels:
            record["sites"][sid] = {"site_id": sid, "status": "no site geometry"}
            continue
        if sid in record["sites"] and record["sites"][sid].get("status") == "ok" and not a.force:
            print(f"{sid}: done already", flush=True)
            continue
        for old in list(RANDOM_DIR.glob(f"{sid}_r*.geojson")):
            old.unlink()
        record["sites"].pop(sid, None)
        print(f"{sid}: start {dt.datetime.now():%H:%M:%S}", flush=True)
        res = run_site(r, parcels, cat, a.n, record)
        record["sites"][sid] = res
        RECORD.write_text(json.dumps(record, indent=1))
        print(f"{sid}: {res['status']}; examined {res.get('counters', {}).get('examined')}, rejected {res.get('rejected_by_reason')}, "
              f"{res.get('bytes', 0) / 1e6:.1f} MB in {res.get('requests')} requests", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
