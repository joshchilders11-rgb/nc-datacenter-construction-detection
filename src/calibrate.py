"""Freeze the series thresholds from the calibration half of the random parcels
(memo Section 7) and write data/thresholds.json.

Usage: python src/calibrate.py            (refuses to overwrite a frozen file)
       python src/calibrate.py --show

The thresholds are the 95th percentile of the step magnitudes (NDVI drop, BSI
rise) found by the same single-step search on each calibration parcel's
monthly site-minus-ring series. The 90th and 97.5th percentiles are stored
as the sensitivity band. Nothing in this file is read by the random-parcel
runs; it is read by detect.py, which refuses to run without it.
"""

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detect_core import MIN_SIDE, detection_series, jsonable, thresholds_from_steps  # noqa: E402
from breaks import fit_step  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
RANDOM_RECORD = PROJECT / "data" / "random_parcels.json"
THRESHOLDS = PROJECT / "data" / "thresholds.json"
SERIES = PROJECT / "outputs" / "series"
PERCENTILES = (95, 90, 97.5)


def calibration_ids():
    rec = json.loads(RANDOM_RECORD.read_text())
    return [a["random_id"] for s in rec["sites"].values() for a in s.get("accepted", []) if a["half"] == "calibration"]


def steps_for(random_id):
    m = SERIES / f"{random_id}_manifest.json"
    c = SERIES / f"{random_id}_s2.csv"
    if not (m.exists() and c.exists()):
        return None
    man = json.loads(m.read_text())
    if man.get("status"):  # ring empty, incomplete or failed: no usable series
        return None
    plan = man["plan"]
    df = pd.read_csv(c)
    df = df[df["kept"] == True]  # noqa: E712
    dates = df["date"].values.astype("datetime64[D]")
    out = {"random_id": random_id, "plan": plan, "n_kept_days": int(len(df))}
    for idx in ("ndvi", "bsi"):
        d, v = detection_series(dates, df[f"diff_{idx}"].values, plan)
        out[f"n_{idx}"] = int(d.size)
        if d.size < 2 * MIN_SIDE:
            out[f"{idx}_step"] = None
            continue
        f = fit_step(d, v, min_side=MIN_SIDE)
        out[f"{idx}_step"] = f["step"]
        out[f"{idx}_break"] = f["break_date"]
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args(argv)
    if a.show:
        print(THRESHOLDS.read_text())
        return 0
    if THRESHOLDS.exists():
        print(f"{THRESHOLDS} exists and is frozen; not overwriting", file=sys.stderr)
        return 1
    ids = calibration_ids()
    rows = [steps_for(r) for r in ids]
    missing = [r for r, s in zip(ids, rows) if s is None]
    rows = [s for s in rows if s is not None and s["ndvi_step"] is not None and s["bsi_step"] is not None]
    if not rows:
        print("no calibration series yet", file=sys.stderr)
        return 1
    ndvi = np.array([r["ndvi_step"] for r in rows])
    bsi = np.array([r["bsi_step"] for r in rows])
    out = {"frozen": dt.datetime.now().isoformat(timespec="seconds"),
           "code_commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=PROJECT).stdout.strip(),
           "rule": "memo Section 7: thresholds = percentile of step magnitudes on the calibration half of the random parcels; "
                   "95 is the operating threshold, 90 and 97.5 the sensitivity band",
           "series": "monthly clearest-day site-minus-ring medians, single-step seasonal regression (breaks.fit_step, min_side 8)",
           "n_calibration_parcels_with_series": len(rows), "calibration_parcels_without_series": missing,
           "parcels_too_short": [r["random_id"] for r in rows if r["ndvi_step"] is None or r["bsi_step"] is None],
           "thresholds": {str(p): thresholds_from_steps(ndvi, bsi, p) for p in PERCENTILES},
           "operating_percentile": "95",
           "steps": rows,
           "pixel": None}
    THRESHOLDS.write_text(json.dumps(jsonable(out), indent=1))
    print(json.dumps(out["thresholds"], indent=1))
    print(f"frozen from {len(rows)} calibration parcels; {len(missing)} without series")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
