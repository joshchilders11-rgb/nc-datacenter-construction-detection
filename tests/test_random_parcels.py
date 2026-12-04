"""Random matched parcels (memo Section 3, with the Section 8 reduction to four
per control site): same county, same dominant pre-clearing land-cover class,
area within a factor of two of the site, at least 600 m from any site parcel
(so the 500 m rings do not overlap), drawn in a fixed seeded order."""

import numpy as np
import pytest
from shapely.geometry import box

from random_parcels import (SEED, area_window, assign_half, dominant_class, far_enough,
                            prefilter_acres, seeded_order, select)


def test_area_window_is_half_to_double_the_site_area():
    assert area_window(40.0) == (20.0, 80.0)


def test_prefilter_on_county_acres_is_looser_than_the_exact_window():
    # 40 ha site = 98.8 acres; 0.4x to 2.5x on the county field keeps 39.5 to 247 acres
    cands = [{"id": "a", "county_acres": 30.0}, {"id": "b", "county_acres": 45.0},
             {"id": "c", "county_acres": 240.0}, {"id": "d", "county_acres": 260.0}]
    assert [c["id"] for c in prefilter_acres(cands, 40.0)] == ["b", "c"]


def test_dominant_class_ignores_nodata_and_returns_the_modal_code():
    lulc = np.array([[2, 2, 0], [0, 2, 0], [11, 0, 5]])  # nodata is the most frequent code
    mask = np.ones_like(lulc, bool)
    assert dominant_class(lulc, mask) == 2
    assert dominant_class(lulc, np.zeros_like(lulc, bool)) is None  # no pixels


def test_dominant_class_uses_only_pixels_inside_the_mask():
    lulc = np.array([[2, 2, 2], [5, 5, 5]])
    mask = np.array([[False, False, False], [True, True, True]])
    assert dominant_class(lulc, mask) == 5


def test_far_enough_rejects_parcels_within_600_m_of_a_site_parcel():
    site = box(0, 0, 1000, 1000)
    assert not far_enough(box(1500, 0, 1600, 100), [site])      # 500 m away
    assert not far_enough(box(1600, 0, 1700, 100), [site])      # exactly 600 m: not more than 600
    assert far_enough(box(1601, 0, 1700, 100), [site])          # 601 m away
    assert far_enough(box(5000, 5000, 5100, 5100), [])          # nothing to be near


def test_assign_half_puts_the_first_two_in_calibration_and_the_next_two_in_evaluation():
    assert [assign_half(k) for k in range(4)] == ["calibration", "calibration", "evaluation", "evaluation"]


def test_seeded_order_is_deterministic_and_a_permutation():
    ids = list(range(100, 200))
    a = seeded_order(ids, SEED)
    b = seeded_order(ids, SEED)
    assert a == b and sorted(a) == ids and a != ids


def test_seeded_order_changes_with_the_seed():
    ids = list(range(100, 200))
    assert seeded_order(ids, SEED) != seeded_order(ids, SEED + 1)


def _cand(cid, x, area_side, lulc):
    return {"id": cid, "geom": box(x, 0, x + area_side, area_side), "lulc_class": lulc}


def test_select_accepts_only_matching_candidates_and_records_every_rejection():
    site = box(0, 0, 632, 632)  # about 40 ha
    cands = [
        _cand("too_small", 2000, 300, 2),       # 9 ha
        _cand("wrong_class", 4000, 632, 5),
        _cand("too_close", 800, 632, 2),         # 168 m from the site
        _cand("ok1", 6000, 632, 2),
        _cand("ok2", 9000, 500, 2),              # 25 ha, inside the window
        _cand("ok3", 12000, 800, 2),             # 64 ha
        _cand("too_big", 15000, 1000, 2),        # 100 ha
        _cand("ok4", 18000, 632, 2),
        _cand("ok5_not_needed", 21000, 632, 2),
    ]
    accepted, rejected = select(iter(cands), site_area_ha=40.0, site_class=2, site_geoms=[site], n=4)
    assert [a["id"] for a in accepted] == ["ok1", "ok2", "ok3", "ok4"]
    assert {r["id"]: r["reason"] for r in rejected} == {
        "too_small": "area", "wrong_class": "land_cover", "too_close": "distance", "too_big": "area"}
    assert [a["half"] for a in accepted] == ["calibration", "calibration", "evaluation", "evaluation"]


def test_select_keeps_accepted_parcels_600_m_apart_from_each_other():
    site = box(0, 0, 632, 632)
    cands = [_cand("ok1", 6000, 632, 2), _cand("near_ok1", 6900, 632, 2), _cand("ok2", 9000, 632, 2)]
    accepted, rejected = select(iter(cands), 40.0, 2, [site], n=2)
    assert [a["id"] for a in accepted] == ["ok1", "ok2"]
    assert rejected[0]["id"] == "near_ok1" and rejected[0]["reason"] == "distance"


def test_select_reports_a_shortfall_when_candidates_run_out():
    site = box(0, 0, 632, 632)
    accepted, rejected = select(iter([_cand("ok1", 6000, 632, 2)]), 40.0, 2, [site], n=4)
    assert len(accepted) == 1 and rejected == []
