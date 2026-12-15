"""This repository stands alone. Faults caught: a path that still points at a sibling folder of
the old portfolio layout, and a docs/ page that links to a file not in docs/."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "style"))


def test_style_is_inside_the_repository_and_no_script_climbs_out():
    assert (ROOT / "style" / "palette.py").exists()
    for f in [*ROOT.glob("src/*.py"), *ROOT.glob("tests/*.py"), *ROOT.glob("style/*.py")]:
        if f.name == "test_layout.py":
            continue
        assert "parents[2]" not in f.read_text(), f.name


def test_readme_and_template_do_not_link_out_of_the_repository():
    for f in (ROOT / "README.md", ROOT / "docs" / "README.template.md"):
        assert not re.search(r"\]\(\.\./|src=\"\.\./|\]\(0[145]-[a-z-]+/", f.read_text()), f.name


def test_no_public_file_links_to_the_private_tracker_repository():
    # The tracker repo is private, so a link to it gives visitors a 404. It is named in plain text.
    for f in (ROOT / "README.md", ROOT / "docs" / "README.template.md", *ROOT.glob("docs/*.html")):
        assert "github.com/joshchilders11-rgb/nc-datacenter-tracker" not in f.read_text(), f.name
    assert "(in progress, not yet public)" in (ROOT / "README.md").read_text()


def test_pages_folder_has_the_map_and_an_index_whose_links_all_resolve():
    import build_pages
    build_pages.main([])
    docs = ROOT / "docs"
    assert (docs / "results_map.html").read_bytes() == (ROOT / "outputs" / "results_map.html").read_bytes()
    assert (docs / ".nojekyll").exists()
    index = (docs / "index.html").read_text()
    assert 'href="results_map.html"' in index
    for ref in re.findall(r'(?:href|src)="([^"#]+)', index):
        if not ref.startswith("https://"):
            assert (docs / ref).exists(), ref


def test_index_sentence_is_the_generated_one_line_result():
    import build_pages
    import build_readme
    assert build_readme.one_line(build_readme.values()) in build_pages.index_html()


def test_index_takes_its_colors_from_the_shared_palette_only():
    import build_css
    import build_pages
    build_pages.main([])
    assert (ROOT / "docs" / "assets" / "palette.css").read_text() == build_css.css_variables()
    assert not re.findall(r"#[0-9a-fA-F]{6}\b", (ROOT / "style" / "site.css").read_text())


def test_readme_says_how_to_reproduce_and_names_each_outside_data_source():
    text = (ROOT / "README.md").read_text()
    how = text.split("## How to reproduce")[1].split("\n## ")[0]
    for needed in ("Python 3.12", "requirements.txt", "data/raw/boundaries", "data/raw/parcels", "python -m pytest"):
        assert needed in how, needed
    order = [how.index(f"`{s}`") for s in ("build_sites.py", "run_series.py", "calibrate.py", "detect.py", "score.py", "build_readme.py", "build_pages.py")]
    assert order == sorted(order)
    lic = text.split("## Data sources and licenses")[1].split("\n## ")[0]
    for needed in ("LICENSE", "LICENSE-data", "Copernicus Sentinel", "NAIP", "Impact Observatory", "Census", "NC OneMap",
                   "Loudoun", "Prince William", "Greenville", "York", "Dorchester", "Douglas", "Rockdale", "Fulton", "keeps its own terms"):
        assert needed in lic, needed


def test_readme_explains_the_commit_hashes_in_result_manifests():
    text = (ROOT / "README.md").read_text()
    assert "code_commit" in text and "combined repository" in text


def test_license_files_are_mit_for_code_and_cc_by_for_my_data():
    assert (ROOT / "LICENSE").read_text().startswith("MIT License")
    data = (ROOT / "LICENSE-data").read_text()
    assert "Attribution 4.0 International" in data and "third-party data, which keeps its own terms" in data
