from budget_report import summarize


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
