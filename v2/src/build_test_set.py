"""Build the held-out test set's positive sites (v2/MEMO.md Section 3).

Usage: python v2/src/build_test_set.py

Reads: the Loudoun County data-center inventory and its parcel outlines
(v2/data/raw/loudoun/, ignored by git), the committed portal lookup logs
(loudoun_plans.txt, loudoun_permits.txt) and the hand-checked table of sites
outside Loudoun (other_sites.csv). Writes: loudoun_decisions.csv (every
inventory parcel with its decision and reason), v2/data/test_sites.csv, the
inventory parcel numbers that the negative draw must skip, and one outline file
per site under v2/data/raw/parcels/ (ignored by git). Reads no imagery.
"""

import csv
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2paths as vp  # noqa: E402
import portal_log  # noqa: E402
import test_set as ts  # noqa: E402
import sites_check  # noqa: E402

PORTAL = "https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st="
INVENTORY_URL = "https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1"
EXTRA_COLUMNS = ["test_group", "date_precision", "event_record"]
with open(vp.DEV_SITES, newline="", encoding="utf-8") as _f:
    V1_COLUMNS = next(csv.reader(_f))  # same columns, same order as version 1
COLUMNS = V1_COLUMNS + EXTRA_COLUMNS
COMPANY_WORDS = re.compile(r"\b(LLC|L L C|INC|CORP|CORPORATION|LP|L P|LLLP|LTD|COMPANY|CO|TRUST|REIT|PARTNERS|PARTNERSHIP|ASSOCIATES|"
                           r"HOLDINGS|PROPERTIES|VENTURE|VENTURES|OWNER|PROPCO|AUTHORITY|ASSOCIATION|BANK|FUND|REALTY|DATA|CENTER|CENTERS|TECHNOLOGY)\b")
EPSG = 32618  # UTM 18N, Loudoun County


def company_or_blank(owner):
    """The owner as the county gives it, only when it is plainly a company."""
    owner = (owner or "").strip()
    return owner if COMPANY_WORDS.search(owner.upper()) else ""


def _status(built):
    return "under construction" if "UNDER CONSTRUCTION" in (built or "").upper() else "operating"


def loudoun_row(pins, inventory, dec):
    first = inventory[pins[0]]
    acres = round(sum(float(inventory[p]["PA_LEGAL_ACRE"]) for p in pins), 3)
    pin_text = ", ".join(f"PIN {p}" for p in pins)
    building = f" First new commercial building permit issued {dec['first_building']}." if dec.get("first_building") else " No new commercial building permit with an issue date was listed."
    return {
        "site_id": f"t_lou_{pins[0]}",
        "name": (first.get("Project") or "").strip() or f"Loudoun inventory parcel {pins[0]}",
        "developer": company_or_blank(first.get("Owner")),
        "state": "VA",
        "county": "Loudoun",
        "mw_stated": "",
        "status": _status(first.get("Built_Status")),
        "role": "positive_control",
        "status_detail": f"county inventory Built_Status: {first.get('Built_Status')}",
        "announced_date": "",
        "rezoning_date": "",
        "permit_date": dec["event_date"],
        "groundbreaking_date": "",
        "construction_by_date": "",
        "operational_date": "",
        "source_url": PORTAL + pins[0],
        "source_type": "Loudoun County LandMARC permit portal, plan and permit search by PIN (dates); "
                       "Loudoun County Existing_Data_Center_Parcel GIS layer (project, owner, PIN, acreage)",
        "location_as_given": f"{pin_text} ({acres} ac in the county inventory)",
        "location_confidence": "parcel",
        "geometry_used": "Loudoun County parcels layer, " + pin_text,
        "analyzable": "yes",
        "notes": f"Test-set positive. Earliest clearing-type record: {dec['event_record']}, {dec['event_kind']} {dec['event_date']}; "
                 f"scored as a lower bound, as in version 1.{building} "
                 "Log: v2/docs/test_set_search_2026-12-14/loudoun_decisions.csv",
        "test_group": dec["group"],
        "date_precision": "day",
        "event_record": dec["event_record"],
    }


def _dev_pins():
    text = vp.DEV_SITES.read_text(encoding="utf-8")
    pins = set(re.findall(r"\b\d{12}\b", text))
    rec = json.loads(vp.DEV_RANDOM.read_text())
    for s in rec["sites"].values():
        pins.update(str(a["parcel_id"]) for a in s.get("accepted", []))
    return pins


def main():
    import geopandas as gpd

    inv_raw = json.loads((vp.RAW / "loudoun" / "dc_layer.json").read_text())
    inventory = {}
    for f in inv_raw["features"]:
        inventory.setdefault(str(f["attributes"]["PA_MCPI"]), f["attributes"])
    parcels = gpd.read_file(vp.RAW / "loudoun" / "inventory_parcels.geojson").to_crs(EPSG)
    geom = {r.PA_MCPI: r.geometry for r in parcels.itertuples()}
    dev_geoms = [gpd.read_file(p).to_crs(EPSG).geometry.union_all()
                 for p in sorted(glob.glob(str(vp.DEV_PARCELS / "va" / "*.geojson")) + glob.glob(str(vp.DEV_PARCELS / "random" / "*.geojson")))]
    lines = (vp.SEARCH / "loudoun_plans.txt").read_text().splitlines()
    permits_file = vp.SEARCH / "loudoun_permits.txt"
    if permits_file.exists():
        lines += permits_file.read_text().splitlines()
    looked = portal_log.parse(lines)
    dev_pins = _dev_pins()

    decisions = []
    for pin in sorted(inventory):
        base = {"pin": pin, "event_date": "", "event_kind": "", "event_record": "", "group": "", "first_building": ""}
        if pin in dev_pins:
            d = {**base, "decision": "exclude", "reason": "development-set parcel"}
        elif pin not in geom:
            d = {**base, "decision": "exclude", "reason": "parcel number not in the county parcel layer"}
        elif ts.too_close(geom[pin], dev_geoms):
            d = {**base, "decision": "exclude", "reason": "within 600 m of a development parcel (portal not read)"}
        elif pin not in looked or looked[pin]["plans"] is None:
            d = {**base, "decision": "not looked up", "reason": "portal lookup missing"}
        else:
            d = ts.decide(pin, looked[pin]["plans"], looked[pin]["permits"], dev_pins)
        decisions.append(d)

    included = [d for d in decisions if d["decision"] == "include"]
    groups = ts.group_sites([{"pin": d["pin"], "event_record": d["event_record"], "geom": geom[d["pin"]]} for d in included])
    by_pin = {d["pin"]: d for d in decisions}
    rows = []
    for g in sorted(sorted(x) for x in groups):
        row = loudoun_row(g, inventory, by_pin[g[0]])
        rows.append(row)
        for p in g:
            by_pin[p]["site_id"] = row["site_id"]
        out = vp.TEST_PARCELS / "va" / f"{row['site_id']}.geojson"
        out.parent.mkdir(parents=True, exist_ok=True)
        sub = parcels[parcels.PA_MCPI.isin(g)].to_crs(4326).copy()
        sub["site_id"] = row["site_id"]
        sub.to_file(out, driver="GeoJSON")

    with open(vp.SEARCH / "loudoun_decisions.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["pin", "project", "built_status", "county_acres", "decision", "reason", "event_date", "event_kind", "event_record",
                "first_building", "group", "site_id"]
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for d in decisions:
            a = inventory[d["pin"]]
            w.writerow({"pin": d["pin"], "project": (a.get("Project") or "").strip(), "built_status": a.get("Built_Status"), "county_acres": a.get("PA_LEGAL_ACRE"),
                        **{k: d.get(k, "") for k in cols[4:]}})

    other = vp.SEARCH / "other_sites.csv"
    if other.exists():
        with open(other, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["decision"] == "include":
                    rows.append({c: r[c] for c in COLUMNS})

    problems = sites_check.check_rows([{c: r[c] for c in sites_check.REQUIRED_COLUMNS} for r in rows]) if rows else ["no rows"]
    if problems:
        raise SystemExit("test_sites.csv not written:\n" + "\n".join(problems))
    with open(vp.TEST_SITES, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    pins = {"VA|Loudoun": sorted(inventory)}
    more = vp.SEARCH / "other_inventory_pins.json"
    if more.exists():
        pins.update(json.loads(more.read_text()))
    (vp.SEARCH / "inventory_pins.json").write_text(json.dumps(pins, indent=0))

    tally = {}
    for d in decisions:
        key = d["decision"] + (": " + re.sub(r"[A-Z]*-?\d[\w-]*|\(.*?\)", "", d["reason"]).strip() if d["reason"] else "")
        tally[key] = tally.get(key, 0) + 1
    for k in sorted(tally):
        print(f"{tally[k]:4d}  {k}")
    print(f"sites written: {len(rows)}")


if __name__ == "__main__":
    main()
