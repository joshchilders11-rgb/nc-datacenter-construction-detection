"""Statewide map of every North Carolina site by result, with an inset of the out-of-state
controls and watch sites.

Usage: python src/statewide_map.py          -> outputs/figures/statewide_map.png

Color is the result, read from outputs/results/<site>.json:
  detected (decision "yes"), not detected ("no"), uncertain ("uncertain").
Shape is the site's role: positive control, negative control, or announced / watch site.
A site with no located parcel was not analyzed. It is a small gray x at the center of its
county (Census cartographic boundaries), because no finer location is sourced.
Fonts and colors come from style/ at the repository root: edit style/portfolio.mplstyle
(fonts, sizes) or style/palette.py (colors), then rerun this script.
Nothing is read from the network.
"""

import json
import sys
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "style"))
import palette  # noqa: E402
from run_series import load_all_parcels, load_sites  # noqa: E402

palette.use()
PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
BOUNDS = PROJECT / "data" / "raw" / "boundaries"
OUT = PROJECT / "outputs" / "figures" / "statewide_map.png"

TITLE = "Did satellites see the clearing? North Carolina data-center sites"
SUBTITLE = "Color shows what the satellite rule found on each site's parcel. Shape shows the kind of site."
NOTE = ("Result: the two-index rule fixed before any imagery was read, applied to Sentinel-2 series for each parcel. "
        "Counts in the legend are North Carolina sites.\nProjection: NC State Plane (EPSG:32119); inset Albers (EPSG:5070). "
        "Boundaries: U.S. Census Bureau cartographic files, 2024. Contains modified Copernicus Sentinel data 2016 to 2026.")
SHAPES = {"positive_control": "^", "negative_control": "v", "announced": "o", "watch": "o"}
SHAPE_LABELS = (("^", "Positive control (construction date on record)"), ("v", "Negative control (denied or withdrawn)"),
                ("o", "Announced or watch site"))
RESULT_LABELS = {"detected": "Clearing detected", "not detected": "Not detected", "uncertain": "Uncertain"}
FIPS = {"NC": "37", "SC": "45", "GA": "13", "VA": "51"}
NC_CRS = "EPSG:32119"      # NAD83 North Carolina state plane, meters
SE_CRS = "EPSG:5070"       # Albers equal area, for the inset


def status_of(row, res):
    if res is None or res.get("status") != "ok":
        return "not analyzed"
    return {"yes": "detected", "no": "not detected", "uncertain": "uncertain"}[res["cleared"]]


def mark(role, status, placed, size=90):
    """How one site is drawn. No located parcel: a small gray x, whatever the role."""
    if placed != "parcel" or status == "not analyzed":
        return {"marker": "x", "color": palette.RESULT["not analyzed"], "size": size * 0.35, "edge": None}
    if role not in SHAPES:
        raise ValueError(f"no map shape for role {role!r}; add it to SHAPES")
    return {"marker": SHAPES[role], "color": palette.RESULT[status], "size": size, "edge": palette.INK}


def drawn_counts(pts):
    """Legend counts, taken from the same rule that draws each point."""
    out = {}
    for r in pts.itertuples():
        key = "not analyzed" if mark(r.role, r.status, r.placed)["marker"] == "x" else r.status
        out[key] = out.get(key, 0) + 1
    return out


def legend_entries(counts):
    out = [(f"{RESULT_LABELS[s]} ({counts.get(s, 0)})",
            dict(marker="o", markerfacecolor=palette.RESULT[s], markeredgecolor=palette.INK, ms=9)) for s in RESULT_LABELS]
    out.append((f"Not analyzed: no parcel located, shown at county center ({counts.get('not analyzed', 0)})",
                dict(marker="x", color=palette.RESULT["not analyzed"], ms=6, markeredgewidth=1.6)))
    out += [(label, dict(marker=m, markerfacecolor=palette.SURFACE, markeredgecolor=palette.INK, ms=9)) for m, label in SHAPE_LABELS]
    return out


def site_points(rows, parcels, counties):
    """GeoDataFrame of one point per site: parcel centroid, else county centroid (placed=county)."""
    recs = []
    for row in rows:
        sid = row["site_id"]
        rp = RESULTS / f"{sid}.json"
        res = json.loads(rp.read_text()) if rp.exists() else None
        if sid in parcels:
            g = parcels[sid]
            pt = g.to_crs(SE_CRS).geometry.union_all().centroid
            placed = "parcel"
        else:
            c = counties[(counties["STATEFP"] == FIPS[row["state"]]) & (counties["NAME"].str.lower() == row["county"].lower())]
            if c.empty:
                print(f"{sid}: county {row['county']} {row['state']} not in the boundary file; left off the map")
                continue
            pt = c.to_crs(SE_CRS).geometry.iloc[0].centroid
            placed = "county"
        recs.append({"site_id": sid, "state": row["state"], "role": row["role"], "status": status_of(row, res), "placed": placed, "geometry": pt})
    return gpd.GeoDataFrame(recs, crs=SE_CRS)


def draw(ax, pts, crs, size):
    p = pts.to_crs(crs)
    for (status, role, placed), g in p.groupby(["status", "role", "placed"]):
        m = mark(role, status, placed, size)
        if m["marker"] == "x":
            ax.scatter(g.geometry.x, g.geometry.y, marker="x", s=m["size"], c=m["color"], linewidths=1.6, zorder=4)
        else:
            ax.scatter(g.geometry.x, g.geometry.y, marker=m["marker"], s=m["size"], facecolors=m["color"], edgecolors=m["edge"],
                       linewidths=0.9, zorder=5)


def scale_bar(ax, km, x0, y0):
    ax.plot([x0, x0 + km * 1000], [y0, y0], color=palette.INK, lw=2, solid_capstyle="butt")
    ax.text(x0 + km * 500, y0 + 6000, f"{km} km", ha="center", va="bottom", fontsize=8, color=palette.MUTED)


def main(argv):
    rows = load_sites()
    parcels = load_all_parcels(rows)
    states = gpd.read_file(BOUNDS / "cb_2024_us_state_20m" / "cb_2024_us_state_20m.shp")
    counties = gpd.read_file(BOUNDS / "cb_2024_us_county_5m" / "cb_2024_us_county_5m.shp")
    pts = site_points(rows, parcels, counties)
    nc = pts[pts["state"] == "NC"]
    other = pts[pts["state"] != "NC"]

    fig = plt.figure(figsize=(12, 7.0))
    ax = fig.add_axes([0.01, 0.20, 0.98, 0.66])
    ncc = counties[counties["STATEFP"] == "37"].to_crs(NC_CRS)
    ncc.plot(ax=ax, facecolor=palette.LAND, edgecolor=palette.SURFACE, linewidth=0.6)
    states[states["STUSPS"] == "NC"].to_crs(NC_CRS).boundary.plot(ax=ax, color=palette.MUTED, linewidth=0.9)
    draw(ax, nc, NC_CRS, 110)
    ax.set_axis_off()
    xmin, ymin, xmax, ymax = ncc.total_bounds
    ax.set_xlim(xmin - 10000, xmax + 10000)
    ax.set_ylim(ymin - 10000, ymax + 10000)
    scale_bar(ax, 100, xmax - 150000, ymin + 20000)

    # inset: out-of-state controls and watch sites, in the empty corner south-west of the state
    ins = fig.add_axes([0.035, 0.175, 0.20, 0.30])
    se = states[states["STUSPS"].isin(["NC", "SC", "GA", "VA", "TN", "WV", "MD", "DC", "KY", "AL", "FL"])].to_crs(SE_CRS)
    se.plot(ax=ins, facecolor=palette.LAND, edgecolor=palette.SURFACE, linewidth=0.6)
    states[states["STUSPS"] == "NC"].to_crs(SE_CRS).boundary.plot(ax=ins, color=palette.MUTED, linewidth=0.7)
    draw(ins, other, SE_CRS, 34)
    b = other.to_crs(SE_CRS).total_bounds
    ins.set_xlim(b[0] - 150000, b[2] + 150000)
    ins.set_ylim(b[1] - 120000, b[3] + 120000)
    ins.set_xticks([]); ins.set_yticks([]); ins.set_xlabel(""); ins.set_ylabel("")
    for sp in ins.spines.values():
        sp.set_visible(True)
        sp.set_edgecolor(palette.RULE)
    fig.text(0.245, 0.33, "Controls and watch\nsites in Virginia,\nSouth Carolina\nand Georgia", fontsize=9, color=palette.MUTED, va="center")

    counts = drawn_counts(nc)
    handles = [Line2D([], [], ls="", label=label, **kw) for label, kw in legend_entries(counts)]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.06), columnspacing=1.6, handletextpad=0.4)
    fig.text(0.02, 0.955, TITLE, fontsize=15, weight="bold", va="center")
    fig.text(0.02, 0.905, SUBTITLE, fontsize=10.5, color=palette.MUTED, va="center")
    fig.text(0.02, 0.012, NOTE, fontsize=7.5, color=palette.MUTED, va="bottom")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT)
    plt.close(fig)
    print(f"wrote {OUT}; NC status counts {counts}; out of state {other['status'].value_counts().to_dict()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
