"""Tests added after the in-project security read of commit 3becb47 (memo Section 10, item 12)."""

import datetime as dt
import json
from types import SimpleNamespace

import numpy as np
import pytest

import run_series
import validate
from s2_harmonize import HarmonizationError, offsets_from_product_metadata, require_band_offsets


def test_budget_stop_sits_under_the_approved_cap_with_room_for_the_unchecked_burst():
    assert run_series.BUDGET_CEILING_BYTES <= 46e9  # Josh: 40 GB, raised to 46 GB at 20:35 on 2026-12-04 (memo Section 10, item 18)
    assert run_series.BUDGET_CEILING_BYTES - run_series.BUDGET_STOP_BYTES >= run_series.MAX_UNCHECKED_BURST_BYTES

    assert run_series.budget_reached(run_series.BUDGET_STOP_BYTES)  # >= not >


def test_budget_total_includes_bytes_of_earlier_runs_of_a_forced_site(tmp_path, monkeypatch):
    monkeypatch.setattr(run_series, "OUT", tmp_path)
    monkeypatch.setattr(run_series, "CHIPS_MANIFEST", tmp_path / "chips" / "manifest.json")
    (tmp_path / "a_manifest.json").write_text(json.dumps({"site_id": "a", "bytes_total": 100, "bytes_prior_runs": 250}))
    (tmp_path / "b_manifest.json").write_text(json.dumps({"site_id": "b", "bytes_total": 10}))
    assert run_series.budget_total() == 360


def test_require_band_offsets_fails_when_a_band_is_missing_after_the_offset_baseline():
    with pytest.raises(HarmonizationError):
        require_band_offsets({"B02": -1000, "B04": -1000, "B08": -1000}, ["B02", "B04", "B08", "B11"], needs=True)
    require_band_offsets({}, ["B02", "B04", "B08", "B11"], needs=False)  # pre-04.00: no offsets expected


def test_zero_quantification_value_is_rejected():
    xml = ('<n1:Level-2A_User_Product xmlns:n1="x"><General_Info><Product_Image_Characteristics>'
           "<BOA_QUANTIFICATION_VALUE unit=\"none\">0</BOA_QUANTIFICATION_VALUE>"
           "</Product_Image_Characteristics></General_Info></n1:Level-2A_User_Product>")
    with pytest.raises(HarmonizationError):
        offsets_from_product_metadata(xml)


def test_implausible_offset_is_rejected():
    xml = ('<n1:Level-2A_User_Product xmlns:n1="x"><General_Info><Product_Image_Characteristics>'
           "<BOA_QUANTIFICATION_VALUE unit=\"none\">10000</BOA_QUANTIFICATION_VALUE>"
           '<BOA_ADD_OFFSET_VALUES_LIST><BOA_ADD_OFFSET band_id="3">500</BOA_ADD_OFFSET></BOA_ADD_OFFSET_VALUES_LIST>'
           "</Product_Image_Characteristics></General_Info></n1:Level-2A_User_Product>")
    with pytest.raises(HarmonizationError):
        offsets_from_product_metadata(xml)


def test_error_text_loses_query_strings():
    msg = "HTTP 403 https://x.blob.core.windows.net/a/b.tif?st=2026&se=2027&sig=SECRET failed"
    out = run_series.redact(msg)
    assert "SECRET" not in out and "sig=" not in out and "b.tif" in out


def test_site_ids_and_states_are_validated():
    run_series.check_site_rows([{"site_id": "ok_site_1", "state": "NC"}])
    with pytest.raises(ValueError):
        run_series.check_site_rows([{"site_id": "../x", "state": "NC"}])
    with pytest.raises(ValueError):
        run_series.check_site_rows([{"site_id": "fine", "state": "XX"}])


def test_completeness_status_marks_a_site_with_many_read_errors_incomplete():
    assert run_series.completeness_status(days_read=100, errors=2) is None
    assert run_series.completeness_status(days_read=100, errors=25).startswith("incomplete")
    assert run_series.completeness_status(days_read=3, errors=3).startswith("incomplete")


def test_s1_days_are_split_by_orbit_direction():
    a = SimpleNamespace(properties={"sat:orbit_state": "ascending"}, id="a")
    d_ = SimpleNamespace(properties={"sat:orbit_state": "descending"}, id="d")
    days = {dt.date(2021, 1, 1): [a, d_], dt.date(2021, 1, 2): [d_]}
    states = run_series.split_by_orbit(days)
    assert [i.id for _, items in states["ascending"] for i in items] == ["a"]
    assert len(states["descending"]) == 2


def test_validation_constants_are_pinned():
    assert (validate.WINDOW_DAYS, validate.PERMIT_BEFORE_DAYS, validate.PERMIT_AFTER_MONTHS) == (92, 30, 12)
    assert (validate.AREA_TOLERANCE, validate.DETECTION_TARGET, validate.FALSE_ALARM_TARGET) == (0.25, 0.80, 0.10)
    assert validate.EXCLUDED_FROM_HEADLINE == {
        "quarry_commerce_center_chantilly": "prior MR-HI zoning; may have had no vegetation to clear"}


def test_confusion_table_reports_an_all_sites_pass_flag():
    pos = [{"site_id": "a", "detected": True, "excluded_from_headline": False, "cleared": "yes"},
           {"site_id": "quarry_commerce_center_chantilly", "detected": False, "excluded_from_headline": True, "cleared": "no"}]
    t = validate.confusion_table(pos, [])
    assert t["meets_detection_target"] is True
    assert t["meets_detection_target_all"] is False


def test_random_rows_are_validated_too(monkeypatch, tmp_path):
    rec = tmp_path / "r.json"
    rec.write_text(json.dumps({"sites": {"a": {"accepted": [{"random_id": "../evil", "half": "calibration", "k": 0}]}}}))
    monkeypatch.setattr(run_series, "RANDOM_RECORD", rec)
    with pytest.raises(ValueError):
        run_series.random_rows([{"site_id": "a", "state": "NC", "county": "X", "role": "positive_control", "name": "A", "notes": "",
                                 "announced_date": "", "rezoning_date": "", "permit_date": "", "groundbreaking_date": "",
                                 "construction_by_date": "", "operational_date": ""}])


def test_redact_also_catches_encoded_or_bare_token_fields():
    msg = "read https://x.net/b.tif%3Fst%3D1%26sig%3DSECRET1 failed; sig=SECRET2 se=2027"
    out = run_series.redact(msg)
    assert "SECRET1" not in out and "SECRET2" not in out


def test_redact_handles_double_encoding_long_tokens_and_auth_headers():
    msg = ("GET https://x.net/c.tif%253Fsig%253DDOUBLEENCODEDSECRET 403; Authorization: Bearer abc.DEF.ghi; "
           "value=QUJDREVGR0hJSktMTU5PUFFSU1RVVldYWVo0MTIz raw")
    out = run_series.redact(msg)
    assert "DOUBLEENCODEDSECRET" not in out and "abc.DEF.ghi" not in out
    assert "QUJDREVGR0hJSktMTU5PUFFSU1RVVldYWVo0MTIz" not in out
    assert "c.tif" in out and "403" in out


def test_redact_removes_base64_runs_with_slashes_and_never_raises():
    msg = "token ABCDEFGHIJKL/MNOPQRSTUVWXYZ0123+abc/def== ok; url https://[bad-host/x?sig=S3 end"
    out = run_series.redact(msg)
    assert "MNOPQRSTUVWXYZ" not in out and "sig=S3" not in out and "S3" not in out
    assert "ok" in out and "end" in out
    assert isinstance(run_series.redact(object()), str)


def test_redact_drops_url_userinfo_and_long_path_segments():
    msg = "GET https://user:PASSW0RD@x.net:443/a/QUJDREVGR0hJSktMTU5PUFFSU1RVVldYWVo0MTIz/b.tif 403"
    out = run_series.redact(msg)
    assert "PASSW0RD" not in out and "user:" not in out
    assert "QUJDREVGR0hJSktMTU5PUFFSU1RVVldYWVo0MTIz" not in out
    assert "x.net" in out and "b.tif" in out


def test_redact_ignores_injected_placeholders_and_deep_encoding():
    out = run_series.redact("x \x000\x00 y https://h.net/p?sig=S9")
    assert "S9" not in out and "\x00" not in out and "h.net/p" in out
    deep = "sig=DEEP"
    for _ in range(8):
        from urllib.parse import quote
        deep = quote(deep, safe="")
    assert "DEEP" not in run_series.redact("err " + deep)


def test_redact_placeholder_cannot_be_forged_through_percent_encoding():
    out = run_series.redact("x %000%00 y https://h.net/p?sig=S9")
    assert "S9" not in out and "\x00" not in out


def test_strip_sas_removes_a_stale_token_from_blob_hrefs_only():
    import imagery
    assert imagery.strip_sas("https://acct.blob.core.windows.net/c/x.tif?st=1&se=2&sp=r&sig=OLD") == "https://acct.blob.core.windows.net/c/x.tif"
    assert imagery.strip_sas("https://acct.blob.core.windows.net/c/x.tif") == "https://acct.blob.core.windows.net/c/x.tif"
    assert imagery.strip_sas("https://example.org/x.tif?keep=1") == "https://example.org/x.tif?keep=1"


def test_fresh_sign_rewrites_every_asset_href_through_the_signer(monkeypatch):
    import imagery
    import pystac
    item = pystac.Item("i", geometry=None, bbox=None, datetime=dt.datetime(2021, 1, 1), properties={})
    item.add_asset("B04", pystac.Asset(href="https://acct.blob.core.windows.net/c/b04.tif?st=1&se=2&sig=OLD"))
    item.add_asset("SCL", pystac.Asset(href="https://acct.blob.core.windows.net/c/scl.tif"))
    monkeypatch.setattr(imagery.pc, "sign_url", lambda u: u + "?sig=NEW")
    out = imagery.fresh_sign([item])[0]
    assert out.assets["B04"].href == "https://acct.blob.core.windows.net/c/b04.tif?sig=NEW"
    assert out.assets["SCL"].href == "https://acct.blob.core.windows.net/c/scl.tif?sig=NEW"


def test_budget_total_counts_the_first_pass_series_set_aside(tmp_path, monkeypatch):
    monkeypatch.setattr(run_series, "OUT", tmp_path)
    monkeypatch.setattr(run_series, "CHIPS_MANIFEST", tmp_path / "chips" / "manifest.json")
    (tmp_path / "a_manifest.json").write_text(json.dumps({"site_id": "a", "bytes_total": 100}))
    (tmp_path / "first_pass").mkdir()
    (tmp_path / "first_pass" / "README.json").write_text(json.dumps({"bytes_total_clamped": 40}))
    assert run_series.budget_total() == 140


def test_calibrate_skips_parcels_whose_manifest_carries_a_status(tmp_path, monkeypatch):
    import calibrate
    monkeypatch.setattr(calibrate, "SERIES", tmp_path)
    (tmp_path / "p_manifest.json").write_text(json.dumps({"site_id": "p", "plan": "monthly", "status": "incomplete: 188 of 255 reads failed"}))
    (tmp_path / "p_s2.csv").write_text("date,kept,diff_ndvi,diff_bsi\n2020-01-01,True,0.1,0.1\n")
    assert calibrate.steps_for("p") is None


def test_s1_day_loop_stops_at_the_budget_like_the_s2_loop():
    # the Sentinel-1 phase had no in-site budget check (in-project security read, 2026-12-04 20:55)
    calls = []
    def read(d, items):
        calls.append(d)
        return {"date": str(d), "bytes": 1}
    days = [(i, ["item"]) for i in range(25)]
    over = iter([False, True])  # first check (day 10) passes, second (day 20) says stop
    rows, stopped = run_series.read_s1_days(days, read, lambda: next(over), check_every=10)
    assert stopped is True
    assert len(rows) == 20 and len(calls) == 20


def test_s1_day_loop_records_a_failed_read_and_goes_on():
    def read(d, items):
        if d == 1:
            raise RuntimeError("boom https://x.example/a?sig=secret")
        return {"date": str(d), "bytes": 1}
    rows, stopped = run_series.read_s1_days([(0, ["a"]), (1, ["b"]), (2, ["c"])], read, lambda: False, check_every=10)
    assert stopped is False
    assert [("error" in r) for r in rows] == [False, True, False]
    assert "secret" not in rows[1]["error"]


def test_budget_total_counts_the_naip_chip_manifest(tmp_path, monkeypatch):
    monkeypatch.setattr(run_series, "OUT", tmp_path)
    monkeypatch.setattr(run_series, "CHIPS_MANIFEST", tmp_path / "chips" / "manifest.json")
    (tmp_path / "a_manifest.json").write_text(json.dumps({"site_id": "a", "bytes_total": 100}))
    assert run_series.budget_total() == 100
    (tmp_path / "chips").mkdir()
    (tmp_path / "chips" / "manifest.json").write_text(json.dumps({"bytes_total": 7}))
    assert run_series.budget_total() == 107
