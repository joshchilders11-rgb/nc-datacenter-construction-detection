# 04. Can free satellite data confirm when North Carolina's announced data-center sites were cleared?

## In short

![Map of North Carolina data-center sites, colored by what the satellite rule found](outputs/figures/statewide_map.png)

- **The question.** Can free satellite images show when an announced data-center site has been cleared for construction?
- **The answer.** Not reliably. A rule fixed before any image was read found the clearing at {{detected}} of {{positives_scored}} sites with a construction date on the public record ({{detection_pct}} percent; the target was 80). It did stay quiet where nothing was built: {{false_alarms}} false alarms on {{negatives_scored}} undeveloped parcels ({{false_alarm_pct}} percent; the ceiling was 10).
- **Why it matters.** North Carolina has dozens of announced projects, and permits say what is planned, not whether ground has been broken. A method that misses most known sites cannot be used to say a site is untouched, so a "not detected" on the map above is not evidence of no construction.

[Read the details](#the-answer-in-more-detail), look at the [validation figure](#results), or open the interactive map (`outputs/results_map.html`; a copy with a short index page is in `docs/`, laid out for GitHub Pages).

## The answer in more detail

Against sites with a documented construction date, the method found clearing in {{detected}} of {{positives_scored}} ({{detection_pct}} percent). The target set before any imagery was read was 80 percent. It did meet the false-alarm target: {{false_alarms}} of {{negatives_scored}} undeveloped parcels ({{false_alarm_pct}} percent) were wrongly called cleared, against a ceiling of 10 percent. {{date_error_sentence}} {{miss_summary}}

## The question and why it matters

North Carolina has dozens of announced data-center projects. Announcements, rezonings and permits say what is planned; they do not say whether ground has been broken. Free satellite imagery (Sentinel-2 optical at 10 m every few days, Sentinel-1 radar, and USDA aerial photographs as a reference) could in principle show when a site was cleared. This project asks how often that call is right, and answers with a confusion table against sites whose construction dates are on the public record, not with a single number.

## Data

- **Site table** (`data/sites.csv`): {{n_sites}} rows, {{n_nc}} in North Carolina plus {{n_va}} Virginia, {{n_sc}} South Carolina and {{n_ga}} Georgia sites used as controls. Roles: {{n_positive}} positive controls (a sourced construction date), {{n_negative}} negative controls (denied or withdrawn), {{n_announced}} announced North Carolina sites, {{n_watch}} watch sites (parcel known, no usable date) and {{n_not_analyzable}} sites with only a town- or county-level location. Every value comes from a record that was opened (county, state, court or SEC record, permit portal, or the developer's own page); news was a lead, never a source. Dates carry only the precision the record gives and are blank where it is silent.
- **Random parcels** (`data/random_parcels.json`): {{n_random}} undeveloped parcels drawn at random near the controls (seed 20261204), split in half: a calibration half that set the thresholds and an evaluation half that was scored as negatives.
- **Parcel geometry** from county parcel layers (NC OneMap, Loudoun, Prince William, Greenville, York, Dorchester, Douglas, Rockdale, Fulton). Raw layers stay out of the repository; the committed interactive map shows polygons only where a layer's terms allow redistribution.
- **Imagery** read as windows from the Microsoft Planetary Computer STAC catalog, never downloaded whole: Sentinel-2 L2A (with the January 2022 reflectance offset applied once, per scene, from each scene's metadata), Sentinel-1 RTC, and NAIP for the reference chips. Contains modified Copernicus Sentinel data 2016 to 2026. Sentinel-1 RTC is processed by Catalyst (CC-BY-4.0); ring land cover is Impact Observatory's 10 m annual map (CC-BY-4.0); NAIP is public domain (USDA FSA).

## Method

For each site with parcel geometry, every clear Sentinel-2 day is read for the parcel and for a ring of comparable land 100 to 500 m around it, and the parcel median minus the ring median is kept for two indices: NDVI (falls when vegetation is removed) and a bare-soil index (rises when soil is exposed). Subtracting the ring removes season and weather, which affect both alike. A single-step search finds the largest step in each series and a 95 percent window around its date. The decision rule, written before any result (memo Section 6):

- **yes**: both steps pass their thresholds and the two windows overlap;
- **uncertain**: one index passes, or both pass but the windows do not overlap;
- **no**: otherwise.

The thresholds are the 95th percentile of the largest step seen on the {{n_calibration_series}} calibration-half random parcels that have a series (NDVI drop {{ndvi_threshold}}, bare-soil rise {{bsi_threshold}}), frozen on {{thresholds_frozen_at}} before any control was scored. The 90th and 97.5th percentiles ({{ndvi_threshold_90}}/{{bsi_threshold_90}} and {{ndvi_threshold_975}}/{{bsi_threshold_975}}) form a sensitivity band; a decision that changes across the band is marked fragile. No control or announced site entered the threshold calculation.

## The validation plan, set before results

Memo Section 7 fixed, before any series was read: the accept window for each positive control (30 days before to 12 months after a permit date; a 92-day window around a groundbreaking date; up to the record date for an upper bound), the two targets above, a date-error target (median within 45 days, 80 percent within 92 days) and a cleared-area target (within 25 percent for two thirds of digitized sites). The thresholds came from random parcels only; the controls were held out; there was no leave-one-out. Everything that deviated from the plan is logged in memo Section 10 with the time it happened.

## Results

Scored on {{scored_at}}. Headline rates are on the pre-registered rule; nothing was tuned after the first score.

| Quantity | Result | Target | Met? |
|---|---|---|---|
| Detection rate on positive controls | {{detected}} of {{positives_scored}} ({{detection_pct}} percent) | at least 80 percent | {{meets_detection}} |
| False-alarm rate on negatives | {{false_alarms}} of {{negatives_scored}} ({{false_alarm_pct}} percent), {{negatives_uncertain}} uncertain | at most 10 percent | {{meets_false_alarm}} |
| Date error, day-precision controls with a break date (n = {{date_error_n}}, indicative) | median {{date_error_median}} days; {{date_error_within_pct}} percent within 92 days | median at most 45 days; 80 percent within 92 days | {{date_error_met}} |
| Cleared area | not scored | within 25 percent for two thirds | not scored |

![Validation figure](outputs/figures/validation.png)

The negatives are {{negatives_withdrawn_sites}} and {{negatives_random_n}} random parcels from the evaluation half; the {{calibration_excluded}} calibration parcels were excluded. The false alarms are {{false_alarm_sites}}.

Per positive control:

{{positive_table}}

Not scored ({{not_scored_n}}), and why:

{{not_scored_list}}

A post-hoc diagnostic, which is not a result and changed no rule: relaxing the overlap test to "break dates within 92 days of each other" would count {{relaxed_detected}} of {{positives_scored}} positives, with {{relaxed_false_alarms}} false alarms. It is reported because it says where the rule fails; it cannot be adopted on these sites (see version 2 below).

## What the misses look like in aerial photographs (Step 5, post-hoc)

NAIP photographs from the years that bracket the event were cut to the parcel for {{chips_text}} (`outputs/chips/`, credit USDA FSA NAIP, public domain). This is diagnosis after the fact, not a new rule.

{{miss_table}}

{{miss_summary}} The overlap test (both indices must break inside overlapping windows) is the rule's weakest part; the upper-bound controls could not be detected by any rule on these series, which begin after the clearing; and the ring contamination comes from controls whose neighbors were under construction at the same time.

![Microsoft Boyd Farms, NAIP 2012 to 2025](outputs/figures/microsoft_boyd_farms_naip.gif)

## The announced North Carolina sites

These calls are not validated: a method that found {{detected}} of {{positives_scored}} known sites says little with a "no", and no "yes" below has been checked against a photograph.

- Announced sites ({{n_announced}}): {{announced_text}}
- Watch sites ({{n_watch}}): {{watch_text}}

Per-site figures with the two series, the fitted windows and the sourced date are in `outputs/figures/series/`. The interactive map `outputs/results_map.html` shows every site and ring colored by result, with parcel polygons where the county's terms allow and a centroid marker elsewhere.

## Limits

- **Sample size.** {{positives_scored}} scored positives and {{date_error_sample}}; the rates have wide uncertainty.
- **Controls are not North Carolina.** {{loudoun_text}}, where data-center pads sit next to other data-center pads; the ring-contamination misses come from there. {{nc_positive_text}}
- **Upper-bound dates.** {{n_upper_bound_word}} controls have only a "construction under way by" date, and the series start too late to see their clearing.
- **Streamed-read budget.** {{total_gb}} GB were read against a {{cap_gb}} GB cap ({{stopped_gb}} GB in {{stopped_n}} runs that failed or stopped, {{prior_gb}} GB in earlier attempts, {{first_pass_gb}} GB in a first pass replaced by the one-tile rule, {{chips_gb}} GB in NAIP chips); {{machine_wide_n}} of {{manifests_n}} series manifests measured bytes machine-wide and are upper bounds. The cleared-area step was dropped because its pixel thresholds could not be calibrated within the cap; an area from an uncalibrated threshold is not reported.
- **Sentinel-1** was read only for the controls and used as a flag (agree/disagree), never in the decision.

## What I would change in a version 2

Rules worth testing, each of which must be tested on new held-out sites and not on these, because these sites have now been looked at:

1. **A single-index rule or an "either index" rule.** {{misses_one_index}} misses had one index pass its threshold and {{misses_both_apart}} had both pass with fitted windows that did not overlap; requiring both to agree in time cost more than it saved.
2. **A longer overlap window**, or testing the break dates instead of the fitted windows (the 92-day diagnostic above is the candidate).
3. **A ring that excludes land under construction**, using the land-cover map's "built" class per year rather than once, so a neighboring pad cannot drag the baseline.
4. **Series that start earlier** for upper-bound controls, so that clearing before the record date is inside the window.
5. **More North Carolina controls** as the current announced sites acquire dates, so the validation is in the geography the question is about.
6. **A calibrated cleared-area step** with its pixel thresholds frozen from the calibration half before any site is digitized.

## How to reproduce

Python 3.12 (the results here were made with 3.12.13).

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pytest tests -q
```

`python -m pytest tests -q` runs {{test_count}} tests. None of them needs the raw data or a connection, so all of them run on a fresh clone. Each names the fault it catches, and the site-table checks are also run on a copy with one fault planted.

A fresh clone has the code, the site table, every measured series, the frozen thresholds, the result tables and the figures. It does not have two folders that git ignores:

| Put here | What | Where to get it |
|---|---|---|
| `data/raw/boundaries/cb_2024_us_state_20m/` and `data/raw/boundaries/cb_2024_us_county_5m/` | Census cartographic boundary files for 2024, unzipped; used only by `statewide_map.py` | `https://www2.census.gov/geo/tiger/GENZ2024/shp/` |
| `data/raw/parcels/<state>/<site>.geojson` | One parcel outline file per site, saved from the county parcel layers named under Data | The layer address and the exact query for every site are logged in `docs/geometry_2026-12-04/`. There is no single script that fetches them all again |
| `data/raw/parcels/random/` | Outlines of the random undeveloped parcels | `sample_random_parcels.py` draws and saves them from the same layers (seed 20261204) |

The pipeline, in order: `build_sites.py`, `sample_random_parcels.py`, `run_series.py`, `calibrate.py`, `detect.py`, `score.py`, `naip_chips.py`, `plots.py`, `statewide_map.py`, `validation_figure.py`, `check_map.py --public`, `build_readme.py`, `build_pages.py`. Three things to know before running it end to end:

- `run_series.py` and `naip_chips.py` read imagery over the network from the Microsoft Planetary Computer and need the parcel outlines. The full run read {{total_gb}} GB against a {{cap_gb}} GB cap, so a second full run would go past the cap recorded in `outputs/series/budget.json`.
- `calibrate.py` refuses to overwrite the frozen thresholds in `data/thresholds.json`. That is on purpose: the rule was fixed before the results were seen.
- `detect.py`, `score.py`, `plots.py`, `validation_figure.py`, `build_readme.py` and `build_pages.py` work from the committed series and result files alone. `detect.py` stamps each result file with the time it ran, so rerunning it changes that one line in every file.

The series and result manifests carry a `code_commit` value. Those are commit hashes from the earlier combined repository this one was split from, so they do not match any commit here; the table of old and new hashes is kept in that repository. `docs/SCOPING_MEMO.md` holds the plan, the validation rules, the measured sizes and licenses, every blocked source and every deviation. `maintenance/count_signed_urls.sh` checks that no signed storage address is in the history outside the test files.

## Data sources and licenses

The code is under the MIT License (`LICENSE`). The site table, result tables, series, figures, maps and notes I made are under CC BY 4.0 (`LICENSE-data`). Third-party data keeps its own terms and is not relicensed here:

- **Copernicus Sentinel-2 and Sentinel-1** (European Space Agency), read through the Microsoft Planetary Computer under the Copernicus Sentinel data terms. The figures contain modified Copernicus Sentinel data 2016 to 2026. The Sentinel-1 RTC product is processed by Catalyst (CC-BY-4.0).
- **NAIP aerial photographs** (USDA Farm Service Agency), public domain; the chips in `outputs/chips/` and the animation are cut from them.
- **Impact Observatory 10 m annual land cover** (CC-BY-4.0), used for the land cover of the comparison rings.
- **County and state parcel layers**: NC OneMap statewide parcels (free and unrestricted use policy) and the county layers of Loudoun, Prince William, Greenville, York, Dorchester, Douglas, Rockdale and Fulton. Their terms differ, the raw layers are not in the repository, and the interactive map shows a polygon only where the layer's terms allow it.
- **U.S. Census Bureau cartographic boundary files**, used for the state and county lines on the statewide map.
- **USGS The National Map** base maps in the interactive map, loaded from USGS when the map is opened.
- **Public records** quoted in the site table (county, state, court and SEC records, permit portals, developer pages) belong to the bodies that issued them; each row links to its source.

## What is not here

Raw imagery and parcel layers (`data/raw/` is ignored by git), owner names from parcel records, anything from commercial listing services or from a source that returned 403 or an interstitial (memo Section 9), the full check map that includes non-redistributable polygons, a cleared area for any site, and any rule tuned after the results were seen.

## Related repositories

- [nc-datacenter-tracker](https://github.com/joshchilders11-rgb/nc-datacenter-tracker): a tracker of announced North Carolina data-center sites that reuses this site table and imagery code (in progress).
- [nc-data-center-moratoria](https://github.com/joshchilders11-rgb/nc-data-center-moratoria): what North Carolina local governments have decided about new data centers.
- [nc-coal-plant-proximity](https://github.com/joshchilders11-rgb/nc-coal-plant-proximity): how many people live near North Carolina's coal-capable plants. It shares this repository's figure style (`style/`).

This repository was split from a combined portfolio repository on 2026-12-12 with its history kept.
