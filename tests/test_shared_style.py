"""Shared portfolio style: every figure script takes fonts and colors from style/ at the
repository root. Fault caught: a script that keeps its own hex colors or font sizes drifts
away from the others when the palette is edited."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(__file__).resolve().parents[1] / "src"
FIGURE_SCRIPTS = ("plots.py", "statewide_map.py", "validation_figure.py", "naip_chips.py", "check_map.py")
sys.path.insert(0, str(ROOT / "style"))


def test_style_files_exist_and_the_sheet_loads():
    import matplotlib
    import palette
    rc = matplotlib.rc_params_from_file(ROOT / "style" / "portfolio.mplstyle", use_default_template=False)
    assert rc["font.size"] > 0 and rc["savefig.dpi"] == 200
    assert Path(palette.STYLE_SHEET) == ROOT / "style" / "portfolio.mplstyle"


def test_result_colors_cover_the_four_results_and_are_distinct():
    import palette
    assert list(palette.RESULT) == ["detected", "not detected", "uncertain", "not analyzed"]
    assert len(set(palette.RESULT.values())) == 4


def test_figure_scripts_hold_no_hex_colors_and_use_the_shared_style():
    for name in FIGURE_SCRIPTS:
        text = (SRC / name).read_text()
        assert not re.findall(r"#[0-9a-fA-F]{6}\b", text), f"{name} has its own hex colors"
        assert "import palette" in text, f"{name} does not import the shared palette"


def test_matplotlib_scripts_apply_the_style_sheet():
    for name in FIGURE_SCRIPTS[:4]:
        assert "palette.use()" in (SRC / name).read_text(), f"{name} does not apply the style sheet"


def test_no_function_in_plots_reuses_the_name_of_the_labels_module():
    """plots.py imports the labels module; a local list of the same name hides it."""
    import ast
    tree = ast.parse((Path(__file__).resolve().parents[1] / "src" / "plots.py").read_text())
    stores = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)]
    assert "labels" not in stores
