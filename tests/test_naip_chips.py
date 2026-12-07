"""naip_chips.read_chip: tile errors are redacted, bytes are measured even when the read
fails, the per-tile loop stops at the budget, and the tile count is capped
(automated security review of 097ff13)."""
import sys
from contextlib import contextmanager
from pathlib import Path

import geopandas as gpd
import numpy as np
import pytest
from rasterio.transform import from_bounds
from shapely.geometry import box

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import naip_chips  # noqa: E402

SIG = "https://x.blob.core.windows.net/t.tif?sig=SECRETSIGNATURE1234567890&se=2026"


class Item:
    def __init__(self, i):
        self.id = f"item{i}"
        self.assets = {"image": type("A", (), {"href": SIG})()}


class FakeSrc:
    crs = "EPSG:26917"
    bounds = (0.0, 0.0, 2000.0, 2000.0)
    transform = from_bounds(0, 0, 2000, 2000, 2000, 2000)

    def read(self, bands, window=None, out_shape=None, resampling=None):
        return np.full(out_shape, 120, dtype=np.uint8)


@pytest.fixture
def geo(monkeypatch):
    monkeypatch.setattr(naip_chips.imagery, "fresh_sign", lambda items: items)
    monkeypatch.setattr(naip_chips.imagery, "process_received_bytes", lambda: 0)
    monkeypatch.setattr(naip_chips.imagery, "received_bytes", lambda: 0)
    site = box(800, 800, 1200, 1200)
    square = gpd.GeoSeries([box(500, 500, 1500, 1500)], crs="EPSG:26917")
    return site, square


def test_a_failed_tile_is_recorded_redacted_and_the_read_goes_on(geo):
    site, square = geo
    calls = []

    @contextmanager
    def opener(it):
        calls.append(it.id)
        if it.id == "item0":
            raise RuntimeError("GET " + SIG + " 403")
        yield FakeSrc()

    rgb, bounds, outline, crs, rec, info = naip_chips.read_chip([Item(0), Item(1)], square, site, "EPSG:26917", over_budget=lambda: False, opener=opener)
    assert calls == ["item0", "item1"] and info["tiles_read"] == 1
    assert len(info["errors"]) == 1 and "SECRETSIGNATURE" not in info["errors"][0]
    assert rgb.max() == 120


def test_no_readable_tile_raises_a_redacted_error_that_carries_the_bytes(geo):
    site, square = geo

    @contextmanager
    def opener(it):
        raise RuntimeError("GET " + SIG + " 403")
        yield

    with pytest.raises(naip_chips.ChipReadError) as e:
        naip_chips.read_chip([Item(0)], square, site, "EPSG:26917", over_budget=lambda: False, opener=opener)
    assert "SECRETSIGNATURE" not in str(e.value) and e.value.rec["bytes_total"] == 0


def test_tile_loop_stops_at_the_budget_and_caps_the_tile_count(geo):
    site, square = geo
    calls = []

    @contextmanager
    def opener(it):
        calls.append(it.id)
        yield FakeSrc()

    budget = iter([True])  # checked before every tile after the first
    *_, info = naip_chips.read_chip([Item(i) for i in range(3)], square, site, "EPSG:26717".replace("26717", "26917"), over_budget=lambda: next(budget), opener=opener)
    assert calls == ["item0"] and info["stopped"] is True
    calls.clear()
    *_, info = naip_chips.read_chip([Item(i) for i in range(naip_chips.MAX_TILES + 5)], square, site, "EPSG:26917", over_budget=lambda: False, opener=opener)
    assert len(calls) == naip_chips.MAX_TILES and info["tiles_offered"] == naip_chips.MAX_TILES + 5


def test_budget_is_checked_after_a_failed_first_tile_too(geo):
    site, square = geo
    calls = []

    @contextmanager
    def opener(it):
        calls.append(it.id)
        raise RuntimeError("boom")
        yield

    with pytest.raises(naip_chips.ChipReadError):
        naip_chips.read_chip([Item(0), Item(1)], square, site, "EPSG:26917", over_budget=lambda: True, opener=opener)
    assert calls == ["item0"]


def test_chip_entry_is_marked_incomplete_when_a_tile_failed_or_the_budget_stopped():
    assert naip_chips.chip_status({"tiles_offered": 2, "tiles_read": 2, "errors": [], "stopped": False}) == "ok"
    assert naip_chips.chip_status({"tiles_offered": 2, "tiles_read": 1, "errors": ["x"], "stopped": False}).startswith("incomplete")
    assert naip_chips.chip_status({"tiles_offered": 3, "tiles_read": 1, "errors": [], "stopped": True}).startswith("incomplete")


def test_a_failure_after_the_read_is_a_chip_read_error_that_still_carries_the_bytes(geo):
    _site, square = geo

    @contextmanager
    def opener(it):
        yield FakeSrc()

    with pytest.raises(naip_chips.ChipReadError) as e:
        naip_chips.read_chip([Item(0)], square, "not a geometry", "EPSG:26917", over_budget=lambda: False, opener=opener)
    assert e.value.rec is not None and "SECRETSIGNATURE" not in str(e.value)


def test_chip_title_uses_the_readable_name_and_plain_role_words():
    import labels
    names = labels.Labels([{"site_id": "x_site", "county": "Catawba", "state": "NC"}], names={"x_site": "Acme, Mill Road"})
    t = naip_chips.chip_title(names, "x_site", 2022, "before", "2022-06-27", "positive_control; window 2023 to 2024", "")
    assert t.splitlines()[0] == "Acme, Mill Road (Catawba County): NAIP 2022 (before; flown 2022-06-27)"
    assert "x_site" not in t and "positive_control" not in t and "positive control" in t
    t2 = naip_chips.chip_title(names, "x_site_r2", 2022, "after", "2022-06-27", "negative_control", "latest available")
    assert t2.startswith("random parcel 2 near Acme, Mill Road") and t2.endswith("latest available")


def test_a_chip_drawn_with_the_old_code_title_is_not_kept():
    old = {"status": "ok"}
    new = {"status": "ok", "title_style": naip_chips.TITLE_STYLE}
    assert not naip_chips.is_current(old)
    assert naip_chips.is_current(new)
    assert not naip_chips.is_current({"status": "incomplete: x", "title_style": naip_chips.TITLE_STYLE})
