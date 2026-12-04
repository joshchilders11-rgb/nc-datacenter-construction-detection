"""Sentinel-2 L2A reflectance with the Processing Baseline 04.00 offset.

From Processing Baseline 04.00 (in force from 2022-01-25) the L2A digital
numbers carry an additive offset (BOA_ADD_OFFSET) so that negative
reflectance can be encoded. Nothing here hardcodes the offset: it is read
from each product's MTD_MSIL2A.xml (the `product-metadata` asset on the
Planetary Computer) and recorded per observation, and assert_harmonized()
refuses a series in which a post-04.00 observation lacks it or a pre-04.00
observation carries one.
"""

import datetime as dt
from defusedxml import ElementTree as ET  # stdlib ElementTree is open to entity-expansion attacks

import numpy as np

OFFSET_BASELINE = (4, 0)
OFFSET_START = dt.datetime(2022, 1, 25)

# band_id as used in MTD_MSIL2A.xml -> band name. B10 (cirrus) keeps id 10
# and is absent from L2A products.
BAND_IDS = {"0": "B01", "1": "B02", "2": "B03", "3": "B04", "4": "B05", "5": "B06", "6": "B07",
            "7": "B08", "8": "B8A", "9": "B09", "10": "B10", "11": "B11", "12": "B12"}


class HarmonizationError(ValueError):
    pass


def parse_baseline(baseline):
    major, minor = str(baseline).split(".")
    return int(major), int(minor)


def needs_offset(baseline):
    """True for Processing Baseline 04.00 and later."""
    return parse_baseline(baseline) >= OFFSET_BASELINE


def offsets_from_product_metadata(xml_text):
    """Return ({band name: offset}, quantification value) from MTD_MSIL2A.xml.

    The offsets dict is empty for products before 04.00, which have no
    BOA_ADD_OFFSET_VALUES_LIST element.
    """
    root = ET.fromstring(xml_text)
    quant = None
    offsets = {}
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if tag == "BOA_QUANTIFICATION_VALUE":
            quant = int(float(el.text))
        elif tag == "BOA_ADD_OFFSET":
            band = BAND_IDS[el.attrib["band_id"]]
            offsets[band] = int(float(el.text))
    if quant is None:
        raise HarmonizationError("BOA_QUANTIFICATION_VALUE not found in product metadata")
    if quant <= 0:
        raise HarmonizationError(f"BOA_QUANTIFICATION_VALUE must be positive, got {quant}")
    for band, off in offsets.items():
        if not (-quant <= off <= 0):
            raise HarmonizationError(f"BOA_ADD_OFFSET for {band} is {off}; expected between -{quant} and 0")
    return offsets, quant


def require_band_offsets(band_offsets, bands, needs):
    """After Processing Baseline 04.00 every band read must carry its own
    offset; a missing band must never fall back to 0 silently."""
    if not needs:
        return
    missing = [b for b in bands if b not in band_offsets]
    if missing:
        raise HarmonizationError(f"BOA_ADD_OFFSET missing for bands {missing}")


def to_reflectance(dn, offset, quantification=10000):
    """(DN + offset) / quantification, with DN 0 treated as nodata."""
    dn = np.asarray(dn, dtype="float64")
    out = (dn + float(offset)) / float(quantification)
    return np.where(dn == 0, np.nan, out)


def assert_harmonized(series):
    """Raise HarmonizationError unless every observation carries the right offset state.

    `series` is a list of dicts with keys datetime, baseline, offset_applied
    (the offset actually added to the DNs before reflectance was computed;
    None if none was applied). A post-04.00 observation must have a non-zero
    offset recorded; a pre-04.00 observation must have none (0 or None); a
    scene acquired on or after 2022-01-25 must report a 04.00 or later
    baseline (older acquisitions reprocessed under Collection 1 may carry a
    later baseline, which is fine as long as the offset came with it).
    """
    problems = []
    for obs in series:
        try:
            needs = needs_offset(obs["baseline"])
        except (ValueError, AttributeError, TypeError):
            problems.append(f"{obs['datetime']:%Y-%m-%d}: baseline missing or unparseable: {obs.get('baseline')!r}")
            continue
        when = obs["datetime"]
        when = when if isinstance(when, dt.datetime) else dt.datetime.combine(when, dt.time())
        if when >= OFFSET_START and not needs:
            problems.append(f"{when:%Y-%m-%d}: acquired after {OFFSET_START:%Y-%m-%d} but baseline {obs['baseline']} is older than 04.00")
        applied = obs.get("offset_applied")
        if needs and not applied:
            problems.append(f"{obs['datetime']:%Y-%m-%d} baseline {obs['baseline']}: no BOA_ADD_OFFSET applied")
        if not needs and applied:
            problems.append(f"{obs['datetime']:%Y-%m-%d} baseline {obs['baseline']}: offset {applied} applied to a pre-04.00 product")
    if problems:
        raise HarmonizationError("series not harmonized for Processing Baseline 04.00: " + "; ".join(problems))
    return None


def common_offsets(by_baseline):
    """Offsets for a solar day whose items carry several processing baselines.

    odc-stac merges the day's tiles into one mosaic, so one set of offsets must
    serve every pixel. The day is usable only if every baseline present maps to
    the same per-band offsets and quantification value. Returns (offsets, quant,
    label) where label is the lowest baseline, so that the acquisition-date
    check in assert_harmonized stays conservative.
    """
    items = list(by_baseline.items())
    offsets0, quant0 = items[0][1]
    for baseline, (offsets, quant) in items[1:]:
        if dict(offsets) != dict(offsets0):
            raise HarmonizationError(f"baselines {sorted(by_baseline)} carry different BOA_ADD_OFFSET values; day not usable")
        if quant != quant0:
            raise HarmonizationError(f"baselines {sorted(by_baseline)} carry different QUANTIFICATION_VALUE; day not usable")
    label = min(by_baseline, key=parse_baseline)
    return offsets0, quant0, label
