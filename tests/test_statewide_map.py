"""Statewide map: color is the result, shape is the role, and a site with no located parcel
is a small gray x. A site's result comes from its result file, never from its role alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "style"))
import palette  # noqa: E402
import statewide_map  # noqa: E402


def test_status_follows_the_result_file():
    assert statewide_map.status_of({"role": "announced"}, {"status": "ok", "cleared": "yes"}) == "detected"
    assert statewide_map.status_of({"role": "watch"}, {"status": "ok", "cleared": "no"}) == "not detected"
    assert statewide_map.status_of({"role": "positive_control"}, {"status": "ok", "cleared": "uncertain"}) == "uncertain"


def test_sites_without_a_result_are_not_analyzed():
    assert statewide_map.status_of({"role": "not_analyzable"}, None) == "not analyzed"
    assert statewide_map.status_of({"role": "negative_control"}, None) == "not analyzed"
    assert statewide_map.status_of({"role": "announced"}, {"status": "failed: x"}) == "not analyzed"


def test_shape_is_the_role_and_announced_and_watch_share_one():
    assert statewide_map.mark("positive_control", "detected", "parcel")["marker"] == "^"
    assert statewide_map.mark("negative_control", "uncertain", "parcel")["marker"] == "v"
    assert statewide_map.mark("announced", "detected", "parcel")["marker"] == statewide_map.mark("watch", "detected", "parcel")["marker"] == "o"


def test_color_is_the_result():
    for status in ("detected", "not detected", "uncertain"):
        assert statewide_map.mark("announced", status, "parcel")["color"] == palette.RESULT[status]


def test_a_site_with_no_parcel_is_a_small_gray_x_whatever_its_role():
    for role in ("not_analyzable", "negative_control", "watch", "positive_control"):
        m = statewide_map.mark(role, "not analyzed", "county")
        assert (m["marker"], m["color"]) == ("x", palette.RESULT["not analyzed"])
        assert m["size"] < statewide_map.mark("announced", "detected", "parcel")["size"]


def test_legend_has_eight_entries_or_fewer_and_american_spelling():
    labels = [l for l, _ in statewide_map.legend_entries({"detected": 5, "not detected": 4, "uncertain": 6, "not analyzed": 13})]
    assert len(labels) <= 8
    text = " ".join(labels) + statewide_map.TITLE + statewide_map.NOTE
    assert "colour" not in text.lower() and "analys" not in text.lower()
    assert statewide_map.TITLE == "Did satellites see the clearing? North Carolina data-center sites"


def test_legend_counts_come_from_what_is_drawn():
    """A site drawn as a gray x is counted as not analyzed even if a result file exists for it."""
    import pandas as pd
    pts = pd.DataFrame([
        {"role": "announced", "status": "detected", "placed": "parcel"},
        {"role": "announced", "status": "detected", "placed": "county"},
        {"role": "watch", "status": "not analyzed", "placed": "county"},
    ])
    assert statewide_map.drawn_counts(pts) == {"detected": 1, "not analyzed": 2}


def test_an_unknown_role_is_an_error_not_a_guess():
    import pytest
    with pytest.raises(ValueError, match="role"):
        statewide_map.mark("mystery_role", "detected", "parcel")
