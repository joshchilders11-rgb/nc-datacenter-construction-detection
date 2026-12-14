"""Checks on the committed test set itself: v2/data/test_sites.csv, the record of
negatives, and the logs they were built from."""

import csv
import datetime as dt
import json
import re

import portal_log
import sites_check
import v2paths as vp


def rows():
    with open(vp.TEST_SITES, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dev_ids():
    ids = set(re.findall(r"\b\d{12}\b", vp.DEV_SITES.read_text(encoding="utf-8")))
    with open(vp.DEV_SITES, newline="", encoding="utf-8") as f:
        dev_site_ids = {r["site_id"] for r in csv.DictReader(f)}
    for s in json.loads(vp.DEV_RANDOM.read_text())["sites"].values():
        ids.update(str(a["parcel_id"]) for a in s.get("accepted", []))
    return ids, dev_site_ids


def test_table_passes_the_version_1_checks():
    v1 = [{c: r[c] for c in sites_check.REQUIRED_COLUMNS} for r in rows()]
    assert sites_check.check_rows(v1) == []
    assert all(r["role"] == "positive_control" for r in rows())


def test_no_test_site_shares_a_parcel_number_or_site_id_with_development():
    ids, dev_site_ids = dev_ids()
    for r in rows():
        assert r["site_id"] not in dev_site_ids
        for pin in re.findall(r"\b\d{12}\b", r["location_as_given"]):
            assert pin not in ids, (r["site_id"], pin)


def test_every_event_is_inside_the_memo_window():
    for r in rows():
        d = r["groundbreaking_date"] or r["construction_by_date"] or r["permit_date"]
        first = dt.date.fromisoformat((d + "-01")[:10] if len(d) == 7 else d)
        assert dt.date(2014, 1, 1) <= first <= dt.date(2025, 12, 14), r["site_id"]
        assert r["test_group"] == ("early" if first < dt.date(2017, 7, 1) else "sentinel_era"), r["site_id"]


def test_every_loudoun_date_is_the_earliest_clearing_record_in_the_portal_log():
    lines = (vp.SEARCH / "loudoun_plans.txt").read_text().splitlines() + (vp.SEARCH / "loudoun_permits.txt").read_text().splitlines()
    looked = portal_log.parse(lines)
    import test_set as ts
    n = 0
    for r in rows():
        if r["county"] != "Loudoun":
            continue
        n += 1
        dates = []
        for pin in re.findall(r"\b\d{12}\b", r["location_as_given"]):
            ev = ts.clearing_events(looked[pin]["plans"], looked[pin]["permits"] or [])
            assert ev, pin
            dates.append(ev[0])
            assert looked[pin]["permits"] is not None, f"permit module not read for {pin}"
        first = min(dates, key=lambda e: e["date"])
        assert r["permit_date"] == first["date"].isoformat() and r["event_record"] == first["record"], r["site_id"]
    assert n > 0


def test_every_positive_has_two_negatives_drawn_with_the_new_seed_and_none_is_a_known_parcel():
    rec = json.loads(vp.TEST_RANDOM.read_text())
    assert rec["rules"]["seed"] == 20261214
    ids, _ = dev_ids()
    inventory = set().union(*json.loads((vp.SEARCH / "inventory_pins.json").read_text()).values())
    seen = set()
    for r in rows():
        s = rec["sites"][r["site_id"]]
        assert s["status"] == "ok" and len(s["accepted"]) == 2, r["site_id"]
        for a in s["accepted"]:
            pid = str(a["parcel_id"])
            assert pid not in ids and pid not in inventory and pid not in seen, (r["site_id"], pid)
            seen.add(pid)


def test_every_inventory_parcel_has_a_decision_and_a_reason():
    with open(vp.SEARCH / "loudoun_decisions.csv", newline="", encoding="utf-8") as f:
        d = list(csv.DictReader(f))
    inv = json.loads((vp.SEARCH / "inventory_pins.json").read_text())["VA|Loudoun"]
    assert sorted(x["pin"] for x in d) == sorted(inv) and len(inv) == 137
    assert all(x["decision"] in {"include", "exclude"} for x in d)
    assert all(x["reason"] for x in d if x["decision"] == "exclude")
    assert all(x["site_id"] for x in d if x["decision"] == "include")


def test_no_committed_file_carries_an_em_dash_or_a_signed_url():
    for p in list(vp.SEARCH.glob("*")) + [vp.TEST_SITES, vp.TEST_RANDOM]:
        t = p.read_text(encoding="utf-8")
        assert "—" not in t, p.name
        assert not re.search(r"[?&]sig=", t), p.name  # the portal's own search links carry st=<parcel>, which is not a signature
