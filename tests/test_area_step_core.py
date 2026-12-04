"""Season choice for the pre and post composites (memo Section 6)."""
import datetime as dt

from area_step import pre_post_seasons


def test_pre_season_is_the_last_full_may_to_september_before_the_window():
    # window starts in March 2021: the 2020 season is the last complete one before it
    assert pre_post_seasons(dt.date(2021, 3, 1), dt.date(2021, 4, 1))[0] == 2020
    # window starts in October 2021: the 2021 season ended in September, so it counts
    assert pre_post_seasons(dt.date(2021, 10, 5), dt.date(2021, 11, 1))[0] == 2021
    # window starts mid-season: that season is not complete before the break
    assert pre_post_seasons(dt.date(2021, 7, 1), dt.date(2021, 8, 1))[0] == 2020


def test_post_season_is_the_first_full_may_to_september_after_the_window():
    assert pre_post_seasons(dt.date(2021, 3, 1), dt.date(2021, 4, 1))[1] == 2021   # ends before May: 2021 season is whole
    assert pre_post_seasons(dt.date(2021, 3, 1), dt.date(2021, 6, 1))[1] == 2022   # ends inside the season
    assert pre_post_seasons(dt.date(2021, 3, 1), dt.date(2021, 11, 1))[1] == 2022


def test_season_days_stops_after_max_tried_gate_reads(monkeypatch):
    """Written after the cap was added (not watched red first)."""
    import datetime as dt
    from types import SimpleNamespace
    import area_step, imagery
    days = {dt.date(2021, 5, 1) + dt.timedelta(days=5 * k): [SimpleNamespace(properties={"eo:cloud_cover": float(k)})]
            for k in range(30)}
    monkeypatch.setattr(imagery, "s2_search", lambda *a, **k: days)
    calls = []
    def fake_gate(items, gbox, m1, m2):
        calls.append(1)
        return None, 0.0, 0.0  # never passes the gate
    monkeypatch.setattr(imagery, "s2_gate", fake_gate)
    out, tried = area_step.season_days(2021, None, None, None, max_days=4, max_tried=7)
    assert out == [] and tried == 7 and len(calls) == 7


def test_season_days_counts_failed_gate_reads_against_the_cap(monkeypatch):
    import datetime as dt
    from types import SimpleNamespace
    import area_step, imagery
    days = {dt.date(2021, 5, 1) + dt.timedelta(days=5 * k): [SimpleNamespace(properties={"eo:cloud_cover": float(k)})]
            for k in range(30)}
    monkeypatch.setattr(imagery, "s2_search", lambda *a, **k: days)
    calls = []
    def failing_gate(items, gbox, m1, m2):
        calls.append(1)
        raise RuntimeError("read failed")
    monkeypatch.setattr(imagery, "s2_gate", failing_gate)
    out, tried = area_step.season_days(2021, None, None, None, max_days=4, max_tried=5)
    assert out == [] and tried == 5 and len(calls) == 5


def test_area_manifest_accumulates_bytes_across_reruns(tmp_path, monkeypatch):
    import json
    import area_step
    monkeypatch.setattr(area_step, "SERIES", tmp_path)
    area_step.write_area_manifest("site_x", 100, ["2020-01-01", "2020-06-01"])
    area_step.write_area_manifest("site_x", 50, ["2020-01-01", "2020-06-01"])
    m = json.loads((tmp_path / "site_x__area_manifest.json").read_text())
    assert m["bytes_total"] == 150 and m["runs"] == 2 and m["site_id"] == "site_x__area"
