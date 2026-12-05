"""Readable site names. Fault caught: a site code left in public prose, a site with no
display name, or a file path mangled by the substitution."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import labels  # noqa: E402

ROWS = [{"site_id": "microsoft_boyd_farms", "county": "Catawba", "state": "NC"},
        {"site_id": "aligned_iad03_sterling", "county": "Loudoun", "state": "VA"},
        {"site_id": "newhill_apex", "county": "Wake", "state": "NC"}]
NAMES = {"microsoft_boyd_farms": "Microsoft, Boyd Farms", "aligned_iad03_sterling": "Aligned IAD-03", "newhill_apex": "New Hill Digital Campus, Apex"}
L = labels.Labels(ROWS, NAMES)


def test_every_site_in_the_table_has_a_display_name():
    data = Path(__file__).resolve().parents[1] / "data"
    ids = [r["site_id"] for r in csv.DictReader(open(data / "sites.csv"))]
    names = labels.load_names()
    assert [i for i in ids if not names.get(i)] == []
    assert sorted(set(names) - set(ids)) == []


def test_short_and_full_names():
    assert L.short("microsoft_boyd_farms") == "Microsoft, Boyd Farms"
    assert L.full("microsoft_boyd_farms") == "Microsoft, Boyd Farms (Catawba County)"
    assert L.full("aligned_iad03_sterling") == "Aligned IAD-03 (Loudoun County, VA)"


def test_random_parcels_are_named_after_their_control():
    assert L.short("newhill_apex_r3") == "random parcel 3 near New Hill Digital Campus, Apex"


def test_an_unknown_code_is_an_error_not_a_guess():
    import pytest
    with pytest.raises(KeyError):
        L.short("nowhere_site")


def test_humanize_gives_the_county_on_first_mention_only():
    out = L.humanize("microsoft_boyd_farms was cleared; microsoft_boyd_farms again, and newhill_apex_r3.")
    assert out == ("Microsoft, Boyd Farms (Catawba County) was cleared; Microsoft, Boyd Farms again, "
                   "and random parcel 3 near New Hill Digital Campus, Apex (Wake County).")


def test_humanize_leaves_paths_and_code_alone():
    s = "see `outputs/figures/microsoft_boyd_farms_naip.gif` and outputs/chips/newhill_apex_r3_2016.png and `microsoft_boyd_farms`"
    assert L.humanize(s) == s


def test_no_site_code_survives_in_prose():
    assert L.codes_left("Microsoft, Boyd Farms and aligned_iad03_sterling") == ["aligned_iad03_sterling"]
    assert L.codes_left("path outputs/figures/series/aligned_iad03_sterling.png") == []


def test_display_names_with_markup_characters_are_refused(tmp_path):
    """Names go into map popups and tooltips, so only plain name characters are allowed."""
    import pytest
    bad = tmp_path / "names.csv"
    bad.write_text('site_id,display_name\nx_site,"Acme `${alert(1)}` <b>"\n')
    with pytest.raises(ValueError, match="x_site"):
        labels.load_names(bad)
