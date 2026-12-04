# 04. Can free satellite data confirm when North Carolina's announced data-center sites were cleared?

Status: Steps 2 to 4 done on 2026-12-04 (time series, thresholds, break detection, validation score). The build stops here for a review. The short answer so far: with the rules fixed in advance, the method found 3 of the 11 scorable sites with a known construction date, so it does not yet meet its own target, and the reasons are listed below.

## What the question is

North Carolina has dozens of announced data-center sites. Announcements, rezonings and permits say what is planned; they do not say whether ground has been broken. This project asks whether free satellite imagery (Sentinel-2 optical, Sentinel-1 radar, NAIP aerial photos as the reference) can tell when and where an announced site was cleared, and how often that call is right. The answer is a confusion table against sites with known construction dates, not a single number.

## What is here

- `docs/SCOPING_MEMO.md`: inventory of existing data, the site table, the control design, the imagery platform choice (Planetary Computer STAC with odc-stac, run locally), known pitfalls, the methods (Section 6), the validation plan with its numbers fixed before any result (Section 7), the measured sizes and licences (Section 8), every blocked source (Section 9), and the approved build plan with every deviation recorded as it happened (Section 10).
- `docs/platform_check_2026-12-02.md`, `docs/site_search_2026-12-02/`, `docs/site_search_2026-12-03/`, `docs/geometry_2026-12-04/`: the fact checks and search logs behind the platform statements, the site table and the parcel geometry, with every record opened and every blocked URL.
- `data/sites.csv`: the final table, 54 rows, written by `src/build_sites.py` from `data/sites_draft.csv` and `data/sites_out_of_state.csv`.
- `data/random_parcels.json`: the 64 random matched parcels drawn on 2026-12-04 with seed 20261204 (`src/sample_random_parcels.py`), split into a calibration half and an evaluation half.
- `data/thresholds.json`: the series thresholds frozen from the calibration half (`src/calibrate.py`). The pixel thresholds for cleared area are not frozen (memo Section 10, item 15).
- `src/`: `geometry.py` and `parcel_layers.py` (site polygons from county parcel layers), `imagery.py` (windowed STAC reads), `s2_harmonize.py` (the Sentinel-2 reflectance offset), `series_core.py` and `run_series.py` (the per-site time series and the byte budget), `breaks.py` and `detect_core.py` (the single-step break search and the decision rule), `detect.py` (Step 3), `area.py` and `area_step.py` (cleared area, not run to completion), `validate.py` and `score.py` (Step 4), `budget_report.py` (the measured bytes table).
- `outputs/series/`: one CSV of polygon medians per observation per site and a manifest per site with the bytes read, the read rule and the code commit. `outputs/series/first_pass/` holds the 18 series read before the one-tile-per-day rule, replaced but kept.
- `outputs/results/`: one JSON per site from `detect.py`, `results.csv`, and `validation.json` and `validation.md` from `score.py`.
- `tests/`: 159 tests, run with `python -m pytest tests -q` from this folder.

## The site table

54 rows: 28 North Carolina, 5 South Carolina, 13 Virginia, 8 Georgia. Roles: 16 positive controls (sites with a sourced construction date, used to measure the detection rate and date error), 4 negative controls (denied or withdrawn North Carolina sites, used with random parcels to measure the false-alarm rate), 7 announced North Carolina sites (the sites the question is about), 14 watch sites (parcel or address known, no usable date), 13 not analyzable (town- or county-level location only). Memo Section 2 lists every positive control with its date type and its known weakness.

Rules the table follows. Every value comes from a record that was opened: a county, city, town, state, court or SEC record, a county permit portal, or a developer's own page. News is a lead, never a source. Dates carry only the precision the record gives (YYYY, YYYY-MM or YYYY-MM-DD) and are blank where the record is silent; nothing is estimated. Four date columns mean four different things: `groundbreaking_date` (a record that construction began), `permit_date` (a dated lower bound: a land-disturbance permit, grading bond or construction-stormwater coverage), `construction_by_date` (a dated upper bound: a record that construction was under way by then) and `operational_date` (first certificate of occupancy, finaled permit or opening). Names of individual parcel owners and petitioners are not in the repo; company names are.

Two sourcing points for the reviewer's judgment. The South Carolina stormwater coverage dates were read from the EPA ECHO service, a federal mirror of the state record, and those rows say "via EPA ECHO". The Loudoun County, Virginia dates were read page by page from the county's public LandMARC permit portal, which shows permit status dates rather than the permit documents.

## How the series and the decision work (Steps 2 and 3, in brief)

For each site with parcel geometry, every Sentinel-2 day that passes a cloud gate is read for the parcel and for a ring of comparable land around it, and the parcel median minus the ring median of two indices (NDVI, which falls when vegetation is removed, and a bare-soil index, which rises) is kept. Controls get every clear day from 18 months before to 12 months after their dated event, plus a Sentinel-1 radar series; announced, watch and random parcels get one clear day per month from 2017 on. A single-step search finds the largest step in each index series and a window around it. The site is called cleared ("yes") when both steps pass their thresholds and the two windows overlap; "uncertain" when one index passes or the windows do not overlap; "no" otherwise. The thresholds are the 95th percentile of the largest step on the 30 calibration-half random parcels that have a series (NDVI drop 0.038, bare-soil rise 0.031), with the 90th and 97.5th percentiles as a sensitivity band; a result that changes across the band is marked fragile. No control or announced site entered the threshold calculation.

## Validation results (Step 4)

Scored on 2026-12-04 against memo Section 7, whose targets were fixed before any series was read. The controls were held out from the thresholds.

| Quantity | Result | Target | Met? |
|---|---|---|---|
| Detection rate on positive controls (headline, Quarry excluded) | 3 of 11 (27 percent) | at least 80 percent | no |
| Detection rate, all positive controls | 3 of 11 (27 percent); Quarry has no series, so the two rates coincide | (reported beside the headline) | |
| False-alarm rate on negative controls | 3 of 30 (10 percent); 3 uncertain | at most 10 percent | yes, at the edge |
| Date error, day-precision controls (indicative, n = 1) | median 16 days; 100 percent within 92 days | median at most 45 days; 80 percent within 92 days | yes, but on one site |
| Area error | not scored: the cleared-area step read no imagery before the byte budget ran out | within 25 percent for two thirds | not scored |

Per positive control (the accept window is the date rule of memo Section 7 applied to the sourced date):

| Site | Rule | Accept window | Result | Break date | NDVI break | BSI break | Sentinel-1 | Detected | Note |
|---|---|---|---|---|---|---|---|---|---|
| amazon_richmond | day | 2025-07-30 to 2026-01-30 | uncertain |  | 2025-12-05 | 2025-10-21 | disagree | no | both indices pass, windows do not overlap |
| microsoft_boyd_farms | day | 2023-12-31 to 2024-07-02 | yes | 2024-04-17 | 2024-04-20 | 2024-04-13 | disagree | yes | break inside the accept window; 16 days from the sourced date |
| dcblox_greenville | day | 2020-12-30 to 2021-07-02 | uncertain |  | 2021-04-03 | 2021-11-24 | disagree | no | both indices pass, windows do not overlap |
| iron_mountain_manassas_va2 | upper_bound | 2018-10-03 to 2020-04-04 | no |  | 2020-03-21 | 2020-03-21 | disagree | no | largest step is a greening, not a clearing |
| switch_douglas_the_keep | upper_bound | 2016-09-30 to 2018-04-02 | no |  | 2018-09-19 | 2018-07-21 | disagree | no | largest step is a greening, not a clearing |
| microsoft_compass_creek_leesburg | lower_bound | 2019-11-03 to 2020-12-03 | no |  | 2020-07-06 | 2018-12-14 | disagree | no | both steps below threshold; fragile across the band |
| microsoft_arcola_business_park | lower_bound | 2021-03-31 to 2022-04-30 | uncertain |  | 2021-09-13 | 2020-12-18 | agree | no | both indices pass, windows do not overlap |
| waterside_north_sterling | lower_bound | 2019-02-11 to 2020-03-13 | yes | 2019-06-19 | 2019-06-17 | 2019-06-21 | disagree | yes | break inside the accept window |
| project_nova_sdc_ashburn | lower_bound | 2019-12-24 to 2021-01-23 | yes | 2020-04-22 | 2020-04-22 | 2020-04-22 | agree | yes | break inside the accept window |
| loudoun_gateway_amazon_iad214 | lower_bound | 2022-07-23 to 2023-08-22 | uncertain |  | 2022-02-05 | 2022-12-05 | disagree | no | one index passes; NDVI step is a greening |
| aligned_iad03_sterling | lower_bound | 2022-04-17 to 2023-05-17 | uncertain |  | 2021-10-29 | 2022-10-06 | disagree | no | one index passes; NDVI step is a greening |

Negative controls scored: 30, made of 1 withdrawn site (newhill_apex, which came out uncertain) and 29 random parcels from the evaluation half; the 32 calibration parcels were excluded. The 3 false alarms are newhill_apex_r3 (Wake County) and iron_mountain_manassas_va2_r2 and r3 (Prince William County); two of the three sit in one county. None has been looked at in aerial imagery, so whether they were in fact cleared for something else is unknown.

Not scored, and why:

- Positive controls: microsoft_lyle_creek (the byte budget ran out inside its rerun; its series stops at 2024-04-02, the month construction began), true_north_compass_leesburg and quarry_commerce_center_chantilly (connection failures during a network outage; reruns not started before the budget ran out), dcblox_north_augusta and meta_newton_stanton_springs (no parcel geometry).
- Negative controls: tract_mooresville (catalog search failed in the outage), tarboro_netzero and ironspur_forsyth (no parcel geometry).
- Random evaluation parcels: tract_mooresville_r2 (188 of 255 reads failed), dcblox_greenville_r3 and aligned_iad03_sterling_r3 (ring empty after the land-cover rule, so no series by design).

What missed the targets and why, as far as the series show:

- Five of the eight misses are sites where both indices show a large clearing-sized step (for example amazon_richmond: NDVI minus 0.37, bare-soil plus 0.17) but the two indices place their breaks weeks to a year apart, so the Section 6 rule that the two windows overlap fails. A post-hoc diagnostic, which is not a result and changed no rule, relaxes that to break dates within 92 days of each other: 4 of 11 positives would then count and the false alarms would stay at 3 of 30. Only amazon_richmond crosses over; the other four have breaks further apart than that.
- Two misses (iron_mountain_manassas_va2, switch_douglas_the_keep) are upper-bound sites whose largest step is a greening. That is what a parcel cleared before the series window starts would show, but this was not checked against imagery.
- One miss (microsoft_compass_creek_leesburg) has steps below both thresholds and is fragile across the band.
- The date error rests on one site. The other two day-precision controls were uncertain, so the planned n = 4 became n = 1.
- The cleared-area target was not scored at all because the composites step had no budget left.

The byte budget: 38.50 GB of streamed reads against the 40 GB allowed, of which 5.19 GB went to runs that failed or stopped, 0.23 GB to earlier attempts at sites later rerun, and 4.66 GB to the first-pass series read before the one-tile rule. Sixteen of the 101 manifests measured bytes machine-wide while several runners shared the machine and are upper bounds. Memo Section 8 has the table and Section 10, item 14, the list of what was cut.

## What the announced and watch sites show

These results are not validated: the method found 3 of 11 known sites, so a "no" below says little, and no "yes" has been checked against aerial imagery (that is Step 5).

- Announced North Carolina sites (7): digitalrealty_moores_chapel (yes, break 2026-03-30) and powerhouse_charlotte (yes, 2025-12-30); edged_long_ferry_rowan uncertain and fragile; compass_statesville, ecotip_chatham, flexential_salisbury and project_delta_stokes no.
- Watch sites (14): 8 yes (dcblox_douglas_atlanta_west 2024-03-15, flexential_douglas_douglasville_1 2019-12-31, google_dorchester_ridgeville 2024-03-30, microsoft_douglas_fty01 2021-12-15, microsoft_fulton_atl06_east_point 2022-09-15, natelli_vance 2025-04-16 and fragile, ntt_gainesville_i66_rt29 2023-03-01, qts_york_rock_hill 2026-03-30); 3 uncertain (core_scientific_marble, dcblox_rockdale_atlanta_east, enovum_nc1_madison, all with both indices passing but windows apart); amazon_icsp_arcola and vantage_va2_sterling not read (outage, then no budget); google_dorchester_st_george has no parcel geometry.

Imagery notice: contains modified Copernicus Sentinel data 2016 to 2026. Sentinel-1 RTC is a Microsoft Planetary Computer product processed by Catalyst (CC-BY-4.0). Land cover for the control rings is Impact Observatory's annual 10 m map (CC-BY-4.0).

## What the tests check

Each test names the fault it catches. On the site table: required columns present in every row; site ids unique and snake_case; every date blank or valid and not after today; `location_confidence`, `analyzable`, `state`, `role` and `status` in their controlled vocabularies; every positive control dated and analyzable; every row has a real URL; no individual's name; no em dash. Each check is also run on a copy of the table with one fault planted and must fail. On the imagery code: the reflectance offset is applied once and only after the baseline that introduced it, and a missing offset is refused; the polygon and monthly medians, the cloud keep set and the window dates are pinned, with the mutation record in memo Section 10, items 7 and 11; the step search finds a planted step with a window that contains it, reports a small step when none is planted, widens across a cloud gap and does not call a step in the wrong direction cleared; the decision rule gives yes, uncertain and no as Section 6 says; the threshold freeze uses the calibration half only; the Section 7 constants and the Quarry exclusion are pinned; the byte budget stops at 38.5 GB and counts failed runs, earlier attempts and composites; error text never carries a signed URL; the results folder is read only for site files.

## What is not here

Raw imagery and parcel geometry (`data/raw/` is ignored by git; nothing was cached), owner names from parcel records, anything from commercial listing services, anything from a source that returned 403 or an interstitial (memo Section 9), a cleared area for any site, a NAIP check of any result, and the composites that the area step did not read.

## Next step, not started

Step 5 (NAIP reference chips and digitized cleared areas for the detected sites) waits on a review of the results above and on decisions about the three sites that failed in the outage, the stopped Lyle Creek series, and whether the byte budget is read against per-process or machine-wide counts (memo Section 10, item 14).
