"""Site geometry: the analysis polygon, the local control ring, and the
land-cover rule for the ring (memo Sections 5 and 6).

Land cover comes from Impact Observatory's annual 10 m map on the Planetary
Computer (io-lulc-annual-v02, CC-BY-4.0, 2017 to 2023) rather than NLCD, a
deviation recorded in the memo: it is on the same catalog, 10 m, and read
with the same windowed requests. Classes: 0 no data, 1 water, 2 trees,
4 flooded vegetation, 5 crops, 7 built, 8 bare, 9 snow, 10 clouds, 11 rangeland.
"""

import math

import numpy as np
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union

INNER_BUFFER_M = 10
RING_INNER_M = 100
RING_OUTER_M = 500
LULC_DROP = (0, 1, 7, 9, 10)  # no data, water, built, snow, clouds


def _union(geoms):
    if isinstance(geoms, (Polygon, MultiPolygon)):
        return geoms
    return unary_union(list(geoms))


def analysis_polygon(site, inner_buffer_m=INNER_BUFFER_M):
    """The site parcel(s) buffered inward, in a metric CRS."""
    return _union(site).buffer(-inner_buffer_m)


def control_ring(site, others, inner_m=RING_INNER_M, outer_m=RING_OUTER_M):
    """Ring from inner_m to outer_m outside the site, minus other site-table parcels."""
    site = _union(site)
    ring = site.buffer(outer_m).difference(site.buffer(inner_m))
    if others:
        ring = ring.difference(_union(others))
    return ring


def local_utm_epsg(lon, lat):
    zone = int(math.floor((lon + 180) / 6)) + 1
    return (32600 if lat >= 0 else 32700) + zone


def ring_landcover_keep(lulc):
    """Pixels of the ring that may be used: not water, built, snow, cloud or no data."""
    return ~np.isin(np.asarray(lulc), LULC_DROP)
