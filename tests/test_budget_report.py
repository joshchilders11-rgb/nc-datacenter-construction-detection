from budget_report import summarize
import budget_report  # noqa: E402


def test_summarize_groups_bytes_by_role_and_counts_stored():
    manifests = [
        {"site_id": "a", "plan": "all", "s2": {"bytes": 100}, "s1": {"bytes": 50}, "bytes_total": 160, "bytes_method": "nettop"},
        {"site_id": "b_r0", "plan": "monthly", "s2": {"bytes": 30}, "s1": {}, "bytes_total": 30, "bytes_method": "machine-wide"},
        {"site_id": "c__area", "kind": "area_step composites", "bytes_total": 20},
        {"site_id": "d", "status": "ring empty after the land-cover rule"},
    ]
    roles = {"a": "positive_control", "b_r0": "random_control", "d": "watch"}
    out = summarize(manifests, roles)
    assert out["by_role"]["positive_control"] == {"sites": 1, "s2_bytes": 100, "s1_bytes": 50, "bytes_total": 160}
    assert out["by_role"]["random_control"]["bytes_total"] == 30
    assert out["area_step_bytes"] == 20
    assert out["bytes_total"] == 210
    assert out["skipped"] == ["d"]
    assert out["bytes_method_counts"] == {"nettop": 1, "machine-wide": 1}


def test_summarize_keeps_bytes_of_stopped_runs_and_earlier_attempts():
    # a failed or incomplete run still read bytes; a rerun carries the earlier attempt's bytes
    manifests = [
        {"site_id": "a", "plan": "all", "s2": {"bytes": 100}, "s1": {}, "bytes_total": 100, "bytes_prior_runs": 40},
        {"site_id": "b", "status": "failed: connection reset", "bytes_total": 70},
        {"site_id": "c", "status": "incomplete: stopped inside the site at the streamed-read budget", "bytes_total": 30},
        {"site_id": "d", "status": "ring empty after the land-cover rule"},
    ]
    roles = {"a": "positive_control", "b": "watch", "c": "positive_control", "d": "watch"}
    out = summarize(manifests, roles)
    assert out["by_role"]["positive_control"]["bytes_total"] == 100
    assert out["stopped_runs_bytes"] == 100
    assert out["stopped_runs"] == ["b", "c"]
    assert out["prior_runs_bytes"] == 40
    assert out["skipped"] == ["d"]
    assert out["bytes_total"] == 240


def test_extra_bytes_counts_the_naip_chip_manifest(tmp_path, monkeypatch):
    import json
    import run_series
    monkeypatch.setattr(run_series, "CHIPS_MANIFEST", tmp_path / "chips" / "manifest.json")
    (tmp_path / "chips").mkdir()
    (tmp_path / "chips" / "manifest.json").write_text(json.dumps({"chips": {}, "bytes_total": 7}))
    monkeypatch.setattr(budget_report, "SERIES", tmp_path / "series")
    extra = budget_report.extra_bytes()
    assert extra["chips_bytes"] == 7
    assert extra["first_pass_bytes"] == 0
