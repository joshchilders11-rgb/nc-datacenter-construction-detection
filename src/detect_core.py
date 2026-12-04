"""Step 3 glue, no network: turn a site's series into a decision (memo
Section 6), set thresholds from the calibration half (Section 7), report
Sentinel-1 agreement, and make results JSON-safe. Tested in
tests/test_detect_core.py on synthetic series."""

import json
from pathlib import Path

import numpy as np

from breaks import decide, fit_step
from series_core import monthly_composite

MIN_SIDE = 8
MIN_OBS = 20
S1_MIN_OBS = 16


def detection_series(dates, values, plan):
    """The series handed to the break search: every finite observation for plan
    'all'; one median per calendar month for plan 'monthly'; one median per
    calendar quarter (stamped on the 45th day of the quarter) for 'quarterly'."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    values = np.asarray(values, float)
    keep = ~np.isnan(values)
    dates, values = dates[keep], values[keep]
    order = np.argsort(dates)
    dates, values = dates[order], values[order]
    if plan == "all":
        return dates, values
    if plan == "monthly":
        m = monthly_composite(dates, values)
        return m["month"], m["value"]
    if plan == "quarterly":
        q = quarterly_composite(dates, values)
        return q["quarter"], q["value"]
    raise ValueError(f"unknown plan {plan!r}")


def quarterly_composite(dates, values):
    months = dates.astype("datetime64[M]")
    qstart = (months.astype(int) // 3 * 3).astype("datetime64[M]")
    uniq = np.unique(qstart)
    out_q, out_v = [], []
    for q in uniq:
        out_q.append(q.astype("datetime64[D]") + np.timedelta64(44, "D"))
        out_v.append(float(np.median(values[qstart == q])))
    return {"quarter": np.array(out_q, dtype="datetime64[D]"), "value": np.array(out_v)}


def _fit_or_none(dates, values):
    try:
        return fit_step(dates, values, min_side=MIN_SIDE)
    except ValueError:
        return None


def analyze(ndvi_dates, ndvi, bsi_dates, bsi, thresholds):
    """Fit both indices and apply the Section 6 decision. Too few observations
    is reported as uncertain, never as an exception."""
    fn = _fit_or_none(ndvi_dates, ndvi)
    fb = _fit_or_none(bsi_dates, bsi)
    n = int(min(len(ndvi), len(bsi)))
    if fn is None or fb is None:
        return {"cleared": "uncertain", "reason": f"{n} observations; the break search needs at least {2 * MIN_SIDE} and the decision {MIN_OBS}",
                "n_obs": n, "break_date": None, "window": None, "ndvi_step": None, "bsi_step": None,
                "ndvi_window": None, "bsi_window": None, "ndvi_break": None, "bsi_break": None}
    out = decide(fn, fb, thresholds["ndvi_drop"], thresholds["bsi_rise"], min_obs=MIN_OBS)
    out["ndvi_break"] = fn["break_date"]
    out["bsi_break"] = fb["break_date"]
    out["first_obs"] = min(fn["first_obs"], fb["first_obs"])
    out["last_obs"] = max(fn["last_obs"], fb["last_obs"])
    return out


def thresholds_from_steps(ndvi_steps, bsi_steps, pct):
    """Section 7: thresholds are a percentile of the step magnitudes on the
    calibration parcels. NDVI drops are negative steps, so the magnitude is
    -step; BSI rises are positive steps."""
    ndvi_steps = np.asarray(ndvi_steps, float)
    bsi_steps = np.asarray(bsi_steps, float)
    return {"ndvi_drop": float(np.percentile(-ndvi_steps, pct)), "bsi_rise": float(np.percentile(bsi_steps, pct)), "percentile": pct,
            "n_calibration": int(min(ndvi_steps.size, bsi_steps.size))}


def s1_agreement(dates, vh_diff, optical_window):
    """Run the same step search on the Sentinel-1 VH site-minus-ring series.
    'agree' if its 95 percent window overlaps the optical window and the VH
    step is a drop (lost canopy); 'disagree' otherwise; 'no data' if short."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    vh = np.asarray(vh_diff, float)
    keep = ~np.isnan(vh)
    dates, vh = dates[keep], vh[keep]
    if dates.size < S1_MIN_OBS:
        return {"agreement": "no data", "n_obs": int(dates.size), "vh_step": None, "vh_break": None, "vh_window": None}
    f = fit_step(dates, vh, min_side=MIN_SIDE)
    lo = max(f["window"][0], np.datetime64(optical_window[0], "D"))
    hi = min(f["window"][1], np.datetime64(optical_window[1], "D"))
    overlap = lo <= hi
    return {"agreement": "agree" if (overlap and f["step"] < 0) else "disagree", "n_obs": int(dates.size),
            "vh_step": f["step"], "vh_break": f["break_date"], "vh_window": f["window"]}


def jsonable(obj):
    if isinstance(obj, dict):
        return {k: jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [jsonable(v) for v in obj]
    if isinstance(obj, np.datetime64):
        return str(obj.astype("datetime64[D]"))
    if isinstance(obj, np.ndarray):
        return [jsonable(v) for v in obj.tolist()] if obj.dtype.kind == "M" else obj.tolist()
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    return obj


def site_result_files(results_dir):
    """The per-site result files in outputs/results, sorted by name. score.py
    writes validation.json into the same folder; it has no site_id and is
    skipped, as is anything else that is not a site result."""
    out = []
    for p in sorted(Path(results_dir).glob("*.json")):
        try:
            if "site_id" in json.loads(p.read_text()):
                out.append(p)
        except (ValueError, OSError):
            continue
    return out


def site_results(results_dir):
    return [json.loads(p.read_text()) for p in site_result_files(results_dir)]
