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

## 2. Site table (Step 0b draft; finalized in Step 1 on 2026-12-03)

The final table is `data/sites.csv`, 54 rows, written by `src/build_sites.py` from two inputs: the Step 0 draft `data/sites_draft.csv` (28 North Carolina rows, unchanged) and `data/sites_out_of_state.csv` (26 control and watch rows for South Carolina, Virginia and Georgia, hand-written from the logs in `docs/site_search_2026-12-03/`). The build script adds the controlled columns (`state`, `status`, `role`, `status_detail`, `permit_date`, `construction_by_date`, `operational_date`), applies the Catawba parcel findings of 2026-12-03, and removes individuals' names that the draft had copied from rezoning records (company names stay). It refuses to write the table if `src/sites_check.py` reports a problem. The checks and their failure controls are in `tests/test_sites.py` (34 tests); see the README for what each check catches and the mutation record.

Rules applied to every row: `source_url` is a county, city, town, state, court or SEC record, a county permit portal, or a developer's own page, that was opened and read; news is a lead only; dates are left blank where the record is silent and carry only the precision the record gives (YYYY, YYYY-MM or YYYY-MM-DD); `mw_stated` is blank unless a primary record states it; no date is estimated. No geometry has been built yet (the `geometry_used` column says what will be built, from NC OneMap parcels or the named county parcel layer).

**Date columns and what they mean.** `groundbreaking_date` is a record that construction began on that date (minutes, a developer's own construction update, or a release). `permit_date` is a dated lower bound: the issue date of a land-disturbance permit or state construction-stormwater coverage, the approval date of an early-grading plan, or the date a grading bond was applied for (the Loudoun LandMARC portal shows the application date and the bond's status, not an issue date), each a county or state record that precedes clearing. `construction_by_date` is a dated upper bound: a record that construction was under way by that date. `operational_date` is the first certificate of occupancy, finaled new-construction permit, or a developer statement that the site is open. Section 7 says how each is scored.

**Counts.**

| | NC | SC | VA | GA | Total |
|---|---|---|---|---|---|
| rows | 28 | 5 | 13 | 8 | 54 |
| positive_control | 3 | 2 | 9 | 2 | 16 |
| negative_control | 4 | 0 | 0 | 0 | 4 |
| announced | 7 | 0 | 0 | 0 | 7 |
| watch | 3 | 3 | 3 | 5 | 14 |
| not_analyzable | 11 | 0 | 1 | 1 | 13 |

Location confidence: 29 parcel, 14 address, 9 town, 2 county. Analyzable (parcel or address): 41 rows; not analyzable: 13.

**Positive controls (16).** The scoring rule for each date type is in Section 7. The table below says which rule each control falls under, because the date-error statistic (median error no more than 45 days) can only be computed from day-precision start dates, and there are four of those.

| site_id | State, county | Construction date on record | Date type for scoring | Operational record | Known weakness |
|---|---|---|---|---|---|
| amazon_richmond | NC, Richmond | groundbreaking 2025-10-30; "over 300 acres have been cleared" by 2025-11-04 (county minutes) | day | none yet | none; the strongest control |
| microsoft_boyd_farms | NC, Catawba | construction "began April 1, 2024" (Microsoft construction update) | day | none yet | start date is the developer's statement, not a permit |
| microsoft_lyle_creek | NC, Catawba | construction "began in March 2024" (Microsoft construction update) | month | none yet | month precision; same source type |
| dcblox_greenville | SC, Greenville | groundbreaking 2021-04-01 (developer release); stormwater coverage 2021-02-04 (via EPA ECHO) | day | open 2022-01-04 (developer release) | small footprint (6 to 8.5 acres); address, not parcel |
| dcblox_north_augusta | SC, Aiken | stormwater coverage issued 2025-05-15 (via EPA ECHO) | permit lower bound | none | lower bound only; small footprint; address, not parcel |
| iron_mountain_manassas_va2 | VA, Prince William | construction 'underway' per the developer release of 2020-01-03, as copied by county economic development | construction_by upper bound | none in the table (developer page lists it as operational) | upper bound only; address, not parcel |
| microsoft_compass_creek_leesburg | VA, Loudoun | early grading plan approved 2019-12-03; grading bond applied 2019-12-09 (LandMARC) | permit lower bound | first permit finaled 2021-10-22 | 311 acre parcel is much larger than the pads; phased 2019 to 2024 |
| microsoft_arcola_business_park | VA, Loudoun | grading bond applied 2021-04-30 (LandMARC) | permit lower bound | CO 2024-01-31 | none beyond the lower-bound date |
| waterside_north_sterling | VA, Loudoun | grading bond applied 2019-03-13 (LandMARC) | permit lower bound | finaled 2020-11-05 | several grading bond applications 2019 to 2020; developer not on county cards |
| project_nova_sdc_ashburn | VA, Loudoun | grading bond applied 2020-01-23 (LandMARC) | permit lower bound | finaled 2021-04-02 | developer not on county cards |
| loudoun_gateway_amazon_iad214 | VA, Loudoun | grading bond applied 2022-08-22 (LandMARC) | permit lower bound | CO 2024-10-25 | none beyond the lower-bound date |
| aligned_iad03_sterling | VA, Loudoun | grading bond applied 2022-05-17 (LandMARC); announced 2022-07-26 (developer release dateline) | permit lower bound | finaled 2024-05-16 | 10 acre campus; rezoning completed after the permit |
| true_north_compass_leesburg | VA, Loudoun | construction began 2019-05-14 (developer release); land disturbance permit 2019-04-02 (LandMARC) | day (and permit lower bound) | CO of a later building, 2026-07-20 | the release says pad preparation preceded the start date; the 2019 building's own permit record was not found |
| quarry_commerce_center_chantilly | VA, Loudoun | grading bond applied 2018-02-07 (LandMARC) | permit lower bound | finaled 2019-01-02 | prior MR-HI zoning suggests quarry land; a bare site gives no vegetation-loss break |
| switch_douglas_the_keep | GA, Douglas | 'began construction in the fourth quarter of 2017' (Switch 10-K), recorded as under construction by 2017-12-31, the last day of that quarter | construction_by upper bound | first data center opened Q1 2020 (10-K), recorded as 2020 | upper bound only; year-level operational date |
| meta_newton_stanton_springs | GA, Newton | '2018 Broke ground' (developer info sheet, year only) | year | operating per developer info sheet, no date | year precision only; address, not parcel |

Josh's Step 0 review asked for 8 to 12 out-of-state controls; the table has 13 (2 SC, 9 VA, 2 GA), of which the eight Loudoun County rows are the only ones with both a dated county lower bound and a dated completion record. No record for any control states the land cover before clearing; where the prior zoning hints at it (Quarry Commerce Center) the note says so.

**Negative controls (4, all NC).** Sites with no approval on record: newhill_apex (Wake; pending per the town, withdrawn per news), tarboro_netzero (Edgecombe; SUP denied 2025-09-08, the one final denial on record), ironspur_forsyth (Forsyth; Planning Board recommended denial 2026-06-11; the commissioners' denial is news only, so its controlled status is rezoning pending), tract_mooresville (Iredell; never heard by the Town Board; the withdrawal is news only, so its controlled status is unknown). Their parcels or addresses come from the record; two (Tarboro, Ironspur) still need the parcel fixed from the docket map or packet site plan before the polygon is built. The random-parcel controls of Section 3 are drawn at build time, not stored in this table.

**Watch sites (14).** Sites with a parcel or address from a record but no usable construction date, or a date outside the window, or a reason they cannot score as a positive control: natelli_vance, enovum_nc1_madison (conversion of an existing plant), core_scientific_marble (existing mill, operating since 2018) in NC; google_dorchester_st_george, google_dorchester_ridgeville and qts_york_rock_hill in SC (under construction, upper-bound dates only, no completion); ntt_gainesville_i66_rt29 (rezoned 2021-12-07, opening 2027), amazon_icsp_arcola (graded 2015 to 2016, before the Sentinel-2 window; infill since) and vantage_va2_sterling (redevelopment of a built business park) in VA; dcblox_rockdale_atlanta_east, microsoft_douglas_fty01, microsoft_fulton_atl06_east_point, dcblox_douglas_atlanta_west and flexential_douglas_douglasville_1 in GA. They get time series and a yes/no/uncertain call, but they do not enter the detection-rate or false-alarm denominators.

**Announced sites (7, all NC).** ecotip_chatham, project_delta_stokes, powerhouse_charlotte, compass_statesville, digitalrealty_moores_chapel, edged_long_ferry_rowan, flexential_salisbury: rezoned or contested, parcel-level, no construction record. These are the sites the project question is about.

**Not analyzable (13).** Town- or county-level locations, or no primary record: kingsboro_netzero, raleigh_ax0926, enovum_nc2_nc3_yadkin, impactdata_greensboro, dcblox_highpoint, apple_maiden, digipowerx_hildebran, microsoft_person, google_lenoir, meta_forest_city, digitalrealty_clt16 in NC; meta_henrico_white_oak in VA (town; groundbreaking 2017 but no parcel record opened, Henrico hosts returned 403); microsoft_fulton_cco06_palmetto in GA. They stay in the table so the map can show them by status, with no imagery analysis.

### Step 0 draft notes, kept for the record

The draft `data/sites_draft.csv` (28 rows) was built on 2026-12-02 from four primary-source searches whose full logs, with quotes, blocked URLs and every query run, are in `docs/site_search_2026-12-02/` (`east.md`, `triad.md`, `catawba_west.md`, `charlotte.md`). The Catawba gap named in Step 0 (the two Microsoft sites had the best construction-start dates after Amazon but no parcel) was closed on 2026-12-03 from the NC OneMap parcel layer, the Catawba County Basemap layer, the Maiden road-closure resolutions and the Conover rezoning ordinance (log: `docs/site_search_2026-12-03/catawba_parcels.md`).

**What no primary record gave.** MW figures for any announced site except Flexential (55 MW, developer Q&A on the city site), Core Scientific (contracted power in its 10-K), Enovum NC-1 (SEC filings) and Eco TIP West (developer's complaint). The county-level MW figures in the December 2025 listing data (for example 480 MW Rowan, 18 MW Chatham, 500 MW Statesville) were not found in any record opened. No NCUC large-load report naming a site could be opened (starw1.ncuc.gov returned 403 to every request).

**Blocked sources** (full lists in each log and in Section 9): charlottenc.gov (Akamai interstitial on every page), statesvillenc.net (403), chathamcountync.gov (403), personcountync.gov (403), greensboro-nc.gov documents (403), starw1.ncuc.gov (403), rockinghamcountync.gov item 55167 (403), raleighnc.gov annexation updates (403), and several agenda packets over the fetch size limit (Tarboro Aug 18, 2025; Guilford Aug 12, 2026; Rutherford; Catawba Dec 15, 2025). None were bypassed. Searches not run because the budget ran out are listed at the end of each log.

**Known gaps in the search itself.** Cabarrus, Gaston, Lincoln and Union counties were only partly swept; Charlotte petitions 2025-082 and 2026-022 and the 2026 American Tower petition were not identified; Davidson, Randolph, Alamance and Surry turned up ordinances and moratoria but no sites in a county record. Out of state, the search covered Loudoun and Prince William counties in Virginia, Greenville, Aiken, Dorchester, Berkeley and York counties in South Carolina, and Douglas, Newton, Rockdale and Fulton counties in Georgia; Henrico (VA), Dorchester (SC) and several Georgia county sites returned 403. The table is a starting set, not a census of data-center sites in any of the four states.

## 3. Controls (Step 0c)

**Positive controls (does the method see real clearing at the right time?)**
- Operating or under-construction data centers whose construction date comes from a public record (permit, rezoning plus groundbreaking in minutes, or a developer or utility filing). Candidates are listed in the site table with status `operating` or `under construction` and a sourced date. Only sites cleared in 2017 or later can be used, because Sentinel-2 L2A over the US starts then (see Section 4). The original Apple Maiden, Google Lenoir and Meta Forest City campuses (2007 to 2012) are too early; their post-2017 expansion buildings are the useful cases if a dated record exists.
- Pass condition, stated in advance: the detected break date falls within the window between the earliest sourced construction-start record and the earliest sourced "operational" record. A detection outside that window counts as a miss, not as a "nearby" hit. The numeric pass rules are in Section 7.
- Added after the Step 0 review (2026-12-03): North Carolina alone gives one strong positive control (Amazon Richmond), which cannot give a detection rate. The brief asked for 8 to 12 operating hyperscale sites in Virginia, South Carolina and Georgia whose construction or groundbreaking dates come from primary records (county permits, minutes, developer filings) and whose location is parcel- or address-level. Those states were chosen for similar climate and land cover; nothing outside the Southeast is used. The final table (Section 2) has 13 such controls: 2 in South Carolina, 9 in Virginia (8 of them Loudoun County parcels with dated grading bonds or land-disturbance permits and dated completion records from the county's LandMARC permit portal) and 2 in Georgia. Five of the 13 rest on an upper bound, a year, or a lower bound with no completion record, and Section 2 names each weakness. The search logs are in `docs/site_search_2026-12-03/` (three Virginia rounds, two South Carolina rounds, one Georgia round).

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

## 6. Methods (Step 0f)

The first draft of this memo received the brief only as far as "and VV/VH". The rest arrived on 2026-12-03 and is folded in below.

Per site:
1. **Analysis polygon.** The parcel polygon (or the union of parcels) from the source record, buffered inward 10 m. For address-level sites, the parcel that contains the address. Town- or county-level sites are listed as not analyzable and get no polygon.
2. **Local control ring.** A ring from 100 m to 500 m outside the parcel, minus any other parcel in the site table, minus water and existing developed land (NLCD classes 21 to 24 in the pre-clearing year). The ring absorbs weather, season and sensor effects that the site shares with its surroundings.
3. **Sentinel-2 series (2017 on):** per observation, the polygon and ring medians of NDVI = (B8 - B4) / (B8 + B4) and BSI = ((B11 + B4) - (B8 + B2)) / ((B11 + B4) + (B8 + B2)), on reflectance after the offset step, after SCL masking, with the valid-pixel share.
4. **Sentinel-1 series:** polygon and ring medians of VV and VH backscatter in dB, and the VV/VH ratio (VV minus VH in dB), per orbit direction, from the RTC collection.
5. **Series used for detection.** For each index, the site median minus the ring median per observation. The subtraction removes what the site shares with its surroundings (season, weather, sensor drift, the 2022 offset if it were ever misapplied to both). Observations with under 50 percent valid pixels in either polygon are dropped and counted.

### Break detection: a single step in a seasonal regression

**What is estimated.** For each site-minus-ring series, a model with a constant, two harmonic pairs (annual and semi-annual) and one step term at a candidate date, fitted by least squares. The candidate break date is searched over every observation date with at least eight observations on each side. The chosen date is the one with the smallest residual sum of squares; the step coefficient is the size of the change.

**Uncertainty window.** The window is the span of candidate dates whose residual sum of squares is within the 95 percent band of the minimum under an F test with one restriction (the standard single-break confidence set), widened to the nearest valid observation on each side so that a cloud gap shows up as a wider window rather than a false precision. The window is reported as two dates.

**Decision.** `cleared: yes` if the step in NDVI is a drop larger than the threshold and the step in BSI is a rise larger than its threshold, both with windows that overlap; `cleared: no` if no index passes its threshold; `cleared: uncertain` otherwise (one index passes, or the windows do not overlap, or fewer than 20 valid observations in the series). The Sentinel-1 series (VV, VH) are run the same way and reported as agreeing, disagreeing or no data; they do not change the decision because the SAR response to clearing (a drop in VH from lost canopy, a rise or fall in VV depending on roughness) is less consistent than the optical one, and the 2022 to 2026 Sentinel-1 gap thins the series. Thresholds are set on the calibration half of the random parcels before any site is run (Section 7).

**Why this and not BFAST or CCDC.** The question is one dated event per polygon, not a per-pixel history of many breaks over a continent. BFAST (R) fits iterated multiple breaks to a regular time series and would need R plus interpolation to a regular grid, which fills cloud gaps with invented values; CCDC is a per-pixel, multi-band, multi-break method built for the Landsat archive and is far heavier than the problem needs. A single-step seasonal regression on the polygon series has four properties that matter here: it works on irregular dates, every piece of it can be unit-tested on synthetic series and shown to fail, the break date comes with a stated confidence set, and the result can be read off a plot. Its known weakness, stated: it finds exactly one break, so a site cleared in two phases reports the larger phase, and a site that was logged and then built reports the earlier of the two if it is larger. The NAIP check is the guard for that case.

### Cleared area from a post-clearing classification

For each `yes` or `uncertain` site: a pre-break composite (median of the last full growing season, May to September, before the window) and a post-break composite (median of the first full growing season after the window), both from masked Sentinel-2. A pixel is classed as cleared if its NDVI change is a drop beyond the pixel threshold and its BSI change is a rise beyond the pixel threshold; groups smaller than nine pixels (0.09 ha) are removed. Cleared area is the count of cleared pixels inside the analysis polygon times 0.01 ha. The pixel thresholds are set on the same calibration parcels as the series thresholds. The area is compared with the area digitized by hand from the first NAIP flight after the break (Section 7). No sample-based area adjustment is made, because the reference is one hand-digitized polygon per site, not a probability sample; the README says so.

## 7. Validation plan (Step g), written before any result

These numbers are fixed now and will not be changed after results are seen. If results miss them, the README says so.

**Correct detection on a positive control.** All of: the site is reported `cleared: yes`; the estimated break date is within 92 days (three months) of the sourced construction-start or groundbreaking date; and, where a NAIP flight exists within 18 months after that date, the cleared area is within 25 percent of the area digitized from that NAIP image. A site reported `uncertain` counts as a miss. A site with no post-clearing NAIP within 18 months is scored on the date rule only, and the README says which sites those are.

Date precision, because the records differ: where the record gives a day (Amazon Richmond, Microsoft Boyd Farms, DC BLOX Greenville, True North), the 92-day rule applies as written and the site enters the date-error table. Where the record gives only a month (Microsoft Lyle Creek, March 2024), the 92 days run from the first and last day of that month. Where the record gives only a year (Meta Stanton Springs, 2018) or only a bound, a date by which construction was under way (Iron Mountain VA-2 by 2020-01-03; Switch by 2017-12-31, the end of the quarter its 10-K names), the detection counts if the break date falls inside that year, or inside the 12 months before the bound, plus 92 days on each side; these sites do not enter the date-error table. Where the only date is a land-disturbance permit issue date, a grading bond application date, an early-grading plan approval or a stormwater coverage issue date (DC BLOX North Augusta, 2025-05-15; the seven Loudoun County controls other than True North), a lower bound, the detection counts if the break date falls between 30 days before the permit date and the earlier of the operational date or 12 months after the permit date. The README lists which rule each site was scored under.

**False alarm on a negative control.** The site is reported `cleared: yes`. Negative controls are the withdrawn or denied North Carolina sites (Tract Mooresville, New Hill Apex, Tarboro NetZero, Iron Spur Forsyth if its parcels can be fixed) and the random matched parcels. An `uncertain` on a negative control is not a false alarm but is counted and reported.

**Targets.**

| Quantity | Target | Reason for the number |
|---|---|---|
| Detection rate on positive controls | at least 80 percent | with 10 to 13 positives, one or two misses from cloud gaps or phased clearing are expected; more than that means the method is not usable |
| False-alarm rate on negative controls | at most 10 percent | farm rotation and timber harvest are common in these counties; a method that flags more than one parcel in ten is not separating construction from land use |
| Date error, where a groundbreaking date exists | median absolute error at most 45 days; at most 92 days for 80 percent of detected positives | the Sentinel-2 revisit is 5 days but winter cloud gaps of 4 to 8 weeks are usual in the Carolinas |
| Area error, where NAIP exists | within 25 percent for at least two thirds of scored positives | NAIP hand digitizing and 10 m pixels each carry edge error |

**Decisions of 2026-12-04 on how the targets are reported (no threshold changed).** The date-error row is reported on the four day-precision controls only (Amazon Richmond, Microsoft Boyd Farms, DC BLOX Greenville, True North) and labelled indicative, n = 4. Quarry Commerce Center is scored under its rule but reported separately and left out of the headline detection rate, because its prior zoning suggests it may have had no vegetation to clear. The Loudoun permit-portal status dates count as lower bounds under the rule above.

**Threshold setting, to keep the test honest.** The random parcels are split in two by a fixed random seed recorded in the repo: a calibration half and an evaluation half. The series thresholds (minimum NDVI drop, minimum BSI rise) are set as the 95th percentile of the step sizes found on the calibration half, and the pixel thresholds the same way. Thresholds are then frozen and written to a file in the repo before any positive control or announced site is run. The false-alarm rate is reported on the evaluation half plus the withdrawn sites, never on the calibration half. A sensitivity band (thresholds at the 90th and 97.5th percentiles) is reported alongside, and if the detection or false-alarm result flips inside that band the README calls the result fragile.

**What a result means.** Meeting all targets would mean that free imagery can date clearing at these sites to within about a season. Missing the detection target would mean the method is not reliable enough to use on the announced sites, and the announced-site results would be reported as exploratory only. A `yes` on an announced site is a cleared parcel, not a data center; the README states that limit.

## 8. Sizes, run time and licences (Step h)

**Download budget.** The brief caps downloads at 2 GB without a further OK. The estimate below says the full plan exceeds that, so the Step 1 summary asks before any imagery is read.

Assumptions, each stated so it can be corrected: analysis window = parcel bounding box plus 500 m on each side; parcel area 50 to 650 acres, so the window is 2.5 to 7 km2 or 25,000 to 70,000 pixels at 10 m; Sentinel-2 bands read = B2, B4, B8 at 10 m plus B11 and SCL at 20 m, about 7 bytes per 10 m pixel per observation before compression; Sentinel-2 items 2017 to 2026 after an item-level cloud filter (under 80 percent) = roughly 450 to 850 per site (tile overlap doubles the count for some sites); Sentinel-1 RTC VV and VH as float32 = 8 bytes per pixel, roughly 300 to 600 observations per site over the same years with the 2022 to 2026 gap.

| Item | Per site | Count | Total |
|---|---|---|---|
| Sentinel-2 window reads | 80 to 400 MB | about 30 analyzable sites and controls | 2.4 to 12 GB |
| Sentinel-1 RTC window reads | 60 to 320 MB | same 30 | 1.8 to 10 GB |
| Random matched parcels, Sentinel-2 only, B4, B8, SCL, no ring | 10 to 40 MB | 10 per site, about 300 | 3 to 12 GB |
| NAIP chips, 4 bands at native resolution, 1 km square, before and after | 4 to 12 MB per pair | about 40 pairs | 0.2 to 0.5 GB |
| NC OneMap parcels, per-county zip files (S3 index read 2026-12-03: Edgecombe 12 MB, Cherokee 20 MB, Burke 29 MB, Caldwell 32 MB, Chatham 33 MB, Catawba 56 MB, Forsyth 64 MB; the index listing was truncated at 1,000 keys so the other counties were not seen, and a statewide file was not seen) | 12 to 65 MB | about 15 NC counties | about 0.3 to 0.8 GB |
| Annual NLCD, NC clip for one or two years | under 100 MB | 2 | under 0.2 GB |

Total: roughly 9 to 36 GB of transient reads, of which nothing but the derived series, thresholds, chips and tables (well under 100 MB) is kept. These are COG range reads over HTTPS, not file downloads, but they are bytes pulled over the network and the cap is read as applying to them. Ways to cut, for the Step 1 decision: 5 random parcels per site instead of 10 (halves the largest line), a 300 m ring instead of 500 m (about 40 percent less per site), Sentinel-1 only for sites whose Sentinel-2 series has a gap longer than 60 days near the expected date, and a hard per-site cap with the run stopping and reporting if it is reached. The first site run will measure the real bytes and the memo will be corrected to the measurement.

**Decision of 2026-12-04 on the budget.** Transient streamed reads are allowed up to 40 GB in total. (Raised to 46 GB at 20:35 for the reruns of Section 10, item 18; the final measured table is below, and the 18:11 table is kept under it for the record.) Stored data (cache plus outputs) stays under 5 GB, and each site's cache is cleared when that site finishes. Reads are windowed to each site's analysis polygon plus its control ring. For positive and negative controls the time window is 18 months before to 12 months after the event date (or the bound date); for North Carolina announced and watch sites, monthly composites from 2017 to the present. The bytes actually read and stored are measured per site and recorded in the table below the run (filled in at Step 2).

**Measured on 2026-12-04 at 21:20, after the reruns of Section 10 item 18, from the 101 manifests in `outputs/series/` plus `outputs/chips/manifest.json`, by `src/budget_report.py` (which prints this table).** Each series manifest's `bytes_total` is the bytes this process received during the site's reads where macOS `nettop` could see the process (86 manifests), the machine's received bytes otherwise (10 manifests, labelled machine-wide and upper bounds; nine finished before the reruns while up to four runners shared the machine, and true_north_compass_leesburg's rerun fell back to the machine-wide count); four manifests record no reads (two random parcels with empty rings and two whose series were never started). Bytes read by runs that were later replaced with `--force` are carried in each manifest's `bytes_prior_runs` and counted.

| Measured | Value |
|---|---|
| Finished series, 14 positive controls (Sentinel-2 every gated day plus Sentinel-1) | 14.67 GB |
| Finished series, 2 negative controls (newhill_apex, tract_mooresville) | 1.02 GB |
| Finished series, 7 announced North Carolina sites (monthly) | 3.87 GB |
| Finished series, 13 watch sites (monthly) | 6.11 GB |
| Finished series, 60 random parcels (monthly, Sentinel-2 only) | 6.53 GB |
| Area-step composites (one calibration parcel before the stop; Section 10, item 15) | 0.05 GB |
| Failed or incomplete runs | none remain: the seven of item 14 were reread (item 19); their earlier bytes are in the next row |
| Earlier attempts at sites later rerun with `--force` (carried in `bytes_prior_runs`, including the 5.19 GB of the runs that stopped at 18:04) | 5.41 GB |
| First-pass series read before the one-tile rule, replaced, bytes kept (Section 10, items 8 and 10) | 4.66 GB |
| NAIP chips for Step 5 (`outputs/chips/manifest.json`, including 0.33 GB of per-date chips later superseded by per-year mosaics and kept in the count) | 0.59 GB |
| All streamed reads, the total the runner's stop enforces | 42.90 GB of the 46 GB allowed; the 45.5 GB stop was not reached |
| Not counted: four partial reads lost when processes were restarted at 14:50 (Section 10, item 13) | a few hundred MB at most, unmeasured |
| Peak stored (nothing is cached) | `outputs/series` 5.4 MB (series CSVs and manifests), `outputs/results` 0.5 MB, `outputs/chips` 8 MB, `outputs/figures` 15 MB, `data/raw/parcels` 13 MB (ignored by git); well under 5 GB |

Earlier measurement, kept for the record. Measured on 2026-12-04 at 18:11 from the 101 manifests in `outputs/series/` by `src/budget_report.py` (which prints this table). Each manifest's `bytes_total` is the bytes this process received during the site's reads where macOS `nettop` could see the process (81 manifests), and the machine's received bytes otherwise (16 manifests, labelled machine-wide: nine of the 89 finished series, six of the seven stopped runs and the one composite read; they date from the period when up to four runners shared the machine, are upper bounds, and run roughly double a per-site content estimate). The per-sensor subtotals inside the manifests were measured machine-wide for every read, so with four runners in parallel they count each other's traffic several times over; they are not reported as gigabytes read.

| Measured | Value |
|---|---|
| Finished series, 11 positive controls (Sentinel-2 every gated day plus Sentinel-1) | 12.34 GB |
| Finished series, 1 negative control (newhill_apex) | 0.92 GB |
| Finished series, 7 announced North Carolina sites (monthly) | 3.87 GB |
| Finished series, 11 watch sites (monthly) | 5.44 GB |
| Finished series, 59 random parcels (monthly, Sentinel-2 only) | 5.81 GB |
| Area-step composites (one calibration parcel before the stop; Section 10, item 15) | 0.05 GB |
| Failed or incomplete runs, bytes read before they stopped (7 sites: amazon_icsp_arcola, microsoft_lyle_creek, quarry_commerce_center_chantilly, tract_mooresville, tract_mooresville_r2, true_north_compass_leesburg, and 14 KB for vantage_va2_sterling) | 5.19 GB |
| Earlier attempts at sites later rerun with `--force` (carried in `bytes_prior_runs`) | 0.23 GB |
| First-pass series read before the one-tile rule, replaced, bytes kept (Section 10, items 8 and 10) | 4.66 GB |
| All streamed reads, the total the runner's stop enforces | 38.50 GB of the 40 GB allowed; the 38.5 GB stop was reached at 18:04 inside microsoft_lyle_creek |
| Not counted: four partial reads lost when processes were restarted at 14:50 (Section 10, item 13) | a few hundred MB at most, unmeasured |
| Sentinel-2 and Sentinel-1 bytes separately | not separable from the per-process totals; see the note above |
| Peak stored (nothing is cached) | `outputs/series` 4.6 MB (series CSVs and manifests), `outputs/results` 0.14 MB, `outputs/composites` 0, `data/raw/parcels` 13.3 MB (parcel geometry, ignored by git); well under 5 GB |

**Read plan for Step 2, written on 2026-12-04 before any site was run.** A probe read of one 2.1 km window on 2026-12-04 measured one Sentinel-2 observation at about 6.1 MB for the four bands (B02, B04, B08, B11) at 10 m, 0.12 MB for the SCL band alone, 3.6 MB for one Sentinel-1 RTC observation (VV and VH) and 0.09 MB for one land-cover read, at about five seconds per Sentinel-2 day. At those costs, reading every scene from 2017 to the present for every site would exceed 40 GB, so the plan is:

1. **SCL gate first.** For each solar day the SCL band is read alone; the four reflectance bands are read only if at least half of the site pixels and half of the ring pixels are valid (SCL classes 4, 5, 6, 7). Days that fail the gate are counted but cost about 2 percent of a full read.
2. **Controls (positive and negative): every gated day** from 18 months before to 12 months after the event or bound date, plus Sentinel-1 RTC for the one orbit direction with more observations in that window (the two directions see the ground at different angles, so one direction gives a cleaner series than both mixed). Estimated 0.45 GB of Sentinel-2 and 0.27 GB of Sentinel-1 per control.
3. **Announced and watch sites: monthly clearest day**, 2017 to the present. Per calendar month the days are ordered by item cloud cover and read in that order until one passes the gate, trying at most three. No Sentinel-1 for these sites. Estimated 0.7 GB per site.
4. **Random matched parcels: 4 per control site** instead of the 10 in Section 3, monthly clearest day within the control site's window, Sentinel-2 only. Estimated 0.15 GB per parcel.
5. **Run order:** controls, then random parcels, then North Carolina announced and watch sites, then out-of-state watch sites with whatever budget remains. A running total of bytes received is kept in `outputs/series/budget.json` and the runner stops before starting a new site once the total reaches 38.5 GB (40 GB less 1.5 GB, more than any site has cost), and from 2026-12-04 14:40 also checks the running total every ten observations inside a site and stops the site with an `incomplete` status if it is reached. (Until 14:40 the stop was written as 38 GiB, which is 40.8 GB, above the ceiling; the total never came near either figure before the change.)
6. **Nothing is cached.** Each window is read once into memory and reduced to the polygon medians; only the per-observation CSV rows and a manifest per site are written. Stored data is therefore the series and manifests (a few MB in total), far under the 5 GB limit.
7. **Land cover for the ring** comes from Impact Observatory's annual 10 m map on the Planetary Computer (`io-lulc-annual-v02`, CC-BY-4.0, years 2017 to 2023) instead of NLCD: same catalog, same 10 m grid, same windowed reads, no separate download. The ring drops no-data, water, built, snow and cloud classes in the year before the event (2017 for sites with no event; years after 2023 use 2023). This is a deviation from Section 6, item 2.
8. **One tile per day where one tile is enough.** Sentinel-2 is delivered in overlapping 100 km MGRS tiles, and a small window often sits inside two tiles of the same pass. From 2026-12-04 13:39 the reader keeps only the least cloudy tile when more than one tile covers the whole window on its own (adjacent tiles carry the same acquisition in their overlap); when no single tile covers the window every tile is read and mosaicked as before. The item ids written to each series row name the tile actually read. Added after four controls and the Georgia and South Carolina random parcels had been read the old way, to keep the North Carolina announced and watch sites inside the 40 GB ceiling; the list of sites read before the rule is in Section 10, item 8.

Bytes are measured as the machine's received network bytes between the start and end of each read (psutil, BSD-3-Clause), which counts anything else the machine receives at the same time, so the figures are upper bounds. The per-site figures go into the manifests and the totals into the table above.

**Run time (estimate, to be measured on the first site).** One site is 500 to 1,500 HTTP range reads per sensor; at 5 to 10 reads per second that is 2 to 5 minutes per sensor per site on a laptop, so about 2 to 5 hours for 30 sites and both sensors, plus 1 to 3 hours for 300 random parcels. The break search is seconds per site. Everything is cached to disk after the first read so re-runs are minutes.

**Storage in the repo.** Derived series as CSV (under 10 MB), thresholds and seeds as JSON, chips as PNG (NAIP is public domain, so chips can be committed if small; see below), plots as PNG or SVG. `data/raw/` is ignored by git and holds the parcel file, NLCD clip and any cached windows.

**Licences, as read on 2026-12-03.**

| Item | Licence as read | Where read | What it requires |
|---|---|---|---|
| Sentinel-1 and Sentinel-2 data | "free, full and open access"; use for reproduction, distribution, adaptation and combination is granted; modified data must carry the notice "Contains modified Copernicus Sentinel data [Year]" | Legal notice on the use of Copernicus Sentinel Data and Service Information (European Commission PDF, sentinels.copernicus.eu, read in full) | The notice on every figure and in the README |
| Sentinel-1 RTC (Planetary Computer derived product) | STAC collection `license` field: CC-BY-4.0; providers: Catalyst (processor), Microsoft (host, licensor) | planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc | Attribution to Microsoft and Catalyst alongside the Copernicus notice |
| Sentinel-2 L2A and Sentinel-1 GRD on the Planetary Computer | STAC `license` field reads "proprietary" with a link to the ESA Sentinel terms; ESA is listed as licensor | the two collection records | The Copernicus notice above governs |
| NAIP | STAC `license` field "proprietary" on both catalogs; Earth Search's licence link is titled "Public Domain" and points to fsa.usda.gov policies; USDA FSA is the licensor | planetarycomputer and earth-search collection records | Credit "USDA FSA NAIP [year]"; chips may be stored in the repo if small |
| NC OneMap statewide parcels | "free and unrestricted use policy" | nconemap.gov/pages/terms (read 2026-12-02) | Owner names are not written into the repo (project rule, not a licence term) |
| Annual NLCD | no licence line on the MRLC page; USGS products are normally public domain; not verified on the page | mrlc.gov (read 2026-12-02) | Cite the product and year |
| Out-of-state parcel geometry | to be read per county from the logs in `docs/site_search_2026-12-03/` before any download | county pages | Stated per county in the site table notes |
| Python packages to add | pystac-client Apache-2.0; planetary-computer MIT; odc-stac Apache License 2.0 (pyproject in the repository; the PyPI licence field is empty); rioxarray Apache-2.0; xarray Apache-2.0; dask BSD-3-Clause; pyarrow Apache-2.0 | PyPI JSON metadata and the odc-stac repository, read 2026-12-03 | None beyond notices |

Versions seen on PyPI on 2026-12-03: pystac-client 0.9.1, planetary-computer 1.0.0, odc-stac 0.5.3, rioxarray 0.25.2, xarray 2026.12.0, dask 2026.11.0, pyarrow 26.0.1. The versions installed will be pinned in `requirements.txt` at install time.

## 9. Sources that were blocked, left as blocked

Per the Step 0 review, a 403, interstitial or login page is recorded and not worked around. The full lists with URLs are at the end of each search log. Summary by host:

| Host | What was wanted | What happened |
|---|---|---|
| charlottenc.gov rezoning pages (2023-030, 2024-144, 2025-082) and the data-center moratorium FAQ | staff analyses, site plans | Akamai interstitial, no content; the approved 2024-144 site plan was found on gis.charlottenc.gov instead |
| statesvillenc.net and its locable.com mirror | council posts and minutes for Compass ZC25-13 | HTTP 403 |
| chathamcountync.gov data-center page and documents 77129, 77422, 77424, 75562 | Eco TIP West records | HTTP 403 |
| starw1.ncuc.gov | NCUC docket search | HTTP 403 |
| personcountync.gov news and documents; personcountyedc.com minutes | Microsoft Person County | HTTP 403 |
| greensboro-nc.gov document 53636 and news 17248 | ImpactData | HTTP 403 |
| rockinghamcountync.gov pview 55167 | Enovum NC-1 | HTTP 403 |
| pub-alamance-nc.escribemeetings.com; citizenportal.ai | Alamance records | HTTP 403 |
| businesswire.com; investor.unifi.com | DC BLOX release; Unifi filing | HTTP 403 |
| ncnewsline.com, datacenterdynamics.com tag page | leads only | HTTP 403 |
| Mecklenburg County Air Quality application viewer | Digital Realty generator review | password required |
| Mecklenburg building permits (Accela); Catawba County GIS | permits; parcels | no fetchable endpoint found |
| Several agenda packets (Tarboro Aug 18 2025; Catawba Dec 15 2025; Rutherford; Guilford Aug 12 2026; local.microsoft.com NC PDF) | packets | over the fetch size limit |
| Image-only PDFs (Mooresville Sept 2025 minutes; Davidson Oct 20 2026 agenda) | minutes | no OCR; Mooresville pages were read visually |

Added from the 2026-12-03 control searches (logs in `docs/site_search_2026-12-03/`):

| Host | What was wanted | What happened |
|---|---|---|
| henrico.gov, henrico.us (releases 2017 and 2018, 2019 minutes, open-data terms); gis.henrico.us and portal.henrico.us | Meta Henrico announcement, parcels | HTTP 403; GIS hosts did not resolve |
| vedp.org; deq.virginia.gov and its govaccess mirror ("Issued Air Permits for Data Centers") | Virginia announcements; data-center air permits with addresses | HTTP 403; mirror timed out |
| eservice.pwcgov.org (BOCS agendas, SUP2023-00006); pwcgov.org FAQ Aug 2022 | Prince William approvals | HTTP 403 (the Jan 2022 FAQ on pwcva.gov was served) |
| permits.performance.gov (QTS RIC5) | federal permitting dashboard | HTTP 403 |
| web.culpepercounty.gov | Amazon Stevensburg rezoning minutes 2022-04-05 | HTTP 403 |
| dorchestercountysc.gov (every page: ordinances 2024 and 2025, data-center fact sheet, documents) | Google Dorchester FILOT ordinances with TMS numbers | HTTP 403; the biggest South Carolina gap |
| agendas.berkeleycountysc.gov; yorkcountysc.gov AgendaCenter; codelibrary.amlegal.com York ordinance table | Google Berkeley and QTS York county records | HTTP 403 |
| epd.georgia.gov narrative sip-29582; flexential.com facility page | Microsoft CCO06 and Flexential Douglasville | HTTP 403 |
| arcgis2.catawbacountync.gov iasWorld service | assessment attributes | token required |
| cms3.revize.com Maiden minutes directory | directory listing | HTTP 403 (individual minutes files opened) |
| Mecklenburg County, Virginia GIS viewer (meck.southsidegis.org) | Microsoft Boydton parcels | browser-compatibility error page only |
| archive.org availability API for a Dorchester ordinance page | an archived copy of a 403 page | the fetch tool's own permission check refused it; not retried |
| Several script-rendered pages (Conover Agenda Center, Rockdale BOC minutes folders, Rockdale GIS hub, data-henrico open data, catawbaedc.org, VGIN parcels page) | minutes and GIS | loaded without content |

Added from the third Virginia round (Loudoun County, `controls_virginia_round3.md`):

| Host | What was wanted | What happened |
|---|---|---|
| leesburgva.gov (data-center presentation document 41420 and a second Town document) | Town of Leesburg approval dates for the Microsoft Compass Creek site plan | HTTP 403; the two Town approval dates (2019-11-26, 2020-05-26) are therefore search-summary only and are not in the table |
| datacenterdynamics.com (Aligned Sterling article) | lead only | HTTP 403 |
| LandMARC backend (loudouncountyvaeg.tylerhost.net .../api/energov/search/search) | the same search results as JSON | a direct POST was refused by the session's permission layer; not retried. Every LandMARC value in the table was read from the public web interface in the browser pane, with no login |
| dhcd.virginia.gov, petersoncos.com, loudoun.gov FAQ 1800, aligneddc.com ?p=14163, vantage-dc.com location page | supporting records | HTTP 404 (not blocked; listed as not found) |

Three points of method to note, each accepted on 2026-12-04 (the ECHO dates are labelled as ECHO's copy of the state record; the Internet Archive read stands because nothing rests on it; the Loudoun portal status dates count as lower bounds). The Loudoun dates come from a county permit portal (Tyler EnerGov "LandMARC") read page by page; they are county records, but the portal shows status dates (issued, finaled, CO) rather than the permit documents, and the rows record what the portal shows. One Catawba County agenda packet (Dec 16, 2024) that returns 404 on the live site was read from an Internet Archive snapshot; it was used only to confirm that the "Project Star" sewer item names no site, and nothing in the table rests on it. The South Carolina stormwater coverage dates were read from the EPA ECHO REST service, which mirrors state-issued NPDES construction coverages (facility name, address, coordinates, issue and inspection dates); it is a federal copy of the state record, and the table labels those values as "via EPA ECHO".

Hosts that returned 404 for guessed URLs are not blocked; they are listed in the logs as not found.

## 10. Build plan as approved on 2026-12-03

Steps from the brief, with the three changes from the review:

1. Finalize the site table (NC plus Virginia, South Carolina and Georgia positive controls), with tests for required columns, valid dates and confidence values. First chase the Boyd Farms and Lyle Creek parcels from Catawba County records. Stop and summarize after this step.
2. Build the Sentinel-2 and Sentinel-1 series for every analyzable site and control, with a test that a series crossing January 2022 fails if it is not harmonized for Processing Baseline 04.00. Needs the download decision from Section 8 first.
3. Run break detection; per site report cleared yes/no/uncertain, the date with its window, cleared area, and which sensors agree.
4. Score against Section 7; put the confusion table in the README; say plainly if targets are missed.
5. NAIP before-and-after chips for every detection and every miss.
6. Outputs: statewide map by status, per-site series plots with the break marked, one before-and-after animation for the clearest case, colour-blind-readable colours.
7. README: question, data, method, validation results, limits.

Commit locally after each step; never push; blocked sources stay blocked.

### Amendments of 2026-12-04 (Step 1 approved)

1. Before step 2, a fresh session reads Section 2 and `data/sites.csv` against the search logs and lists mismatches; those are fixed and committed first.
2. Steps 2 to 4 then run under the budget rule in Section 8 and the reporting rules in Section 7. The build stops after step 4 with the detection rate, false-alarm rate, date error (indicative, n = 4) and anything that missed a target.
3. Commit locally after each step. Nothing is pushed.

### Deviations recorded at the start of Step 2 (2026-12-04)

1. Ring land cover from `io-lulc-annual-v02` instead of NLCD (Section 8, read plan, item 7).
2. Four random matched parcels per control site instead of ten (Section 8, item 4), to fit the 40 GB ceiling.
3. Sentinel-1 series built for controls only, one orbit direction (Section 8, item 2); announced and watch sites get Sentinel-2 monthly series only.
4. Out-of-state watch sites run last and may be reduced or dropped if the budget runs out; the summary will say which.
5. Five analyzable sites have no parcel geometry and get no series: tarboro_netzero (no Edgecombe parcel within 5 percent of 52.185 acres fronts Anaconda Road; the one acreage match is landlocked), ironspur_forsyth (the record names no PIN and no acreage), dcblox_north_augusta (Aiken County has no public parcel service and the city layer has no parcel at the address), google_dorchester_st_george (no Dorchester parcel or address point for 550 Sugar Hill Road) and meta_newton_stanton_springs (Newton County publishes no parcel layer). The logs are in `docs/geometry_2026-12-04/`. That leaves 14 positive controls, 2 negative controls, 7 announced and 13 watch sites with geometry. Two parcels were saved as candidates only, not accepted, for the Compass Statesville and Tarboro sites; they are not used.
6. Random matched parcels were drawn on 2026-12-04 with seed 20261204 (`data/random_parcels.json`): 4 per control site with geometry, 64 in all, from the same county layer the site came from, area within a factor of two, same dominant io-lulc class in the year before the event, at least 600 m from any site parcel and from any parcel already drawn in that state. The Greenville County layer used for the Greenville draw is labelled for GCGIA member use and answers without a token; its polygons stay out of the repo like every other parcel file.
7. Series code (`src/series_core.py`, `src/geometry.py`, `src/imagery.py`, `src/run_series.py`) and tests were committed before the full runs. The `series_core` tests were written in the same pass as the code rather than watched failing first; mutation checks (median to mean, dropping the NaN filter, flipping the SCL keep set) were run afterwards and each was caught by the tests. The network module `imagery.py` has no unit tests; it is checked by the first live site manifest.

8. The one-tile-per-day read rule (Section 8, read plan, item 8) was added at 13:39 on 2026-12-04 (commit 57e2735), after the series for microsoft_arcola_business_park, amazon_richmond, dcblox_greenville, switch_douglas_the_keep, the eight Georgia and South Carolina random parcels (dcblox_greenville_r0 to r3, switch_douglas_the_keep_r0 to r3) and the Virginia and North Carolina control runs that were already in progress had started with every tile read and mosaicked. Both readers see the same acquisition in the overlap, so the polygon medians should differ only by the per-tile atmospheric correction; the difference was not measured. Which sites were read which way can be told from the number of item ids per row in each series CSV.

9. Threshold approach, fixed on 2026-12-04 before calibration: the series thresholds are the 95th percentile of the step sizes on the calibration half of the random parcels only (Section 7), with the 90th and 97.5th percentiles as the sensitivity band. No positive or negative control, and no announced site, enters the threshold calculation; they are scored as a held-out test. Leave-one-out tuning on the positives was not used.
10. Every site read before the one-tile-per-day rule (Section 10, item 8) is reread under it on 2026-12-04 so all series share one read rule; each manifest now records `read_rule` and `code_commit`. Manifests from the first pass were replaced, and their bytes are included in the streamed-read total reported in Section 8 as a separate line. The Virginia and North Carolina control runners started at 13:12 and 13:20 were stopped at 14:14 for this and restarted.

11. Mutation sweep on `src/series_core.py`, run on 2026-12-04 at 14:25 before Step 4 (requested by Josh): twelve hand-written mutants (NDVI and BSI sign flips, BSI without the blue band, zero denominator not NaN, SCL keep set without class 7, polygon and monthly median replaced by mean, valid share counting NaN, month stamp on day 0, 18 months before changed to 12, window end not capped at today, undated controls given the full range). Eleven were caught by the suite. One survived: removing the cap of the window end at today. A test for that cap was added and shown to fail against the mutant. The sweep script is not kept in the repo; the mutant list above is the record.

12. Security read of commit 3becb47, 2026-12-04 14:30. The security-review plugin could not be rerun from this session (it needs the working directory inside the repository), so a separate AI session read the commit's code with the same checklist. This is an in-project AI reading, not the plugin and not an outside review. It raised fifteen points. Fixed in the same afternoon, each with a test watched failing first where the code is testable without the network: the budget stop was 38 GiB, above the 40 GB decision (now 38.5 GB, with an in-site check every ten observations); bytes of a run that raised, or of a run replaced with `--force`, dropped out of the budget (a failed run now writes a `failed` manifest with its bytes; earlier runs' bytes are carried in `bytes_prior_runs`); a site with most reads failed looked finished (now `incomplete`, and rerun without `--force`); only B04's offset was checked (every band read must now carry an offset after baseline 04.00, and all four are recorded per row); a zero quantification value or an implausible offset was accepted (now rejected); error text could carry signed-URL query strings (now removed before writing; no file written so far contained one); no HTTP timeouts (GDAL and STAC timeouts and retries set); a Sentinel-1 day with both orbit directions was lost (days are now split by direction); a site polygon too small to hold pixels was read anyway (now a status manifest); site ids and states are checked against a fixed pattern and list; parcel centroids are taken in lon/lat; the validation constants and the Quarry exclusion are pinned by a test and an all-sites pass flag is reported beside the headline flag. Accepted and recorded rather than changed: offsets are cached per processing baseline, not read from every product (the first product of each baseline is checked); control windows may start before 2017 (Switch Douglas starts 2016-06-30) and the land-cover year for those sites is clamped to 2017; the per-sensor byte subtotals count failed reads as zero while the manifest total does not. Series already read were not affected by these fixes except where noted above (the one-tile rule, item 8).

13. Expired storage tokens, found 2026-12-04 14:50. powerhouse_charlotte lost 139 of 214 reads to HTTP 403: Planetary Computer signs each item's asset links once, at the catalog search, with a token that lasts about an hour from when the process first obtained it, and the signing library leaves an already-signed link alone, so a long process reading a long site kept using a token that had expired. newhill_apex_r1 lost one read the same way. From commit dcd70db every read strips the old token and signs again. powerhouse_charlotte was reread with `--force`; flexential_salisbury, whose catalog search failed on a DNS error that ended the old process, was run afterwards. All four series processes running at 14:50 were stopped and restarted on the new code so no further site could be hit; the site each was reading at the moment it was stopped wrote no manifest, so the bytes of those four partial reads (a few hundred MB at most) are missing from the Section 8 total, which is otherwise an upper bound. Sites finished before 14:50 under the one-tile rule are unaffected unless their manifest shows read errors; only the two named above do.

14. Budget stop reached, 2026-12-04 18:04. The streamed-read total (Section 8 table) reached 38.5 GB inside the rerun of microsoft_lyle_creek after 150 of its gated days, so that control's Sentinel-2 series stops at 2024-04-02 (the window runs to 2025-03-31 and construction began in March 2024 by Microsoft's statement), it has no Sentinel-1 series, and it is not scored. Also without a usable series at the stop, in the run order of Section 8 item 5: tract_mooresville (negative control; its catalog search failed on a DNS error in the 15:20 to 17:00 network outage and the rerun had not started), true_north_compass_leesburg and quarry_commerce_center_chantilly (positive controls; connection errors in the same outage, reruns not started), tract_mooresville_r2 (evaluation-half random parcel; 188 of 255 reads failed, `incomplete`), amazon_icsp_arcola (watch; 198 of 259 reads failed, `incomplete`) and vantage_va2_sterling (watch; catalog search failed). The area step read no composite for any site, so no cleared area is reported and the Section 7 area target is not scored. Had the nine machine-wide manifests been counted at a per-process estimate the total would be a few GB lower; whether to continue on that basis is Josh's call and was not made before the stop, so the stop stands as written. `src/budget_report.py` was corrected at 18:10 (test watched failing first) to count the bytes of failed and incomplete runs and of earlier attempts, which it had left out, so its total now matches the runner's.

15. Pixel thresholds not frozen. `area_step.py --calibrate` ran at 18:05, when the total stood at 38.45 GB. Its guard checks the total before each parcel, so it read one parcel, amazon_richmond_r0 (54 MB, 42,773 pixels, growing seasons 2024 and 2026), then skipped the other 31 calibration parcels at the guard (two of them, loudoun_gateway_amazon_iad214_r0 and aligned_iad03_sterling_r0, also have no fitted window because their rings were empty). The percentiles it wrote from that one parcel were, for the record: 95th, NDVI drop 0.0817 and BSI rise 0.1063; 90th, 0.0565 and 0.0789; 97.5th, 0.1797 and 0.2486. They were not kept. Section 7 defines the pixel thresholds as percentiles pooled over the calibration parcels, and one parcel is not that; `data/thresholds.json` keeps `pixel: null` so a later `--calibrate` starts clean, and the one composite read is counted in the Section 8 table.

16. Results-folder bug, found 2026-12-04 18:06 and fixed at 18:07. `detect.py` and `area_step.py` read every JSON file in `outputs/results/` as a site result, and `score.py` writes `validation.json` into the same folder, so `area_step.py` stopped with a KeyError after writing a "not computed" note into the yes and uncertain result files it had reached, and `detect.py` would have put a blank row into `results.csv`. Fixed with a test watched failing first (`tests/test_results_listing.py`): only files that carry a `site_id` are read. `detect.py` was then rerun for every site, so no result file carries the half-written note, and `score.py` was rerun on the rebuilt results.

17. Step 4 scored at 18:08 on the held-out controls with the thresholds of item 9. Headline: 3 of 11 positive controls detected (27 percent, target 80), 3 of 30 negatives false alarms (10 percent, target at most 10; one withdrawn site and 29 evaluation-half random parcels), date error on 1 day-precision control (16 days; indicative, n = 1 because the other two day-precision controls were uncertain), cleared area not computed. Quarry was not scored at all (item 14), so the headline and all-sites rates coincide. The full table, the per-site rows and the post-hoc relaxed-overlap diagnostic are in the project README and in `outputs/results/validation.json`. No threshold or rule in Section 7 was changed.

18. Streamed-read cap raised from 40 GB to 46 GB, Josh's decision of 2026-12-04 at 20:35, recorded here before any further read. Reason: seven sites lost their series to the network outage, the budget stop or failed reads (item 14) and are to be reread with no rule change: microsoft_lyle_creek, true_north_compass_leesburg, quarry_commerce_center_chantilly, tract_mooresville, tract_mooresville_r2, amazon_icsp_arcola and vantage_va2_sterling. The extra 6 GB is for those reruns only. The machine-wide byte counts stay as they are (the conservative reading; the sixteen machine-wide manifests are not restated). The runner's stop moves from 38.5 GB to 45.5 GB: the margin under the cap is 0.5 GB instead of 1.5 GB because the in-site check every ten observations limits an overshoot to about 250 MB at worst (ten months of three attempts at about 6 MB each in the monthly plan, or ten days plus one Sentinel-1 read in the daily plan; an in-project security read at 20:50 pointed out that the first figure written here, 100 MB, was too low) and the reruns run one process at a time. The margin-over-burst invariant is pinned by a test. If the stop ends a rerun it is recorded and the next site is not started; the cap is not raised again without asking. Same read rule (one tile per day, item 8), same frozen thresholds (`data/thresholds.json`, item 9). Step 4 is rescored afterwards with the Section 7 rule as the headline and the 92-day diagnostic as secondary.

19. Reruns under the 46 GB cap, 2026-12-04 20:38 to 21:18, one process at a time, same read rule (item 8) and thresholds (item 9); the log is kept out of git (item 20). Every run exited 0 and none reached the 45.5 GB stop. microsoft_lyle_creek: 430 s, 1,598 MB, 185 of 251 gated Sentinel-2 days kept, 66 Sentinel-1 days, finished 20:46. tract_mooresville: 981 s, 95 MB, 635 of 892 days kept, 271 Sentinel-1 days, 21:02. true_north_compass_leesburg: 225 s, 524 MB (machine-wide count; nettop could not see the process), 128 of 202 days, 65 Sentinel-1 days, 21:06. quarry_commerce_center_chantilly: 197 s, 209 MB, 94 of 160 days, 65 Sentinel-1 days, 21:09. tract_mooresville_r2: 212 s, 713 MB, 119 of 121 days, 21:13. amazon_icsp_arcola: 183 s, 445 MB, 116 of 130 days, 21:16. vantage_va2_sterling: 142 s, 227 MB, 117 of 124 days, 21:18. Running total after the last run: 42.90 GB (Section 8 table), the 0.59 GB of NAIP chips included. Rescored at 21:19 with the thresholds unchanged (`score.py`, `outputs/results/validation.json`): headline 4 of 13 positive controls detected (31 percent; target 80). microsoft_lyle_creek is now detected (break 2023-12-22 inside its month-rule window 2023-11-30 to 2024-07-01). true_north_compass_leesburg is called cleared, but its break (2018-06-30) is outside the accept window (2019-02-11 to 2019-08-14), so it counts as a miss: the NAIP photograph flown 2018-11-11 shows the parcel already mass-graded, so the sourced groundbreaking date is later than the clearing; recorded in `docs/miss_diagnosis.md`, nothing in the rule or the site table changed. quarry_commerce_center_chantilly is uncertain and in any case excluded from the headline by the pre-registered rule (all-sites rate 4 of 14, 29 percent). Negatives: 3 of 32 false alarms (9 percent; target at most 10; two withdrawn or denied sites and 30 evaluation-half random parcels), 4 uncertain (tract_mooresville among them). Date error now rests on two day-precision controls (16 days on microsoft_boyd_farms, detected; 318 days on true_north_compass_leesburg, not detected; median 167 days, one of two within 92 days), so the item 17 reading "met on one site" no longer holds and the row is reported as not met, indicative, n = 2. Relaxed 92-day diagnostic, post-hoc and secondary: 5 of 13 positives and 3 of 32 negatives. Cleared area dropped under Josh's item 4 of 20:35: the pixel thresholds of item 15 stay null. With 42.90 GB read, 2.6 GB remained under the stop; calibrating the thresholds on the 31 remaining calibration parcels would cost about 1.7 GB at the 54 MB per parcel measured in item 15, and the composites for the 36 sites called cleared or uncertain (check-map counts at 21:20) about 1.8 GB more at the same cost, so calibration and measurement together do not fit, and a threshold calibrated on fewer parcels than planned, or an area from the one-parcel percentiles, would be an uncalibrated number. The README says the step was dropped and reports no area.

20. Steps 5 and 6, 2026-12-04 20:48 to 21:30. NAIP chips are read by `src/naip_chips.py` from the Planetary Computer `naip` collection: 41 chips for 18 sites (every positive control, every false alarm, the rerun sites), before and after the sourced date or the fitted break, 512-pixel 8-bit PNGs (8 MB in total, committed with the credit "USDA FSA NAIP [year], public domain"), and one animation of microsoft_boyd_farms over seven NAIP years (2012 to 2025). They cost 0.59 GB, counted in the Section 8 total: 0.33 GB of that is a first pass of per-date chips (adjacent NAIP quarter-quads are flown on different days, so a per-date mosaic left blank corners), replaced by per-year mosaics, and the very first read used an unclipped window that pulled full-resolution blocks (132 MB for one chip) before the clipped read that lets GDAL use overviews (3 to 7 MB per chip); all of those bytes are kept. Chip reads check the running total before every tile after the first and read at most nine tiles. What the chips show for each miss is written in `docs/miss_diagnosis.md`, labelled post-hoc diagnosis, not a rule. Figures (`src/plots.py`, `src/statewide_map.py`, `src/validation_figure.py`, `src/check_map.py --public`) and the README (`src/build_readme.py` from `docs/README.template.md`, every number from the result files; `--check` fails when the README is stale) are rebuilt from the files after the rescoring. In-project security reads by a separate agent (not an outside review) of the Step 5 and 6 code found: popup text in the check map was not HTML-escaped and the public map showed the backend's error text (fixed: every value escaped, the public map shows a fixed label); the chip reader wrote errors unredacted, lost the bytes of a failed read, had no budget check inside its tile loop and no cap on tiles (fixed: redacted errors, bytes recorded in a finally block, budget checked per tile, at most nine tiles, incomplete chips never cached); each fix with a test watched failing first (`tests/test_check_map.py`, `tests/test_naip_chips.py`). The run logs committed earlier in the day carried short-lived signed asset links inside library warnings; at c4fb019 the logs were untracked and `outputs/series/logs/` ignored, but the earlier commits still hold them in history. The repository has never been pushed; whether to rewrite that history before any push is Josh's call and is listed in the final checklist.

## Sources read for this memo

Listed in the sections above with the date read. Searches and pages that failed to open are listed in Section 9 and at the end of each search log.
