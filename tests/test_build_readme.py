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


def test_render_refuses_a_malformed_placeholder_left_in_the_text():
    with pytest.raises(ValueError, match="placeholder"):
        build_readme.render("a {{ x }} b", {"x": 1})


def test_miss_rows_rejects_a_row_with_the_wrong_number_of_cells(tmp_path, monkeypatch):
    f = tmp_path / "miss.md"
    f.write_text("| Site | Headline | What the chips show | Reading |\n|---|---|---|---|\n| a | x | cleared | one | too many |\n")
    monkeypatch.setattr(build_readme, "MISS_DIAGNOSIS", f)
    with pytest.raises(ValueError, match="cells"):
        build_readme.miss_rows()


def test_positive_table_escapes_pipes_in_interpolated_text():
    v = {"positives": [{"site_id": "a", "rule": "day", "accept_from": "2025-01-01", "accept_to": "2025-04-01", "cleared": "uncertain",
                        "detected": False, "reason": "uncertain", "fragile": False, "excluded_from_headline": False}]}
    results = {"a": {"reason": "odd | text"}}
    assert r"odd \| text" in build_readme.positive_table(v, results)


def test_miss_summary_excludes_misses_whose_chips_cannot_confirm_clearing(tmp_path, monkeypatch):
    f = tmp_path / "miss.md"
    f.write_text("| Site | Headline | What the chips show | Reading |\n|---|---|---|---|\n"
                 "| a | uncertain | x | cleared but indices disagreed on timing (not confirmable in NAIP yet) |\n"
                 "| b | no | x | cleared before the series began |\n"
                 "| c | no | x | not visibly cleared at the parcel scale |\n"
                 "| d | uncertain | x | cleared; ring (other: ring contamination) |\n")
    monkeypatch.setattr(build_readme, "MISS_DIAGNOSIS", f)
    text = build_readme.miss_summary()
    assert "2 of the 4 misses" in text and "no photograph after the event" in text


def test_miss_reason_counts_group_headline_misses_by_the_detect_reason():
    v = {"positives": [{"site_id": "a", "detected": False, "excluded_from_headline": False},
                       {"site_id": "b", "detected": False, "excluded_from_headline": False},
                       {"site_id": "c", "detected": False, "excluded_from_headline": False},
                       {"site_id": "d", "detected": True, "excluded_from_headline": False},
                       {"site_id": "e", "detected": False, "excluded_from_headline": True}]}
    results = {"a": {"reason": "one index passes, the other does not"}, "b": {"reason": "both indices pass but windows do not overlap"},
               "c": {"reason": "neither index passes its threshold"}, "d": {"reason": "both indices pass, windows overlap"},
               "e": {"reason": "one index passes, the other does not"}}
    assert build_readme.miss_reason_counts(v, results) == {"one_index": 1, "both_apart": 1, "neither": 1}


def test_series_manifest_paths_leave_out_area_step_manifests(tmp_path):
    (tmp_path / "a_manifest.json").write_text("{}")
    (tmp_path / "b__area_manifest.json").write_text("{}")
    assert [p.name for p in build_readme.series_manifest_paths(tmp_path)] == ["a_manifest.json"]


def test_loudoun_text_counts_scored_positives_in_loudoun():
    rows = [{"site_id": "a", "role": "positive_control", "state": "VA", "county": "Loudoun"},
            {"site_id": "b", "role": "positive_control", "state": "VA", "county": "Loudoun"},
            {"site_id": "c", "role": "positive_control", "state": "NC", "county": "Catawba"},
            {"site_id": "d", "role": "positive_control", "state": "VA", "county": "Loudoun"}]
    v = {"positives": [{"site_id": "a", "excluded_from_headline": False}, {"site_id": "b", "excluded_from_headline": False},
                       {"site_id": "c", "excluded_from_headline": False}, {"site_id": "d", "excluded_from_headline": True}]}
    assert build_readme.loudoun_text(rows, v) == "2 of the 3 scored positive controls are in Loudoun County, Virginia"


def test_chips_text_counts_chip_sites_by_what_they_are():
    chips = {"chips": {"a_2019": {"site_id": "a"}, "a_2021": {"site_id": "a"}, "b_2019": {"site_id": "b"}, "c_2019": {"site_id": "c"},
                       "fa_2019": {"site_id": "fa"}, "cal_2019": {"site_id": "cal"}}}
    rows = [{"site_id": "a", "role": "positive_control", "notes": ""}, {"site_id": "b", "role": "positive_control", "notes": ""},
            {"site_id": "c", "role": "positive_control", "notes": ""}, {"site_id": "d", "role": "positive_control", "notes": ""},
            {"site_id": "fa", "role": "random_control", "notes": "evaluation half"}, {"site_id": "cal", "role": "random_control", "notes": "calibration half"}]
    v = {"negatives": [{"site_id": "fa", "false_alarm": True}]}
    t = build_readme.chips_text(chips, rows, v)
    assert "6 chips over 5 sites" in t and "3 of the 4 positive controls" in t and "1 scored false alarm" in t and "1 calibration-half" in t


def test_plural_adds_an_s_only_when_needed():
    assert build_readme.plural(1, "site") == "1 site" and build_readme.plural(2, "site") == "2 sites"


# --- presentation pass, 2026-12-05 ---

def _top(text):
    """The text between the title and the second-level heading that follows 'In short'."""
    start = text.index("## In short")
    return text[start:text.index("\n## ", start + 5)]


def test_template_opens_with_in_short_one_image_three_bullets_and_a_link_down():
    t = build_readme.TEMPLATE.read_text()
    assert t.index("## In short") < t.index("\n## ", t.index("## In short") + 5)
    top = _top(t)
    assert top.count("![") == 1
    assert sum(1 for l in top.splitlines() if l.startswith("- **")) == 3
    assert "](#" in top
    assert "memo" not in top.lower() and "section" not in top.lower()


def test_finish_puts_readable_names_in_place_of_site_codes():
    import labels
    names = labels.Labels([{"site_id": "microsoft_boyd_farms", "county": "Catawba", "state": "NC"}], {"microsoft_boyd_farms": "Microsoft, Boyd Farms"})
    out = build_readme.finish("microsoft_boyd_farms was found; see `outputs/figures/series/microsoft_boyd_farms.png`", names)
    assert out == "Microsoft, Boyd Farms (Catawba County) was found; see `outputs/figures/series/microsoft_boyd_farms.png`"


def test_finish_refuses_british_spelling_in_public_text():
    import labels
    import pytest
    names = labels.Labels([], {})
    with pytest.raises(ValueError):
        build_readme.finish("coloured by result", names)


def test_one_line_result_is_one_sentence_with_numbers_from_the_confusion_table():
    s = build_readme.one_line({"detected": 3, "positives_scored": 11, "false_alarms": 2, "negatives_scored": 30})
    assert "3 of 11" in s and "2 false alarms on 30" in s
    assert s.count(". ") == 0 and s.endswith(".")


def test_readme_test_count_is_the_count_for_the_command_the_sentence_names():
    # The sentence says "python -m pytest tests -q", so the number must count tests/ only,
    # not v2/tests. Fault caught: a count that silently grows when v2 adds tests.
    import subprocess, sys, re
    out = subprocess.run([sys.executable, "-m", "pytest", "--co", "-q", "tests"], cwd=build_readme.PROJECT,
                         capture_output=True, text=True).stdout
    expected = int(re.search(r"(\d+) tests? collected", out).group(1))
    assert build_readme.test_count() == expected
