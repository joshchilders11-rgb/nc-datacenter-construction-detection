"""Scoring against memo Section 7. The numbers here are the memo's and must
not move: 92 days, 30 days before a permit, 12 months after, 25 percent area."""

import datetime as dt

import pytest

from validate import date_rule, score_positive, score_negative, confusion_table

D = dt.date


def _row(**kw):
    base = dict(site_id="x", role="positive_control", groundbreaking_date="", permit_date="", construction_by_date="", operational_date="")
    base.update(kw); return base


def _res(cleared="yes", date="2020-06-15"):
    return {"cleared": cleared, "break_date": D.fromisoformat(date) if date else None}


# ---- which rule applies ---------------------------------------------------

def test_rule_selection():
    assert date_rule(_row(groundbreaking_date="2025-10-30")) == "day"
    assert date_rule(_row(groundbreaking_date="2024-03")) == "month"
    assert date_rule(_row(groundbreaking_date="2018")) == "year"
    assert date_rule(_row(construction_by_date="2020-01-03")) == "upper_bound"
    assert date_rule(_row(permit_date="2025-05-15")) == "lower_bound"
    # a groundbreaking day beats a permit lower bound when both exist (True North)
    assert date_rule(_row(groundbreaking_date="2019-05-14", permit_date="2019-04-02")) == "day"


# ---- day rule: 92 days ----------------------------------------------------

def test_day_rule_92_days_inclusive():
    row = _row(groundbreaking_date="2020-06-15")
    assert score_positive(row, _res(date="2020-09-15"))["detected"] is True   # 92 days after
    assert score_positive(row, _res(date="2020-09-16"))["detected"] is False  # 93 days
    assert score_positive(row, _res(date="2020-03-15"))["detected"] is True   # 92 days before
    assert score_positive(row, _res(date="2020-06-15"))["date_error_days"] == 0


def test_uncertain_is_a_miss():
    row = _row(groundbreaking_date="2020-06-15")
    out = score_positive(row, _res(cleared="uncertain", date="2020-06-15"))
    assert out["detected"] is False and out["reason"] == "uncertain"


# ---- month rule ---------------------------------------------------------------

def test_month_rule_runs_from_first_and_last_day_of_month():
    row = _row(groundbreaking_date="2024-03")
    assert score_positive(row, _res(date="2023-11-30"))["detected"] is True   # 92 days before Mar 1
    assert score_positive(row, _res(date="2023-11-29"))["detected"] is False
    assert score_positive(row, _res(date="2024-07-01"))["detected"] is True   # 92 days after Mar 31
    assert score_positive(row, _res(date="2024-07-02"))["detected"] is False
    assert score_positive(row, _res(date="2024-03-10"))["date_error_days"] is None  # not in the date-error table


# ---- year and upper bound ------------------------------------------------------

def test_year_rule_is_the_year_plus_92_days_each_side():
    row = _row(groundbreaking_date="2018")
    lo = D(2018, 1, 1) - dt.timedelta(days=92)  # 2017-10-01
    assert score_positive(row, _res(date=lo.isoformat()))["detected"] is True
    assert score_positive(row, _res(date=(lo - dt.timedelta(days=1)).isoformat()))["detected"] is False
    assert score_positive(row, _res(date="2019-04-02"))["detected"] is True
    assert score_positive(row, _res(date="2019-04-03"))["detected"] is False


def test_upper_bound_rule_twelve_months_before_plus_92_each_side():
    row = _row(construction_by_date="2020-01-03")
    assert score_positive(row, _res(date="2018-10-03"))["detected"] is True   # 2019-01-03 minus 92
    assert score_positive(row, _res(date="2018-10-02"))["detected"] is False
    assert score_positive(row, _res(date="2020-04-04"))["detected"] is True   # 2020-01-03 plus 92
    assert score_positive(row, _res(date="2020-04-05"))["detected"] is False


# ---- lower bound (permit) --------------------------------------------------------

def test_lower_bound_rule_minus_30_to_earlier_of_operational_or_12_months():
    row = _row(permit_date="2021-04-30", operational_date="2024-01-31")
    assert score_positive(row, _res(date="2021-03-31"))["detected"] is True
    assert score_positive(row, _res(date="2021-03-30"))["detected"] is False
    assert score_positive(row, _res(date="2022-04-30"))["detected"] is True
    assert score_positive(row, _res(date="2022-05-01"))["detected"] is False
    row2 = _row(permit_date="2021-04-30", operational_date="2021-10-01")
    assert score_positive(row2, _res(date="2021-10-01"))["detected"] is True
    assert score_positive(row2, _res(date="2021-10-02"))["detected"] is False


# ---- negatives and the table -------------------------------------------------------

def test_negative_scoring():
    assert score_negative(_res("yes"))["false_alarm"] is True
    assert score_negative(_res("no"))["false_alarm"] is False
    out = score_negative(_res("uncertain"))
    assert out["false_alarm"] is False and out["uncertain"] is True


def test_confusion_table_counts_and_rates():
    pos = [{"detected": True}, {"detected": True}, {"detected": False}, {"detected": False, "excluded_from_headline": True, "site_id": "quarry_commerce_center_chantilly"}]
    neg = [{"false_alarm": False, "uncertain": False}] * 9 + [{"false_alarm": True, "uncertain": False}]
    t = confusion_table(pos, neg)
    assert t["positives_scored"] == 3 and t["detected"] == 2
    assert t["detection_rate"] == pytest.approx(2 / 3)
    assert t["negatives_scored"] == 10 and t["false_alarms"] == 1
    assert t["false_alarm_rate"] == pytest.approx(0.1)
    assert t["meets_detection_target"] is False and t["meets_false_alarm_target"] is True
    # the all-sites rate is always reported next to the headline rate
    assert t["positives_all"] == 4 and t["detected_all"] == 2 and t["detection_rate_all"] == pytest.approx(0.5)
    assert t["excluded"] == ["quarry_commerce_center_chantilly"]


def test_control_area_rule_25_percent():
    row = _row(groundbreaking_date="2020-06-15")
    out = score_positive(row, {**_res(), "cleared_ha": 10.0}, naip_ha=8.0)
    assert out["area_ok"] is True   # 25 percent over
    out = score_positive(row, {**_res(), "cleared_ha": 10.1}, naip_ha=8.0)
    assert out["area_ok"] is False
