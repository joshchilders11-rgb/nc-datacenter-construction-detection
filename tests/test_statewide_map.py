"""Statewide map: a site's status comes from its result file, never from its role alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import statewide_map  # noqa: E402


def test_status_follows_the_result_file():
    assert statewide_map.status_of({"role": "announced"}, {"status": "ok", "cleared": "yes"}) == "clearing detected"
    assert statewide_map.status_of({"role": "watch"}, {"status": "ok", "cleared": "no"}) == "not detected"
    assert statewide_map.status_of({"role": "positive_control"}, {"status": "ok", "cleared": "uncertain"}) == "uncertain"


def test_sites_without_a_result_are_not_analyzable_or_not_analyzed():
    assert statewide_map.status_of({"role": "not_analyzable"}, None) == "not analyzable"
    assert statewide_map.status_of({"role": "negative_control"}, None) == "not analyzed (no series)"
    assert statewide_map.status_of({"role": "announced"}, {"status": "failed: x"}) == "not analyzed (no series)"
