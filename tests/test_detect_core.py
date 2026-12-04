"""Step 3 glue: series to decision (memo Section 6), thresholds from the
calibration half (Section 7), Sentinel-1 agreement, JSON-safe output."""

import numpy as np
import pytest

from detect_core import (analyze, detection_series, jsonable, s1_agreement, thresholds_from_steps)


def _dates(n, start="2019-01-05", step_days=10):
    return np.datetime64(start) + np.arange(n) * np.timedelta64(step_days, "D")


def _seasonal(dates, amp=0.1):
    t = (dates - np.datetime64("2000-01-01")).astype("timedelta64[D]").astype(float) / 365.25
    return amp * np.sin(2 * np.pi * t)


def test_detection_series_all_plan_keeps_every_finite_observation_in_date_order():
    d = np.array(["2020-03-01", "2020-01-01", "2020-02-01"], dtype="datetime64[D]")
    v = np.array([0.3, 0.1, np.nan])
    out_d, out_v = detection_series(d, v, "all")
    assert out_d.tolist() == [np.datetime64("2020-01-01"), np.datetime64("2020-03-01")]
    assert out_v.tolist() == [0.1, 0.3]


def test_detection_series_monthly_plan_takes_one_median_per_month():
    d = np.array(["2020-01-03", "2020-01-20", "2020-02-10"], dtype="datetime64[D]")
    v = np.array([0.1, 0.3, 0.5])
    out_d, out_v = detection_series(d, v, "monthly")
    assert out_d.tolist() == [np.datetime64("2020-01-15"), np.datetime64("2020-02-15")]
    assert out_v.tolist() == [0.2, 0.5]


def test_analyze_finds_a_clear_step_and_says_yes():
    rng = np.random.default_rng(1)
    d = _dates(80)
    true_break = d[40]
    ndvi = _seasonal(d) + 0.6 - 0.5 * (d >= true_break) + rng.normal(0, 0.02, d.size)
    bsi = -0.1 + 0.3 * (d >= true_break) + rng.normal(0, 0.02, d.size)
    res = analyze(d, ndvi, d, bsi, {"ndvi_drop": 0.15, "bsi_rise": 0.10})
    assert res["cleared"] == "yes"
    assert abs((np.datetime64(res["break_date"]) - true_break).astype(int)) <= 10
    assert res["ndvi_step"] < -0.4 and res["bsi_step"] > 0.25


def test_analyze_says_no_when_there_is_no_step():
    rng = np.random.default_rng(2)
    d = _dates(80)
    res = analyze(d, _seasonal(d) + rng.normal(0, 0.02, 80), d, rng.normal(0, 0.02, 80), {"ndvi_drop": 0.15, "bsi_rise": 0.10})
    assert res["cleared"] == "no"


def test_analyze_is_uncertain_with_too_few_observations_and_does_not_raise():
    d = _dates(12)
    res = analyze(d, np.linspace(0.6, 0.1, 12), d, np.linspace(-0.1, 0.3, 12), {"ndvi_drop": 0.15, "bsi_rise": 0.10})
    assert res["cleared"] == "uncertain"
    assert "observations" in res["reason"]


def test_thresholds_are_the_requested_percentile_of_drop_and_rise_magnitudes():
    # NDVI steps are signed changes; a drop is a negative step, so the magnitude is -step
    ndvi_steps = np.array([-0.30, -0.10, 0.05, -0.20, 0.00])
    bsi_steps = np.array([0.20, 0.05, -0.02, 0.10, 0.00])
    t = thresholds_from_steps(ndvi_steps, bsi_steps, pct=50)
    assert t["ndvi_drop"] == pytest.approx(0.10)   # median of (0.30, 0.10, -0.05, 0.20, 0.00)
    assert t["bsi_rise"] == pytest.approx(0.05)
    t95 = thresholds_from_steps(ndvi_steps, bsi_steps, pct=95)
    assert t95["ndvi_drop"] > t["ndvi_drop"]


def test_s1_agreement_overlapping_window_with_a_vh_drop_agrees():
    rng = np.random.default_rng(3)
    d = _dates(60, step_days=12)
    vh = -0.2 - 1.5 * (d >= d[30]) + rng.normal(0, 0.2, 60)
    optical_window = (d[28], d[32])
    out = s1_agreement(d, vh, optical_window)
    assert out["agreement"] == "agree" and out["vh_step"] < -1.0


def test_s1_agreement_disagrees_when_its_break_is_elsewhere():
    rng = np.random.default_rng(4)
    d = _dates(60, step_days=12)
    vh = -0.2 - 1.5 * (d >= d[45]) + rng.normal(0, 0.2, 60)
    out = s1_agreement(d, vh, (d[10], d[14]))
    assert out["agreement"] == "disagree"


def test_s1_agreement_reports_no_data_when_the_series_is_short():
    d = _dates(10)
    assert s1_agreement(d, np.zeros(10), (d[2], d[4]))["agreement"] == "no data"


def test_jsonable_turns_numpy_dates_and_scalars_into_plain_values():
    out = jsonable({"a": np.datetime64("2020-01-15"), "b": (np.datetime64("2020-01-01"), np.datetime64("2020-02-01")),
                    "c": np.float64(1.5), "d": np.int64(3), "e": [np.float64(0.5)], "f": None})
    assert out == {"a": "2020-01-15", "b": ["2020-01-01", "2020-02-01"], "c": 1.5, "d": 3, "e": [0.5], "f": None}


def test_s1_agreement_disagrees_when_vh_rises_even_if_the_window_overlaps():
    rng = np.random.default_rng(5)
    d = _dates(60, step_days=12)
    vh = -0.2 + 1.5 * (d >= d[30]) + rng.normal(0, 0.2, 60)   # a rise, not the drop clearing gives
    out = s1_agreement(d, vh, (d[28], d[32]))
    assert out["agreement"] == "disagree" and out["vh_step"] > 1.0


def test_detection_series_quarterly_takes_one_median_per_quarter():
    import numpy as np
    from detect_core import detection_series
    dates = np.array(["2020-01-05", "2020-02-20", "2020-03-10", "2020-05-01"], dtype="datetime64[D]")
    vals = np.array([0.1, 0.5, 0.3, 0.9])
    d, v = detection_series(dates, vals, "quarterly")
    assert v.tolist() == [0.3, 0.9]
    assert d.size == 2


def test_detection_series_rejects_an_unknown_plan():
    import numpy as np
    import pytest
    from detect_core import detection_series
    with pytest.raises(ValueError):
        detection_series(np.array(["2020-01-05"], dtype="datetime64[D]"), np.array([0.1]), "weekly")
