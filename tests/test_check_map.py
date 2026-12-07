"""check_map popups: every interpolated value is HTML-escaped, and the public map
carries no backend error text (automated security review of 7e8b140)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import check_map  # noqa: E402

ROW = {"site_id": "x<script>alert(1)</script>", "name": "n", "role": "watch", "county": "c", "state": "NC", "notes": ""}


def test_popup_escapes_every_interpolated_value():
    html = check_map.popup_html(ROW, None, "not scored")
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_public_popup_hides_backend_status_text():
    res = {"status": "failed: HTTPSConnectionPool(host='x', port=443)"}
    public = check_map.popup_html(ROW, res, "not scored", public=True)
    assert "HTTPSConnectionPool" not in public
    assert "run incomplete" in public
    private = check_map.popup_html(ROW, res, "not scored", public=False)
    assert "HTTPSConnectionPool" in private


def test_calibration_half_random_parcel_called_cleared_is_its_own_category_not_a_false_alarm():
    row = {"site_id": "x_r0", "role": "random_control", "notes": "random parcel for x; calibration half", "state": "NC", "county": "c", "name": ""}
    cat = check_map.category(row, {"status": "ok", "cleared": "yes"}, {"negatives": []})
    assert cat == "calibration half (not scored)" and cat in check_map.COLOURS
    row2 = dict(row, notes="random parcel for x; evaluation half")
    assert check_map.category(row2, {"status": "ok", "cleared": "yes"}, {"negatives": []}) == "false alarm"


def test_choose_basemap_uses_usgs_when_a_tile_loads_and_osm_otherwise():
    usgs = check_map.choose_basemap(probe=lambda url: True)
    assert [l["name"] for l in usgs["layers"]] == ["USGS Topo", "USGS Imagery Only"]
    assert all("basemap.nationalmap.gov" in l["url"] and "USGS" in l["attr"] for l in usgs["layers"])
    assert "api" not in usgs["layers"][0]["url"].lower() and "key" not in usgs["layers"][0]["url"].lower()
    osm = check_map.choose_basemap(probe=lambda url: False)
    assert [l["name"] for l in osm["layers"]] == ["OpenStreetMap"]
    assert "OpenStreetMap contributors" in osm["layers"][0]["attr"]
    assert usgs["note"] != osm["note"] and "USGS" in usgs["note"] and "OpenStreetMap" in osm["note"]


def test_region_views_group_site_bounds_by_state_with_nc_first():
    bounds = {"a": ("NC", [[35.0, -80.0], [35.1, -79.9]]), "b": ("NC", [[36.0, -78.0], [36.1, -77.9]]),
              "c": ("VA", [[39.0, -77.6], [39.1, -77.5]])}
    views = check_map.region_views(bounds)
    assert list(views) == ["NC", "VA"]
    assert views["NC"] == [[35.0, -80.0], [36.1, -77.9]] and views["VA"] == [[39.0, -77.6], [39.1, -77.5]]


def test_region_buttons_call_fit_bounds_on_the_map_for_each_state():
    html = check_map.region_buttons("map_x", {"NC": [[35.0, -80.0], [36.1, -77.9]], "VA": [[39.0, -77.6], [39.1, -77.5]]})
    assert html.count("map_x.fitBounds(") == 2 and ">NC<" in html and ">VA<" in html


def test_popup_leads_with_the_readable_name_when_one_is_given_and_escapes_it():
    out = check_map.popup_html({**ROW, "site_id": "a_b"}, None, "not scored", title="Site <A> (Wake County)")
    assert out.startswith("<b>Site &lt;A&gt; (Wake County)</b>")
    assert "site code a_b" in out


def test_popup_and_tooltip_text_cannot_close_a_javascript_template_string():
    """The map library writes popups and tooltips inside JavaScript backtick strings, so a
    backtick or a dollar-brace in a value must not survive as typed."""
    assert check_map.safe("a `b` ${c} <d>") == "a &#96;b&#96; &#36;{c} &lt;d&gt;"
    row = dict(ROW, name="Site `x` ${alert(1)}")
    out = check_map.popup_html(row, None, "not scored")
    assert "`" not in out and "${" not in out


def test_outside_scripts_and_style_sheets_are_pinned_with_integrity_hashes():
    page = ('<script src="https://cdn.example/a.js"></script>\n'
            '<link rel="stylesheet" href="https://cdn.example/a.css"/>\n<script>var x = 1;</script>')
    out = check_map.pin(page, {"https://cdn.example/a.js": "sha384-AAA", "https://cdn.example/a.css": "sha384-BBB"})
    assert '<script src="https://cdn.example/a.js" integrity="sha384-AAA" crossorigin="anonymous"></script>' in out
    assert '<link rel="stylesheet" href="https://cdn.example/a.css" integrity="sha384-BBB" crossorigin="anonymous"/>' in out
    assert "<script>var x = 1;</script>" in out


def test_an_outside_file_with_no_recorded_hash_is_an_error():
    import pytest
    with pytest.raises(ValueError, match="b.js"):
        check_map.pin('<script src="https://cdn.example/b.js"></script>', {})


def test_the_public_map_on_file_loads_nothing_from_outside_without_a_hash():
    import re
    page = check_map.OUT_PUBLIC.read_text()
    tags = re.findall(r'<(?:script|link)[^>]*(?:src|href)="https?://[^"]+"[^>]*>', page)
    assert tags and all('integrity="sha384-' in t for t in tags)


def test_unpinned_outside_files_are_found_by_a_real_parser_in_every_spelling():
    page = ("<script src='https://cdn.example/a.js'></script><SCRIPT SRC=//cdn.example/b.js></SCRIPT>"
            '<link href="https://cdn.example/c.css" rel="stylesheet">'
            '<script src="https://cdn.example/ok.js" integrity="sha384-AAA" crossorigin="anonymous"></script>'
            "<style>@font-face{src:url('https://cdn.example/f.woff')}</style><script src=\"local.js\"></script>")
    assert check_map.outside_unpinned(page) == ["https://cdn.example/a.js", "//cdn.example/b.js", "https://cdn.example/c.css", "https://cdn.example/ok.js",
                                                "https://cdn.example/f.woff"]


def test_the_unused_icon_font_block_is_removed():
    page = "<style>@font-face{font-family:'Glyphicons Halflings';src:url('https://cdn.example/g.eot');}\n.x{color:red}</style>"
    out = check_map.drop_icon_fonts(page)
    assert "@font-face" not in out and ".x{color:red}" in out


def test_the_public_map_on_file_has_no_unpinned_outside_file():
    assert check_map.outside_unpinned(check_map.OUT_PUBLIC.read_text()) == []


def test_a_malformed_integrity_value_does_not_count_as_pinned():
    bad = '<script src="https://cdn.example/a.js" integrity="sha" crossorigin="anonymous"></script>'
    nocors = '<script src="https://cdn.example/b.js" integrity="sha384-' + "A" * 64 + '"></script>'
    good = '<script src="https://cdn.example/c.js" integrity="sha384-' + "A" * 64 + '" crossorigin="anonymous"></script>'
    assert check_map.outside_unpinned(bad + nocors + good) == ["https://cdn.example/a.js", "https://cdn.example/b.js"]
