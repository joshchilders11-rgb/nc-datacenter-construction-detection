"""Single-step seasonal regression for one site-minus-ring series.

Model: constant + annual and semi-annual harmonics + one step at a candidate
date, fitted by least squares. The break is the candidate with the smallest
residual sum of squares. The uncertainty window is the F-test 95 percent
confidence set of candidates, widened to the nearest observation on each
side so that a cloud gap shows as a wider window (memo Section 6).
"""

import numpy as np
from scipy import stats

EPOCH = np.datetime64("2000-01-01")
N_PARAMS = 6


def _years(dates):
    d = np.asarray(dates, dtype="datetime64[s]")
    return (d - EPOCH).astype("timedelta64[s]").astype(float) / (86400.0 * 365.25)


def harmonic_design(dates, break_index):
    """Columns: 1, sin(2 pi t), cos(2 pi t), sin(4 pi t), cos(4 pi t), step(i >= break_index)."""
    t = _years(dates)
    n = len(t)
    step = (np.arange(n) >= break_index).astype(float)
    return np.column_stack([np.ones(n), np.sin(2 * np.pi * t), np.cos(2 * np.pi * t),
                            np.sin(4 * np.pi * t), np.cos(4 * np.pi * t), step])


def fit_step(dates, y, min_side=8, alpha=0.05):
    """Search every break position with at least min_side observations on each side.

    Returns a dict: break_date (midpoint between the last observation before
    the step and the first after), window (two datetime64 dates), step (size
    of the change in the series' units), n_obs, rss_min, candidates, rss.
    """
    dates = np.asarray(dates, dtype="datetime64[s]")
    y = np.asarray(y, dtype=float)
    order = np.argsort(dates)
    dates, y = dates[order], y[order]
    n = len(y)
    if n < 2 * min_side:
        raise ValueError(f"{n} observations; need at least {2 * min_side} for a break search with min_side={min_side}")
    candidates = np.arange(min_side, n - min_side + 1)
    rss = np.empty(len(candidates))
    steps = np.empty(len(candidates))
    for j, i in enumerate(candidates):
        X = harmonic_design(dates, i)
        coef, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        r = y - X @ coef
        rss[j] = float(r @ r)
        steps[j] = coef[5]
    best = int(np.argmin(rss))
    dof = n - N_PARAMS
    f_crit = stats.f.ppf(1 - alpha, 1, dof)
    inside = rss <= rss[best] * (1.0 + f_crit / dof)
    lo_i = int(candidates[inside].min())
    hi_i = int(candidates[inside].max())
    i_best = int(candidates[best])
    gap = dates[i_best] - dates[i_best - 1]
    break_date = dates[i_best - 1] + gap / 2
    return {
        "break_date": break_date.astype("datetime64[D]"),
        "window": (dates[lo_i - 1].astype("datetime64[D]"), dates[hi_i].astype("datetime64[D]")),
        "step": float(steps[best]),
        "n_obs": int(n),
        "rss_min": float(rss[best]),
        "candidates": dates[candidates].astype("datetime64[D]"),
        "rss": rss,
        "first_obs": dates[0].astype("datetime64[D]"),
        "last_obs": dates[-1].astype("datetime64[D]"),
    }


def decide(ndvi, bsi, ndvi_drop, bsi_rise, min_obs=20):
    """Memo Section 6 decision rule.

    yes: NDVI step is a drop of at least ndvi_drop and BSI step is a rise of
    at least bsi_rise, and the two windows overlap. no: neither index passes.
    uncertain: one passes, windows do not overlap, or fewer than min_obs
    observations in either series.
    """
    out = {"ndvi_step": ndvi["step"], "bsi_step": bsi["step"], "ndvi_window": ndvi["window"], "bsi_window": bsi["window"],
           "n_obs": min(ndvi["n_obs"], bsi["n_obs"]), "window": None, "break_date": None}
    if ndvi["n_obs"] < min_obs or bsi["n_obs"] < min_obs:
        out.update(cleared="uncertain", reason="fewer than 20 valid observations")
        return out
    ndvi_pass = ndvi["step"] <= -abs(ndvi_drop)
    bsi_pass = bsi["step"] >= abs(bsi_rise)
    if ndvi_pass and bsi_pass:
        lo = max(ndvi["window"][0], bsi["window"][0])
        hi = min(ndvi["window"][1], bsi["window"][1])
        if lo <= hi:
            mid = ndvi["break_date"] + (bsi["break_date"] - ndvi["break_date"]) / 2
            out.update(cleared="yes", reason="both indices pass, windows overlap", window=(lo, hi), break_date=mid.astype("datetime64[D]"))
        else:
            out.update(cleared="uncertain", reason="both indices pass but windows do not overlap")
    elif not ndvi_pass and not bsi_pass:
        out.update(cleared="no", reason="neither index passes its threshold")
    else:
        out.update(cleared="uncertain", reason="one index passes, the other does not")
    return out
