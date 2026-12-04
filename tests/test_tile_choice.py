"""Read-efficiency rule (memo Section 8, read plan item 8): when several tiles
of the same solar day each cover the whole window, read only the least cloudy
one; when none covers it alone, read them all and let odc-stac mosaic."""

from types import SimpleNamespace

from shapely.geometry import box, mapping

from imagery import prefer_single_tile


def _item(name, geom, cloud):
    return SimpleNamespace(id=name, geometry=mapping(geom), properties={"eo:cloud_cover": cloud})


WINDOW = box(-77.60, 39.00, -77.58, 39.02)  # lon/lat window of about 2 km


def test_one_of_two_covering_tiles_is_kept_the_least_cloudy():
    a = _item("a", box(-78, 38.5, -77, 39.5), 30.0)
    b = _item("b", box(-78, 38.5, -77, 39.5), 10.0)
    assert [i.id for i in prefer_single_tile([a, b], WINDOW)] == ["b"]


def test_partial_tiles_are_all_kept():
    a = _item("a", box(-78, 38.5, -77.59, 39.5), 5.0)   # covers the west half only
    b = _item("b", box(-77.59, 38.5, -77, 39.5), 5.0)   # east half only
    assert [i.id for i in prefer_single_tile([a, b], WINDOW)] == ["a", "b"]


def test_a_single_item_is_returned_unchanged():
    a = _item("a", box(-78, 38.5, -77, 39.5), 50.0)
    assert prefer_single_tile([a], WINDOW) == [a]
