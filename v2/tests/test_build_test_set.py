"""Turning an included Loudoun parcel (or group of parcels) into a site-table row."""

import build_test_set as b
import sites_check

INV = {"111111111111": {"Project": "45865 MARIES ROAD", "Owner": "MECP 1 ASHBURN 2 LLC", "PA_LEGAL_ACRE": 9.618, "Built_Status": "UNDER CONSTRUCTION"},
       "222222222222": {"Project": "45865 MARIES ROAD", "Owner": "MECP 1 ASHBURN 2 LLC", "PA_LEGAL_ACRE": 3.0, "Built_Status": "UNDER CONSTRUCTION"}}
DEC = {"pin": "111111111111", "decision": "include", "event_date": "2024-11-19", "event_kind": "grading bond applied",
       "event_record": "GBOND-2024-0245", "group": "sentinel_era", "first_building": "2025-03-01", "reason": ""}


def test_row_passes_the_version_1_table_checks_as_a_positive_control():
    row = b.loudoun_row(["111111111111"], INV, DEC)
    v1_row = {c: row[c] for c in sites_check.REQUIRED_COLUMNS}
    assert sites_check.check_rows([v1_row]) == []
    assert row["role"] == "positive_control" and row["analyzable"] == "yes"


def test_grading_bond_date_goes_in_permit_date_and_nowhere_else():
    row = b.loudoun_row(["111111111111"], INV, DEC)
    assert row["permit_date"] == "2024-11-19"
    assert row["groundbreaking_date"] == "" and row["construction_by_date"] == "" and row["operational_date"] == ""


def test_row_names_the_record_the_group_and_the_portal_search():
    row = b.loudoun_row(["111111111111"], INV, DEC)
    assert row["site_id"] == "t_lou_111111111111"
    assert row["event_record"] == "GBOND-2024-0245" and row["test_group"] == "sentinel_era" and row["date_precision"] == "day"
    assert row["source_url"].endswith("st=111111111111") and "m=3" in row["source_url"]
    assert "GBOND-2024-0245" in row["notes"] and "2025-03-01" in row["notes"]


def test_two_parcels_of_one_site_are_both_listed_and_acres_added():
    row = b.loudoun_row(["111111111111", "222222222222"], INV, DEC)
    assert "111111111111" in row["location_as_given"] and "222222222222" in row["location_as_given"]
    assert "12.618" in row["location_as_given"]


def test_status_follows_the_county_inventory():
    assert b.loudoun_row(["111111111111"], INV, DEC)["status"] == "under construction"
    inv = {"111111111111": {**INV["111111111111"], "Built_Status": "BUILT"}}
    assert b.loudoun_row(["111111111111"], inv, DEC)["status"] == "operating"
    inv = {"111111111111": {**INV["111111111111"], "Built_Status": "BULT/UNDER CONSTRUCTION"}}
    assert b.loudoun_row(["111111111111"], inv, DEC)["status"] == "under construction"


def test_owner_is_kept_only_when_it_is_a_company():
    assert b.company_or_blank("MECP 1 ASHBURN 2 LLC") == "MECP 1 ASHBURN 2 LLC"
    assert b.company_or_blank("SMITH JOHN A & MARY B") == ""
    assert b.company_or_blank("DIGITAL LOUDOUN 3 L P") == "DIGITAL LOUDOUN 3 L P"
    assert b.company_or_blank(None) == ""


def test_a_parcel_with_no_project_name_in_the_inventory_is_named_by_its_parcel_number():
    inv = {"111111111111": {**INV["111111111111"], "Project": None}}
    assert b.loudoun_row(["111111111111"], inv, DEC)["name"] == "Loudoun inventory parcel 111111111111"
