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
