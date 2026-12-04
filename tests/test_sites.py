"""Tests for the site table, data/sites.csv.

Each test states the fault it would catch. The failure controls at the bottom
plant that fault in a copy of the table and require the check to fail, so a
check that cannot fail is caught here too.
"""

import csv
import datetime as dt
from pathlib import Path

import pytest

from sites_check import (
    CONFIDENCE_VALUES,
    REQUIRED_COLUMNS,
    ROLE_VALUES,
    STATE_VALUES,
    STATUS_VALUES,
    check_rows,
    parse_partial_date,
)

PROJECT = Path(__file__).resolve().parents[1]
SITES_CSV = PROJECT / "data" / "sites.csv"


def load(path=SITES_CSV):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---- the real table ---------------------------------------------------------


def test_table_exists_and_has_rows():
    rows = load()
    assert len(rows) >= 28, "the final table must hold at least the 28 Step 0 rows"


def test_required_columns_present():
    with open(SITES_CSV, newline="", encoding="utf-8") as f:
        header = next(csv.reader(f))
    missing = [c for c in REQUIRED_COLUMNS if c not in header]
    assert not missing, f"missing columns: {missing}"


def test_site_ids_unique_and_snake_case():
    rows = load()
    ids = [r["site_id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate site_id"
    bad = [i for i in ids if not i or not all(ch.islower() or ch.isdigit() or ch == "_" for ch in i)]
    assert not bad, f"site_id not lowercase snake_case: {bad}"


@pytest.mark.parametrize("column", ["announced_date", "rezoning_date", "permit_date", "groundbreaking_date", "construction_by_date", "operational_date"])
def test_dates_are_blank_or_valid_iso(column):
    """Catches a typo like 2025-13-01 or a month name copied from a record."""
    rows = load()
    bad = []
    for r in rows:
        try:
            parse_partial_date(r[column])
        except ValueError:
            bad.append((r["site_id"], r[column]))
    assert not bad, f"{column}: {bad}"


def test_dates_not_in_the_future():
    rows = load()
    today = dt.date.today()
    bad = []
    for r in rows:
        for c in ("announced_date", "rezoning_date", "permit_date", "groundbreaking_date", "construction_by_date", "operational_date"):
            d = parse_partial_date(r[c])
            if d is not None and d > today:
                bad.append((r["site_id"], c, r[c]))
    assert not bad, f"dates after today: {bad}"


def test_confidence_values():
    rows = load()
    bad = [(r["site_id"], r["location_confidence"]) for r in rows if r["location_confidence"] not in CONFIDENCE_VALUES]
    assert not bad, f"location_confidence outside {sorted(CONFIDENCE_VALUES)}: {bad}"


def test_analyzable_only_for_parcel_or_address():
    """A town-level site must never be marked analyzable."""
    rows = load()
    bad = [
        (r["site_id"], r["location_confidence"], r["analyzable"])
        for r in rows
        if r["analyzable"] == "yes" and r["location_confidence"] not in {"parcel", "address"}
    ]
    assert not bad, f"analyzable=yes without parcel or address confidence: {bad}"


def test_analyzable_is_yes_or_no():
    rows = load()
    bad = [(r["site_id"], r["analyzable"]) for r in rows if r["analyzable"] not in {"yes", "no"}]
    assert not bad


def test_state_values():
    rows = load()
    bad = [(r["site_id"], r["state"]) for r in rows if r["state"] not in STATE_VALUES]
    assert not bad, f"state outside {sorted(STATE_VALUES)}: {bad}"


def test_role_values():
    rows = load()
    bad = [(r["site_id"], r["role"]) for r in rows if r["role"] not in ROLE_VALUES]
    assert not bad, f"role outside {sorted(ROLE_VALUES)}: {bad}"


def test_status_values():
    rows = load()
    bad = [(r["site_id"], r["status"]) for r in rows if r["status"] not in STATUS_VALUES]
    assert not bad, f"status outside {sorted(STATUS_VALUES)}: {bad}"


def test_positive_controls_have_a_construction_date_and_are_analyzable():
    """A positive control without a sourced construction date cannot be scored."""
    rows = load()
    bad = [
        r["site_id"]
        for r in rows
        if r["role"] == "positive_control"
        and (not (r["groundbreaking_date"] or r["permit_date"] or r["construction_by_date"]) or r["analyzable"] != "yes")
    ]
    assert not bad, f"positive controls missing a construction date or not analyzable: {bad}"


def test_control_positive_control_without_any_construction_date_is_caught():
    problems = check_rows(_with({"role": "positive_control", "groundbreaking_date": "", "permit_date": "", "construction_by_date": ""}))
    assert any("positive_control" in p for p in problems)
    # a dated upper bound alone is enough
    assert not any("positive_control" in p for p in check_rows(_with({"role": "positive_control", "groundbreaking_date": "", "permit_date": "", "construction_by_date": "2020-01-03"})))
    assert not any("positive_control" in p for p in check_rows(_with({"role": "positive_control", "groundbreaking_date": "", "permit_date": "2021-02-04", "construction_by_date": ""})))


def test_every_analyzable_row_and_control_has_a_source_url():
    """A blank URL is allowed only on a not_analyzable lead with no record opened."""
    rows = load()
    bad = [
        r["site_id"]
        for r in rows
        if not r["source_url"].startswith("http") and not (r["source_url"] == "" and r["role"] == "not_analyzable")
    ]
    assert not bad, f"rows without a source_url: {bad}"


def test_control_short_row_is_caught():
    """csv.DictReader fills a short row with None; the check must not skip it."""
    rows = load()
    rows[-1] = {**rows[-1], "notes": None}
    problems = check_rows(rows)
    assert any("missing column" in p for p in problems)


def test_control_url_without_host_is_caught():
    problems = check_rows(_with({"source_url": "http://"}))
    assert any("source_url" in p for p in problems)
    problems = check_rows(_with({"source_url": "https://example.org/a b"}))
    assert any("source_url" in p for p in problems)


def test_no_individual_names_in_known_rows():
    """The two rows that carried individuals' names in the draft must not carry them now."""
    rows = {r["site_id"]: r for r in load()}
    for sid, fragment in [("natelli_vance", "Galloway"), ("ironspur_forsyth", "Serber")]:
        assert fragment not in " ".join(rows[sid].values()), sid


def test_control_blank_url_on_control_is_caught():
    problems = check_rows(_with({"source_url": "", "role": "positive_control"}))
    assert any("source_url" in p for p in problems)


def test_no_em_dashes_anywhere():
    text = SITES_CSV.read_text(encoding="utf-8")
    assert "\u2014" not in text


def test_check_rows_passes_on_the_real_table():
    assert check_rows(load()) == []


# ---- failure controls: each planted fault must be caught --------------------


def _with(row_updates):
    rows = load()
    rows[0] = {**rows[0], **row_updates}
    return rows


def test_control_bad_date_is_caught():
    problems = check_rows(_with({"announced_date": "2025-13-01"}))
    assert any("announced_date" in p for p in problems)


def test_control_month_name_date_is_caught():
    problems = check_rows(_with({"groundbreaking_date": "March 2024"}))
    assert any("groundbreaking_date" in p for p in problems)


def test_control_month_only_date_keeps_its_month():
    """Caught a mutation that parsed YYYY-MM as January: the month must survive."""
    assert parse_partial_date("2024-03") == dt.date(2024, 3, 1)
    assert parse_partial_date("2024-03-15") == dt.date(2024, 3, 15)
    with pytest.raises(ValueError):
        parse_partial_date("2024-13")
    problems = check_rows(_with({"groundbreaking_date": "2024-13"}))
    assert any("groundbreaking_date" in p for p in problems)


def test_control_bad_confidence_is_caught():
    problems = check_rows(_with({"location_confidence": "approximate"}))
    assert any("location_confidence" in p for p in problems)


def test_control_town_marked_analyzable_is_caught():
    problems = check_rows(_with({"location_confidence": "town", "analyzable": "yes"}))
    assert any("analyzable" in p for p in problems)


def test_control_missing_column_is_caught():
    rows = load()
    rows = [{k: v for k, v in r.items() if k != "state"} for r in rows]
    problems = check_rows(rows)
    assert any("state" in p for p in problems)


def test_control_duplicate_id_is_caught():
    rows = load()
    rows.append(dict(rows[0]))
    problems = check_rows(rows)
    assert any("duplicate" in p for p in problems)


def test_control_future_date_is_caught():
    problems = check_rows(_with({"operational_date": "2999-01-01"}))
    assert any("operational_date" in p for p in problems)


def test_control_clean_table_has_no_problems():
    """The controls above only mean something if the clean table passes."""
    assert check_rows(load()) == []
