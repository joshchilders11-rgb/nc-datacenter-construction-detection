"""Single-step seasonal regression (memo Section 6).

Synthetic site-minus-ring series: constant + annual + semi-annual terms,
noise, and one step at a known date. The fit must find the date, the window
must contain it, and a series without a step must not report one.
"""

import datetime as dt

import numpy as np
import pytest

from breaks import decide, fit_step, harmonic_design

RNG = np.random.default_rng(20261204)


def _dates(start="2019-01-03", years=3.0, mean_gap_days=7.0, n=None):
    """Irregular observation dates, like a cloud-masked Sentinel-2 series."""
    gaps = RNG.exponential(mean_gap_days, size=n or int(365 * years / mean_gap_days))
    t0 = dt.datetime.fromisoformat(start)
    out = [t0]
    for g in gaps:
        out.append(out[-1] + dt.timedelta(days=float(max(1.0, g))))
    return np.array(out[:-1], dtype="datetime64[s]")


def _series(dates, step_date=None, step=-0.4, noise=0.03, amp=0.12):
    t = (dates - np.datetime64("2019-01-01")).astype("timedelta64[s]").astype(float) / 86400 / 365.25
    y = 0.05 + amp * np.sin(2 * np.pi * t) + 0.3 * amp * np.cos(4 * np.pi * t) + RNG.normal(0, noise, len(t))
    if step_date is not None:
        y = y + step * (dates >= np.datetime64(step_date))
    return y


def test_design_matrix_has_constant_two_harmonic_pairs_and_a_step():
    dates = _dates(n=30)
    X = harmonic_design(dates, break_index=10)
    assert X.shape == (30, 6)
    assert np.all(X[:, 0] == 1)
    assert np.all(X[:10, 5] == 0) and np.all(X[10:, 5] == 1)


def test_finds_the_step_date_and_window_contains_it():
    dates = _dates()
    truth = np.datetime64("2020-06-15")
    y = _series(dates, step_date=truth)
    r = fit_step(dates, y)
    assert abs((r["break_date"] - truth) / np.timedelta64(1, "D")) <= 21
    assert r["window"][0] <= truth <= r["window"][1]
    assert -0.5 < r["step"] < -0.3
    assert r["n_obs"] == len(dates)


def test_window_is_wider_than_a_point_and_reports_two_dates():
    dates = _dates()
    r = fit_step(dates, _series(dates, step_date="2020-06-15"))
    lo, hi = r["window"]
    assert lo < hi
    assert isinstance(lo, np.datetime64) and isinstance(hi, np.datetime64)


def test_no_step_series_reports_a_small_step():
    dates = _dates()
    r = fit_step(dates, _series(dates, step_date=None))
    assert abs(r["step"]) < 0.08


def test_window_widens_across_a_cloud_gap():
    """A 120-day gap around the true date must put the gap inside the window."""
    dates = _dates()
    keep = ~((dates > np.datetime64("2020-05-01")) & (dates < np.datetime64("2020-08-29")))
    dates = dates[keep]
    y = _series(dates, step_date="2020-06-15")
    r = fit_step(dates, y)
    lo, hi = r["window"]
    assert lo <= np.datetime64("2020-05-01") and hi >= np.datetime64("2020-08-29")


def test_too_few_observations_raises():
    dates = _dates(n=12)
    with pytest.raises(ValueError):
        fit_step(dates, _series(dates), min_side=8)


def test_control_a_step_in_the_wrong_direction_is_not_cleared():
    """A rise in NDVI (greening) must never be called clearing."""
    dates = _dates()
    r_ndvi = fit_step(dates, _series(dates, step_date="2020-06-15", step=+0.4))
    r_bsi = fit_step(dates, _series(dates, step_date="2020-06-15", step=-0.2, amp=0.05))
    out = decide(r_ndvi, r_bsi, ndvi_drop=0.15, bsi_rise=0.08)
    assert out["cleared"] == "no"


def test_decide_yes_when_both_pass_and_windows_overlap():
    dates = _dates()
    r_ndvi = fit_step(dates, _series(dates, step_date="2020-06-15", step=-0.4))
    r_bsi = fit_step(dates, _series(dates, step_date="2020-06-15", step=+0.2, amp=0.05))
    out = decide(r_ndvi, r_bsi, ndvi_drop=0.15, bsi_rise=0.08)
    assert out["cleared"] == "yes"
    assert out["window"][0] <= np.datetime64("2020-06-15") <= out["window"][1]


def test_decide_uncertain_when_only_one_index_passes():
    dates = _dates()
    r_ndvi = fit_step(dates, _series(dates, step_date="2020-06-15", step=-0.4))
    r_bsi = fit_step(dates, _series(dates, step_date=None, amp=0.05))
    out = decide(r_ndvi, r_bsi, ndvi_drop=0.15, bsi_rise=0.08)
    assert out["cleared"] == "uncertain"


def test_decide_uncertain_when_windows_do_not_overlap():
    dates = _dates()
    r_ndvi = fit_step(dates, _series(dates, step_date="2019-09-01", step=-0.4))
    r_bsi = fit_step(dates, _series(dates, step_date="2021-06-01", step=+0.2, amp=0.05))
    out = decide(r_ndvi, r_bsi, ndvi_drop=0.15, bsi_rise=0.08)
    assert out["cleared"] == "uncertain"


def test_decide_uncertain_under_twenty_observations():
    dates = _dates(n=19)
    r_ndvi = fit_step(dates, _series(dates, step_date="2019-03-01", step=-0.4), min_side=3)
    r_bsi = fit_step(dates, _series(dates, step_date="2019-03-01", step=+0.2, amp=0.05), min_side=3)
    assert decide(r_ndvi, r_bsi, ndvi_drop=0.15, bsi_rise=0.08)["cleared"] == "uncertain"
