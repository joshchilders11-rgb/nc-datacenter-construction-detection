"""Fetch the outline of every parcel in the Loudoun County data-center inventory
from the county parcel layer (the layer version 1 used), by parcel number.
Only the parcel number, acreage and geometry are requested; no owner fields.
Output (ignored by git): v2/data/raw/loudoun/inventory_parcels.geojson and a fetch log.

Usage: python v2/src/fetch_inventory_parcels.py
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2paths as vp  # noqa: E402
import parcel_layers as pl  # noqa: E402

LAYER = pl.LAYERS[("VA", "Loudoun")]
OUT = vp.RAW / "loudoun" / "inventory_parcels.geojson"
BATCH = 40


def main():
    inv = json.loads((vp.RAW / "loudoun" / "dc_layer.json").read_text())
    pins = sorted({str(f["attributes"]["PA_MCPI"]) for f in inv["features"]})
    fetcher = pl.Fetcher()
    feats = []
    for i in range(0, len(pins), BATCH):
        chunk = pins[i:i + BATCH]
        where = "PA_MCPI IN (" + ",".join(f"'{p}'" for p in chunk) + ")"
        data = fetcher.get(LAYER["url"] + "/query", {"where": where, "outFields": "PA_MCPI,PA_LEGAL_ACRE",
                                                     "returnGeometry": "true", "outSR": "4326", "f": "geojson"})
        feats.extend(data.get("features", []))
    OUT.write_text(json.dumps({"type": "FeatureCollection", "features": feats}))
    got = sorted({f["properties"]["PA_MCPI"] for f in feats})
    log = {"fetched": dt.datetime.now().isoformat(timespec="seconds"), "layer": LAYER["url"], "pins_asked": len(pins),
           "pins_returned": len(got), "features": len(feats), "missing": sorted(set(pins) - set(got)),
           "bytes": fetcher.bytes, "requests": fetcher.requests}
    (vp.RAW / "loudoun" / "inventory_parcels_fetch_log.json").write_text(json.dumps(log, indent=1))
    print(json.dumps(log))


if __name__ == "__main__":
    main()
