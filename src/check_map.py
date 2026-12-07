"""Interactive check map of every site polygon and control ring, coloured by
result, with a popup per site (Josh's request of 2026-12-04, Part 1 item 5).

Usage:
  python src/check_map.py                 # outputs/check_map.html, every parcel (not committed)
  python src/check_map.py --public        # outputs/results_map.html, parcels from layers whose
                                          # terms allow redistribution only (memo Section 8)

Categories (one colour each, Okabe-Ito palette, readable with colour-vision
deficiency; a dashed outline marks the control ring, which carries no colour):
  detected                 positive control, break inside the accept window
  missed                   positive control scored and not detected
  false alarm              negative control or random parcel called cleared
  uncertain                any site whose decision was uncertain
  break found, unvalidated announced or watch site called cleared (no sourced date to check)
  no break                 any other site with a series and a "no"
  not scored               no series, or a failed or incomplete run
  calibration half (not scored)  random parcel whose series set the thresholds; its decision is shown
                           in the popup but is not a result, whatever it is
"""

import argparse
import html
import json
import sys
from pathlib import Path

import folium
import geopandas as gpd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "style"))
import palette  # noqa: E402  (colors: edit style/palette.py)
from run_series import load_all_parcels, load_sites, random_rows, site_geometry  # noqa: E402
import labels  # noqa: E402
import validate  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "outputs" / "results"
OUT_ALL = PROJECT / "outputs" / "check_map.html"
OUT_PUBLIC = PROJECT / "outputs" / "results_map.html"

# Parcel layers whose terms, as read in docs/geometry_2026-12-04/, allow redistribution: NC OneMap
# (free and unrestricted use), Loudoun County VA (public, acknowledgement requested), York County SC
# (no redistribution restriction found). Every other layer (Greenville SC: member use; Dorchester SC:
# no redistribution in digital form; Prince William VA: redistribution not addressed; Douglas, Rockdale
# and Fulton GA: no terms published, county to be asked) stays out of the committed map, where those
# sites are shown as a centroid marker instead of a polygon.
PUBLISHABLE = {("NC", None), ("VA", "Loudoun"), ("SC", "York")}


def publishable(row):
    return (row["state"], None) in PUBLISHABLE or (row["state"], row["county"]) in PUBLISHABLE

# Basemaps (checked 2026-12-05): USGS The National Map tile caches need no key and are public
# domain. The USGS Topo service's copyrightText, read from its REST page that day, is "USGS The
# National Map: National Boundaries Dataset, 3DEP Elevation Program, Geographic Names Information
# System, National Hydrography Dataset, National Land Cover Database, National Structures Dataset,
# and National Transportation Dataset; USGS Global Ecosystems; U.S. Census Bureau TIGER/Line data;
# USFS Road data; Natural Earth Data; U.S. Department of State HIU; NOAA National Centers for
# Environmental Information. Data refreshed September 4, 2026-v1.2"; the Imagery Only service's is
# "USDA, USGS The National Map: Orthoimagery. Data refreshed June, 2024.v1.2". The attribution bar
# carries the short credit so it fits on one line. If a USGS tile does not load when the map is
# built, the map falls back to the OpenStreetMap standard tiles with the attribution their policy
# requires. No basemap with an API key.
USGS_LAYERS = [
    {"name": "USGS Topo", "url": "https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}",
     "attr": "USGS The National Map (USGS Topo), public domain"},
    {"name": "USGS Imagery Only", "url": "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}",
     "attr": "USDA, USGS The National Map: Orthoimagery, public domain"},
]
OSM_LAYER = {"name": "OpenStreetMap", "url": "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
             "attr": "&copy; OpenStreetMap contributors (ODbL)"}
PROBE_TILE = USGS_LAYERS[0]["url"].format(z=7, y=50, x=35)  # a tile over the Carolinas


def probe_tile(url):
    """True when the tile URL answers with an image; never raises."""
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "research-client/1.0"})
        return r.status_code == 200 and r.headers.get("content-type", "").startswith("image/")
    except Exception:
        return False


def choose_basemap(probe=probe_tile):
    if probe(PROBE_TILE):
        return {"layers": USGS_LAYERS, "note": "Basemap: USGS The National Map, USGS Topo (default) and USGS Imagery Only, public domain."}
    return {"layers": [OSM_LAYER], "note": "Basemap: OpenStreetMap standard tiles (USGS tiles did not load when this map was built); map data &copy; OpenStreetMap contributors, ODbL."}


def region_views(bounds_by_site):
    """{state: [[south, west], [north, east]]} over every site's bounds, NC first, then by state name."""
    views = {}
    for _sid, (state, b) in bounds_by_site.items():
        v = views.get(state)
        views[state] = b if v is None else [[min(v[0][0], b[0][0]), min(v[0][1], b[0][1])], [max(v[1][0], b[1][0]), max(v[1][1], b[1][1])]]
    order = sorted(views, key=lambda st: (st != "NC", st))
    return {st: views[st] for st in order}


def region_buttons(map_name, views):
    """A fixed box of buttons, one per state, each fitting the map to that state's sites."""
    btns = "".join(f'<button style="margin:2px;font:12px Helvetica Neue,Helvetica,Arial,sans-serif" onclick="{map_name}.fitBounds({json.dumps(b)})">{safe(st)}</button>'
                   for st, b in views.items())
    return (f'<div style="position:fixed;top:10px;left:50px;z-index:9999;background:white;padding:6px 8px;border:1px solid {palette.RULE};font:12px Helvetica Neue,Helvetica,Arial,sans-serif">'
            f'zoom to: {btns}</div>')


COLOURS = {k: palette.OUTCOME[k] for k in ("detected", "missed", "false alarm", "uncertain", "break found, unvalidated", "no break",
                                         "not scored", "calibration half (not scored)")}
ORDER = list(COLOURS)


def category(row, res, validation):
    """One of the ORDER labels for a site row and its detect.py result."""
    if res is None or res.get("status") != "ok":
        return "not scored"
    role = row["role"]
    cleared = res.get("cleared")
    if role == "positive_control":
        hit = next((p for p in validation.get("positives", []) if p["site_id"] == row["site_id"]), None)
        if hit is not None and hit.get("detected"):
            return "detected"
        return "uncertain" if cleared == "uncertain" else "missed"
    if role == "random_control" and "calibration half" in str(row.get("notes", "")):
        return "calibration half (not scored)"  # its series set the thresholds, so its decision is not a result
    if role in ("negative_control", "random_control"):
        return {"yes": "false alarm", "uncertain": "uncertain"}.get(cleared, "no break")
    return {"yes": "break found, unvalidated", "uncertain": "uncertain"}.get(cleared, "no break")


INTEGRITY = PROJECT / "data" / "cdn_integrity.json"
UNUSED = ("awesome", "fontawesome")   # marker-icon libraries folium adds by default; this map draws no icons


def pin(page, table):
    """Add an integrity hash to every script and style sheet loaded from another site, so the
    browser refuses a file that is not byte for byte the one recorded. No hash on file: error."""
    import re

    def sub(m):
        tag, url = m.group(0), m.group(1)
        if url not in table:
            raise ValueError(f"no integrity hash on file for {url}; add it to data/cdn_integrity.json")
        extra = f' integrity="{table[url]}" crossorigin="anonymous"'
        return tag[:-2] + extra + "/>" if tag.endswith("/>") else tag[:-1] + extra + ">"
    return re.sub(r'<(?:script|link)[^>]*(?:src|href)="(https?://[^"]+)"[^>]*>', sub, page)


def drop_icon_fonts(page):
    """Remove the @font-face rule for the marker-icon font, which this map never uses and
    which would otherwise name font files on a CDN that cannot carry an integrity hash."""
    import re
    return re.sub(r"@font-face\s*\{[^}]*\}", "", page)


def outside_unpinned(page):
    """Every file the page would load from another site without an integrity hash: scripts and
    style sheets (read with a real HTML parser, any quoting or case) and url(...) in styles.
    Map tiles are fetched by the map code at run time and are images, not code; they are not listed."""
    import re
    from html.parser import HTMLParser
    found = []

    def outside(u):
        return bool(u) and u.strip().lower().startswith(("http://", "https://", "//"))

    class P(HTMLParser):
        in_style = False

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            self.in_style = tag == "style"
            url = a.get("src") if tag == "script" else a.get("href") if tag == "link" else None
            pinned = re.fullmatch(r"sha(256|384|512)-[A-Za-z0-9+/]{43,}={0,2}", str(a.get("integrity") or "")) and a.get("crossorigin") == "anonymous"
            if outside(url) and not pinned:
                found.append(url)
            if a.get("style"):
                self.css(a["style"])

        def handle_endtag(self, tag):
            if tag == "style":
                self.in_style = False

        def handle_data(self, data):
            if self.in_style:
                self.css(data)

        def css(self, text):
            found.extend(u for u in re.findall(r"url\(\s*['\"]?([^'\")\s]+)", text) if outside(u))
            found.extend(u for u in re.findall(r"@import\s+['\"]([^'\"]+)", text) if outside(u))

    P().feed(page)
    return found


def safe(x):
    """Escape a value for a popup or tooltip. folium writes these inside JavaScript backtick
    strings, so backticks and dollar signs are escaped as well as HTML characters."""
    return html.escape("" if x is None else str(x)).replace("`", "&#96;").replace("$", "&#36;")


def popup_html(row, res, cat, public=False, title=None):
    """Popup text; every interpolated value is HTML-escaped. In public mode a failed or
    incomplete run is shown as a fixed label, never as the backend's error text."""
    def e(x):
        return safe(x)

    def f(x, nd=3):
        return "" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else e(x))
    head = [f"<b>{e(title)}</b>", f"site code {e(row['site_id'])}"] if title else [f"<b>{e(row['site_id'])}</b>"]
    lines = head + [e(row.get('name', '')),
             f"{e(row['role'].replace('_', ' '))}, {e(row['county'])} County, {e(row['state'])}", f"<b>{e(cat)}</b>"]
    if row["role"] == "random_control":
        lines.append(e(row.get("notes", "")))  # names the control site and the calibration or evaluation half
    if res is None:
        lines.append("no series (no manifest)")
    elif res.get("status") != "ok":
        lines.append("status: run incomplete or failed (see the result file)" if public else f"status: {e(str(res.get('status'))[:120])}")
    else:
        th = res.get("thresholds_used") or {}
        lines += [f"decision: {e(res.get('cleared'))} ({e(res.get('reason'))})",
                  f"break date: {e(res.get('break_date') or '')}; NDVI break {e(res.get('ndvi_break') or '')}; BSI break {e(res.get('bsi_break') or '')}",
                  f"steps: NDVI {f(res.get('ndvi_step'))}, BSI {f(res.get('bsi_step'))}; thresholds NDVI drop {f(th.get('ndvi_drop'))}, BSI rise {f(th.get('bsi_rise'))}",
                  f"Sentinel-1: {e((res.get('s1') or {}).get('agreement'))}; fragile across the band: {e(res.get('fragile'))}",
                  f"kept days {e(res.get('kept_days'))}, plan {e(res.get('plan'))}, window {e(res.get('window'))}"]
        if row["role"] == "positive_control":
            lo, hi = validate.accept_window(row)
            lines.append(f"accept window ({e(validate.date_rule(row))}): {e(lo)} to {e(hi)}")
    lines.append(f"result file: outputs/results/{e(row['site_id'])}.json")
    return "<br>".join(lines)


def build(public=False):
    rows = load_sites()
    names = labels.Labels(rows)
    rows = rows + random_rows(rows)
    parcels = load_all_parcels(rows)
    validation = json.loads((RESULTS / "validation.json").read_text()) if (RESULTS / "validation.json").exists() else {}
    basemap = choose_basemap()
    m = folium.Map(tiles=None, control_scale=True)
    m.default_js = [(n, u) for n, u in m.default_js if not any(w in u for w in UNUSED)]
    m.default_css = [(n, u) for n, u in m.default_css if not any(w in u for w in UNUSED)]
    for i, layer in enumerate(basemap["layers"]):
        folium.TileLayer(tiles=layer["url"], attr=layer["attr"], name=layer["name"], show=(i == 0), max_zoom=16).add_to(m)
    groups = {c: folium.FeatureGroup(name=c, show=True) for c in ORDER}
    bounds = {}
    counts = {c: 0 for c in ORDER}
    left_out = []
    for row in rows:
        sid = row["site_id"]
        if sid not in parcels:
            continue
        rp = RESULTS / f"{sid}.json"
        res = json.loads(rp.read_text()) if rp.exists() else None
        cat = category(row, res, validation)
        counts[cat] += 1
        epsg, site, poly, ring = site_geometry(row, parcels)
        g = gpd.GeoSeries([poly, ring], crs=epsg).to_crs(4326)
        colour = COLOURS[cat]
        popup = folium.Popup(popup_html(row, res, cat, public=public, title=names.full(sid)), max_width=420)
        if public and not publishable(row):
            # the layer's terms do not allow the polygon to be redistributed: a marker at the centroid,
            # whose location is already public through the site table's address or parcel number
            left_out.append(sid)
            c = g.iloc[0].centroid
            folium.CircleMarker([c.y, c.x], radius=9, color=colour, fill=True, fill_color=colour, fill_opacity=0.7,
                                tooltip=f"{safe(names.short(sid))}: {cat} (polygon not redistributable)", popup=popup).add_to(groups[cat])
            bounds[sid] = (row["state"], [[c.y - 0.005, c.x - 0.005], [c.y + 0.005, c.x + 0.005]])
            continue
        c = g.iloc[0].centroid  # a marker under the polygon so the site is visible at statewide zoom
        folium.CircleMarker([c.y, c.x], radius=9, color=colour, weight=1, fill=True, fill_color=colour, fill_opacity=0.6,
                            tooltip=f"{safe(names.short(sid))}: {cat}").add_to(groups[cat])
        folium.GeoJson(g.iloc[1].__geo_interface__, style_function=lambda _f, c=colour: {"color": c, "weight": 1, "dashArray": "4 4", "fill": False},
                       tooltip=f"{safe(names.short(sid))}: control ring").add_to(groups[cat])
        folium.GeoJson(g.iloc[0].__geo_interface__, style_function=lambda _f, c=colour: {"color": c, "weight": 2, "fillColor": c, "fillOpacity": 0.45},
                       tooltip=f"{safe(names.short(sid))}: {cat}", popup=popup).add_to(groups[cat])
        b = g.iloc[1].bounds
        bounds[sid] = (row["state"], [[b[1], b[0]], [b[3], b[2]]])
    for c in ORDER:
        groups[c].add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    views = region_views(bounds)
    if views:
        m.fit_bounds(next(iter(views.values())))  # North Carolina by default; the buttons reach the other states
        m.get_root().html.add_child(folium.Element(region_buttons(m.get_name(), views)))
    legend = "".join(f'<div><span style="display:inline-block;width:14px;height:14px;background:{COLOURS[c]};margin-right:6px;vertical-align:middle"></span>{c} ({counts[c]})</div>' for c in ORDER)
    note = ("Polygons only where the parcel layer's terms allow redistribution (NC OneMap, Loudoun County VA, York County SC); "
            "elsewhere a marker at the parcel centroid. Calibration-half random parcels have their own color: their decisions are not results." if public
            else "Check map, not for redistribution: includes parcels from layers whose terms do not allow it. "
                 "Calibration-half random parcels have their own color: their decisions are not results.")
    m.get_root().html.add_child(folium.Element(
        f'<div style="position:fixed;bottom:30px;left:10px;z-index:9999;background:white;padding:10px 12px;border:1px solid {palette.RULE};font:13px Helvetica Neue,Helvetica,Arial,sans-serif">'
        f'<b>Data-center sites and controls, 2026-12-04</b><br>filled polygon = analysis parcel; dashed = control ring (100 to 500 m)<br>{legend}'
        f'<div style="margin-top:6px;max-width:360px;color:{palette.MUTED}">{note} {basemap["note"]}</div></div>'))
    out = OUT_PUBLIC if public else OUT_ALL
    table = {k: v for k, v in json.loads(INTEGRITY.read_text()).items() if not k.startswith("_")}
    page = pin(drop_icon_fonts(m.get_root().render()), table)
    left = outside_unpinned(page)
    if left:
        raise ValueError(f"the map would load files from another site with no integrity hash: {left}")
    Path(out).write_text(page)
    print(f"wrote {out}; basemap {[l['name'] for l in basemap['layers']]}; views {list(views)}; counts {counts}; left out {left_out}")
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", action="store_true")
    a = ap.parse_args(argv)
    build(public=a.public)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
