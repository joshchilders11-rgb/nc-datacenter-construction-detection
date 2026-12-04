"""Random matched parcels for the false-alarm rate (memo Section 3; count reduced
to four per control site in Section 8). Pure logic only; the county layer
reads are in parcel_layers.py and the driver is sample_random_parcels.py.

Rules, fixed before any parcel was drawn:
- same county as the control site;
- area within a factor of two of the site parcel (exact test on the polygon
  area in the local UTM zone; a looser 0.4x to 2.5x screen on the county's
  acreage field avoids fetching geometry for parcels that cannot pass);
- same dominant land-cover class (io-lulc-annual-v02, the year before the
  site's event) over the parcel's pixels, nodata ignored;
- at least 600 m from every site-table parcel and every parcel already drawn,
  so that 500 m control rings do not overlap;
- drawn in the order of a seeded permutation of the layer's object ids
  (SEED below), the first two accepted go to the calibration half and the
  next two to the evaluation half.
"""

import numpy as np

SEED = 20261204
N_PER_SITE = 4
AREA_FACTOR = 2.0
PREFILTER_FACTORS = (0.4, 2.5)
MIN_DISTANCE_M = 600.0
HA_PER_ACRE = 0.40468564224


def area_window(site_area_ha, factor=AREA_FACTOR):
    return (site_area_ha / factor, site_area_ha * factor)


def prefilter_acres(candidates, site_area_ha, factors=PREFILTER_FACTORS):
    lo = factors[0] * site_area_ha / HA_PER_ACRE
    hi = factors[1] * site_area_ha / HA_PER_ACRE
    out = []
    for c in candidates:
        a = c.get("county_acres")
        if a is not None and lo <= float(a) <= hi:
            out.append(c)
    return out


def dominant_class(lulc, mask):
    """Modal io-lulc class over the masked pixels, ignoring nodata (0); None if empty."""
    vals = np.asarray(lulc)[np.asarray(mask, bool)]
    vals = vals[vals != 0]
    if vals.size == 0:
        return None
    codes, counts = np.unique(vals, return_counts=True)
    return int(codes[np.argmax(counts)])


def far_enough(geom, others, min_m=MIN_DISTANCE_M):
    return all(geom.distance(o) > min_m for o in others)


def assign_half(k):
    return "calibration" if k < N_PER_SITE // 2 else "evaluation"


def seeded_order(ids, seed=SEED):
    rng = np.random.default_rng(seed)
    ids = list(ids)
    return [ids[i] for i in rng.permutation(len(ids))]


def select(candidates, site_area_ha, site_class, site_geoms, n=N_PER_SITE):
    """Walk candidates in order; accept until n pass. Each candidate is a dict with
    'id', 'geom' (metric CRS) and 'lulc_class' (or a callable returning it, so the
    land-cover read happens only for parcels that pass the cheaper tests).
    Returns (accepted, rejected); every rejection carries its reason."""
    lo, hi = area_window(site_area_ha)
    accepted, rejected = [], []
    keep_away = list(site_geoms)
    for c in candidates:
        if len(accepted) >= n:
            break
        area_ha = c["geom"].area / 1e4
        if not (lo <= area_ha <= hi):
            rejected.append({"id": c["id"], "reason": "area", "area_ha": area_ha})
            continue
        if not far_enough(c["geom"], keep_away):
            rejected.append({"id": c["id"], "reason": "distance", "area_ha": area_ha})
            continue
        lc = c["lulc_class"]() if callable(c["lulc_class"]) else c["lulc_class"]
        if lc != site_class:
            rejected.append({"id": c["id"], "reason": "land_cover", "area_ha": area_ha, "lulc_class": lc})
            continue
        k = len(accepted)
        accepted.append({**c, "lulc_class": lc, "area_ha": area_ha, "half": assign_half(k), "k": k})
        keep_away.append(c["geom"])
    return accepted, rejected
