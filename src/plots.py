"""Per-site time-series figures (Step 6): the site-minus-ring NDVI and bare-soil
index series, the Sentinel-1 VH series where one was read, the fitted break
windows from outputs/results/<site>.json, and for controls the sourced event
date and the Section 7 accept window.

Usage: python src/plots.py [--site ID ...]
Writes outputs/figures/series/<site>.png (random parcels under random/).
Nothing is read from the network; every number is taken from the series CSVs
and the result files.
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "style"))
import palette  # noqa: E402  (fonts and colors: edit style/portfolio.mplstyle or style/palette.py)
import validate  # noqa: E402
from run_series import load_sites, random_rows  # noqa: E402
from series_core import event_period  # noqa: E402
import labels  # noqa: E402

palette.use()

PROJECT = Path(__file__).resolve().parents[1]
SERIES = PROJECT / "outputs" / "series"
RESULTS = PROJECT / "outputs" / "results"
FIGURES = PROJECT / "outputs" / "figures" / "series"

C_NDVI, C_BSI, C_VH, C_EVENT, C_BREAK = (palette.SERIES[k] for k in ("ndvi", "bsi", "vh", "event", "break"))
DECISION = {"yes": "clearing detected", "no": "not detected", "uncertain": "uncertain"}
NOTICE = "Contains modified Copernicus Sentinel data 2016 to 2026"


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def plot_site(row, res, out, names=None):
    sid = row["site_id"]
    s2 = pd.read_csv(SERIES / f"{sid}_s2.csv", parse_dates=["date"])
    s2 = s2[s2["kept"] == True]  # noqa: E712
    s1p = SERIES / f"{sid}_s1.csv"
    s1 = None
    if s1p.exists() and s1p.stat().st_size > 0:
        s1 = pd.read_csv(s1p, parse_dates=["date"])
        if "error" in s1:
            s1 = s1[s1["error"].isna()]
        if not len(s1):
            s1 = None
    panels = [("diff_ndvi", "NDVI, site minus ring", C_NDVI, "ndvi"), ("diff_bsi", "Bare-soil index, site minus ring", C_BSI, "bsi")]
    n = 2 + (1 if s1 is not None else 0)
    fig, axes = plt.subplots(n, 1, figsize=(10, 2.6 * n + 0.8), sharex=True)
    axes = list(axes)
    ev = event_period(row) if row["role"] in ("positive_control", "negative_control") else None
    accept = None
    if row["role"] == "positive_control":
        try:
            accept = validate.accept_window(row)
        except ValueError:
            accept = None
    for ax, (col, label, colour, key) in zip(axes[:2], panels):
        ax.plot(s2["date"], s2[col], color=colour, lw=1, marker="o", ms=2.5, label=label)
        ax.axhline(0, color=palette.ZERO, lw=0.6)
        win = res.get(f"{key}_window")
        brk = res.get(f"{key}_break")
        if win:
            ax.axvspan(_d(win[0]), _d(win[1]), color=colour, alpha=0.18, lw=0, label=f"fitted break window ({key.upper()})")
        if brk:
            ax.axvline(_d(brk), color=colour, lw=1.2, ls="--")
        ax.set_ylabel(label.split(",")[0], fontsize=9)
        ax.tick_params(labelsize=8)
    if s1 is not None:
        ax = axes[2]
        ax.plot(s1["date"], s1["diff_vh"], color=C_VH, lw=1, marker="o", ms=2.5, label="Sentinel-1 VH (dB), site minus ring")
        ax.axhline(0, color=palette.ZERO, lw=0.6)
        vw = (res.get("s1") or {}).get("vh_window")
        if vw:
            ax.axvspan(_d(vw[0]), _d(vw[1]), color=C_VH, alpha=0.18, lw=0, label="fitted VH break window")
        ax.set_ylabel("VH (dB)", fontsize=9)
        ax.tick_params(labelsize=8)
    for ax in axes:
        if accept:
            ax.axvspan(accept[0], accept[1], color=palette.BAND, alpha=0.35, lw=0, label="accept window, set before scoring")
        if ev:
            ax.axvline(ev[0], color=C_EVENT, lw=1.4, label="sourced event date")
            if ev[1] != ev[0]:
                ax.axvspan(ev[0], ev[1], color=C_EVENT, alpha=0.15, lw=0)
        if res.get("break_date"):
            ax.axvline(_d(res["break_date"]), color=C_BREAK, lw=1.0, ls=":", label="combined break date")
    axes[-1].xaxis.set_major_locator(mdates.YearLocator())
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    handles, legend_text = [], []
    for ax in axes:
        for h, l in zip(*ax.get_legend_handles_labels()):
            if l not in legend_text:
                handles.append(h)
                legend_text.append(l)
    fig.legend(handles, legend_text, loc="lower center", ncol=3, fontsize=8, bbox_to_anchor=(0.5, -0.01))
    th = res.get("thresholds_used") or {}
    frag = "; fragile across the threshold band" if res.get("fragile") else ""
    names = names or labels.for_site_table()
    fig.suptitle(f"{names.full(sid)}: {DECISION.get(res.get('cleared'), res.get('cleared'))}", x=0.02, ha="left", y=0.985, fontsize=12)
    fig.text(0.02, 0.945, f"{row['role'].replace('_', ' ').capitalize()}. Rule outcome: {res.get('reason')}{frag}.\n"
                 f"Steps: NDVI {res.get('ndvi_step'):+.3f} (threshold drop {th.get('ndvi_drop', 0):.3f}), BSI {res.get('bsi_step'):+.3f} (threshold rise {th.get('bsi_rise', 0):.3f}); "
                 f"{res.get('kept_days')} clear days kept, plan {res.get('plan')}; Sentinel-1 {res.get('s1', {}).get('agreement')}. {NOTICE}.",
                 fontsize=8, color=palette.MUTED, va="top")
    fig.tight_layout(rect=(0, 0.07, 1, 0.935))
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=110)
    plt.close(fig)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    a = ap.parse_args(argv)
    rows = load_sites()
    rows = rows + random_rows(rows)
    n = 0
    names = labels.for_site_table()
    for row in rows:
        sid = row["site_id"]
        if a.site and sid not in a.site:
            continue
        rp = RESULTS / f"{sid}.json"
        if not rp.exists():
            continue
        res = json.loads(rp.read_text())
        if res.get("status") != "ok":
            continue
        out = (FIGURES / "random" / f"{sid}.png") if row["role"] == "random_control" else (FIGURES / f"{sid}.png")
        plot_site(row, res, out, names)
        n += 1
    print(f"wrote {n} figures under {FIGURES}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
