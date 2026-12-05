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


def test_positive_table_explains_a_miss_from_the_result_file_not_the_bare_decision():
    v = {"positives": [{"site_id": "a", "rule": "day", "accept_from": "2025-01-01", "accept_to": "2025-04-01", "cleared": "uncertain",
                        "detected": False, "reason": "uncertain", "fragile": False, "excluded_from_headline": False}]}
    results = {"a": {"reason": "both indices pass but windows do not overlap"}}
    table = build_readme.positive_table(v, results)
    assert "both indices pass but windows do not overlap" in table


def test_date_error_text_names_each_day_precision_site_and_whether_it_was_detected():
    v = {"date_error_day_precision": {"n": 2, "values": [16, 318], "median_days": 167.0, "share_within_92": 0.5, "meets_median_target": False},
         "positives": [{"site_id": "a", "rule": "day", "detected": True, "date_error_days": 16},
                       {"site_id": "b", "rule": "day", "detected": False, "date_error_days": 318},
                       {"site_id": "c", "rule": "month", "detected": True, "date_error_days": None}]}
    t = build_readme.date_error_text(v)
    assert "a" in t["date_error_sentence"] and "16 days" in t["date_error_sentence"]
    assert "b" in t["date_error_sentence"] and "318 days" in t["date_error_sentence"] and "not detected" in t["date_error_sentence"]
    assert t["date_error_met"].startswith("no") and "1 of 2" in t["date_error_met"]
    assert "two" in t["date_error_sample"] or "2" in t["date_error_sample"]


def test_date_error_text_with_no_day_precision_site_says_so():
    v = {"date_error_day_precision": {"n": 0, "values": [], "median_days": None, "share_within_92": None, "meets_median_target": False}, "positives": []}
    t = build_readme.date_error_text(v)
    assert "no day-precision" in t["date_error_sentence"]
    assert t["date_error_met"] == "not testable"


def test_nc_positive_text_counts_detected_and_uncertain_nc_controls():
    rows = [{"site_id": "a", "role": "positive_control", "state": "NC"}, {"site_id": "b", "role": "positive_control", "state": "NC"},
            {"site_id": "c", "role": "positive_control", "state": "NC"}, {"site_id": "d", "role": "positive_control", "state": "VA"}]
    v = {"positives": [{"site_id": "a", "detected": True, "cleared": "yes", "excluded_from_headline": False},
                       {"site_id": "b", "detected": True, "cleared": "yes", "excluded_from_headline": False},
                       {"site_id": "c", "detected": False, "cleared": "uncertain", "excluded_from_headline": False},
                       {"site_id": "d", "detected": False, "cleared": "no", "excluded_from_headline": False}]}
    t = build_readme.nc_positive_text(rows, v)
    assert "3" in t and "2" in t and "detected" in t and "uncertain" in t


def test_miss_summary_counts_the_diagnosis_readings_for_headline_misses_only(tmp_path, monkeypatch):
    f = tmp_path / "miss.md"
    f.write_text("| Site | Headline | What the chips show | Reading |\n|---|---|---|---|\n"
                 "| a | uncertain | x | cleared but indices disagreed on timing |\n"
                 "| b | no | x | cleared before the series began, as far as 50 observations can show |\n"
                 "| c | no | x | not visibly cleared at the parcel scale |\n"
                 "| d | uncertain | x | cleared; the control ring changed more than the site (other: ring contamination) |\n"
                 "| e (false alarm) | yes | x | not cleared; tillage |\n"
                 "| f (excluded from the headline by the pre-registered rule) | uncertain | x | cleared but indices disagreed on timing |\n")
    monkeypatch.setattr(build_readme, "MISS_DIAGNOSIS", f)
    c = build_readme.miss_categories()
    assert c == {"indices disagreed on timing": ["a"], "cleared before the series began": ["b"],
                 "not visibly cleared": ["c"], "other": ["d"]}
    text = build_readme.miss_summary()
    # the false alarm and the excluded site are not among the 4 misses
    assert "3 of the 4 misses" in text and "ring contamination" in text
