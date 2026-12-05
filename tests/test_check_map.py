"""check_map popups: every interpolated value is HTML-escaped, and the public map
carries no backend error text (automated security review of 7e8b140)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import check_map  # noqa: E402

ROW = {"site_id": "x<script>alert(1)</script>", "name": "n", "role": "watch", "county": "c", "state": "NC", "notes": ""}


def test_popup_escapes_every_interpolated_value():
    html = check_map.popup_html(ROW, None, "not scored")
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_public_popup_hides_backend_status_text():
    res = {"status": "failed: HTTPSConnectionPool(host='x', port=443)"}
    public = check_map.popup_html(ROW, res, "not scored", public=True)
    assert "HTTPSConnectionPool" not in public
    assert "run incomplete" in public
    private = check_map.popup_html(ROW, res, "not scored", public=False)
    assert "HTTPSConnectionPool" in private
