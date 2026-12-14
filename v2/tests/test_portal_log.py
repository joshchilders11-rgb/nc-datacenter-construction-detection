"""The committed log of portal lookups (one line per clearing-type record, or one
empty line per parcel that had none) and how it is read back into records."""

import pytest

import portal_log as plog

LINES = """\
# pin|module|found|parsed|record|kind|applied|done|status|main_parcel
111|plans|13|13|GBOND-2025-0028|GB|02/26/2025||Active Bond|111
111|plans|13|13|CPAP-2019-0029|EG|10/01/2019|12/03/2019|Approved|222
333|plans|4|4||||||
111|permits|40|40|X20190350001|LD|02/19/2019|04/02/2019|Issued|111
111|permits|40|40|B1|NB|01/01/2020|03/17/2020|Finaled|111
""".splitlines()


def test_lines_become_records_the_rules_can_read():
    by_pin = plog.parse(LINES)
    assert set(by_pin) == {"111", "333"}
    plans = by_pin["111"]["plans"]
    assert plans[0] == {"n": "GBOND-2025-0028", "a": "02/26/2025", "c": "", "s": "Active Bond", "p": "111",
                        "t": "Grading - Grading Bond", "d": ""}
    assert plans[1]["d"] == "early grading" and plans[1]["c"] == "12/03/2019" and plans[1]["p"] == "222"
    permits = by_pin["111"]["permits"]
    assert permits[0]["t"] == "Land Disturbance" and permits[0]["c"] == "04/02/2019"
    assert permits[1]["t"] == "Building Commercial - New Construction"


def test_a_parcel_with_no_clearing_record_is_still_listed_with_its_counts():
    by_pin = plog.parse(LINES)
    assert by_pin["333"]["plans"] == [] and by_pin["333"]["plans_found"] == 4


def test_permits_stay_none_until_the_permit_module_was_read_for_that_parcel():
    by_pin = plog.parse(LINES)
    assert by_pin["333"]["permits"] is None
    assert by_pin["111"]["permits_found"] == 40


def test_a_lookup_that_did_not_read_every_result_is_refused():
    bad = ["111|plans|130|100|GBOND-1|GB|01/01/2020||Active Bond|111"]
    with pytest.raises(ValueError, match="111.*100 of 130"):
        plog.parse(bad)


def test_unknown_kind_or_wrong_field_count_is_refused():
    with pytest.raises(ValueError):
        plog.parse(["111|plans|1|1|X|ZZ|01/01/2020||Approved|111"])
    with pytest.raises(ValueError):
        plog.parse(["111|plans|1|1|X"])


def test_checksum_is_stable_and_changes_with_one_character():
    a = plog.checksum(["111|plans|1|1|GBOND-1|GB|01/01/2020||Active Bond|111"])
    b = plog.checksum(["111|plans|1|1|GBOND-1|GB|01/01/2021||Active Bond|111"])
    assert a != b and a == plog.checksum(["111|plans|1|1|GBOND-1|GB|01/01/2020||Active Bond|111"])
