# 04. Can free satellite data confirm when North Carolina's announced data-center sites were cleared?

Status: Step 1 done (final site table). No imagery has been downloaded, no time series built, no result produced. The build stops here for a review before any download, because the imagery estimate (9 to 36 GB of transient reads, memo Section 8) exceeds the 2 GB cap set for this project.

## What the question is

North Carolina has dozens of announced data-center sites. Announcements, rezonings and permits say what is planned; they do not say whether ground has been broken. This project asks whether free satellite imagery (Sentinel-2 optical, Sentinel-1 radar, NAIP aerial photos as the reference) can tell when and where an announced site was cleared, and how often that call is right. The answer will be a confusion table against sites with known construction dates, not a single number.

## What is here

- `docs/SCOPING_MEMO.md`: inventory of existing data, the site table, the control design, the imagery platform choice (Planetary Computer STAC with odc-stac, run locally), known pitfalls, the methods, the validation plan with its numbers fixed before any result, sizes and licences, every blocked source, and the approved build plan.
- `docs/platform_check_2026-12-02.md`: the fact check behind the platform and imagery statements, with URLs and quotes.
- `docs/site_search_2026-12-02/`: four logs of the primary-source search for North Carolina sites (east, Triad, Catawba and west, Charlotte region).
- `docs/site_search_2026-12-03/`: the Catawba parcel chase and the out-of-state control searches (Virginia, three rounds; South Carolina, two rounds; Georgia, one round), with every record opened, every blocked URL and every query run.
- `data/sites_draft.csv`: the 28 North Carolina rows from Step 0, unchanged.
- `data/sites_out_of_state.csv`: 26 control and watch rows for Virginia, South Carolina and Georgia, hand-written from the 2026-12-03 logs.
- `data/sites.csv`: the final table, 54 rows, written by `src/build_sites.py` from the two inputs above.
- `src/sites_check.py`: the checks on the table. `src/build_sites.py` refuses to write the table if any check fails.
- `tests/test_sites.py`: 34 tests, run with `python -m pytest tests -q` from this folder.

## The site table

54 rows: 28 North Carolina, 5 South Carolina, 13 Virginia, 8 Georgia. Roles: 16 positive controls (sites with a sourced construction date, used to measure the detection rate and date error), 4 negative controls (denied or withdrawn North Carolina sites, used with random parcels to measure the false-alarm rate), 7 announced North Carolina sites (the sites the question is about), 14 watch sites (parcel or address known, no usable date), 13 not analyzable (town- or county-level location only). Memo Section 2 lists every positive control with its date type and its known weakness.

Rules the table follows. Every value comes from a record that was opened: a county, city, town, state, court or SEC record, a county permit portal, or a developer's own page. News is a lead, never a source. Dates carry only the precision the record gives (YYYY, YYYY-MM or YYYY-MM-DD) and are blank where the record is silent; nothing is estimated. Four date columns mean four different things: `groundbreaking_date` (a record that construction began), `permit_date` (a dated lower bound: a land-disturbance permit, grading bond or construction-stormwater coverage), `construction_by_date` (a dated upper bound: a record that construction was under way by then) and `operational_date` (first certificate of occupancy, finaled permit or opening). Names of individual parcel owners and petitioners are not in the repo; company names are.

Two sourcing points for the reviewer's judgment. The South Carolina stormwater coverage dates were read from the EPA ECHO service, a federal mirror of the state record, and those rows say "via EPA ECHO". The Loudoun County, Virginia dates were read page by page from the county's public LandMARC permit portal, which shows permit status dates rather than the permit documents.

## What the tests check

Each test names the fault it catches. On the real table: required columns present in every row (a short row filled with None by the CSV reader is caught, not skipped); site ids unique and snake_case; every date blank or a valid YYYY, YYYY-MM or YYYY-MM-DD, and not after today; `location_confidence` in {parcel, address, town, county}; `analyzable` yes or no, and yes only with parcel or address confidence; `state`, `role` and `status` in their controlled vocabularies; every positive control has a `groundbreaking_date`, `permit_date` or `construction_by_date` and is analyzable; every row has a real http(s) URL in `source_url` (host present, no whitespace), except a blank on a not-analyzable lead; no individual's name in the two rows that carried one in the draft; no em dash anywhere.

Failure controls: each check is also run on a copy of the table with one fault planted (a date of 2025-13-01, "March 2024", 2024-13, a confidence of "approximate", a town-level site marked analyzable, a missing column, a short row, a duplicate id, a date in 2999, a URL with no host, a URL with a space, a blank URL on a positive control, a positive control with no construction date) and must fail. Mutation record: three mutations of `sites_check.py` were tried (accept any digit string as a date; parse YYYY-MM as January; drop the analyzable-versus-confidence rule). The second survived the first version of the tests, so `test_control_month_only_date_keeps_its_month` was added; all three are now caught.

## What is not here

Raw data and imagery (`data/raw/` is ignored by git), owner names from parcel records, anything from commercial listing services, and anything from a source that returned 403 or an interstitial (those are listed in memo Section 9 and left as blocked). The imagery packages listed in memo Section 8 are not installed yet.

## Next step, not started

Build the Sentinel-2 and Sentinel-1 time series for every analyzable site and control (memo Section 10, step 2), after a decision on the download size.
