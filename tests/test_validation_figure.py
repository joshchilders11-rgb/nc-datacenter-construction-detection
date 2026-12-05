"""Validation figure: every plotted point comes from a result file and carries its role,
the headline outcome and the two steps; thresholds are the frozen ones."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import validation_figure  # noqa: E402


def test_points_carry_steps_outcome_and_role():
    rows = [{"site_id": "a", "role": "positive_control"}, {"site_id": "b", "role": "random_control", "notes": "evaluation half"}]
    results = {"a": {"status": "ok", "ndvi_step": -0.2, "bsi_step": 0.1, "cleared": "yes", "windows_overlap": True},
               "b": {"status": "ok", "ndvi_step": 0.05, "bsi_step": -0.02, "cleared": "no", "windows_overlap": False}}
    validation = {"positives": [{"site_id": "a", "detected": True}], "negatives": [{"site_id": "b", "cleared": "no"}]}
    pts = validation_figure.points(rows, results, validation)
    assert [p["site_id"] for p in pts] == ["a", "b"]
    assert pts[0]["outcome"] == "detected" and pts[0]["ndvi_drop"] == 0.2 and pts[0]["bsi_rise"] == 0.1
    assert pts[1]["outcome"] == "correct no" and pts[1]["group"] == "negative"


def test_calibration_parcels_are_left_out():
    rows = [{"site_id": "c_r0", "role": "random_control", "notes": "calibration half"}]
    results = {"c_r0": {"status": "ok", "ndvi_step": -0.3, "bsi_step": 0.3, "cleared": "yes"}}
    assert validation_figure.points(rows, results, {"positives": [], "negatives": []}) == []
