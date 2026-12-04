"""Windowed reads from the Planetary Computer STAC for one site.

Everything that touches the network is here; the arithmetic it feeds is in
series_core.py, s2_harmonize.py and geometry.py, which are tested without
network. Reads are COG range requests through odc-stac on a 10 m grid
aligned to the Sentinel-2 UTM tiling, limited to the site's ring bounding
box. Bytes are measured as the machine's received network bytes (psutil)
between the start and end of each read, so the figure is an upper bound.
"""

import datetime as dt
import os
import time

import numpy as np
import odc.stac
import planetary_computer as pc
import psutil
import pystac_client
import requests
from odc.geo.geobox import GeoBox
from odc.geo.geom import BoundingBox
from rasterio import features
from shapely.geometry import box, shape

from geometry import ring_landcover_keep
from s2_harmonize import common_offsets, needs_offset, offsets_from_product_metadata, require_band_offsets, to_reflectance
from series_core import indices, polygon_stats, scl_valid_mask

CATALOG = "https://planetarycomputer.microsoft.com/api/stac/v1"
S2_BANDS = ["B02", "B04", "B08", "B11"]
MAX_ITEM_CLOUD = 80
MIN_VALID_SHARE = 0.5
UA = {"User-Agent": "research-client/1.0"}
LULC_YEARS = (2017, 2023)


# HTTP timeouts and retries for the GDAL reads behind odc-stac, and for the STAC client.
for _k, _v in (("GDAL_HTTP_TIMEOUT", "120"), ("GDAL_HTTP_MAX_RETRY", "3"), ("GDAL_HTTP_RETRY_DELAY", "5")):
    os.environ.setdefault(_k, _v)
STAC_TIMEOUT = 60


def open_catalog():
    return pystac_client.Client.open(CATALOG, modifier=pc.sign_inplace, timeout=STAC_TIMEOUT)


def received_bytes():
    """Machine-wide received bytes (psutil). Per-observation deltas are an upper
    bound and are inflated when several site runs share the machine."""
    return psutil.net_io_counters().bytes_recv


def process_received_bytes():
    """Bytes received by this process alone, from macOS nettop (one sample).
    Returns None if nettop is unavailable; the caller then falls back to the
    machine-wide counter and says so in the manifest."""
    import os
    import subprocess
    try:
        out = subprocess.run(["nettop", "-P", "-L", "1", "-p", str(os.getpid()), "-J", "bytes_in"],
                             capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    total = 0
    for line in out.splitlines()[1:]:
        parts = line.split(",")
        if len(parts) > 1 and parts[1].strip().isdigit():
            total += int(parts[1])
    return total


def aligned_geobox(bounds_utm, epsg, resolution=10):
    """GeoBox covering bounds (minx, miny, maxx, maxy in the UTM CRS), snapped to the 10 m grid."""
    minx, miny, maxx, maxy = bounds_utm
    minx = np.floor(minx / resolution) * resolution
    miny = np.floor(miny / resolution) * resolution
    maxx = np.ceil(maxx / resolution) * resolution
    maxy = np.ceil(maxy / resolution) * resolution
    return GeoBox.from_bbox(BoundingBox(minx, miny, maxx, maxy, crs=f"EPSG:{epsg}"), resolution=resolution)


def rasterize(geom, gbox):
    """Boolean mask of pixels whose centre is inside geom (geom in the geobox CRS)."""
    if geom.is_empty:
        return np.zeros(gbox.shape, bool)
    arr = features.rasterize([(geom.__geo_interface__, 1)], out_shape=gbox.shape, transform=gbox.transform, fill=0, dtype="uint8")
    return arr.astype(bool)


def bbox4326(gbox):
    return list(gbox.extent.to_crs("EPSG:4326").boundingbox.bbox)


def solar_day(item):
    return item.datetime.date()


def group_by_day(items):
    days = {}
    for it in items:
        days.setdefault(solar_day(it), []).append(it)
    return dict(sorted(days.items()))


def prefer_single_tile(items_day, window):
    """Read-efficiency rule (memo Section 8, read plan item 8). When more than one
    tile of a solar day each covers the whole window on its own, keep only the
    least cloudy one (adjacent MGRS tiles carry the same acquisition in their
    overlap, so the second read adds bytes, not information). When no single
    tile covers the window, every tile is kept and odc-stac mosaics them."""
    if len(items_day) < 2:
        return list(items_day)
    covering = [i for i in items_day if shape(i.geometry).covers(window)]
    if not covering:
        return list(items_day)
    return [min(covering, key=lambda i: i.properties.get("eo:cloud_cover", 100.0))]


def window4326(gbox):
    return box(*bbox4326(gbox))


def s2_search(cat, gbox, start, end, max_cloud=MAX_ITEM_CLOUD):
    items = cat.search(collections=["sentinel-2-l2a"], bbox=bbox4326(gbox), datetime=f"{start}/{end}",
                       query={"eo:cloud_cover": {"lt": max_cloud}}).item_collection()
    return group_by_day(sorted(items, key=lambda i: i.datetime))


def s1_search(cat, gbox, start, end):
    items = cat.search(collections=["sentinel-1-rtc"], bbox=bbox4326(gbox), datetime=f"{start}/{end}").item_collection()
    return group_by_day(sorted(items, key=lambda i: i.datetime))


class OffsetCache:
    """BOA_ADD_OFFSET per band, read once per distinct processing baseline from
    the product-metadata asset (about 50 KB each) and reused."""

    def __init__(self):
        self.by_baseline = {}
        self.reads = 0

    def get(self, item):
        baseline = item.properties["s2:processing_baseline"]
        if baseline not in self.by_baseline:
            href = item.assets["product-metadata"].href
            r = requests.get(href, headers=UA, timeout=120)
            r.raise_for_status()
            self.reads += 1
            offsets, quant = offsets_from_product_metadata(r.text)
            if needs_offset(baseline) and not offsets:
                raise RuntimeError(f"{item.id}: baseline {baseline} but no BOA_ADD_OFFSET in product metadata")
            if not needs_offset(baseline) and offsets:
                raise RuntimeError(f"{item.id}: baseline {baseline} carries BOA_ADD_OFFSET values")
            self.by_baseline[baseline] = (offsets, quant)
        return self.by_baseline[baseline]


def strip_sas(href):
    """Blob-storage hrefs without their SAS query, so a stale token can be replaced."""
    from urllib.parse import urlsplit, urlunsplit
    u = urlsplit(href)
    if not u.netloc.endswith("blob.core.windows.net"):
        return href
    return urlunsplit((u.scheme, u.netloc, u.path, "", ""))


def fresh_sign(items):
    """Re-sign every asset right before a read. The search signs items once, and
    planetary_computer leaves an already-signed href alone, so a token issued at
    the search can expire during a long site (seen as HTTP 403 on
    powerhouse_charlotte, 2026-12-04). Stripping the old query first makes the
    signer fetch or reuse a token that is still valid."""
    out = []
    for it in items:
        it = it.clone()
        for a in it.assets.values():
            a.href = pc.sign_url(strip_sas(a.href))
        out.append(it)
    return out


def _load(items, bands, gbox, dtype, resampling="nearest"):
    items = fresh_sign(items)
    ds = odc.stac.load(items, bands=bands, geobox=gbox, groupby="solar_day", resampling=resampling, dtype=dtype, chunks={})
    ds = ds.compute()
    if ds.sizes["time"] != 1:
        raise RuntimeError(f"expected one solar day, got {ds.sizes['time']}")
    return ds.isel(time=0)


def s2_gate(items_day, gbox, site_mask, ring_mask):
    """Read SCL only and return the valid shares; the four bands are read only if both pass."""
    items_day = prefer_single_tile(items_day, window4326(gbox))
    ds = _load(items_day, ["SCL"], gbox, "uint8")
    valid = scl_valid_mask(ds.SCL.values)
    site_share = float((valid & site_mask).sum() / max(site_mask.sum(), 1))
    ring_share = float((valid & ring_mask).sum() / max(ring_mask.sum(), 1))
    return valid, site_share, ring_share


def s2_observation(items_day, gbox, site_mask, ring_mask, offsets: OffsetCache):
    """One solar day: SCL gate, then reflectance with the baseline offset, indices and polygon medians."""
    t0 = time.time()
    b0 = received_bytes()
    items_day = prefer_single_tile(items_day, window4326(gbox))
    valid, site_share, ring_share = s2_gate(items_day, gbox, site_mask, ring_mask)
    rec = {"date": solar_day(items_day[0]).isoformat(), "item_ids": ";".join(i.id for i in items_day),
           "n_items": len(items_day), "site_valid_share": site_share, "ring_valid_share": ring_share,
           "item_cloud_cover": float(np.mean([i.properties["eo:cloud_cover"] for i in items_day]))}
    baselines = sorted({i.properties["s2:processing_baseline"] for i in items_day})
    rec["baselines_on_day"] = ";".join(baselines)
    rec["baseline"] = baselines[0]
    rec["kept"] = site_share >= MIN_VALID_SHARE and ring_share >= MIN_VALID_SHARE
    if rec["kept"]:
        # Two tiles on one day may carry different baselines (one reprocessed). The
        # mosaic can only take one offset, so the day is used only if they agree.
        by_baseline = {}
        for it in items_day:
            b = it.properties["s2:processing_baseline"]
            if b not in by_baseline:
                by_baseline[b] = offsets.get(it)
        band_offsets, quant, rec["baseline"] = common_offsets(by_baseline)
        require_band_offsets(band_offsets, S2_BANDS, needs_offset(rec["baseline"]))
        ds = _load(items_day, S2_BANDS, gbox, "uint16")
        refl = {}
        for b in S2_BANDS:
            off = band_offsets.get(b, 0)
            refl[b] = to_reflectance(ds[b].values, off, quant)
        rec["offset_applied"] = band_offsets.get("B04", 0)
        rec["offsets_all_bands"] = ";".join(f"{b}={band_offsets.get(b, 0)}" for b in S2_BANDS)
        rec["quantification"] = quant
        ndvi, bsi = indices(refl["B02"], refl["B04"], refl["B08"], refl["B11"])
        for name, arr in (("ndvi", ndvi), ("bsi", bsi)):
            s = polygon_stats(arr, site_mask, valid)
            r = polygon_stats(arr, ring_mask, valid)
            rec[f"site_{name}"] = s["median"]
            rec[f"ring_{name}"] = r["median"]
            rec[f"diff_{name}"] = s["median"] - r["median"]
    else:
        rec["offset_applied"] = None
        rec["quantification"] = None
        for name in ("ndvi", "bsi"):
            rec[f"site_{name}"] = rec[f"ring_{name}"] = rec[f"diff_{name}"] = float("nan")
    rec["bytes"] = received_bytes() - b0
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


def s1_observation(items_day, gbox, site_mask, ring_mask):
    """One solar day of Sentinel-1 RTC: VV and VH in dB, polygon medians, orbit state."""
    t0 = time.time()
    b0 = received_bytes()
    states = {i.properties["sat:orbit_state"] for i in items_day}
    if len(states) != 1:
        raise RuntimeError(f"mixed orbit states on one day: {states}")
    ds = _load(items_day, ["vv", "vh"], gbox, "float32")
    rec = {"date": solar_day(items_day[0]).isoformat(), "item_ids": ";".join(i.id for i in items_day),
           "orbit_state": states.pop(), "platform": items_day[0].properties.get("platform", "")}
    with np.errstate(divide="ignore", invalid="ignore"):
        vv = 10 * np.log10(np.where(ds.vv.values > 0, ds.vv.values, np.nan))
        vh = 10 * np.log10(np.where(ds.vh.values > 0, ds.vh.values, np.nan))
    valid = ~(np.isnan(vv) | np.isnan(vh))
    for name, arr in (("vv", vv), ("vh", vh), ("ratio", vv - vh)):
        s = polygon_stats(arr, site_mask, valid)
        r = polygon_stats(arr, ring_mask, valid)
        rec[f"site_{name}"] = s["median"]
        rec[f"ring_{name}"] = r["median"]
        rec[f"diff_{name}"] = s["median"] - r["median"]
    rec["site_valid_share"] = polygon_stats(vv, site_mask, valid)["valid_share"]
    rec["bytes"] = received_bytes() - b0
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


def lulc_data(cat, gbox, year):
    """Raw io-lulc-annual-v02 class codes on the geobox for the given year (clamped to 2017 to 2023)."""
    year = min(max(int(year), LULC_YEARS[0]), LULC_YEARS[1])
    items = [i for i in cat.search(collections=["io-lulc-annual-v02"], bbox=bbox4326(gbox)).item_collection()
             if i.properties["start_datetime"].startswith(str(year))]
    if not items:
        raise RuntimeError(f"no io-lulc-annual-v02 item for {year}")
    ds = odc.stac.load(items, bands=["data"], geobox=gbox, resampling="nearest", dtype="uint8", chunks={}).compute()
    data = ds.data.isel(time=0).values if "time" in ds.data.dims else ds.data.values
    return data, year, [i.id for i in items]


def lulc_keep_mask(cat, gbox, year):
    """Ring land-cover rule from io-lulc-annual-v02 for the given year."""
    data, year, ids = lulc_data(cat, gbox, year)
    return ring_landcover_keep(data), year, ids


def season_composite(cat, gbox, days, offsets: OffsetCache, max_days=6):
    """Per-pixel median NDVI and BSI over the given solar days (a growing season),
    masked per day with SCL. `days` is a list of (date, [items]) already known to
    pass the gate, best first; at most max_days are read. Returns (ndvi, bsi,
    n_days_used, bytes)."""
    b0 = received_bytes()
    ndvi_stack, bsi_stack, used = [], [], 0
    for d, items in days[:max_days]:
        items = prefer_single_tile(items, window4326(gbox))
        by_baseline = {}
        for it in items:
            b = it.properties["s2:processing_baseline"]
            if b not in by_baseline:
                by_baseline[b] = offsets.get(it)
        band_offsets, quant, label = common_offsets(by_baseline)
        require_band_offsets(band_offsets, S2_BANDS, needs_offset(label))
        ds = _load(items, S2_BANDS + ["SCL"], gbox, "uint16")
        valid = scl_valid_mask(ds.SCL.values)
        refl = {b: to_reflectance(ds[b].values, band_offsets.get(b, 0), quant) for b in S2_BANDS}
        ndvi, bsi = indices(refl["B02"], refl["B04"], refl["B08"], refl["B11"])
        ndvi = np.where(valid, ndvi, np.nan)
        bsi = np.where(valid, bsi, np.nan)
        ndvi_stack.append(ndvi)
        bsi_stack.append(bsi)
        used += 1
    if not used:
        return None, None, 0, received_bytes() - b0
    with np.errstate(all="ignore"):
        ndvi_med = np.nanmedian(np.stack(ndvi_stack), axis=0)
        bsi_med = np.nanmedian(np.stack(bsi_stack), axis=0)
    return ndvi_med, bsi_med, used, received_bytes() - b0
