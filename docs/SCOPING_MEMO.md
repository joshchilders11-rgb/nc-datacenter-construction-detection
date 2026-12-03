# Scoping memo: can free satellite data confirm when and where North Carolina's announced data-center sites were cleared?

Step 0 of project 04. Written 2026-12-02. Nothing in this memo is a result; it is an inventory and a plan, and it stops at the point where Josh's OK is needed.

**A note on the brief.** The pasted request ends mid-sentence in item (f) ("Time series of NDVI and a bare-soil index (BSI) from Sentinel-2, and VV/VH"). Anything after that point (the rest of the methods, outputs, tests, and the README spec) did not reach me. Section 6 below plans the methods as far as the brief goes and marks where it was cut off.

## 1. Inventory of existing work (nothing modified; copies only)

### 1a. `~/nc_datacenter_siting` (not a git repository)

| Item | What it is | Source and license | Reusable here? |
|---|---|---|---|
| `cerf_data_centers/` | PNNL's CERF-DC siting package, v1.0.0 (Dec 8, 2025), DOI 10.5281/zenodo.17859233 | BSD 3-Clause, Battelle | Not needed. It sites hypothetical data centers; it holds no real sites. |
| `data/raw_msdlive/8km0d-11b79/` and `data/nc_clipped/*.tif` | CERF-DC package data v1.1 (Mongird 2026, DOI 10.57931/3020487): 100 m CONUS rasters (suitability, land value, tax rates, substation distance, cooling fractions), clipped to NC (12 GeoTIFFs, about 1.8 GB) | CC BY 4.0 (read on the MSD-LIVE record, 2026-12-02) | Optional. `distance_to_substation.tif` could help describe control parcels. Not a site list. |
| `data/component_a_sources/nlr_s2p_*` | NLR (formerly NREL) "Speed to Power" county layer, Baxtel data, Dec 2025 and Jun 2025 vintages: MW by county and stage for 16 NC counties | Pulled from the public layer-lair API, Aug 31 2026; county totals only. The project-level Baxtel points layer is marked CUI and licensed. | County totals only, no coordinates. The point layer is restricted and must not be used. |
| `data/component_a_sources/duke_llr_fall2026`, `ncuc_e100_sub207`, `ncuc_llt_settlement`, `dec_schedule_hlf` | Duke Energy large-load reports (Spring 2025 to Fall 2026) and the Oct 2026 large-load tariff settlement | NCUC public filings | Counts and MW only (42 projects, 7,660 MW in Fall 2026). Sites and ESAs are confidential. No locations. |
| `data/component_a_sources/ncdoc_datacenter_memo_2026-04-06`, `epri_*` | NC Commerce memo (Apr 2026) and EPRI reports | Public documents | State and county totals; no sites. |
| `zoning_constraints_by_county/` (27 GeoJSONs), `nc_zoning_coverage.csv` | County zoning polygons pulled Aug 2026 from each county's public ArcGIS REST endpoint, with source URLs | Per-county open data; terms vary by county | Yes, as context for a site's zoning. Not a site list. |
| `data/constraints/nc_counties`, `nc_places`, `nc_aiannh_cherokee` | Census TIGER-style boundary shapefiles (NAD83) | Public domain | Yes, for county assignment of sites. |
| `agol/` | The moratoria layers (own work, project 02/03) | Own | Context only. |
| `validate_sites.py`, `local_siting.py`, `water_headroom.py` | Scripts that score hypothetical candidate pixels | Own | No. They never held a verified site list. `ZONING_CONSTRAINT_LAYER.md` says so: "No team-verified site list exists." |

### 1b. Thesis Project folder

| Item | What it is | Source and license | Reusable here? |
|---|---|---|---|
| `Thesis Files/Collaboratory Data Centers/Data/DataCenterMap Data/datacentermap.csv` | Data Center Map export for NC, pulled Sept 21 2026: 126 listings, 119 with coordinates, all with an address field. Stage: 74 operational, 9 under construction, 32 planned, 11 canceled. | Commercial export from Data Center Map (DCM). DCM's public pages describe exports but publish no redistribution terms (terms page returns 404; "About our data" page read 2026-12-02). The export's licence terms are not in the folder. | **As a lead list only.** Do not republish its coordinates or attributes. Every analyzed site gets re-sourced from a public record, which also gives parcel precision that DCM lacks. |
| `DCM Data Dictionary 2026.pdf` | Field definitions. Stage is "indicative"; Planned "does not mean permits or power have been secured". | DCM | Read for field meaning. |
| `NC Data Centers Old vs New at a Glance.pdf` (Greta, Oct 11 2026) and `Analysis/NC_data_centers_classified.xlsx` | Rollup of the 126 listings into 73 sites by size tier | Own team work on the DCM export | Confirms the lead list and which sites are campuses. |
| `Data/unique_demand_nodes_&_locations.csv` | 666 model nodes (CERF/water-model demand points) | Own model output | No. Not real sites. |
| `~/ThesisApp/data/largeload.json` | Duke large-load totals by report; its `sites` list is empty by design ("Never invent a location") | Own | No sites. |

### 1c. `~/gis-portfolio` (git, clean at 9a04ad4)

- Python 3.12 venv at `.venv` with rasterio, geopandas, shapely, pyproj, numpy, pandas, matplotlib, pytest. **Missing for this project:** pystac-client, odc-stac, xarray, rioxarray, dask, planetary-computer (and earthengine-api if GEE is chosen). Nothing is installed yet.
- `01-coal-plant-proximity/data/raw/nlcd2025_*.tif`: Annual NLCD Collection 1.2, year 2025, from the MRLC web coverage service. The same service gives any year 1985 to 2025 (MRLC page read 2026-12-02), which this project needs for the land cover **before** each site's clearing.
- `reference/tl_2024_37_bg`: 2024 block groups (not needed here).
- `.gitignore` already ignores `**/data/raw/`, so raw imagery and parcel downloads under `04-datacenter-construction/data/raw/` stay out of git.

### 1d. Public data to add (licence checked where it could be read)

| Dataset | Use | Licence as read |
|---|---|---|
| NC OneMap statewide parcels (`nc-parcels-fgdb-most-recent.zip`, S3; or the `NC1Map_Parcels` REST service) | Parcel geometry for sites whose record gives a parcel ID or address | NC OneMap terms page (read 2026-12-02): "free and unrestricted use policy"; "Written release agreements ... are not required". Parcels carry owner names from county records: keep owner fields out of the repo. |
| Annual NLCD, Collection 1.2 (1985 to 2025) | Pre-clearing land cover for matching control parcels; a check that a site was vegetated before clearing | MRLC page gives no licence line; USGS products are normally public domain, **not verified on the page**. |
| Microsoft US Building Footprints | Already used in project 01; optional check that a cleared site later gained buildings | ODbL (checked in project 01) |

## 2. Site table (Step 0b)

The draft table is `data/sites_draft.csv` (28 rows, one per site or petition). It was built on 2026-12-02 from four primary-source searches whose full logs, with quotes, blocked URLs and every query run, are in `docs/site_search_2026-12-02/` (`east.md`, `triad.md`, `catawba_west.md`, `charlotte.md`). Rules applied: every row's `source_url` is a county, city, town, state, court or SEC record, or a developer's own page, that was opened and read; news articles are listed in the logs as leads only; dates are left blank where the record is silent; `mw_stated` is blank unless a primary record states it. No geometry has been built yet (the `geometry_used` column says what would be built from NC OneMap parcels).

**Counts.** 28 rows: 11 parcel-level, 6 address-level, 9 town-level, 2 county-level. 15 are analyzable as sourced (11 parcel plus 4 address); 13 are not.

**Analyzable as sourced**

| site_id | County | Status (from the record) | Location confidence | Likely role |
|---|---|---|---|---|
| amazon_richmond | Richmond | under construction; mobilized 2025-10-01, groundbreaking 2025-10-30, "over 300 acres have been cleared" by 2025-11-04 (county minutes) | parcel (plat reference) | positive control, the strongest one |
| enovum_nc1_madison | Rockingham | operating in part (placed in service Q3 2026, SEC 10-Q) | parcel (Parcel ID 169992) | weak positive control: conversion of an existing plant |
| core_scientific_marble | Cherokee | operating since 2018 (SEC 10-K) | address | "no clearing" check on an operating site: existing mill |
| powerhouse_charlotte | Mecklenburg | rezoned 2023-09-18; "permitting phase" Jan 2025 (developer) | parcel (5 tax parcels) | announced site |
| digitalrealty_moores_chapel | Mecklenburg | rezoned (site plan amendment) 2025-05-19; draft air permit Oct 2026 | parcel (053-161-01) | announced site; prior 2020 petition, so clearing may predate 2025 |
| compass_statesville | Iredell | rezoned 2025-10-06; 401 certification pending | parcel (8 PINs) | announced site |
| edged_long_ferry_rowan | Rowan | rezoned (dates news only); moratorium-exempt | parcel (7 parcel IDs) | announced site |
| flexential_salisbury | Rowan | rezoned 2026-10-06; 55 MW stated by developer | parcel (3 PIDs) | announced site |
| project_delta_stokes | Stokes | rezoned 2026-09-14; litigation pending; no permit | parcel (4 PINs) | announced site |
| ecotip_chatham | Chatham | contested; court order for developer 2026-09-17 | parcel (9 parcel numbers) | announced site |
| natelli_vance | Vance | rezoned 2026-04-20; use not stated in the record | parcel (PIN 0414 01005) | watch site only (use is news) |
| newhill_apex | Wake | pending per town (Oct 2026); withdrawn per news | address (4 addresses) | negative control |
| tract_mooresville | Iredell | never heard; withdrawn per news | parcel (4 PINs) | negative control |
| tarboro_netzero | Edgecombe | SUP denied 2025-09-08 | address (road frontage, 52.185 ac) | negative control; parcel to confirm from the packet site plan |
| ironspur_forsyth | Forsyth | Planning Board recommended denial 2026-06-11; county denial news only | address (road description) | negative control, if the docket map fixes the parcels |

**Not analyzable as sourced** (town- or county-level, or no primary record): kingsboro_netzero (town; withdrawn), raleigh_ax0926 (address, but the data-center use is news only), enovum_nc2_nc3_yadkin (county), impactdata_greensboro and dcblox_highpoint (town; no primary record), apple_maiden, microsoft_boyd_farms, microsoft_lyle_creek (town), digipowerx_hildebran (town; company link unsourced), microsoft_person (county), google_lenoir and meta_forest_city (town; original campuses predate 2017), digitalrealty_clt16 (address, no primary record, under 1 acre urban building).

**The gap that matters most.** The two Microsoft Catawba sites have the best sourced construction-start dates after Amazon (Microsoft's own construction updates: Boyd Farms "began April 1, 2024", Lyle Creek "began in March 2024"), but no primary record opened gives a parcel or street address. If the parcels can be fixed from a county record (the county parcel layer, or a Maiden or Conover road-closure or sewer-extension record), they become two more positive controls. That is the first thing to chase if Step 0 is approved.

**What no primary record gave.** MW figures for any announced site except Flexential (55 MW, developer Q&A on the city site), Core Scientific (contracted power in its 10-K), Enovum NC-1 (SEC filings) and Eco TIP West (developer's complaint). The county-level MW figures in the December 2025 listing data (for example 480 MW Rowan, 18 MW Chatham, 500 MW Statesville) were not found in any record opened. No NCUC large-load report naming a site could be opened (starw1.ncuc.gov returned 403 to every request).

**Blocked sources** (full lists in each log): charlottenc.gov (Akamai interstitial on every page), statesvillenc.net (403), chathamcountync.gov (403), personcountync.gov (403), greensboro-nc.gov documents (403), starw1.ncuc.gov (403), rockinghamcountync.gov item 55167 (403), raleighnc.gov annexation updates (403), and several agenda packets over the fetch size limit (Tarboro Aug 18, 2025; Guilford Aug 12, 2026; Rutherford; Catawba Dec 15, 2025). None were bypassed. Searches not run because the budget ran out are listed at the end of each log.

**Known gaps in the search itself.** Cabarrus, Gaston, Lincoln and Union counties were only partly swept; Charlotte petitions 2025-082 and 2026-022 and the 2026 American Tower petition were not identified; Davidson, Randolph, Alamance and Surry turned up ordinances and moratoria but no sites in a county record. The table is a starting set, not a census of North Carolina data-center sites.

## 3. Controls (Step 0c)

**Positive controls (does the method see real clearing at the right time?)**
- Operating or under-construction data centers whose construction date comes from a public record (permit, rezoning plus groundbreaking in minutes, or a developer or utility filing). Candidates are listed in the site table with status `operating` or `under construction` and a sourced date. Only sites cleared in 2017 or later can be used, because Sentinel-2 L2A over the US starts then (see Section 4). The original Apple Maiden, Google Lenoir and Meta Forest City campuses (2007 to 2012) are too early; their post-2017 expansion buildings are the useful cases if a dated record exists.
- Pass condition, stated in advance: the detected break date falls within the window between the earliest sourced construction-start record and the earliest sourced "operational" record. A detection outside that window counts as a miss, not as a "nearby" hit.

**Negative controls (false-positive rate)**
- Announced-but-not-built sites: the canceled and withdrawn entries in the site table (Tract Mooresville, Natelli New Hill, Kingsboro NetZero, and any failed rezoning found in county records). Pass condition: no break in the analysis polygon, or a break explained by something visible in NAIP (a farm field rotation, logging).
- Random similar parcels: for each analyzed site, 10 parcels drawn at random from the same county, with the same dominant pre-clearing NLCD class (year before the site's earliest record) and an area within a factor of two of the site parcel. Drawn from the NC OneMap parcel layer with a fixed random seed recorded in the repo. These give the background rate of breaks (farming, timber harvest, other construction), which is what the site detections must be compared against.
- Reporting rule: the result is the share of sites with a detected break and the share of controls with one, with counts, in the same table. No single-number headline.

## 4. Imagery and platform (Step 0d)

Facts below were read on 2026-12-02 from the pages named; the full list with quotes is in `docs/platform_check_2026-12-02.md`.

### The two options

| | Google Earth Engine | Microsoft Planetary Computer STAC + odc-stac (local) |
|---|---|---|
| Cost and access | Free for noncommercial use, including academic research. Requires a Google Cloud project registered as noncommercial through a questionnaire in the Cloud Console; no billing account needed (developers.google.com/earth-engine/guides/access). | Free. No account. The STAC API is live; asset reads use a short-lived SAS token from the public token endpoint, handled by the `planetary-computer` package; a subscription key is optional and only raises rate limits. The Hub (hosted notebooks) was retired June 6, 2024; "the Planetary Computer Data and APIs will remain available and unchanged." |
| Sentinel-2 L2A | `COPERNICUS/S2_SR_HARMONIZED` (offset already removed) | `sentinel-2-l2a`, extent from 2015-06-27. Not harmonized: the offset must be read from each item and applied. |
| Sentinel-1 | GRD, terrain-corrected by Google | `sentinel-1-grd` and `sentinel-1-rtc` (radiometrically terrain corrected gamma0), both from 2014. RTC removes the terrain step from our pipeline. |
| NAIP | Available | `naip`, 2010 to 2025, ground sample distance 0.3, 0.6 or 1 m. |
| Where the computation runs | Server side, deferred; results depend on catalog versions and reducer defaults; needs a provenance sidecar | Locally in Python on small clips; every step is a function that pytest can run on a synthetic array |
| Test-first fit | Weak: server objects cannot be unit tested without network | Strong |

### Choice: Planetary Computer STAC with odc-stac, run locally

Reasons, in order:
1. The study area is small: a few dozen parcels of 10 to 300 acres, each with a 500 m ring, nine years of Sentinel-2 and Sentinel-1. That is a laptop-sized job, so the main thing Earth Engine offers (archive-scale compute) is not needed.
2. The brief requires tests that are shown to fail first. Local functions on arrays make that straightforward; Earth Engine's deferred objects do not.
3. Sentinel-1 RTC is already produced on the Planetary Computer; the SAR terrain pitfall in Section 5 is handled by the product choice.
4. No account, no Cloud project, and nothing tied to a personal Google identity.

Costs of this choice, stated: the Sentinel-2 offset harmonization is our responsibility (a test covers it), SCL is the cloud mask (the brief asks for SCL; Cloud Score+ is an Earth Engine asset), and the Planetary Computer rate limits unkeyed clients. Fallbacks: Element 84's Earth Search (`sentinel-2-l2a`, `sentinel-1-grd`, `naip`, no authentication) for optical and GRD; Earth Engine if Microsoft's API degrades, in which case the provenance sidecar in the google-earth-engine skill applies.

### Imagery facts that shape the plan

- **Sentinel-2 L2A start.** ESA's systematic L2A production was Europe-only pilot from May 2017, Euro-Mediterranean from March 26, 2018, and worldwide from December 13, 2018. The Planetary Computer collection reaches back to June 2015 over the US, so the processing baseline of every item before December 2018 must be read and recorded before it is trusted in a time series. The brief's "from 2017 on" is possible, but 2017 and 2018 observations get a flag.
- **Processing Baseline 04.00:** in force from January 25, 2022 (sentiwiki.copernicus.eu). The offset value is read from item metadata; the value -1000 appears only in an ESA forum post, so it is not hardcoded.
- **Sentinel-1 revisit.** Sentinel-1B ended in August 2022; 1C launched December 5, 2024 and 1D on November 4, 2025; the six-day repeat was re-established on June 24, 2026 and 1A was retired June 29, 2026 (ESA pages). So 2022 to mid-2026 has thinner SAR coverage than before or after. Per-site observation counts by year will be reported.
- **NAIP years for North Carolina**, with resolution: 2004 (2 m, partial), 2005, 2006, 2008, 2009, 2010, 2012, 2014, 2016 (1 m), 2018, 2020, 2022 (60 cm), 2025 (30 cm; items dated July 2025 are in the Planetary Computer). No 2024 North Carolina items were found in either STAC catalog; 2024 is listed as not verified rather than absent. Sources: NCSU Libraries NAIP page, NOAA InPort records for 2018 and 2022, and STAC searches.

## 5. Known pitfalls and how the plan handles them (Step 0e)

| Pitfall | Plan |
|---|---|
| Sentinel-2 Processing Baseline 04.00 added a reflectance offset (BOA_ADD_OFFSET, applied from January 2022) | Read the baseline and offset from each item's metadata, never hardcode; convert to reflectance before any index; a unit test feeds one pre-2022 and one post-2022 synthetic scene with the same true reflectance and requires identical NDVI. If the chosen collection is already harmonized (GEE's `S2_SR_HARMONIZED`), do not correct twice; the test asserts which path is taken per item. |
| Cloud and shadow | Mask with the SCL band (drop 3, 8, 9, 10, 11; keep 4, 5, 6; treat 7 with care), then require a minimum share of valid pixels per observation per polygon, recorded per date. Observations under the threshold are dropped, not filled. |
| Seasonal vegetation swing | Two complementary treatments: compare each observation with the same calendar window in earlier years (same-season differencing), and fit a seasonal model (harmonic terms) with a step term, so a break is a drop that the season cannot explain. Report both. |
| Radar speckle and terrain | Use terrain-corrected backscatter (RTC gamma0 if the platform has it; otherwise GRD with a stated terrain correction), average over the polygon rather than filter pixels, work in dB, compare VV and VH separately and as a ratio, and keep the orbit direction fixed per site. |
| Misregistration and polygon edges | Buffer analysis polygons inward by one pixel (10 m) and keep the control ring at least 20 m away from the polygon edge. |
| Thresholds "chosen because they looked right" | Thresholds are set on the control parcels (the false-positive rate they give), stated before the site run, and reported with a sensitivity band. |
| Imagery as the only evidence | NAIP is the visual check for each detected break, with the NAIP year and date recorded. A break that NAIP contradicts is reported as a contradiction. |

## 6. Methods (Step 0f), as far as the brief reached

Per site:
1. **Analysis polygon.** The parcel polygon (or the union of parcels) from the source record, buffered inward 10 m. For address-level sites, the parcel that contains the address. Town- or county-level sites are listed as not analyzable and get no polygon.
2. **Local control ring.** A ring from 100 m to 500 m outside the parcel, minus any other parcel in the site table, minus water and existing developed land (NLCD classes 21 to 24 in the pre-clearing year). The ring absorbs weather, season and sensor effects that the site shares with its surroundings.
3. **Sentinel-2 series (2017 on):** per observation, the polygon and ring medians of NDVI = (B8 - B4) / (B8 + B4) and BSI = ((B11 + B4) - (B8 + B2)) / ((B11 + B4) + (B8 + B2)), on reflectance after the offset step, after SCL masking, with the valid-pixel share.
4. **Sentinel-1 series:** polygon and ring medians of VV and VH backscatter in dB, and VV/VH, per orbit direction. [The brief cut off here: "and VV/VH".]
5. **Break detection, contrast, outputs, tests and README spec:** not in the text I received. My default, pending the rest of the brief: a step-change search on the site-minus-ring difference series with the seasonal model from Section 5; the reported quantity is the break date with its uncertainty window, the size of the drop in NDVI and rise in BSI, and the NAIP check.

## 7. What a "yes" would let me start (Step 1)

1. Add the imagery dependencies to a `requirements.txt` for this project and install them into the existing venv.
2. Tests first: offset harmonization, SCL masking, NDVI and BSI on known arrays, ring construction, same-season differencing and the seasonal step model on synthetic series, each shown to fail before the code exists.
3. Build the site table from the primary records in Section 2 and the NC OneMap parcels (parcel geometry only for `parcel` and `address` confidence), and commit the table with its sources.
4. Run the positive and negative controls before any announced site.

## Sources read for this memo

Listed in the sections above with the date read. Searches and pages that failed to open are listed in Section 2 under "Blocked".
