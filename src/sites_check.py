"""Checks for the site table (data/sites.csv).

check_rows(rows) returns a list of problem strings; an empty list means the
table passes. tests/test_sites.py runs it on the real table and on copies with
planted faults, so every check here has been shown to fail.
"""

import datetime as dt
import sys
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED_COLUMNS = [
    "site_id",
    "name",
    "developer",
    "state",
    "county",
    "mw_stated",
    "status",
    "role",
    "announced_date",
    "rezoning_date",
    "permit_date",
    "groundbreaking_date",
    "construction_by_date",
    "operational_date",
    "source_url",
    "source_type",
    "location_as_given",
    "location_confidence",
    "geometry_used",
    "analyzable",
    "notes",
]

DATE_COLUMNS = ["announced_date", "rezoning_date", "permit_date", "groundbreaking_date", "construction_by_date", "operational_date"]

CONFIDENCE_VALUES = {"parcel", "address", "town", "county"}
STATE_VALUES = {"NC", "VA", "SC", "GA"}
ROLE_VALUES = {"positive_control", "negative_control", "announced", "watch", "not_analyzable"}
STATUS_VALUES = {
    "announced",
    "rezoned",
    "rezoning pending",
    "permitted",
    "under construction",
    "operating",
    "withdrawn",
    "denied",
    "canceled",
    "contested",
    "unknown",
}


def parse_partial_date(text):
    """Return a date for '', 'YYYY', 'YYYY-MM' or 'YYYY-MM-DD'; None for blank.

    A partial date resolves to the first day of its period. Anything else
    raises ValueError, so a month name copied from a record is rejected.
    """
    text = (text or "").strip()
    if not text:
        return None
    parts = text.split("-")
    if not all(p.isdigit() for p in parts):
        raise ValueError(f"not a numeric ISO date: {text!r}")
    if len(parts) == 1 and len(parts[0]) == 4:
        return dt.date(int(parts[0]), 1, 1)
    if len(parts) == 2 and len(parts[0]) == 4 and len(parts[1]) == 2:
        return dt.date(int(parts[0]), int(parts[1]), 1)
    if len(parts) == 3 and len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2:
        return dt.date(int(parts[0]), int(parts[1]), int(parts[2]))
    raise ValueError(f"not YYYY, YYYY-MM or YYYY-MM-DD: {text!r}")


def is_url(text):
    """True for an http(s) URL with a host and no whitespace or control characters."""
    if not text or any(ch.isspace() or ord(ch) < 32 for ch in text):
        return False
    parts = urlsplit(text)
    return parts.scheme in {"http", "https"} and bool(parts.netloc)


def check_rows(rows, today=None):
    today = today or dt.date.today()
    problems = []
    if not rows:
        return ["table has no rows"]
    # Every row must carry every required column (csv.DictReader fills short
    # rows with None and long rows with a restkey, so check each row, not the header).
    for i, r in enumerate(rows):
        missing = [c for c in REQUIRED_COLUMNS if c not in r or r[c] is None]
        if missing:
            problems.append(f"row {i} ({r.get('site_id')}): missing column(s): {missing}")
        if None in r:
            problems.append(f"row {i} ({r.get('site_id')}): more cells than columns")
    if problems:
        return problems

    seen = set()
    for r in rows:
        sid = r["site_id"]
        if sid in seen:
            problems.append(f"duplicate site_id: {sid}")
        seen.add(sid)
        if not sid or not all(ch.islower() or ch.isdigit() or ch == "_" for ch in sid):
            problems.append(f"site_id not lowercase snake_case: {sid!r}")
        for c in DATE_COLUMNS:
            try:
                d = parse_partial_date(r[c])
            except ValueError as e:
                problems.append(f"{sid}: {c}: {e}")
                continue
            if d is not None and d > today:
                problems.append(f"{sid}: {c} is after today: {r[c]}")
        if r["location_confidence"] not in CONFIDENCE_VALUES:
            problems.append(f"{sid}: location_confidence not allowed: {r['location_confidence']!r}")
        if r["analyzable"] not in {"yes", "no"}:
            problems.append(f"{sid}: analyzable must be yes or no: {r['analyzable']!r}")
        if r["analyzable"] == "yes" and r["location_confidence"] not in {"parcel", "address"}:
            problems.append(f"{sid}: analyzable=yes but location_confidence is {r['location_confidence']}")
        if r["state"] not in STATE_VALUES:
            problems.append(f"{sid}: state not allowed: {r['state']!r}")
        if r["role"] not in ROLE_VALUES:
            problems.append(f"{sid}: role not allowed: {r['role']!r}")
        if r["status"] not in STATUS_VALUES:
            problems.append(f"{sid}: status not allowed: {r['status']!r}")
        # A positive control needs a construction date from a record: the start
        # date (groundbreaking_date), a dated lower bound (permit_date, the
        # land-disturbance permit or coverage issue date) or a dated upper bound,
        # a record that construction was under way by that date (construction_by_date).
        if r["role"] == "positive_control" and (
            not (r["groundbreaking_date"] or r["permit_date"] or r["construction_by_date"]) or r["analyzable"] != "yes"
        ):
            problems.append(f"{sid}: positive_control needs a groundbreaking_date, permit_date or construction_by_date, and analyzable=yes")
        # Every analyzable row and every control needs a primary record. A blank
        # URL is allowed only for a not_analyzable row (a lead with no record opened).
        if not is_url(r["source_url"]) and not (r["source_url"] == "" and r["role"] == "not_analyzable"):
            problems.append(f"{sid}: source_url is not a URL")
        if any("\u2014" in v for v in r.values()):
            problems.append(f"{sid}: em dash in a cell")
    return problems


def main(argv):
    import csv

    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "data" / "sites.csv"
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    problems = check_rows(rows)
    for p in problems:
        print(p)
    print(f"{len(rows)} rows, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
