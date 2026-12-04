"""Cleared area from a pre and post composite (memo Section 6)."""

import numpy as np

from area import cleared_hectares, cleared_mask


def _composites():
    """20 by 20 pixels. A 10 by 10 block is cleared; a 2 by 2 speck looks cleared too."""
    ndvi_pre = np.full((20, 20), 0.7); ndvi_post = ndvi_pre.copy()
    bsi_pre = np.full((20, 20), -0.3); bsi_post = bsi_pre.copy()
    ndvi_post[5:15, 5:15] = 0.15; bsi_post[5:15, 5:15] = 0.25
    ndvi_post[0:2, 18:20] = 0.1; bsi_post[0:2, 18:20] = 0.3
    return ndvi_pre, ndvi_post, bsi_pre, bsi_post


def test_block_is_cleared_and_speck_is_removed():
    m = cleared_mask(*_composites(), ndvi_drop=0.3, bsi_rise=0.2, min_pixels=9)
    assert m[5:15, 5:15].all()
    assert not m[0:2, 18:20].any()
    assert m.sum() == 100


def test_area_in_hectares_at_ten_metres():
    m = cleared_mask(*_composites(), ndvi_drop=0.3, bsi_rise=0.2, min_pixels=9)
    assert np.isclose(cleared_hectares(m), 1.0)


def test_control_both_conditions_are_required():
    """NDVI drop alone (no BSI rise) must not count: that is a wet field or shadow."""
    ndvi_pre, ndvi_post, bsi_pre, bsi_post = _composites()
    bsi_post = bsi_pre.copy()
    m = cleared_mask(ndvi_pre, ndvi_post, bsi_pre, bsi_post, ndvi_drop=0.3, bsi_rise=0.2, min_pixels=9)
    assert m.sum() == 0


def test_control_nan_pixels_are_never_cleared():
    ndvi_pre, ndvi_post, bsi_pre, bsi_post = _composites()
    ndvi_post[5:15, 5:15] = np.nan
    m = cleared_mask(ndvi_pre, ndvi_post, bsi_pre, bsi_post, ndvi_drop=0.3, bsi_rise=0.2, min_pixels=9)
    assert m.sum() == 0


def test_polygon_mask_limits_the_count():
    ndvi_pre, ndvi_post, bsi_pre, bsi_post = _composites()
    inside = np.zeros((20, 20), bool); inside[5:10, 5:15] = True
    m = cleared_mask(ndvi_pre, ndvi_post, bsi_pre, bsi_post, ndvi_drop=0.3, bsi_rise=0.2, min_pixels=9, inside=inside)
    assert m.sum() == 50
