"""Build data/sites.csv from the Step 0 draft and the out-of-state control rows.

Inputs
  data/sites_draft.csv            the 28 North Carolina rows from Step 0, unchanged
  data/sites_out_of_state.csv     control rows for Virginia, South Carolina and
                                  Georgia, hand-written from the 2026-12-03 logs
Output
  data/sites.csv                  one table, controlled vocabularies, checked by
                                  src/sites_check.py and tests/test_sites.py

Every value still comes from the record named in source_url. This script only
adds the controlled columns (state, status, role, status_detail,
permit_date, construction_by_date, operational_date), applies the Catawba parcel findings of 2026-12-03, and
removes one individual's name that the draft carried from a rezoning record
(parcel owner names stay out of the repo).
"""

import csv
import sys
from pathlib import Path

from sites_check import REQUIRED_COLUMNS, check_rows

PROJECT = Path(__file__).resolve().parents[1]
DRAFT = PROJECT / "data" / "sites_draft.csv"
OUT_OF_STATE = PROJECT / "data" / "sites_out_of_state.csv"
OUT = PROJECT / "data" / "sites.csv"

COLUMNS = REQUIRED_COLUMNS[: REQUIRED_COLUMNS.index("role") + 1] + ["status_detail"] + REQUIRED_COLUMNS[
    REQUIRED_COLUMNS.index("role") + 1 :
]

# site_id -> (controlled status, role). The draft's long status text moves to
# status_detail. Roles follow SCOPING_MEMO.md Sections 2 and 3.
NC_STATUS_ROLE = {
    "amazon_richmond": ("under construction", "positive_control"),
    "natelli_vance": ("rezoned", "watch"),
    "newhill_apex": ("rezoning pending", "negative_control"),
    "tarboro_netzero": ("denied", "negative_control"),
    "kingsboro_netzero": ("withdrawn", "not_analyzable"),
    "ecotip_chatham": ("contested", "announced"),
    "raleigh_ax0926": ("withdrawn", "not_analyzable"),
    "enovum_nc1_madison": ("operating", "watch"),
    "enovum_nc2_nc3_yadkin": ("announced", "not_analyzable"),
    "ironspur_forsyth": ("rezoning pending", "negative_control"),
    "impactdata_greensboro": ("announced", "not_analyzable"),
    "dcblox_highpoint": ("unknown", "not_analyzable"),
    "project_delta_stokes": ("rezoned", "announced"),
    "apple_maiden": ("operating", "not_analyzable"),
    "microsoft_boyd_farms": ("under construction", "positive_control"),
    "microsoft_lyle_creek": ("under construction", "positive_control"),
    "digipowerx_hildebran": ("unknown", "not_analyzable"),
    "microsoft_person": ("announced", "not_analyzable"),
    "google_lenoir": ("operating", "not_analyzable"),
    "meta_forest_city": ("operating", "not_analyzable"),
    "core_scientific_marble": ("operating", "watch"),
    "powerhouse_charlotte": ("rezoned", "announced"),
    "compass_statesville": ("rezoned", "announced"),
    "tract_mooresville": ("unknown", "negative_control"),
    "digitalrealty_moores_chapel": ("rezoned", "announced"),
    "digitalrealty_clt16": ("unknown", "not_analyzable"),
    "edged_long_ferry_rowan": ("rezoned", "announced"),
    "flexential_salisbury": ("rezoned", "announced"),
}

# Field replacements applied to the draft rows. Each one names its reason.
NC_OVERRIDES = {
    # The draft copied individuals' names from rezoning records (the Vance
    # County landowner; the Forsyth County petitioners). Project rule: parcel
    # owner and petitioner names of individuals stay out of the repo. Company
    # names stay.
    "natelli_vance": {"developer": "Natelli Holdings, LLC (applicant)"},
    # Parcels fixed on 2026-12-03 from the NC OneMap parcel layer (owner
    # MICROSOFT CORPORATION, a company) cross-checked to the Catawba County
    # Basemap layer, with the Maiden road-closure resolutions and the Conover
    # rezoning ordinance tying the parcels to the projects. Log:
    # docs/site_search_2026-12-03/catawba_parcels.md
    "microsoft_boyd_farms": {
        "location_as_given": "'off Zeb Haynes Road in Maiden, North Carolina' (Microsoft); assessor site address 1250 OLD MAIDEN RD, PIN 363707699340, 296.02 GIS acres, Plat 86-21, Deed Book/Page 3829/1469 (NC OneMap parcels, Catawba County); 1260 Old Maiden Rd is a listing address only",
        "location_confidence": "parcel",
        "geometry_used": "to build: NC OneMap parcels PARNO 363707699340 (296.02 gisacres) plus adjoining 363711762766 (0.85) and 363711669790 (2.64), Catawba County, cross-checked to the county Basemap FeatureServer layer 2",
        "analyzable": "yes",
        "source_type": "developer construction-update page (date); NC OneMap and Catawba County parcel layers (location); Town of Maiden minutes 2023-10-10 and 2023-11-14 (road closure as 'the primary entrance for the Microsoft project')",
        "notes": "Positive control. Construction start 2024-04-01 is Microsoft's own statement, not a permit. Parcel ownership plus the Maiden road-closure resolutions (Res. #06-2024 intent, Res. #08-2024 order closing Old Maiden Road) tie the parcel to the project; the parcel intersects the Maiden city limit and ETJ. No rezoning found. Log: docs/site_search_2026-12-03/catawba_parcels.md and docs/site_search_2026-12-02/catawba_west.md",
    },
    "microsoft_lyle_creek": {
        "location_as_given": "'along NC HWY 16 ... behind the Smithfield development', '220 +/- acres' (City of Conover Developments page); assessor site address 1723 N NC 16 HWY, PIN 374207698666, 221.01 GIS acres, Plat 86-24, Deed Book/Page 3829/1464 (NC OneMap parcels); 1521 N NC 16 Hwy is a listing address only",
        "location_confidence": "parcel",
        "geometry_used": "to build: NC OneMap parcel PARNO 374207698666 (221.01 gisacres), Catawba County, cross-checked to the county Basemap FeatureServer layer 2; inside the Conover city limit polygon",
        "analyzable": "yes",
        "rezoning_date": "2022-10-03",
        "source_type": "developer construction-update page (date); NC OneMap and Catawba County parcel layers (location); Conover Council Action Report 2022-10-03, Ordinance 35-22 (rezoning of the tracts including PIN 374207698666 to M-1-CD)",
        "notes": "Positive control. Construction start March 2024 is Microsoft's own statement, not a permit. The Conover action report of 2022-10-03 names PIN 374207698666 among the rezoned tracts but does not name the applicant; four other PINs in that ordinance no longer exist in OneMap (recombination inferred, not recorded). Log: docs/site_search_2026-12-03/catawba_parcels.md and docs/site_search_2026-12-02/catawba_west.md",
    },
    "ironspur_forsyth": {
        "developer": "petitioners: Wall Family of North Carolina, LLC and four individual landowners named in docket F-1669 (names withheld here); Drox Group named only in news",
        "status_detail": "Planning Board recommended denial 2026-06-11 (record); the commissioners' denial of 2026-07-30 is news only, so the controlled status is rezoning pending; negative control because no approval is on record",
    },
    "tract_mooresville": {
        "status_detail": "no approval on record: Planning Board recommended approval 2025-04-22, the item never reached the Town Board; withdrawal (Aug 2025) is news only, so the controlled status is unknown",
    },
    "flexential_salisbury": {
        "mw_stated": "55 (developer Q&A posted by the City: 'The facility is designed for a total utility draw of 55 megawatts.')",
    },
}

# Substring fixes from the 2026-12-04 cross-check of the table against the
# logs (docs/site_search_2026-12-03/crosscheck_2026-12-04.md). Each pair must
# match exactly one cell or the build stops.
NC_TEXT_FIXES = {
    "amazon_richmond": [("first foundations 2026-01-15 (county manager reports in minutes)",
                         "foundations for the first building 'will begin on January 15th' per the county manager's report in the minutes (a plan, not a completed event)")],
    "newhill_apex": [("Apex adopted a 12-month data-center moratorium effective 2026-04-28.",
                      "Apex considered a 12-month data-center moratorium at its 2026-04-14 meeting (packet opened); the adoption vote is news only.")],
    "edged_long_ferry_rowan": [("exempt from the county's one-year moratorium (Apr 2026)",
                                "exempt from the county's one-year moratorium (hearing notice dated 2026-04-06 for 2026-04-20; a July 2026 notice confirms adoption without dating the vote)")],
}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build():
    rows = []
    for r in read(DRAFT):
        sid = r["site_id"]
        status, role = NC_STATUS_ROLE[sid]
        out = {c: r.get(c, "") for c in COLUMNS}
        out["state"] = "NC"
        out["status_detail"] = r["status"]
        out["status"] = status
        out["role"] = role
        out["operational_date"] = ""
        out["construction_by_date"] = ""
        out["permit_date"] = ""
        out.update(NC_OVERRIDES.get(sid, {}))
        for old, new in NC_TEXT_FIXES.get(sid, []):
            hits = [c for c in COLUMNS if old in out[c]]
            if len(hits) != 1:
                raise SystemExit(f"{sid}: text fix {old[:40]!r} matched {len(hits)} cells, expected 1")
            out[hits[0]] = out[hits[0]].replace(old, new)
        rows.append(out)

    if OUT_OF_STATE.exists():
        for r in read(OUT_OF_STATE):
            missing = [c for c in COLUMNS if c not in r]
            if missing:
                raise SystemExit(f"{OUT_OF_STATE.name}: row {r.get('site_id')} lacks {missing}")
            rows.append({c: r[c] for c in COLUMNS})
    else:
        print(f"note: {OUT_OF_STATE.name} not present; writing North Carolina rows only")

    problems = check_rows(rows)
    if problems:
        for p in problems:
            print(p)
        raise SystemExit(f"{len(problems)} problems; sites.csv not written")

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    by_state = {}
    for r in rows:
        by_state[r["state"]] = by_state.get(r["state"], 0) + 1
    print(f"wrote {OUT.relative_to(PROJECT)}: {len(rows)} rows, by state {by_state}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    build()
