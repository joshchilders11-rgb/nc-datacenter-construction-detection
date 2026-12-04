"""County parcel layers used to draw random matched parcels (network code).

One entry per county that holds a control site with geometry. The layers are
the ones the parcel-fetch logs in docs/geometry_2026-12-04/ used, read the same
way: ArcGIS REST query endpoints, User-Agent research-client/1.0, only the
object id, the parcel identifier and the acreage field requested. No owner,
address, value or sale fields are requested or stored.
"""

import json
import time

import requests

UA = {"User-Agent": "research-client/1.0"}
TIMEOUT = 120
RETRIES = 3

NC_ONEMAP = "https://services.nconemap.gov/secure/rest/services/NC1Map_Parcels/FeatureServer/1"

LAYERS = {
    # (state, county) -> layer definition
    ("NC", "Richmond"): dict(url=NC_ONEMAP, where="cntyname='Richmond'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("NC", "Wake"): dict(url=NC_ONEMAP, where="cntyname='Wake'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("NC", "Catawba"): dict(url=NC_ONEMAP, where="cntyname='Catawba'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("NC", "Iredell"): dict(url=NC_ONEMAP, where="cntyname='Iredell'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("NC", "Edgecombe"): dict(url=NC_ONEMAP, where="cntyname='Edgecombe'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("NC", "Forsyth"): dict(url=NC_ONEMAP, where="cntyname='Forsyth'", oid="objectid", pid="parno", acres="gisacres", max_records=5000),
    ("VA", "Loudoun"): dict(url="https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5", where="1=1",
                            oid="OBJECTID", pid="PA_MCPI", acres="PA_LEGAL_ACRE", max_records=3000),
    ("VA", "Prince William"): dict(url="https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2", where="1=1",
                                   oid="OBJECTID", pid="GPIN", acres="Acreage", max_records=2000),
    ("GA", "Douglas"): dict(url="https://maps.douglascountyga.gov/arcgis/rest/services/CountyLayers/Parcels/MapServer/15", where="1=1",
                            oid="OBJECTID", pid="ParcelNo", acres="totalacres", max_records=2000),
    ("SC", "Greenville"): dict(url="https://www.gcgis.org/arcgis3/rest/services/GCGIA/GCGIA_FeatureAccess/FeatureServer/10", where="1=1",
                               oid="OBJECTID", pid="PIN", acres="TACRES", max_records=2000),
}


class Fetcher:
    """Counts bytes and requests; retries connection errors a few times."""

    def __init__(self):
        self.bytes = 0
        self.requests = 0
        self.log = []

    def get(self, url, params):
        last = None
        for attempt in range(RETRIES):
            try:
                # POST: the object-id lists are far too long for a GET URL (HTTP 414)
                r = requests.post(url, data=params, headers=UA, timeout=TIMEOUT)
                self.requests += 1
                self.bytes += len(r.content)
                self.log.append({"url": url, "where": params.get("where"), "n_ids": len(str(params.get("objectIds", "")).split(",")) if params.get("objectIds") else 0,
                                 "status": r.status_code, "bytes": len(r.content), "t": time.strftime("%Y-%m-%dT%H:%M:%S")})
                r.raise_for_status()
                data = r.json()
                if "error" in data:
                    raise RuntimeError(f"ArcGIS error: {data['error']}")
                return data
            except (requests.ConnectionError, requests.Timeout) as e:
                last = e
                time.sleep(5 * (attempt + 1))
        raise RuntimeError(f"failed after {RETRIES} attempts: {last}")


def fetch_ids(layer, fetcher):
    data = fetcher.get(layer["url"] + "/query", {"where": layer["where"], "returnIdsOnly": "true", "f": "json"})
    return data["objectIds"]


def fetch_attributes(layer, oids, fetcher):
    """[{oid, pid, county_acres}] for a batch of object ids (no geometry)."""
    out = []
    for i in range(0, len(oids), layer["max_records"]):
        chunk = oids[i:i + layer["max_records"]]
        data = fetcher.get(layer["url"] + "/query", {"objectIds": ",".join(map(str, chunk)),
                                                     "outFields": ",".join([layer["oid"], layer["pid"], layer["acres"]]),
                                                     "returnGeometry": "false", "f": "json"})
        for f in data.get("features", []):
            a = f["attributes"]
            out.append({"oid": a[layer["oid"]], "pid": a.get(layer["pid"]), "county_acres": a.get(layer["acres"])})
    return out


def fetch_geometry(layer, oids, fetcher):
    """GeoJSON features (EPSG:4326) for a batch of object ids, identifier and acreage only."""
    feats = []
    for i in range(0, len(oids), min(layer["max_records"], 200)):
        chunk = oids[i:i + min(layer["max_records"], 200)]
        data = fetcher.get(layer["url"] + "/query", {"objectIds": ",".join(map(str, chunk)),
                                                     "outFields": ",".join([layer["oid"], layer["pid"], layer["acres"]]),
                                                     "returnGeometry": "true", "outSR": "4326", "f": "geojson"})
        feats.extend(data.get("features", []))
    return feats
