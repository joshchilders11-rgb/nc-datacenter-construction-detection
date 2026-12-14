"""Paths for version 2. Everything v2 writes lives under v2/; v1 files are read only."""
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
V2 = PROJECT / "v2"
V1_SRC = PROJECT / "src"
if str(V1_SRC) not in sys.path:
    sys.path.insert(0, str(V1_SRC))

SEARCH = V2 / "docs" / "test_set_search_2026-12-14"
RAW = V2 / "data" / "raw"                      # ignored by git
TEST_PARCELS = RAW / "parcels"                 # <state>/<site_id>.geojson and random/<id>.geojson
TEST_SITES = V2 / "data" / "test_sites.csv"
TEST_RANDOM = V2 / "data" / "test_random_parcels.json"
DEV_SITES = PROJECT / "data" / "sites.csv"
DEV_RANDOM = PROJECT / "data" / "random_parcels.json"
DEV_PARCELS = PROJECT / "data" / "raw" / "parcels"
BUDGET = V2 / "results" / "budget.json"
