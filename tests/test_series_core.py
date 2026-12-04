"""Per-observation reductions and time windows (memo Section 6, items 3 to 5,
and the 2026-12-04 window decision)."""

import datetime as dt

import numpy as np
import pytest

from series_core import indices, monthly_composite, polygon_stats, scl_valid_mask, time_window


def test_scl_mask_drops_cloud_shadow_cloud_cirrus_snow_and_nodata():
    scl = np.array([[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]])
    m = scl_valid_mask(scl)
    assert m.tolist() == [[False, False, False, False], [True, True, True, True], [False, False, False, False]]


def test_indices_match_their_formulas_and_guard_zero_denominators():
    b2 = np.array([0.05, 0.0]); b4 = np.array([0.08, 0.0]); b8 = np.array([0.40, 0.0]); b11 = np.array([0.20, 0.0])
    ndvi, bsi = indices(b2, b4, b8, b11)
    assert np.isclose(ndvi[0], (0.40 - 0.08) / (0.40 + 0.08))
    assert np.isclose(bsi[0], ((0.20 + 0.08) - (0.40 + 0.05)) / ((0.20 + 0.08) + (0.40 + 0.05)))
    assert np.isnan(ndvi[1]) and np.isnan(bsi[1])


def test_polygon_stats_median_and_valid_share():
    arr = np.array([[1.0, 2.0, 3.0], [4.0, np.nan, 6.0], [7.0, 8.0, 9.0]])
    poly = np.array([[True, True, True], [True, True, True], [False, False, False]])
    valid = ~np.isnan(arr)
    out = polygon_stats(arr, poly, valid)
    assert out["median"] == pytest.approx(3.0)      # median of 1,2,3,4,6
    assert out["valid_share"] == pytest.approx(5 / 6)
    assert out["n_pixels"] == 6


def test_control_nan_inside_a_valid_mask_is_still_dropped():
    """A NaN index value (zero denominator) under a valid SCL pixel must not poison the median."""
    arr = np.array([[1.0, np.nan], [3.0, 5.0]])
    out = polygon_stats(arr, np.ones((2, 2), bool), np.ones((2, 2), bool))
    assert out["median"] == pytest.approx(3.0) and out["valid_share"] == pytest.approx(0.75)


def test_polygon_stats_with_no_valid_pixels_is_nan_not_an_error():
    arr = np.full((2, 2), np.nan); poly = np.ones((2, 2), bool)
    out = polygon_stats(arr, poly, ~np.isnan(arr))
    assert np.isnan(out["median"]) and out["valid_share"] == 0.0


def test_monthly_composite_takes_the_median_per_month_and_counts():
    dates = np.array(["2019-01-03", "2019-01-18", "2019-01-28", "2019-03-02"], dtype="datetime64[D]")
    vals = np.array([0.1, 0.8, 0.3, 0.9])  # median 0.3, mean 0.4: a mean would fail here
    out = monthly_composite(dates, vals)
    assert out["month"].tolist() == [np.datetime64("2019-01-15"), np.datetime64("2019-03-15")]
    assert out["value"].tolist() == [0.3, 0.9]
    assert out["n"].tolist() == [3, 1]


def test_control_monthly_composite_ignores_nan_observations():
    dates = np.array(["2019-01-03", "2019-01-18"], dtype="datetime64[D]")
    out = monthly_composite(dates, np.array([np.nan, 0.5]))
    assert out["value"].tolist() == [0.5] and out["n"].tolist() == [1]


def _row(**kw):
    base = dict(site_id="x", role="positive_control", groundbreaking_date="", permit_date="", construction_by_date="", operational_date="")
    base.update(kw); return base


def test_control_window_is_18_months_before_to_12_months_after_the_event():
    assert time_window(_row(groundbreaking_date="2024-04-01")) == (dt.date(2022, 10, 1), dt.date(2025, 4, 1))
    assert time_window(_row(permit_date="2021-04-30")) == (dt.date(2019, 10, 30), dt.date(2022, 4, 30))
    assert time_window(_row(construction_by_date="2020-01-03")) == (dt.date(2018, 7, 3), dt.date(2021, 1, 3))
    # month and year precision span the whole period
    assert time_window(_row(groundbreaking_date="2024-03")) == (dt.date(2022, 9, 1), dt.date(2025, 3, 31))
    assert time_window(_row(groundbreaking_date="2018")) == (dt.date(2016, 7, 1), dt.date(2019, 12, 31))


def test_announced_and_watch_windows_run_from_2017_to_today():
    today = dt.date(2026, 12, 4)
    assert time_window(_row(role="announced"), today=today) == (dt.date(2017, 1, 1), today)
    assert time_window(_row(role="watch"), today=today) == (dt.date(2017, 1, 1), today)


def test_negative_control_without_a_date_runs_from_2017():
    today = dt.date(2026, 12, 4)
    assert time_window(_row(role="negative_control"), today=today) == (dt.date(2017, 1, 1), today)


def test_time_window_treats_a_random_matched_parcel_like_its_control():
    # A random parcel carries its control site's dates and the role random_control;
    # it must get the same 18-months-before to 12-months-after window, not 2017 to today.
    row = {"role": "random_control", "groundbreaking_date": "2021-04-01", "construction_by_date": "", "permit_date": ""}
    start, end = time_window(row, today=dt.date(2026, 12, 4))
    assert (start, end) == (dt.date(2019, 10, 1), dt.date(2022, 4, 1))


def test_group_key_monthly_quarterly_and_unknown():
    import datetime as dt
    import pytest
    from run_series import group_key
    d = dt.date(2021, 8, 9)
    assert group_key(d, "monthly") == (2021, 8)
    assert group_key(d, "quarterly") == (2021, 2)
    with pytest.raises(ValueError):
        group_key(d, "weekly")


def test_run_metadata_names_the_read_rule_and_commit():
    from run_series import run_metadata
    m = run_metadata()
    assert m["read_rule"] == "one tile per solar day where one tile covers the window; else all tiles mosaicked"
    assert len(m["code_commit"]) >= 7


def test_bytes_record_clamps_a_negative_machine_wide_delta():
    from run_series import bytes_record
    rec = bytes_record(p_start=None, p_end=None, machine=-385_000_000)
    assert rec["bytes_total"] == 0 and rec["bytes_machine_wide"] == -385_000_000
    assert "negative" in rec["bytes_method"]
    rec2 = bytes_record(p_start=10, p_end=110, machine=500)
    assert rec2["bytes_total"] == 100 and rec2["bytes_method"].startswith("nettop")


def test_control_window_end_is_capped_at_today():
    """Added after a mutation sweep on 2026-12-04: removing the cap survived the suite."""
    import datetime as dt
    from series_core import time_window
    row = {"role": "positive_control", "groundbreaking_date": "2026-06-15"}
    start, end = time_window(row, today=dt.date(2026, 12, 4))
    assert end == dt.date(2026, 12, 4)
    assert start == dt.date(2024, 12, 15)
