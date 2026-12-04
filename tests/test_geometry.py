"""Analysis polygon and control ring (memo Section 6, items 1 and 2, and the
Section 5 edge rule: 10 m inward buffer, ring at least 20 m off the edge)."""

import numpy as np
import pytest
from shapely.geometry import box

from geometry import analysis_polygon, control_ring, local_utm_epsg, ring_landcover_keep

SQUARE = box(0, 0, 1000, 1000)  # 100 ha, metres


def test_analysis_polygon_is_buffered_inward_ten_metres():
    p = analysis_polygon(SQUARE)
    assert p.area == pytest.approx(980 * 980)
    assert SQUARE.contains(p)


def test_control_ring_runs_from_100_to_500_metres_outside_the_parcel():
    ring = control_ring(SQUARE, others=[])
    assert ring.distance(SQUARE) == pytest.approx(100, abs=0.5)  # buffer arcs are polygon segments
    assert ring.intersects(SQUARE.buffer(100.5)) and not ring.intersects(SQUARE.buffer(99.5))
    assert SQUARE.buffer(500.1).contains(ring)
    assert ring.area == pytest.approx(SQUARE.buffer(500).area - SQUARE.buffer(100).area, rel=1e-6)


def test_control_ring_excludes_other_site_parcels():
    other = box(1200, 0, 1400, 1000)  # inside the ring band
    ring = control_ring(SQUARE, others=[other])
    assert not ring.intersects(other.buffer(-0.01))
    assert ring.area < control_ring(SQUARE, others=[]).area


def test_control_ring_with_a_multipart_site_uses_the_union():
    parts = [box(0, 0, 400, 1000), box(600, 0, 1000, 1000)]
    ring = control_ring(parts, others=[])
    # the 200 m gap between the parts is within 100 m of both, so it is not ring
    assert not ring.intersects(box(450, 450, 550, 550))


def test_local_utm_epsg_for_the_carolinas_and_virginia():
    assert local_utm_epsg(-81.0, 35.6) == 32617   # zone 17N
    assert local_utm_epsg(-77.5, 39.0) == 32618   # zone 18N (Loudoun)
    assert local_utm_epsg(-84.7, 33.7) == 32616   # zone 16N (Douglas County, GA)


def test_ring_landcover_keep_drops_water_and_built_and_nodata():
    lulc = np.array([[1, 2, 4], [5, 7, 8], [11, 0, 10]])
    keep = ring_landcover_keep(lulc)
    assert keep.tolist() == [[False, True, True], [True, False, True], [True, False, False]]
