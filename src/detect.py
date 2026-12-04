"""Step 3: break detection per site from the series in outputs/series/.

Usage: python src/detect.py [--site ID ...] [--roles ...]

Reads each site's manifest and series, builds the detection series (every kept
day for controls, one median per month otherwise), runs the single-step
search on the NDVI and BSI site-minus-ring series, applies the frozen
thresholds from data/thresholds.json (operating 95th percentile, with the 90th
and 97.5th as a sensitivity band), reports Sentinel-1 VH agreement where a
Sentinel-1 series exists, and writes outputs/results/<site>.json plus
outputs/results/results.csv. Cleared area is filled in by area_step.py.
Refuses to run without a frozen thresholds file.
"""

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detect_core import analyze, detection_series, jsonable, s1_agreement  # noqa: E402
from run_series import load_sites, random_rows  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
SERIES = PROJECT / "outputs" / "series"
RESULTS = PROJECT / "outputs" / "results"
THRESHOLDS = PROJECT / "data" / "thresholds.json"


def load_series(site_id):
    m = SERIES / f"{site_id}_manifest.json"
    if not m.exists():
        return None
    man = json.loads(m.read_text())
    if man.get("status") or not (SERIES / f"{site_id}_s2.csv").exists():
        return man.get("status", "no series file")
    s2 = pd.read_csv(SERIES / f"{site_id}_s2.csv")
    s2 = s2[s2["kept"] == True]  # noqa: E712
    s1p = SERIES / f"{site_id}_s1.csv"
    s1 = pd.read_csv(s1p) if s1p.exists() and s1p.stat().st_size > 0 else None
    if s1 is not None and "error" in s1:
        s1 = s1[s1["error"].isna()]
    return man, s2, s1


def detect_site(row, thresholds):
    sid = row["site_id"]
    loaded = load_series(sid)
    if loaded is None or isinstance(loaded, str):
        return {"site_id": sid, "role": row["role"], "state": row["state"], "status": loaded or "no series"}
    man, s2, s1 = loaded
    plan = man["plan"]
    dates = s2["date"].values.astype("datetime64[D]")
    dn, vn = detection_series(dates, s2["diff_ndvi"].values, plan)
    db, vb = detection_series(dates, s2["diff_bsi"].values, plan)
    op = thresholds["operating_percentile"]
    res = {"site_id": sid, "role": row["role"], "state": row["state"], "county": row["county"], "status": "ok", "plan": plan,
           "window": man["window"], "kept_days": int(len(s2)), "detection_obs": int(min(dn.size, db.size)),
           "thresholds_used": thresholds["thresholds"][op], "operating_percentile": op}
    main = analyze(dn, vn, db, vb, thresholds["thresholds"][op])
    res.update({k: main.get(k) for k in ("cleared", "reason", "break_date", "window_break", "ndvi_step", "bsi_step",
                                          "ndvi_break", "bsi_break", "ndvi_window", "bsi_window", "first_obs", "last_obs")})
    res["break_window"] = main.get("window")
    res["sensitivity"] = {p: analyze(dn, vn, db, vb, thresholds["thresholds"][p])["cleared"]
                          for p in thresholds["thresholds"] if p != op}
    res["fragile"] = len({res["cleared"], *res["sensitivity"].values()}) > 1
    if s1 is not None and len(s1):
        ref_window = res["break_window"] or (res["ndvi_window"] if res["ndvi_window"] else None)
        if ref_window is not None:
            res["s1"] = s1_agreement(s1["date"].values.astype("datetime64[D]"), s1["diff_vh"].values, ref_window)
        else:
            res["s1"] = {"agreement": "not compared", "n_obs": int(len(s1)), "note": "no optical window to compare with"}
        res["s1"]["orbit_state"] = man.get("s1", {}).get("orbit_state")
    else:
        res["s1"] = {"agreement": "no data", "n_obs": 0}
    res["cleared_ha"] = None  # filled by area_step.py
    res["detected_at"] = dt.datetime.now().isoformat(timespec="seconds")
    return jsonable(res)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    ap.add_argument("--roles", nargs="*", default=[])
    a = ap.parse_args(argv)
    if not THRESHOLDS.exists():
        print("data/thresholds.json is missing; run calibrate.py first (memo Section 7)", file=sys.stderr)
        return 1
    thresholds = json.loads(THRESHOLDS.read_text())
    RESULTS.mkdir(parents=True, exist_ok=True)
    rows = load_sites()
    rows = rows + random_rows(rows)
    todo = [r for r in rows if (not a.site or r["site_id"] in a.site) and (not a.roles or r["role"] in a.roles)
            and (SERIES / f"{r['site_id']}_manifest.json").exists()]
    out_rows = []
    for r in todo:
        res = detect_site(r, thresholds)
        (RESULTS / f"{r['site_id']}.json").write_text(json.dumps(res, indent=1))
        out_rows.append(res)
        print(f"{r['site_id']}: {res.get('cleared')} ({res.get('reason')}) break {res.get('break_date')} "
              f"ndvi {res.get('ndvi_step')} bsi {res.get('bsi_step')} S1 {res.get('s1', {}).get('agreement')} "
              f"{'FRAGILE' if res.get('fragile') else ''}", flush=True)
    # one table across every result file, not just this run
    allres = [json.loads(p.read_text()) for p in sorted(RESULTS.glob("*.json"))]
    cols = ["site_id", "role", "state", "county", "status", "plan", "kept_days", "detection_obs", "cleared", "reason", "break_date",
            "break_window", "ndvi_step", "bsi_step", "ndvi_window", "bsi_window", "fragile", "sensitivity", "cleared_ha"]
    with open(RESULTS / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols + ["s1_agreement", "s1_vh_step"])
        w.writeheader()
        for r in allres:
            rec = {c: (json.dumps(r.get(c)) if isinstance(r.get(c), (dict, list)) else r.get(c)) for c in cols}
            rec["s1_agreement"] = r.get("s1", {}).get("agreement")
            rec["s1_vh_step"] = r.get("s1", {}).get("vh_step")
            w.writerow(rec)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
