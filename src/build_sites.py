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
operational_date), applies the Catawba parcel findings of 2026-12-03, and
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
    "ironspur_forsyth": ("denied", "negative_control"),
    "impactdata_greensboro": ("announced", "not_analyzable"),
    "dcblox_highpoint": ("unknown", "not_analyzable"),
    "project_delta_stokes": ("rezoned", "announced"),
    "apple_maiden": ("operating", "not_analyzable"),
    "microsoft_boyd_farms": ("under construction", "not_analyzable"),
    "microsoft_lyle_creek": ("under construction", "not_analyzable"),
    "digipowerx_hildebran": ("unknown", "not_analyzable"),
    "microsoft_person": ("announced", "not_analyzable"),
    "google_lenoir": ("operating", "not_analyzable"),
    "meta_forest_city": ("operating", "not_analyzable"),
    "core_scientific_marble": ("operating", "watch"),
    "powerhouse_charlotte": ("rezoned", "announced"),
    "compass_statesville": ("rezoned", "announced"),
    "tract_mooresville": ("withdrawn", "negative_control"),
    "digitalrealty_moores_chapel": ("rezoned", "announced"),
    "digitalrealty_clt16": ("unknown", "not_analyzable"),
    "edged_long_ferry_rowan": ("rezoned", "announced"),
    "flexential_salisbury": ("rezoned", "announced"),
}

# Field replacements applied to the draft rows. Each one names its reason.
NC_OVERRIDES = {
    # The draft copied the landowner's name from the Vance County minutes.
    # Project rule: parcel owner names stay out of the repo.
    "natelli_vance": {"developer": "Natelli Holdings, LLC (applicant)"},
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
        out.update(NC_OVERRIDES.get(sid, {}))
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
