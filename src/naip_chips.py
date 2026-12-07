"""Step 5: NAIP before-and-after chips for every positive control and every
false alarm, from the NAIP years that bracket each site's event, plus the
frames for one before-and-after animation.

Usage:
  python src/naip_chips.py                       # before/after chips for positives and false alarms
  python src/naip_chips.py --site ID --all-years # one chip per NAIP year at a site (animation frames)
  python src/naip_chips.py --gif ID              # outputs/figures/<ID>_naip.gif from that site's chips

"Before" is the latest NAIP acquisition dated before the site's accept window
(positive controls, memo Section 7) or before its detected break date (false
alarms); "after" is the earliest acquisition after the window or the break.
When no NAIP exists after the event yet, the latest acquisition is used and the
chip says so. Each chip is a true-colour 512-pixel square around the parcel,
read as a window from the Planetary Computer NAIP COG with the parcel outline
drawn on it. Bytes are measured per read and written to outputs/chips/manifest.json,
which counts toward the streamed-read cap (run_series.budget_total).

NAIP is a USDA Farm Service Agency product in the public domain (memo Section 8
licence table); every chip carries the credit "USDA FSA NAIP <year>". The chips
are interpretation aids for the post-hoc diagnosis in the README, not a rule.
"""

import argparse
import datetime as dt
import io
import json
import sys
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
import rasterio  # noqa: E402
from rasterio.enums import Resampling  # noqa: E402
from rasterio.windows import from_bounds  # noqa: E402
from shapely.geometry import box  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "style"))
import palette  # noqa: E402  (fonts and colors: edit style/portfolio.mplstyle or style/palette.py)
import labels  # noqa: E402

palette.use()
import imagery  # noqa: E402
import validate  # noqa: E402
from run_series import (BUDGET_STOP_BYTES, CHIPS_MANIFEST, budget_total, bytes_record, load_all_parcels,  # noqa: E402
                        load_sites, random_rows, redact, site_geometry)

PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
CHIPS = PROJECT / "outputs" / "chips"
FIGURES = PROJECT / "outputs" / "figures"
PX = 512
MIN_SIDE_M = 800
PAD_M = 150


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def naip_items(cat, bbox_wgs84):
    """NAIP acquisitions over the chip square, oldest first, grouped by NAIP year
    (adjacent quarter-quad tiles are often flown days apart): (year, [items]).
    A square that crosses a tile edge gets every tile of that year, mosaicked in read_chip."""
    found = list(cat.search(collections=["naip"], bbox=list(bbox_wgs84), limit=200).items())
    by_year = {}
    for it in found:
        by_year.setdefault(it.datetime.year, []).append(it)
    return [(y, sorted(by_year[y], key=lambda i: i.datetime)) for y in sorted(by_year)]


def dates_of(day):
    return sorted({i.datetime.date() for i in day[1]})


def pick_before_after(days, lo, hi):
    """(before, after, note): the latest NAIP year whose tiles were all flown before lo and the
    earliest whose tiles were all flown after hi, each as (year, items); with none after,
    the latest available and a note."""
    before = [x for x in days if dates_of(x)[-1] < lo]
    after = [x for x in days if dates_of(x)[0] > hi]
    note = ""
    b = before[-1] if before else None
    if after:
        a = after[0]
    else:
        a = days[-1] if days else None
        note = "no NAIP acquisition after the event yet; latest available shown"
        if a is not None and b is not None and a[0] == b[0]:
            b = before[-2] if len(before) > 1 else None
    return b, a, note


def chip_square(site_utm, epsg):
    minx, miny, maxx, maxy = site_utm.bounds
    side = max(maxx - minx, maxy - miny) + 2 * PAD_M
    side = max(side, MIN_SIDE_M)
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    return gpd.GeoSeries([box(cx - side / 2, cy - side / 2, cx + side / 2, cy + side / 2)], crs=epsg)


MAX_TILES = 9  # a chip square is under 3 km on a side; more same-year tiles than this is a search error


def chip_status(info):
    """ok when every offered tile (up to MAX_TILES) was read; otherwise an incomplete note."""
    wanted = min(info["tiles_offered"], MAX_TILES)
    if info["stopped"]:
        return f"incomplete: streamed-read budget reached after {info['tiles_read']} of {wanted} tiles"
    if info["errors"] or info["tiles_read"] < wanted:
        return f"incomplete: {info['tiles_read']} of {wanted} tiles read; {len(info['errors'])} failed"
    return "ok"


class ChipReadError(RuntimeError):
    """No tile of a chip could be read; carries the bytes record of the attempt."""

    def __init__(self, msg, rec):
        super().__init__(msg)
        self.rec = rec


def read_chip(items, square, site_utm, epsg, over_budget=None, opener=None):
    """RGB mosaic (PX x PX x 3) of every same-year tile under the chip square, the square's
    bounds in the first tile's CRS, the site outline in that CRS, the bytes record, and an
    info dict (tiles_offered, tiles_read, errors, stopped).
    Each tile is a plain windowed read at the chip's resolution (so GDAL uses the overviews);
    a boundless read would go through a VRT and pull full-resolution blocks. A tile that fails
    is recorded with its error redacted and the mosaic goes on; the loop checks the streamed-read
    budget before every tile after the first and reads at most MAX_TILES tiles. Bytes are
    measured whether or not the read succeeds."""
    if over_budget is None:
        over_budget = lambda: budget_total() >= BUDGET_STOP_BYTES  # noqa: E731
    if opener is None:
        opener = lambda it: rasterio.open(it.assets["image"].href)  # noqa: E731
    p0, m0 = imagery.process_received_bytes(), imagery.received_bytes()  # before signing: that round trip counts too
    signed = imagery.fresh_sign(items)
    canvas = np.zeros((PX, PX, 3), np.uint8)
    crs0 = sq = res = None
    info = {"tiles_offered": len(items), "tiles_read": 0, "errors": [], "stopped": False}
    try:
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MERGE_CONSECUTIVE_RANGES="YES"):
            for n, it in enumerate(signed[:MAX_TILES]):
                if n and over_budget():  # every attempt after the first, failed attempts included
                    info["stopped"] = True
                    break
                try:
                    with opener(it) as src:
                        if crs0 is None:
                            crs0 = src.crs
                            sq = square.to_crs(crs0).total_bounds
                            res = (sq[2] - sq[0]) / PX
                        elif src.crs != crs0:
                            info["errors"].append(f"{it.id}: tile CRS differs from the first tile; skipped")
                            continue
                        L, B, R, T = src.bounds
                        inter = (max(sq[0], L), max(sq[1], B), min(sq[2], R), min(sq[3], T))
                        if inter[0] >= inter[2] or inter[1] >= inter[3]:
                            continue
                        c0, c1 = int(round((inter[0] - sq[0]) / res)), int(round((inter[2] - sq[0]) / res))
                        r0, r1 = int(round((sq[3] - inter[3]) / res)), int(round((sq[3] - inter[1]) / res))
                        c1, r1 = min(c1, PX), min(r1, PX)
                        if c1 - c0 <= 0 or r1 - r0 <= 0:
                            continue
                        win = from_bounds(*inter, transform=src.transform)
                        data = src.read([1, 2, 3], window=win, out_shape=(3, r1 - r0, c1 - c0), resampling=Resampling.average)
                        if data.dtype != np.uint8:
                            data = np.clip(data / max(1, np.percentile(data, 99.5)) * 255, 0, 255).astype(np.uint8)
                        tile = np.moveaxis(data, 0, -1)
                        keep = tile.sum(axis=2) > 0  # NAIP nodata is black; do not overwrite with it
                        canvas[r0:r1, c0:c1][keep] = tile[keep]
                        info["tiles_read"] += 1
                except Exception as e:  # one bad tile must not lose the chip or leak its signed URL
                    info["errors"].append(f"{getattr(it, 'id', '?')}: {redact(e)[:200]}")
    finally:
        p1, m1 = imagery.process_received_bytes(), imagery.received_bytes()
        rec = bytes_record(p0, p1, int(m1 - m0))
    if not info["tiles_read"]:
        raise ChipReadError("no tile could be read: " + "; ".join(info["errors"]), rec)
    try:
        outline = gpd.GeoSeries([site_utm], crs=epsg).to_crs(crs0).iloc[0]
    except Exception as e:  # after a successful read: keep the bytes and the redacted cause
        raise ChipReadError("outline failed after the read: " + redact(e)[:200], rec)
    return canvas, tuple(sq), outline, str(crs0), rec, info


def draw_chip(rgb, bounds, outline, title, credit, out):
    fig, ax = plt.subplots(figsize=(5.12, 5.5), dpi=100)
    ax.imshow(rgb, extent=(bounds[0], bounds[2], bounds[1], bounds[3]))
    geoms = getattr(outline, "geoms", [outline])
    for g in geoms:
        x, y = g.exterior.xy
        ax.plot(x, y, color=palette.CHIP_OUTLINE_EDGE, lw=2.6)
        ax.plot(x, y, color=palette.CHIP_OUTLINE, lw=1.4)
    side = bounds[2] - bounds[0]
    x0 = bounds[0] + 0.05 * side
    y0 = bounds[1] + 0.05 * side
    ax.plot([x0, x0 + 250], [y0, y0], color="white", lw=3)
    ax.plot([x0, x0 + 250], [y0, y0], color="black", lw=1)
    ax.text(x0 + 125, y0 + 0.02 * side, "250 m", ha="center", color="white", fontsize=8,
            bbox=dict(facecolor="black", alpha=0.5, lw=0, pad=1))
    ax.set_xlim(bounds[0], bounds[2])
    ax.set_ylim(bounds[1], bounds[3])
    ax.set_axis_off()
    ax.set_title(title, fontsize=9)
    fig.text(0.5, 0.01, credit, ha="center", fontsize=7, color=palette.MUTED)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    out.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    # 8-bit palette PNG: about a third of the size of the RGB PNG, so the chips can stay in git
    Image.open(buf).convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT).save(out, optimize=True)


def load_manifest():
    if CHIPS_MANIFEST.exists():
        return json.loads(CHIPS_MANIFEST.read_text())
    return {"chips": {}, "bytes_prior_runs": 0, "bytes_total": 0,
            "source": "Planetary Computer STAC collection naip, asset image; USDA FSA NAIP, public domain"}


def save_manifest(man):
    man["bytes_total"] = int(sum(c.get("bytes_total", 0) for c in man["chips"].values())) + int(man.get("bytes_prior_runs", 0))
    man["updated"] = dt.datetime.now().isoformat(timespec="seconds")
    CHIPS_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    CHIPS_MANIFEST.write_text(json.dumps(man, indent=1))


def bracket_for(row, res):
    """(lo, hi, label) the chips should bracket."""
    if row["role"] == "positive_control":
        lo, hi = validate.accept_window(row)
        return lo, hi, f"accept window {lo} to {hi} ({validate.date_rule(row)})"
    bd = _d(res.get("break_date")) if res else None
    if bd is None:
        return None, None, "no break date"
    return bd, bd, f"detected break {bd}"


def targets(rows):
    """Positive controls with geometry, and every negative or random parcel called cleared (false alarm)."""
    out = []
    for r in rows:
        rp = RESULTS / f"{r['site_id']}.json"
        res = json.loads(rp.read_text()) if rp.exists() else None
        if r["role"] == "positive_control":
            out.append((r, res, "positive control"))
        elif r["role"] in ("negative_control", "random_control") and res and res.get("cleared") == "yes":
            out.append((r, res, "false alarm"))
    return out


TITLE_STYLE = "names"   # chips drawn before 2026-12-07 carried site codes in their titles and lack this mark


def chip_title(names, sid, year, kind, flown, label, note):
    """Chip title: readable site name with county, never the site code."""
    return f"{names.full(sid)}: NAIP {year} ({kind}; flown {flown})\n{label.replace('_', ' ')}" + (f"\n{note}" if note else "")


def is_current(entry):
    """A chip on file is kept only if it read completely and was drawn with the readable title."""
    return entry.get("status") == "ok" and entry.get("title_style") == TITLE_STYLE


def make_chip(man, row, res, kind, day, note, parcels, label, names=None):
    sid = row["site_id"]
    year, items = day
    dates = dates_of(day)
    date = dates[-1]
    key = f"{sid}_{year}"
    out = CHIPS / f"{key}.png"
    if key in man["chips"] and out.exists() and is_current(man["chips"][key]):
        return key, "kept"
    if budget_total() >= BUDGET_STOP_BYTES:
        return key, "not read: streamed-read budget reached"
    epsg, site, poly, ring = site_geometry(row, parcels)
    square = chip_square(site, epsg)
    try:
        rgb, bounds, outline, crs, rec, info = read_chip(items, square, site, epsg)
    except ChipReadError as e:  # keep the bytes of the failed attempt in the manifest, like a failed series run
        man["bytes_prior_runs"] = int(man.get("bytes_prior_runs", 0)) + int(e.rec.get("bytes_total", 0))
        man.setdefault("failed", {})[key] = {"site_id": sid, "status": f"failed: {str(e)[:300]}", **e.rec, "at": dt.datetime.now().isoformat(timespec="seconds")}
        save_manifest(man)
        return key, f"failed: {str(e)[:120]}"
    flown = ", ".join(d.isoformat() for d in dates)
    title = chip_title(names or labels.for_site_table(), sid, year, kind, flown, label, note)
    draw_chip(rgb, bounds, outline, title, f"USDA FSA NAIP {year}, public domain; parcel outline from the county parcel layer; chip CRS {crs}", out)
    if key in man["chips"]:
        man["bytes_prior_runs"] = int(man.get("bytes_prior_runs", 0)) + int(man["chips"][key].get("bytes_total", 0))
    man["chips"][key] = {"site_id": sid, "kind": kind, "item_ids": [i.id for i in items], "dates": [d.isoformat() for d in dates], "year": year,
                         "mosaic": True, "status": chip_status(info), "title_style": TITLE_STYLE, "note": note, "file": str(out.relative_to(PROJECT)), **rec,
                         **{k: info[k] for k in ("tiles_offered", "tiles_read", "errors", "stopped")},
                         "read_at": dt.datetime.now().isoformat(timespec="seconds")}
    save_manifest(man)
    return key, f"{rec['bytes_total'] / 1e6:.1f} MB"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", nargs="*", default=[])
    ap.add_argument("--all-years", action="store_true")
    ap.add_argument("--gif", default=None)
    a = ap.parse_args(argv)
    rows = load_sites()
    rows = rows + random_rows(rows)
    if a.gif:
        import imageio.v2 as imageio
        frames = sorted(CHIPS.glob(f"{a.gif}_*.png"))
        if not frames:
            print("no chips for", a.gif, file=sys.stderr)
            return 1
        out = FIGURES / f"{a.gif}_naip.gif"
        out.parent.mkdir(parents=True, exist_ok=True)
        imgs = [imageio.imread(f) for f in frames]
        imageio.mimsave(out, imgs, duration=1200, loop=0)
        print(f"wrote {out} from {len(frames)} frames: {[f.name for f in frames]}")
        return 0
    parcels = load_all_parcels(rows)
    cat = imagery.open_catalog()
    man = load_manifest()
    todo = targets(rows) if not a.site else [(r, json.loads((RESULTS / f"{r['site_id']}.json").read_text()) if (RESULTS / f"{r['site_id']}.json").exists() else None,
                                              r["role"]) for r in rows if r["site_id"] in a.site]
    for row, res, why in todo:
        sid = row["site_id"]
        if sid not in parcels:
            print(f"{sid}: no parcel geometry, no chip")
            continue
        epsg, site, poly, ring = site_geometry(row, parcels)
        days = naip_items(cat, chip_square(site, epsg).to_crs(4326).total_bounds)
        if not days:
            print(f"{sid}: no NAIP items over the parcel")
            continue
        if a.all_years:
            for day in days:
                key, msg = make_chip(man, row, res, "frame", day, "", parcels, why)
                print(f"{key}: {msg}", flush=True)
            continue
        lo, hi, label = bracket_for(row, res)
        if lo is None:
            print(f"{sid}: {label}; no chips")
            continue
        before, after, note = pick_before_after(days, lo, hi)
        for kind, day in (("before", before), ("after", after)):
            if day is None:
                print(f"{sid}: no NAIP {kind} item")
                continue
            key, msg = make_chip(man, row, res, kind, day, note if kind == "after" else "", parcels, f"{why}; {label}")
            print(f"{key} ({kind}): {msg}", flush=True)
    print(f"chips manifest: {len(man['chips'])} chips, {man.get('bytes_total', 0) / 1e6:.0f} MB; budget total now {budget_total() / 1e9:.2f} GB")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as e:  # never let a traceback carry a signed URL to the terminal or a log
        print(f"naip_chips failed: {redact(e)[:300]}", file=sys.stderr)
        sys.exit(1)
