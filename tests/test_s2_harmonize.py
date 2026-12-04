"""Sentinel-2 Processing Baseline 04.00 harmonization.

From 2022-01-25 the L2A digital numbers carry an additive offset
(BOA_ADD_OFFSET). A series that crosses that date must fail loudly if the
offset was not read and applied; otherwise a step of about 0.1 reflectance
appears at the baseline change and reads as land-cover change.
"""

import datetime as dt

import numpy as np
import pytest

from s2_harmonize import (
    HarmonizationError,
    assert_harmonized,
    needs_offset,
    offsets_from_product_metadata,
    to_reflectance,
)

MTD_WITH_OFFSET = """<?xml version="1.0" encoding="UTF-8"?>
<n1:Level-2A_User_Product xmlns:n1="https://psd-14.sentinel2.eo.esa.int/PSD/User_Product_Level-2A.xsd">
<n1:General_Info><Product_Image_Characteristics>
<QUANTIFICATION_VALUES_LIST><BOA_QUANTIFICATION_VALUE unit="none">10000</BOA_QUANTIFICATION_VALUE></QUANTIFICATION_VALUES_LIST>
<BOA_ADD_OFFSET_VALUES_LIST>
<BOA_ADD_OFFSET band_id="0">-1000</BOA_ADD_OFFSET>
<BOA_ADD_OFFSET band_id="1">-1000</BOA_ADD_OFFSET>
<BOA_ADD_OFFSET band_id="3">-1000</BOA_ADD_OFFSET>
<BOA_ADD_OFFSET band_id="7">-1000</BOA_ADD_OFFSET>
<BOA_ADD_OFFSET band_id="11">-1000</BOA_ADD_OFFSET>
</BOA_ADD_OFFSET_VALUES_LIST>
</Product_Image_Characteristics></n1:General_Info></n1:Level-2A_User_Product>"""

MTD_WITHOUT_OFFSET = """<?xml version="1.0" encoding="UTF-8"?>
<n1:Level-2A_User_Product xmlns:n1="https://psd-14.sentinel2.eo.esa.int/PSD/User_Product_Level-2A.xsd">
<n1:General_Info><Product_Image_Characteristics>
<QUANTIFICATION_VALUES_LIST><BOA_QUANTIFICATION_VALUE unit="none">10000</BOA_QUANTIFICATION_VALUE></QUANTIFICATION_VALUES_LIST>
</Product_Image_Characteristics></n1:General_Info></n1:Level-2A_User_Product>"""


def test_offsets_are_read_from_product_metadata_not_hardcoded():
    offsets, quant = offsets_from_product_metadata(MTD_WITH_OFFSET)
    assert quant == 10000
    assert offsets == {"B01": -1000, "B02": -1000, "B04": -1000, "B08": -1000, "B11": -1000}
    offsets, quant = offsets_from_product_metadata(MTD_WITHOUT_OFFSET)
    assert offsets == {} and quant == 10000


def test_control_a_different_offset_value_in_the_xml_is_used_as_written():
    """If the offset were hardcoded at -1000, this would not come back as -2000."""
    offsets, _ = offsets_from_product_metadata(MTD_WITH_OFFSET.replace("-1000", "-2000"))
    assert offsets["B04"] == -2000


@pytest.mark.parametrize("baseline,expected", [("02.14", False), ("03.01", False), ("04.00", True), ("05.10", True), ("05.00", True)])
def test_needs_offset_by_baseline(baseline, expected):
    assert needs_offset(baseline) is expected


def test_same_true_reflectance_gives_the_same_ndvi_across_the_baseline_change():
    """A pre-2022 scene (no offset) and a post-2022 scene (offset -1000) encode
    the same surface. After harmonization NDVI is identical; without it, not."""
    red_true, nir_true = 0.08, 0.40
    red_pre = np.array([[red_true * 10000]]); nir_pre = np.array([[nir_true * 10000]])
    red_post = red_pre + 1000; nir_post = nir_pre + 1000  # DN = reflectance*10000 - offset
    ndvi = lambda r, n: (n - r) / (n + r)
    pre = ndvi(to_reflectance(red_pre, 0), to_reflectance(nir_pre, 0))
    post = ndvi(to_reflectance(red_post, -1000), to_reflectance(nir_post, -1000))
    assert np.allclose(pre, post)
    assert np.isclose(pre, ndvi(red_true, nir_true))
    # the failure this guards against
    unharmonized = ndvi(to_reflectance(red_post, 0), to_reflectance(nir_post, 0))
    assert float(np.abs(unharmonized - pre).max()) > 0.05


def test_to_reflectance_treats_zero_dn_as_nodata():
    out = to_reflectance(np.array([0, 1500]), -1000)
    assert np.isnan(out[0]) and np.isclose(out[1], 0.05)


def _obs(date, baseline, offset):
    return {"datetime": dt.datetime.fromisoformat(date), "baseline": baseline, "offset_applied": offset}


def test_series_crossing_january_2022_fails_if_not_harmonized():
    series = [_obs("2021-11-02", "03.01", 0), _obs("2022-02-10", "04.00", None), _obs("2022-03-02", "04.00", None)]
    with pytest.raises(HarmonizationError) as e:
        assert_harmonized(series)
    assert "04.00" in str(e.value) or "offset" in str(e.value).lower()


def test_series_crossing_january_2022_passes_when_offsets_were_applied():
    series = [_obs("2021-11-02", "03.01", 0), _obs("2022-02-10", "04.00", -1000), _obs("2022-03-02", "05.10", -1000)]
    assert_harmonized(series) is None


def test_control_a_post_baseline_item_with_offset_zero_recorded_is_rejected():
    """Recording 0 for a 04.00 item means the offset was not applied."""
    with pytest.raises(HarmonizationError):
        assert_harmonized([_obs("2021-11-02", "03.01", 0), _obs("2022-02-10", "04.00", 0)])


def test_control_pre_baseline_item_with_an_offset_applied_is_rejected():
    """Correcting twice is the mirror error: a pre-04.00 item must carry no offset."""
    with pytest.raises(HarmonizationError):
        assert_harmonized([_obs("2021-11-02", "03.01", -1000), _obs("2022-02-10", "04.00", -1000)])


def test_all_pre_2022_series_needs_no_offset():
    assert_harmonized([_obs("2019-05-01", "02.12", 0), _obs("2020-05-01", "02.14", 0)]) is None


def test_control_post_2022_acquisition_with_a_pre_04_baseline_is_rejected():
    """Every scene acquired on or after 2022-01-25 was processed with 04.00 or later;
    an older baseline on such a date means the metadata is wrong, so the series stops."""
    with pytest.raises(HarmonizationError):
        assert_harmonized([_obs("2022-02-10", "03.01", 0)])


def test_pre_2022_acquisition_reprocessed_under_a_later_baseline_is_fine_with_its_offset():
    """Collection 1 reprocessing gives old scenes baseline 05.00 and an offset."""
    assert_harmonized([_obs("2019-05-01", "05.00", -1000)]) is None


def test_control_missing_or_unparseable_baseline_is_rejected():
    with pytest.raises(HarmonizationError):
        assert_harmonized([_obs("2019-05-01", None, 0)])
    with pytest.raises(HarmonizationError):
        assert_harmonized([_obs("2019-05-01", "N/A", 0)])


# Two tiles on one solar day can carry different baselines (one tile reprocessed).
# The merged pixels can only be converted with one offset, so the day is usable
# only if every baseline present maps to the same per-band offsets.
def test_common_offsets_accepts_two_baselines_with_identical_offsets():
    from s2_harmonize import common_offsets
    by_baseline = {"04.00": ({"B02": -1000, "B04": -1000, "B08": -1000, "B11": -1000}, 10000),
                   "05.10": ({"B02": -1000, "B04": -1000, "B08": -1000, "B11": -1000}, 10000)}
    offsets, quant, label = common_offsets(by_baseline)
    assert offsets["B04"] == -1000 and quant == 10000
    assert label == "04.00"  # the lowest baseline is reported, so the date check stays conservative


def test_common_offsets_rejects_baselines_whose_offsets_differ():
    from s2_harmonize import HarmonizationError, common_offsets
    by_baseline = {"03.00": ({}, 10000), "05.10": ({"B04": -1000}, 10000)}
    with pytest.raises(HarmonizationError):
        common_offsets(by_baseline)


def test_common_offsets_rejects_differing_quantification():
    from s2_harmonize import HarmonizationError, common_offsets
    by_baseline = {"04.00": ({"B04": -1000}, 10000), "05.10": ({"B04": -1000}, 20000)}
    with pytest.raises(HarmonizationError):
        common_offsets(by_baseline)
