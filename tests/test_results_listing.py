"""The results folder holds one JSON per site plus score.py's validation.json.
detect.py and area_step.py must read only the site files."""

import json

from detect_core import site_results


def test_site_results_skips_files_without_a_site_id(tmp_path):
    (tmp_path / "a_site.json").write_text(json.dumps({"site_id": "a_site", "cleared": "yes"}))
    (tmp_path / "validation.json").write_text(json.dumps({"confusion": {"detected": 3}}))
    out = site_results(tmp_path)
    assert [r["site_id"] for r in out] == ["a_site"]


def test_site_results_is_sorted_by_file_name(tmp_path):
    for sid in ("zeta", "alpha"):
        (tmp_path / f"{sid}.json").write_text(json.dumps({"site_id": sid}))
    assert [r["site_id"] for r in site_results(tmp_path)] == ["alpha", "zeta"]
