"""Step 4: score the Step 3 results against memo Section 7 (validate.py holds
the fixed numbers) and write outputs/results/validation.json plus a Markdown
table for the README.

Usage: python src/score.py

Positives: every positive_control with a result. Negatives: the negative
controls plus the evaluation half of the random parcels (never the
calibration half). Date error: day-precision positives only, labelled
indicative (n = 4 at most). Quarry Commerce Center is scored but left out of
the headline rate; the all-sites rate is printed beside it. A post-hoc
diagnostic (what the rate would be if the NDVI and BSI windows were allowed
to differ by up to 92 days) is written separately and labelled as such; it is
not a result and no threshold is changed.
"""

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402
from run_series import load_sites, random_rows  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
OUT_JSON = RESULTS / "validation.json"
OUT_MD = RESULTS / "validation.md"
DIAG_DAYS = validate.WINDOW_DAYS


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def result_for(sid):
    p = RESULTS / f"{sid}.json"
    return json.loads(p.read_text()) if p.exists() else None


def relaxed_decision(res):
    """Post-hoc diagnostic only: both indices pass and their break dates are
    within DIAG_DAYS of each other. Not used for any target."""
    if res.get("cleared") == "yes":
        return "yes", _d(res["break_date"])
    th = res.get("thresholds_used") or {}
    nd, bs = res.get("ndvi_step"), res.get("bsi_step")
    if nd is None or bs is None or not th:
        return res.get("cleared"), None
    if nd <= -abs(th["ndvi_drop"]) and bs >= abs(th["bsi_rise"]):
        a, b = _d(res["ndvi_break"]), _d(res["bsi_break"])
        if abs((a - b).days) <= DIAG_DAYS:
            return "yes", a + (b - a) / 2
    return res.get("cleared"), None


def main(argv):
    rows = load_sites()
    rand = random_rows(rows)
    by_id = {r["site_id"]: r for r in rows + rand}
    positives, negatives, missing = [], [], []
    diag_pos = []
    for r in rows:
        if r["role"] == "positive_control":
            res = result_for(r["site_id"])
            if res is None or res.get("status") != "ok":
                missing.append({"site_id": r["site_id"], "role": r["role"], "why": "no series" if res is None else res.get("status")})
                continue
            bd = _d(res.get("break_date")) if res.get("break_date") else None
            sc = validate.score_positive(r, {"cleared": res["cleared"], "break_date": bd, "cleared_ha": res.get("cleared_ha")})
            sc["fragile"] = res.get("fragile")
            sc["s1"] = res.get("s1", {}).get("agreement")
            sc["ndvi_break"] = res.get("ndvi_break")
            sc["bsi_break"] = res.get("bsi_break")
            positives.append(sc)
            rc, rbd = relaxed_decision(res)
            dsc = validate.score_positive(r, {"cleared": rc, "break_date": rbd})
            diag_pos.append({"site_id": r["site_id"], "relaxed": rc, "detected_relaxed": dsc["detected"], "excluded_from_headline": dsc["excluded_from_headline"]})
        elif r["role"] == "negative_control":
            res = result_for(r["site_id"])
            if res is None or res.get("status") != "ok":
                missing.append({"site_id": r["site_id"], "role": r["role"], "why": "no series" if res is None else res.get("status")})
                continue
            n = validate.score_negative(res)
            n.update(site_id=r["site_id"], kind="withdrawn or denied site", fragile=res.get("fragile"), relaxed=relaxed_decision(res)[0])
            negatives.append(n)
    rec = json.loads((PROJECT / "data" / "random_parcels.json").read_text())
    cal_n = 0
    for s in rec["sites"].values():
        for a in s.get("accepted", []):
            res = result_for(a["random_id"])
            if a["half"] == "calibration":
                cal_n += 1
                continue
            if res is None or res.get("status") != "ok":
                missing.append({"site_id": a["random_id"], "role": "random evaluation parcel", "why": "no series"})
                continue
            n = validate.score_negative(res)
            n.update(site_id=a["random_id"], kind="random parcel, evaluation half", fragile=res.get("fragile"), relaxed=relaxed_decision(res)[0])
            negatives.append(n)
    table = validate.confusion_table(positives, negatives)
    errs = [p["date_error_days"] for p in positives if p.get("date_error_days") is not None]
    date_error = {"n": len(errs), "label": "indicative", "values": errs,
                  "median_days": float(np.median(errs)) if errs else None,
                  "share_within_92": (float(np.mean([e <= 92 for e in errs])) if errs else None),
                  "meets_median_target": (float(np.median(errs)) <= 45) if errs else None}
    diag = {"label": "post-hoc diagnostic, not a result: both indices pass and their break dates are within 92 days of each other, "
                     "instead of the Section 6 rule that the 95 percent windows overlap; no threshold changed",
            "positives_detected_relaxed_headline": sum(1 for d in diag_pos if d["detected_relaxed"] and not d["excluded_from_headline"]),
            "positives_scored_headline": sum(1 for d in diag_pos if not d["excluded_from_headline"]),
            "negatives_false_alarm_relaxed": sum(1 for n in negatives if n["relaxed"] == "yes"),
            "negatives_scored": len(negatives), "per_site": diag_pos}
    out = {"scored_at": dt.datetime.now().isoformat(timespec="seconds"), "rules": "memo Section 7, numbers in src/validate.py",
           "confusion": table, "date_error_day_precision": date_error, "positives": positives, "negatives": negatives,
           "calibration_parcels_excluded": cal_n, "not_scored": missing, "diagnostic_relaxed_overlap": diag}
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))

    # Markdown for the README
    L = []
    L.append("| Quantity | Result | Target | Met? |")
    L.append("|---|---|---|---|")
    dr = table["detection_rate"]
    L.append(f"| Detection rate on positive controls (headline, Quarry excluded) | {table['detected']} of {table['positives_scored']}"
             f" ({dr * 100:.0f} percent) | at least 80 percent | {'yes' if table['meets_detection_target'] else 'no'} |")
    L.append(f"| Detection rate, all positive controls | {table['detected_all']} of {table['positives_all']}"
             f" ({table['detection_rate_all'] * 100:.0f} percent) | (reported beside the headline) | |")
    fa = table["false_alarm_rate"]
    L.append(f"| False-alarm rate on negative controls | {table['false_alarms']} of {table['negatives_scored']}"
             f" ({fa * 100:.0f} percent); {table['negatives_uncertain']} uncertain | at most 10 percent | {'yes' if table['meets_false_alarm_target'] else 'no'} |")
    if errs:
        L.append(f"| Date error, day-precision controls (indicative, n = {len(errs)}) | median {date_error['median_days']:.0f} days; "
                 f"{date_error['share_within_92'] * 100:.0f} percent within 92 days | median at most 45 days; 80 percent within 92 days | "
                 f"{'yes' if date_error['meets_median_target'] and date_error['share_within_92'] >= 0.8 else 'no'} |")
    else:
        L.append("| Date error, day-precision controls | no day-precision control was detected, so no date error can be reported | median at most 45 days | no |")
    L.append("| Area error | not scored at this step (NAIP digitizing is Step 5) | within 25 percent for two thirds | not yet |")
    L.append("")
    L.append("Per positive control:")
    L.append("")
    L.append("| Site | Rule | Accept window | Result | Break date | NDVI break | BSI break | Sentinel-1 | Detected | Note |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for p in positives:
        note = "excluded from headline" if p["excluded_from_headline"] else ""
        if p.get("fragile"):
            note = (note + "; " if note else "") + "fragile across the threshold band"
        L.append(f"| {p['site_id']} | {p['rule']} | {p['accept_from']} to {p['accept_to']} | {p['cleared']} | {p['break_date'] or ''} | "
                 f"{p.get('ndvi_break') or ''} | {p.get('bsi_break') or ''} | {p.get('s1') or ''} | {'yes' if p['detected'] else 'no'} | {p['reason']}{'; ' + note if note else ''} |")
    L.append("")
    L.append(f"Negative controls scored: {len(negatives)} ({sum(1 for n in negatives if n['kind'].startswith('withdrawn'))} withdrawn or denied sites, "
             f"{sum(1 for n in negatives if n['kind'].startswith('random'))} random parcels from the evaluation half; "
             f"{cal_n} calibration parcels excluded).")
    if missing:
        L.append("")
        L.append("Not scored: " + "; ".join(f"{m['site_id']} ({m['why']})" for m in missing) + ".")
    L.append("")
    L.append(f"Post-hoc diagnostic, not a result: with the overlap rule relaxed to break dates within 92 days of each other, "
             f"{diag['positives_detected_relaxed_headline']} of {diag['positives_scored_headline']} headline positives would count as detected and "
             f"{diag['negatives_false_alarm_relaxed']} of {diag['negatives_scored']} negatives would be false alarms. No threshold was changed.")
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
