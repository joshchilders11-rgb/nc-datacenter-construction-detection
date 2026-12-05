"""Step 6: validation figure. Every scored positive and negative control, and every random
parcel of the evaluation half, plotted by its NDVI drop and bare-soil rise against the two
frozen thresholds (data/thresholds.json, memo Section 7), marked by the headline outcome.

Usage: python src/validation_figure.py   -> outputs/figures/validation.png
Every number comes from outputs/results/<site>.json and outputs/results/validation.json.
The calibration half of the random parcels set the thresholds and is left out.
"""

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "style"))
import palette  # noqa: E402  (fonts and colors: edit style/portfolio.mplstyle or style/palette.py)
from detect_core import site_results  # noqa: E402
from run_series import load_sites, random_rows  # noqa: E402
import labels  # noqa: E402

palette.use()

PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
OUT = PROJECT / "outputs" / "figures" / "validation.png"
THRESHOLDS = PROJECT / "data" / "thresholds.json"

O = palette.OUTCOME
STYLE = {  # outcome -> (color, marker)
    "detected": (O["detected"], "^"), "missed": (O["missed"], "^"), "uncertain positive": (O["uncertain"], "^"),
    "false alarm": (O["false alarm"], "v"), "uncertain negative": (O["uncertain"], "v"), "correct no": (O["correct no"], "v"),
}


def points(rows, results, validation):
    """One record per scored site: group, outcome, ndvi_drop (positive = drop), bsi_rise."""
    detected = {p["site_id"]: p.get("detected") for p in validation.get("positives", [])}
    scored_neg = {n["site_id"] for n in validation.get("negatives", [])}
    out = []
    for r in rows:
        sid, role = r["site_id"], r["role"]
        res = results.get(sid)
        if res is None or res.get("status") != "ok":
            continue
        if role == "random_control" and "calibration half" in (r.get("notes") or ""):
            continue
        if role == "positive_control":
            group = "positive"
            outcome = "detected" if detected.get(sid) else ("uncertain positive" if res.get("cleared") == "uncertain" else "missed")
        elif role in ("negative_control", "random_control"):
            group = "negative"
            outcome = {"yes": "false alarm", "uncertain": "uncertain negative"}.get(res.get("cleared"), "correct no")
        else:
            continue
        out.append({"site_id": sid, "role": role, "group": group, "outcome": outcome, "cleared": res.get("cleared"),
                    "ndvi_drop": -float(res["ndvi_step"]), "bsi_rise": float(res["bsi_step"]),
                    "overlap": bool(res.get("windows_overlap")) if "windows_overlap" in res else None,
                    "scored": sid in detected or sid in scored_neg})
    return out


def main(argv):
    rows = load_sites()
    rows = rows + random_rows(rows)
    results = {r["site_id"]: r for r in site_results(RESULTS)}
    validation = json.loads((RESULTS / "validation.json").read_text())
    th = json.loads(THRESHOLDS.read_text())
    op = th["thresholds"][str(th["operating_percentile"])]
    t_ndvi, t_bsi = float(op["ndvi_drop"]), float(op["bsi_rise"])
    pts = points(rows, results, validation)
    names = labels.for_site_table()
    fig, ax = plt.subplots(figsize=(9, 7))
    for outcome, (colour, marker) in STYLE.items():
        g = [p for p in pts if p["outcome"] == outcome]
        if not g:
            continue
        ax.scatter([p["ndvi_drop"] for p in g], [p["bsi_rise"] for p in g], marker=marker, s=70, c=colour,
                   edgecolors=palette.INK, linewidths=0.6, label=f"{outcome} ({len(g)})", zorder=5)
    placed = []  # direct labels for the positive controls only; a label that would sit on another goes to the left
    for p in sorted((p for p in pts if p["group"] == "positive"), key=lambda p: -p["bsi_rise"]):
        x, y = p["ndvi_drop"], p["bsi_rise"]
        left = any(abs(y - py) < 0.02 and 0 <= x - px < 0.2 or abs(y - py) < 0.02 and 0 <= px - x < 0.2 and not pl for px, py, pl in placed)
        placed.append((x, y, left))
        ax.annotate(names.short(p["site_id"]), (x, y), fontsize=6.5, color=palette.MUTED, xytext=(-6, 3) if left else (5, 3),
                    textcoords="offset points", ha="right" if left else "left")
    ax.axvline(t_ndvi, color=palette.SERIES["ndvi"], lw=1, ls="--")
    ax.axhline(t_bsi, color=palette.SERIES["bsi"], lw=1, ls="--")
    ax.axvspan(t_ndvi, ax.get_xlim()[1] if ax.get_xlim()[1] > t_ndvi else t_ndvi + 0.1, ymin=0, ymax=1, color=palette.LAND, zorder=0)
    ax.text(t_ndvi, ax.get_ylim()[1], f" NDVI drop threshold {t_ndvi:.4f}", fontsize=8, va="top", color=palette.MUTED)
    ax.text(ax.get_xlim()[0], t_bsi, f" BSI rise threshold {t_bsi:.4f}", fontsize=8, va="bottom", color=palette.MUTED)
    ax.axhline(0, color=palette.ZERO, lw=0.5)
    ax.axvline(0, color=palette.ZERO, lw=0.5)
    ax.set_xlabel("Largest NDVI step, site minus ring (drop shown positive)")
    ax.set_ylabel("Largest bare-soil index step, site minus ring (rise positive)")
    c = validation["confusion"]
    ax.set_title(f"The rule found {c['detected']} of {c['positives_scored']} known construction sites", pad=26)
    ax.text(0, 1.02, f"Detected {c['detected']} of {c['positives_scored']} ({c['detection_rate']:.0%}; target 80%). "
            f"False alarms: {c['false_alarms']} of {c['negatives_scored']} undeveloped parcels ({c['false_alarm_rate']:.0%}; target at most 10%).",
            transform=ax.transAxes, fontsize=9.5, color=palette.MUTED)
    ax.legend(loc="lower right", title="Outcome", frameon=True, facecolor=palette.SURFACE, edgecolor=palette.GRID)
    fig.text(0.01, 0.01, "Passing both thresholds is necessary, not sufficient: the rule also needs the two break windows to overlap, "
             "so a point in the upper-right quadrant can still be a miss. Triangles up: positive controls; down: negatives and "
             "evaluation-half random parcels. Calibration-half parcels left out. Contains modified Copernicus Sentinel data 2016 to 2026.",
             fontsize=7.5, color=palette.MUTED, wrap=True)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT)
    plt.close(fig)
    print(f"wrote {OUT}: {len(pts)} points; outcomes {dict((o, sum(1 for p in pts if p['outcome'] == o)) for o in STYLE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
