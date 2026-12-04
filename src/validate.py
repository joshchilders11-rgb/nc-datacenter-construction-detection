"""Scoring against the validation plan in memo Section 7. The numbers are the
memo's, fixed before any result: 92 days, 30 days before a permit, 12 months,
25 percent area, targets 80 percent detection and 10 percent false alarms.
"""

import calendar
import datetime as dt

WINDOW_DAYS = 92
PERMIT_BEFORE_DAYS = 30
PERMIT_AFTER_MONTHS = 12
AREA_TOLERANCE = 0.25
DETECTION_TARGET = 0.80
FALSE_ALARM_TARGET = 0.10
# Decision of 2026-12-04 (memo Section 7): scored under its rule, reported separately,
# left out of the headline detection rate because its prior zoning suggests it may
# have had no vegetation to clear. The all-sites rate is always reported beside it.
EXCLUDED_FROM_HEADLINE = {"quarry_commerce_center_chantilly": "prior MR-HI zoning; may have had no vegetation to clear"}


def _parse(text):
    text = (text or "").strip()
    if not text:
        return None, None
    parts = text.split("-")
    if len(parts) == 1:
        return dt.date(int(parts[0]), 1, 1), "year"
    if len(parts) == 2:
        return dt.date(int(parts[0]), int(parts[1]), 1), "month"
    return dt.date.fromisoformat(text), "day"


def _add_months(d, months):
    y, m = divmod(d.month - 1 + months, 12)
    y += d.year
    m += 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def date_rule(row):
    """Which Section 7 rule the row is scored under."""
    d, prec = _parse(row.get("groundbreaking_date"))
    if d is not None:
        return prec
    if (row.get("construction_by_date") or "").strip():
        return "upper_bound"
    if (row.get("permit_date") or "").strip():
        return "lower_bound"
    raise ValueError(f"{row.get('site_id')}: no construction date to score against")


def accept_window(row):
    """The closed date interval in which a detected break counts as correct."""
    rule = date_rule(row)
    w = dt.timedelta(days=WINDOW_DAYS)
    if rule == "day":
        d, _ = _parse(row["groundbreaking_date"])
        return d - w, d + w
    if rule == "month":
        d, _ = _parse(row["groundbreaking_date"])
        last = dt.date(d.year, d.month, calendar.monthrange(d.year, d.month)[1])
        return d - w, last + w
    if rule == "year":
        d, _ = _parse(row["groundbreaking_date"])
        return dt.date(d.year, 1, 1) - w, dt.date(d.year, 12, 31) + w
    if rule == "upper_bound":
        d, _ = _parse(row["construction_by_date"])
        return _add_months(d, -12) - w, d + w
    # lower bound: permit or coverage date
    d, _ = _parse(row["permit_date"])
    hi = _add_months(d, PERMIT_AFTER_MONTHS)
    op, _ = _parse(row.get("operational_date"))
    if op is not None and op < hi:
        hi = op
    return d - dt.timedelta(days=PERMIT_BEFORE_DAYS), hi


def score_positive(row, result, naip_ha=None):
    rule = date_rule(row)
    lo, hi = accept_window(row)
    out = {"site_id": row.get("site_id"), "rule": rule, "accept_from": lo, "accept_to": hi,
           "cleared": result.get("cleared"), "break_date": result.get("break_date"),
           "detected": False, "reason": None, "date_error_days": None, "area_ok": None,
           "excluded_from_headline": row.get("site_id") in EXCLUDED_FROM_HEADLINE}
    if result.get("cleared") != "yes":
        out["reason"] = result.get("cleared") or "no result"
        return out
    b = result.get("break_date")
    if b is None:
        out["reason"] = "no break date"
        return out
    in_window = lo <= b <= hi
    out["detected"] = bool(in_window)
    out["reason"] = "break inside the accept window" if in_window else "break outside the accept window"
    if rule == "day":
        d, _ = _parse(row["groundbreaking_date"])
        out["date_error_days"] = abs((b - d).days)
    if naip_ha is not None and result.get("cleared_ha") is not None and naip_ha > 0:
        out["area_ok"] = abs(result["cleared_ha"] - naip_ha) / naip_ha <= AREA_TOLERANCE + 1e-12
    return out


def score_negative(result):
    c = result.get("cleared")
    return {"cleared": c, "false_alarm": c == "yes", "uncertain": c == "uncertain"}


def confusion_table(positives, negatives):
    scored = [p for p in positives if not p.get("excluded_from_headline")]
    detected = sum(1 for p in scored if p["detected"])
    fa = sum(1 for n in negatives if n["false_alarm"])
    t = {"positives_scored": len(scored), "detected": detected, "missed": len(scored) - detected,
         "negatives_scored": len(negatives), "false_alarms": fa,
         "negatives_uncertain": sum(1 for n in negatives if n.get("uncertain")),
         "excluded": [p.get("site_id") for p in positives if p.get("excluded_from_headline")]}
    t["positives_all"] = len(positives)
    t["detected_all"] = sum(1 for p in positives if p["detected"])
    t["detection_rate_all"] = t["detected_all"] / len(positives) if positives else None
    t["detection_rate"] = detected / len(scored) if scored else None
    t["false_alarm_rate"] = fa / len(negatives) if negatives else None
    t["meets_detection_target"] = t["detection_rate"] is not None and t["detection_rate"] >= DETECTION_TARGET
    t["meets_detection_target_all"] = t["detection_rate_all"] is not None and t["detection_rate_all"] >= DETECTION_TARGET
    t["meets_false_alarm_target"] = t["false_alarm_rate"] is not None and t["false_alarm_rate"] <= FALSE_ALARM_TARGET
    return t
