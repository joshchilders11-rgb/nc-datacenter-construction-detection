"""Pure functions behind the time series: masks, indices, polygon medians,
monthly composites and the per-site time window. No network here, so every
function is tested on synthetic arrays in tests/test_series_core.py."""

import calendar
import datetime as dt

import numpy as np

# Sentinel-2 scene classification (SCL): keep 4 vegetation, 5 not vegetated,
# 6 water, 7 unclassified; drop 0 nodata, 1 saturated, 2 dark, 3 cloud shadow,
# 8 and 9 clouds, 10 cirrus, 11 snow (memo Section 5).
SCL_KEEP = (4, 5, 6, 7)
SERIES_START = dt.date(2017, 1, 1)
MONTHS_BEFORE = 18
MONTHS_AFTER = 12


def scl_valid_mask(scl):
    return np.isin(np.asarray(scl), SCL_KEEP)


def _nd(a, b):
    den = a + b
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den == 0, np.nan, (a - b) / den)


def indices(b2, b4, b8, b11):
    """NDVI = (B8 - B4) / (B8 + B4); BSI = ((B11 + B4) - (B8 + B2)) / ((B11 + B4) + (B8 + B2))."""
    b2, b4, b8, b11 = (np.asarray(x, float) for x in (b2, b4, b8, b11))
    return _nd(b8, b4), _nd(b11 + b4, b8 + b2)


def polygon_stats(arr, poly_mask, valid_mask):
    """Median of valid pixels inside the polygon, and the valid share of the polygon."""
    poly_mask = np.asarray(poly_mask, bool)
    sel = poly_mask & np.asarray(valid_mask, bool)
    n = int(poly_mask.sum())
    vals = np.asarray(arr, float)[sel]
    vals = vals[~np.isnan(vals)]
    return {"median": float(np.median(vals)) if vals.size else float("nan"),
            "valid_share": (vals.size / n) if n else 0.0, "n_pixels": n}


def monthly_composite(dates, values):
    """Median per calendar month of the non-NaN values; month stamped on its 15th."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    values = np.asarray(values, float)
    keep = ~np.isnan(values)
    dates, values = dates[keep], values[keep]
    months = dates.astype("datetime64[M]")
    uniq = np.unique(months)
    out_m, out_v, out_n = [], [], []
    for m in uniq:
        v = values[months == m]
        out_m.append(m.astype("datetime64[D]") + np.timedelta64(14, "D"))
        out_v.append(float(np.median(v)))
        out_n.append(int(v.size))
    return {"month": np.array(out_m, dtype="datetime64[D]"), "value": np.array(out_v), "n": np.array(out_n)}


def _parse(text):
    text = (text or "").strip()
    if not text:
        return None, None
    p = text.split("-")
    if len(p) == 1:
        return dt.date(int(p[0]), 1, 1), "year"
    if len(p) == 2:
        return dt.date(int(p[0]), int(p[1]), 1), "month"
    return dt.date.fromisoformat(text), "day"


def _add_months(d, months):
    y, m = divmod(d.month - 1 + months, 12)
    y += d.year
    m += 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


# random_control rows are the random matched parcels; they carry their control site's dates
CONTROL_ROLES = ("positive_control", "negative_control", "random_control")


def event_period(row):
    """(first, last) dates of the event a control is anchored to, or None."""
    for col in ("groundbreaking_date", "construction_by_date", "permit_date"):
        d, prec = _parse(row.get(col))
        if d is None:
            continue
        if prec == "year":
            return d, dt.date(d.year, 12, 31)
        if prec == "month":
            return d, dt.date(d.year, d.month, calendar.monthrange(d.year, d.month)[1])
        return d, d
    return None


def time_window(row, today=None):
    """Decision of 2026-12-04: controls get 18 months before to 12 months after
    the event (or bound) date; announced, watch and undated rows run from
    2017-01-01 to today."""
    today = today or dt.date.today()
    ev = event_period(row) if row.get("role") in CONTROL_ROLES else None
    if ev is None:
        return SERIES_START, today
    first, last = ev
    return _add_months(first, -MONTHS_BEFORE), min(_add_months(last, MONTHS_AFTER), today)
