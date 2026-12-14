"""Rules that decide which county-inventory parcels become test positives
(v2/MEMO.md Section 3). Pure logic on portal records; no network, no imagery."""

import datetime as dt

import test_set as ts


def plan(n, applied, typ="Grading - Grading Bond", status="Active Bond", done="", desc="", parcel="111"):
    return {"n": n, "a": applied, "t": typ, "c": done, "s": status, "p": parcel, "d": desc}


def permit(n, issued, typ="Building Commercial - New Construction", status="Finaled", parcel="111"):
    return {"n": n, "a": "", "t": typ, "c": issued, "s": status, "p": parcel, "d": ""}


def test_us_date_is_parsed_and_blank_is_none():
    assert ts.us_date("04/14/2021") == dt.date(2021, 4, 14)
    assert ts.us_date("") is None


def test_grading_bond_application_is_a_clearing_record():
    ev = ts.clearing_events([plan("GBOND-2021-0023", "04/14/2021")], [])
    assert [(e["date"], e["kind"], e["record"]) for e in ev] == [(dt.date(2021, 4, 14), "grading bond applied", "GBOND-2021-0023")]


def test_performance_bonds_and_site_plans_are_not_clearing_records():
    plans = [plan("PBOND-2021-0056", "03/23/2021", typ="Performance Bond"),
             plan("STMP-2020-0014", "10/08/2020", typ="Engineering Plan", done="07/20/2021", status="Approved")]
    assert ts.clearing_events(plans, []) == []


def test_withdrawn_or_void_grading_bond_is_ignored():
    plans = [plan("GBOND-2019-0001", "01/05/2019", status="Withdrawn"), plan("GBOND-2019-0002", "02/05/2019", status="Void")]
    assert ts.clearing_events(plans, []) == []


def test_early_grading_plan_counts_on_its_approval_date_not_its_application_date():
    p = plan("CPAP-2019-0029", "10/01/2019", typ="Engineering Plan", status="Approved", done="12/03/2019",
             desc="IAD001 : REQUEST APPROVAL OF CONSTRUCTION PLANS AND PROFILES (CPAP) FOR EARLY GRADING OF PAD SITE")
    ev = ts.clearing_events([p], [])
    assert [(e["date"], e["kind"]) for e in ev] == [(dt.date(2019, 12, 3), "early grading plan approved")]


def test_early_grading_plan_without_an_approval_date_is_ignored():
    p = plan("CPAP-2024-0001", "10/01/2024", typ="Engineering Plan", status="In Review", done="", desc="EARLY GRADING")
    assert ts.clearing_events([p], []) == []


def test_land_disturbance_permit_counts_on_its_issue_date():
    ev = ts.clearing_events([], [permit("X20190350001", "04/02/2019", typ="Land Disturbance - Infrastructure/Commercial", status="Issued")])
    assert [(e["date"], e["kind"]) for e in ev] == [(dt.date(2019, 4, 2), "land disturbance permit issued")]


def test_new_building_permit_is_a_building_record_but_an_alteration_is_not():
    permits = [permit("B1", "05/01/2010"), permit("B2", "05/01/2009", typ="Building Commercial - Alteration")]
    b = ts.building_events(permits)
    assert [(e["date"], e["record"]) for e in b] == [(dt.date(2010, 5, 1), "B1")]


def test_decision_takes_the_earliest_clearing_record_as_the_event():
    plans = [plan("GBOND-2023-0167", "11/29/2023"), plan("GBOND-2021-0023", "04/14/2021", status="Released")]
    d = ts.decide("111", plans, [], dev_pins=set())
    assert d["decision"] == "include" and d["event_date"] == "2021-04-14" and d["event_record"] == "GBOND-2021-0023"
    assert d["group"] == "sentinel_era"


def test_event_between_2014_and_mid_2017_goes_to_the_early_group():
    d = ts.decide("111", [plan("GBOND-2015-0008", "10/20/2015")], [], dev_pins=set())
    assert d["decision"] == "include" and d["group"] == "early"
    d = ts.decide("111", [plan("GBOND-2017-0100", "07/01/2017")], [], dev_pins=set())
    assert d["group"] == "sentinel_era"


def test_parcel_cleared_before_2014_is_left_out():
    plans = [plan("GBOND-2021-0023", "04/14/2021"), plan("GBOND-2008-0002", "06/01/2008", status="Released")]
    d = ts.decide("111", plans, [], dev_pins=set())
    assert d["decision"] == "exclude" and "before 2014" in d["reason"]


def test_new_building_before_the_grading_record_means_the_land_was_built_on_first():
    d = ts.decide("111", [plan("GBOND-2021-0023", "04/14/2021")], [permit("B1", "05/01/2010")], dev_pins=set())
    assert d["decision"] == "exclude" and "before 2014" in d["reason"] and "B1" in d["reason"]


def test_new_building_in_window_before_the_grading_record_is_left_out_as_undated_clearing():
    # the building proves the land was disturbed earlier, but a building permit does not date the clearing
    d = ts.decide("111", [plan("GBOND-2021-0023", "04/14/2021")], [permit("B1", "05/01/2016")], dev_pins=set())
    assert d["decision"] == "exclude" and "earlier new building" in d["reason"]


def test_new_building_after_the_grading_record_does_not_matter():
    d = ts.decide("111", [plan("GBOND-2021-0023", "04/14/2021")], [permit("B1", "11/01/2021")], dev_pins=set())
    assert d["decision"] == "include" and d["first_building"] == "2021-11-01"


def test_no_dated_clearing_record_is_left_out():
    d = ts.decide("111", [plan("STPL-2019-0002", "01/01/2019", typ="Engineering Plan")], [], dev_pins=set())
    assert d["decision"] == "exclude" and d["reason"] == "no dated clearing record"


def test_development_parcel_is_left_out_whatever_its_records():
    d = ts.decide("111", [plan("GBOND-2021-0023", "04/14/2021")], [], dev_pins={"111"})
    assert d["decision"] == "exclude" and d["reason"] == "development-set parcel"


def test_event_too_recent_for_a_full_after_window_is_left_out():
    d = ts.decide("111", [plan("GBOND-2026-0005", "03/01/2026")], [], dev_pins=set())
    assert d["decision"] == "exclude" and "12 months" in d["reason"]
    d = ts.decide("111", [plan("GBOND-2025-0200", "12/14/2025")], [], dev_pins=set())
    assert d["decision"] == "include"


def test_decision_waits_for_the_permit_lookup_before_including():
    d = ts.decide("111", [plan("GBOND-2021-0023", "04/14/2021")], None, dev_pins=set())
    assert d["decision"] == "needs permit lookup"


def test_parcels_sharing_one_event_record_and_touching_become_one_site():
    from shapely.geometry import box
    parcels = [{"pin": "A", "event_record": "GBOND-1", "geom": box(0, 0, 100, 100)},
               {"pin": "B", "event_record": "GBOND-1", "geom": box(100, 0, 200, 100)},
               {"pin": "C", "event_record": "GBOND-1", "geom": box(900, 0, 1000, 100)},
               {"pin": "D", "event_record": "GBOND-2", "geom": box(200, 0, 300, 100)}]
    groups = ts.group_sites(parcels)
    assert sorted(sorted(g) for g in groups) == [["A", "B"], ["C"], ["D"]]


def test_too_close_to_development_parcels_is_detected():
    from shapely.geometry import box
    dev = [box(0, 0, 100, 100)]
    assert ts.too_close(box(650, 0, 700, 100), dev) is True      # 550 m away
    assert ts.too_close(box(701, 0, 800, 100), dev) is False     # 601 m away


def test_a_house_or_an_electrical_permit_is_not_a_new_commercial_building():
    permits = [permit("R1", "05/01/1990", typ="Building Residential - New Construction"),
               permit("E1", "05/01/1995", typ="Electrical (Commercial) - New Construction"),
               permit("Z1", "05/01/1996", typ="Zoning (Commercial) - New Construction")]
    assert ts.building_events(permits) == []


def test_earliest_clearing_record_filed_under_another_main_parcel_leaves_the_parcel_out():
    # the portal lists the record under this parcel, but it is filed for a neighbor:
    # it cannot date this parcel's clearing, and it cannot be ruled out either
    plans = [plan("GBOND-2018-0214", "01/11/2018")]
    permits = [permit("X20160240001", "03/24/2016", typ="Land Disturbance", status="Released", parcel="999")]
    d = ts.decide("111", plans, permits, set())
    assert d["decision"] == "exclude" and "another main parcel" in d["reason"] and "X20160240001" in d["reason"]


def test_record_with_no_main_parcel_is_treated_like_another_parcels_record():
    plans = [plan("GBOND-2018-0214", "01/11/2018")]
    permits = [permit("X20134470001", "09/05/2015", typ="Land Disturbance", status="Released", parcel="")]
    assert ts.decide("111", plans, permits, set())["decision"] == "exclude"


def test_later_record_under_another_main_parcel_does_not_matter():
    plans = [plan("GBOND-2018-0214", "01/11/2018")]
    permits = [permit("GRADE-2025-000065", "06/23/2025", typ="Land Disturbance", status="Issued", parcel="999")]
    d = ts.decide("111", plans, permits, set())
    assert d["decision"] == "include" and d["event_record"] == "GBOND-2018-0214"


def test_new_building_before_the_event_leaves_the_parcel_out_even_under_another_main_parcel():
    plans = [plan("GBOND-2018-0214", "01/11/2018")]
    permits = [permit("B70214160100", "11/07/2015", parcel="999")]
    assert ts.decide("111", plans, permits, set())["decision"] == "exclude"
