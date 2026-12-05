"""README builder: every number in README.md is rendered from the result files, and an
unfilled placeholder is an error, never silent."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import build_readme  # noqa: E402


def test_render_fills_every_placeholder_and_refuses_unknown_ones():
    assert build_readme.render("a {{x}} b {{y}}", {"x": 1, "y": "two"}) == "a 1 b two"
    with pytest.raises(KeyError, match="y"):
        build_readme.render("a {{x}} b {{y}}", {"x": 1})


def test_rates_are_whole_percentages_from_the_confusion_table():
    v = {"confusion": {"detected": 3, "positives_scored": 11, "false_alarms": 3, "negatives_scored": 30,
                       "detection_rate": 3 / 11, "false_alarm_rate": 0.1}}
    n = build_readme.confusion_numbers(v)
    assert n["detected"] == 3 and n["positives_scored"] == 11
    assert n["detection_pct"] == "27" and n["false_alarm_pct"] == "10"


def test_miss_table_is_taken_from_the_diagnosis_file_verbatim(tmp_path, monkeypatch):
    f = tmp_path / "miss.md"
    f.write_text("<!-- note -->\n\n| Site | x |\n|---|---|\n| a | b |\n")
    monkeypatch.setattr(build_readme, "MISS_DIAGNOSIS", f)
    assert build_readme.miss_table() == "| Site | x |\n|---|---|\n| a | b |"
