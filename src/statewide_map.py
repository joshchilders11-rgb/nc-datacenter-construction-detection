"""Step 6: statewide map of every North Carolina site by result, with an inset of the
out-of-state controls and watch sites.

Usage: python src/statewide_map.py          -> outputs/figures/statewide_map.png

Status (one colour each, Okabe-Ito palette) comes from outputs/results/<site>.json:
  clearing detected  decision "yes"      not detected  decision "no"      uncertain  decision "uncertain"
  not analyzable     no parcel could be located (site table, analyzable = no)
  not analyzed       a parcel exists but no series was read, or the run failed
Marker shape is the site's role. A site with no parcel geometry is drawn at the centroid of
its county (Census cartographic boundaries), hollow, because no finer location is sourced.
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
from run_series import load_all_parcels, load_sites  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
BOUNDS = PROJECT / "data" / "raw" / "boundaries"
OUT = PROJECT / "outputs" / "figures" / "statewide_map.png"

COLOURS = {"clearing detected": "#009E73", "not detected": "#56B4E9", "uncertain": "#E69F00",
           "not analyzed (no series)": "#999999", "not analyzable": "#000000"}
MARKERS = {"announced": "o", "watch": "s", "positive_control": "^", "negative_control": "v", "not_analyzable": "x", "random_control": "."}
FIPS = {"NC": "37", "SC": "45", "GA": "13", "VA": "51"}
NC_CRS = "EPSG:32119"      # NAD83 North Carolina state plane, metres
SE_CRS = "EPSG:5070"       # Albers equal area, for the inset


def status_of(row, res):
    if row["role"] == "not_analyzable":
        return "not analyzable"
    if res is None or res.get("status") != "ok":
        return "not analyzed (no series)"
    return {"yes": "clearing detected", "no": "not detected", "uncertain": "uncertain"}[res["cleared"]]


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
        kw = dict(marker=MARKERS[role], s=size, linewidths=1.2, zorder=5)
        if role == "not_analyzable":
            ax.scatter(g.geometry.x, g.geometry.y, c=COLOURS[status], **kw)  # an x has no face to leave hollow
        elif placed == "county":
            ax.scatter(g.geometry.x, g.geometry.y, facecolors="none", edgecolors=COLOURS[status], **kw)
        else:
            ax.scatter(g.geometry.x, g.geometry.y, facecolors=COLOURS[status], edgecolors="black", **kw)


def scale_bar(ax, km, x0, y0, crs_m=True):
    ax.plot([x0, x0 + km * 1000], [y0, y0], color="black", lw=2, solid_capstyle="butt")
    ax.text(x0 + km * 500, y0, f"{km} km", ha="center", va="bottom", fontsize=7)


def main(argv):
    rows = load_sites()
    parcels = load_all_parcels(rows)
    states = gpd.read_file(BOUNDS / "cb_2024_us_state_20m" / "cb_2024_us_state_20m.shp")
    counties = gpd.read_file(BOUNDS / "cb_2024_us_county_5m" / "cb_2024_us_county_5m.shp")
    pts = site_points(rows, parcels, counties)
    nc = pts[pts["state"] == "NC"]
    other = pts[pts["state"] != "NC"]

    fig = plt.figure(figsize=(12, 7.2))
    ax = fig.add_axes([0.01, 0.16, 0.98, 0.78])
    ncc = counties[counties["STATEFP"] == "37"].to_crs(NC_CRS)
    ncc.plot(ax=ax, facecolor="#f4f4f4", edgecolor="#bbbbbb", linewidth=0.4)
    states[states["STUSPS"] == "NC"].to_crs(NC_CRS).boundary.plot(ax=ax, color="#555555", linewidth=0.8)
    draw(ax, nc, NC_CRS, 70)
    ax.set_axis_off()
    xmin, ymin, xmax, ymax = ncc.total_bounds
    ax.set_xlim(xmin - 10000, xmax + 10000)
    ax.set_ylim(ymin - 10000, ymax + 10000)
    scale_bar(ax, 100, xmin + 20000, ymin + 5000)

    # inset: out-of-state controls and watch sites
    ins = fig.add_axes([0.70, 0.52, 0.29, 0.40])
    se = states[states["STUSPS"].isin(["NC", "SC", "GA", "VA", "TN", "WV", "MD", "DC", "KY", "AL", "FL"])].to_crs(SE_CRS)
    se.plot(ax=ins, facecolor="#f4f4f4", edgecolor="#bbbbbb", linewidth=0.4)
    states[states["STUSPS"].isin(["SC", "GA", "VA"])].to_crs(SE_CRS).boundary.plot(ax=ins, color="#555555", linewidth=0.6)
    draw(ins, other, SE_CRS, 34)
    b = other.to_crs(SE_CRS).total_bounds
    ins.set_xlim(b[0] - 150000, b[2] + 150000)
    ins.set_ylim(b[1] - 120000, b[3] + 120000)
    ins.set_xticks([]); ins.set_yticks([]); ins.set_xlabel(""); ins.set_ylabel("")
    for sp in ins.spines.values():
        sp.set_edgecolor("#888888")
    ins.set_title("Out-of-state controls and watch sites (VA, SC, GA)", fontsize=8)
    scale_bar(ins, 200, b[0] - 120000, b[1] - 90000)

    counts = nc["status"].value_counts().to_dict()
    handles = [Line2D([], [], marker="o", ls="", markerfacecolor=COLOURS[s], markeredgecolor="black", ms=9, label=f"{s} ({counts.get(s, 0)} NC)") for s in COLOURS]
    handles += [Line2D([], [], marker=MARKERS[r], ls="", markerfacecolor="#dddddd", markeredgecolor="black", ms=9, label=r.replace("_", " "))
                for r in ("announced", "watch", "positive_control", "negative_control", "not_analyzable")]
    handles.append(Line2D([], [], marker="o", ls="", markerfacecolor="none", markeredgecolor="#555555", ms=9, label="hollow or x: drawn at the county centroid (no parcel located)"))
    fig.legend(handles=handles, loc="lower center", ncol=4, fontsize=8, frameon=False, bbox_to_anchor=(0.5, 0.0))
    n_nc = len(nc)
    fig.suptitle(f"North Carolina data-center sites by clearing result, {n_nc} NC sites ({len(nc[nc['placed'] == 'parcel'])} with a located parcel)", fontsize=12, y=0.98)
    fig.text(0.01, 0.135, "Colour: decision from the pre-registered two-index rule (memo Section 6) on Sentinel-2 series; shape: site role; "
             "x: no parcel could be located, drawn at the county centroid.\nProjection: NC State Plane (EPSG:32119); inset Albers (EPSG:5070). "
             "Boundaries: Census cartographic 2024. Contains modified Copernicus Sentinel data 2016 to 2026.", fontsize=7, color="#444444")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150)
    plt.close(fig)
    print(f"wrote {OUT}; NC status counts {counts}; out of state {other['status'].value_counts().to_dict()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
