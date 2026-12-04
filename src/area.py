"""Cleared area from a pre-break and a post-break composite (memo Section 6)."""

import numpy as np
from scipy import ndimage

PIXEL_HA = 0.01  # a 10 m Sentinel-2 pixel


def cleared_mask(ndvi_pre, ndvi_post, bsi_pre, bsi_post, ndvi_drop, bsi_rise, min_pixels=9, inside=None):
    """Pixels whose NDVI fell by at least ndvi_drop and BSI rose by at least bsi_rise.

    NaN in any input is never cleared. Connected groups (8-neighbour) smaller
    than min_pixels are removed. `inside` restricts the result to a polygon mask.
    """
    d_ndvi = np.asarray(ndvi_post, float) - np.asarray(ndvi_pre, float)
    d_bsi = np.asarray(bsi_post, float) - np.asarray(bsi_pre, float)
    with np.errstate(invalid="ignore"):
        m = (d_ndvi <= -abs(ndvi_drop)) & (d_bsi >= abs(bsi_rise))
    m &= ~(np.isnan(d_ndvi) | np.isnan(d_bsi))
    if inside is not None:
        m &= np.asarray(inside, bool)
    labels, n = ndimage.label(m, structure=np.ones((3, 3), bool))
    if n:
        sizes = ndimage.sum(m, labels, index=np.arange(1, n + 1))
        small = np.isin(labels, np.flatnonzero(sizes < min_pixels) + 1)
        m &= ~small
    return m


def cleared_hectares(mask, pixel_ha=PIXEL_HA):
    return float(np.count_nonzero(mask)) * pixel_ha
