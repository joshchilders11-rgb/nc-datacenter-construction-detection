# Version 2 memo: pre-registration

Written 2026-12-14, before any version 2 method was run and before any test-set record or
image was read. Anything changed after the commit that adds this file is listed in
Section 9, "Deviations", with its date and reason.

Version 1 is frozen. Its rule, thresholds, results and README section are not edited.
Everything for version 2 lives in `v2/`.

## 1. Question

Version 1 found the clearing at 4 of 13 dated sites (target 80 percent). Version 2 asks
whether a better detector, built only on the version 1 sites, finds the clearing at new
sites it has never seen.

## 2. The two sets

**Development set.** Every row of `data/sites.csv` (54 sites) and every random parcel in
`data/random_parcels.json`. All version 2 methods are built, compared and tuned on these
and nothing else.

**Test set.** New sites, in `v2/data/test_sites.csv` (positives) and
`v2/data/test_random_parcels.json` (negatives). No test-set image is read until this memo
is committed. No test-set series is read until one final detector is frozen (Section 7).
The commit that freezes the test set is recorded in Section 8.

A parcel can be in only one set. A test parcel may not share a parcel number with any
development site or development random parcel, and its outline must be at least 600 m from
every development parcel, so that the 500 m comparison rings do not overlap.

## 3. Test-set positives: who gets in (fixed before any record was looked up)

A site is a test positive only if all of these hold.

1. **It is a data center by a primary record**: it is in a county's own data-center
   inventory, or a county, state or company record names it as one.
2. **A primary record dates the start of land disturbance or construction.** The same
   date types and the same order of preference as version 1: a groundbreaking date, then a
   date by which construction was under way, then a permit date (a land-disturbance permit
   issue date, a grading bond application date, or an early-grading approval). News is a
   lead only. Dates carry the precision the record gives.
3. **The date is 2014-01-01 or later.** Sites dated 2017-07-01 or later are the
   **Sentinel-era** group (Sentinel-2 has at least 18 months of record before them, the
   same lead version 1 used). Sites dated 2014-01-01 to 2017-06-30 are the **early**
   group; only a longer record (method b) could see them.
4. **The dated record is the first clearing of that land in the county's records.** If an
   earlier grading or new-building record exists on the same parcel, the earliest one is
   the event. If the earliest is before 2014, the site is left out.
5. **The parcel is known** from the record (parcel number or address matched in the
   county parcel layer) and passes rule 2 of Section 2.
6. **Selection is exhaustive, not picked.** Every parcel in a searched inventory that
   passes rules 1 to 5 goes in. The log lists every parcel looked up and why each one
   left out was left out. Parcels of one project that share the same dated record and
   touch each other are one site.

Counties: mostly Loudoun and Prince William (Virginia), using the permit portal and
records version 1 used, and any new North Carolina, South Carolina or Georgia site that
passes. Hosts that refused automated access in version 1 stay off limits.

Known limit, stated now: most test positives will be in Loudoun County, where 10 of the
16 development positives also are. The test sites are different parcels, but the same
county, climate and building style. The results say how the detector does on new parcels,
mostly in Northern Virginia; they say less about other regions. Results are reported by
state and county for that reason.

## 4. Test-set negatives

For each test positive, 2 random parcels from the same county, drawn with the version 1
rules (`src/random_parcels.py`): area within a factor of two, same dominant land-cover
class the year before the event, at least 600 m from every site parcel (development and
test), every development random parcel and every parcel already drawn. Seed 20261214.
Parcels in a county data-center inventory are skipped. Every accepted parcel is a test
negative; there is no calibration half, because nothing is tuned on the test set.

Drawing them reads a small land-cover window per candidate parcel. That is the only
imagery read for the test set before the final detector is frozen, and it happens after
this memo is committed.

## 5. Candidate methods (development set only)

Each is compared with version 1 on the development set.

- a) One combined change score from the NDVI drop and the bare-soil rise, or the two with a
  fixed allowed lag, in place of requiring the two breaks to overlap.
- b) A longer record: Harmonized Landsat Sentinel-2 if the Planetary Computer has it,
  otherwise Landsat 8 and 9 back to 2013.
- c) A cleaner comparison ring: ring pixels already developed before the event window
  (by Impact Observatory land cover or NLCD) are dropped.
- d) A seasonal model fitted on the period before the window, flagging a sustained
  departure from it.
- e) Sentinel-1 on every site: change in VV and VH backscatter, including the rise when
  structures go up.
- f) Pixel-level output: the share of parcel pixels that changed, which gives a cleared
  area. The pixel threshold is set on development random parcels.
- g) A classifier on per-parcel time-series features, trained on development sites only,
  with cross-validation blocked by county, and feature importance reported.

How each is built, and which choices were made on the way, is written into Section 6 as
the work is done, before the test set is run.

## 6. Development results and choices

(Filled in during Step 2. Development-set numbers only.)

## 7. Metrics, targets and decision rules (fixed now)

**Scoring of one site.** Unchanged from version 1 (`docs/SCOPING_MEMO.md`, Section 7): a
positive is detected only if the detector says cleared and its date falls inside the
window the record's date type allows (within 92 days of a day-precision date; the wider
version 1 windows for month, year, bound and permit-type dates). "Uncertain" is a miss. A
negative is a false alarm only if the detector says cleared.

**Headline numbers, on the test set.**

| Quantity | Target | Reported as |
|---|---|---|
| Detection rate, Sentinel-era test positives | at least 80 percent | count, rate, 95 percent Wilson interval |
| False-alarm rate, test negatives | at most 10 percent | count, rate, 95 percent Wilson interval |
| Date error, detected day-precision positives | median at most 45 days; at least 80 percent within 92 days | median, share within 92 days, n |

The targets are version 1's, unchanged. Also reported, without a target: the detection
rate on the early group; version 1's frozen rule run on the same test sites; results by
state and county; every miss, with aerial photo chips.

**What counts as meeting the target.** The point estimate must meet it. The interval is
reported beside it and the README says in words when the interval is wide. If the test
set ends with fewer than 30 Sentinel-era positives, the README says so in the same
sentence as the rate.

**Choosing the final detector.** One detector is chosen using development results only:
the one with the highest development detection rate among those whose development
false-alarm rate on the version 1 evaluation half is at most 10 percent; ties go to the
simpler method (fewer data sources, then fewer fitted values). For the classifier,
development numbers are the county-blocked cross-validation numbers, never the fit on its
own training sites. The rule and every threshold are then written into Section 8 and
committed. The test set is run once. Nothing is retuned afterwards. A curve of detection
against false alarms across thresholds is drawn on the development set.

**Read budget.** Imagery is streamed and never stored whole. Version 2 stops and asks
before its total reads pass 30 GB. The running total is kept in `v2/results/budget.json`.

## 8. Frozen items

| Item | Commit | Date |
|---|---|---|
| This memo (pre-registration) | the commit that adds this file | 2026-12-14 |
| Test set (positives and negatives) | to be recorded when Step 1 ends | |
| Final detector, rule and thresholds | to be recorded before the test run | |

## 9. Deviations

Listed in the order they happened. Items 1 to 6 were decided while the test set was being
built, after county records were read and before any satellite or aerial image of a test
site was opened and before any version 2 method was run. Each of items 1 to 4 can only
remove sites; none adds one.

1. **Twelve months of record after the event.** A site is left out if its event is after
   2025-12-14, because the permit-type scoring window runs 12 months past the date.
   Section 3 did not say this.
2. **An earlier new-building permit removes the parcel.** Section 3, rule 4, said the
   earliest grading or new-building record "is the event". A building permit does not
   date clearing, so a parcel whose first new commercial building permit comes before its
   first clearing record is left out instead (3 parcels).
3. **A record filed under another main parcel removes the parcel.** The portal lists some
   land disturbance permits under a parcel while showing a different main parcel. If that
   is the earliest clearing record, it cannot date this parcel's clearing and cannot be
   ruled out, so the parcel is left out (17 parcels; 9 of them have such a record dated
   2014 or later, so at most 9 more parcels could have entered under the literal rule).
4. **Portal lookups were limited to parcels that pass the distance rule.** 49 inventory
   parcels within 600 m of a development parcel were not evaluated.
5. **"Share the same dated record" was read as "have the same event record".** Two
   touching parcels are one site only if the record that sets their date is the same
   record. One pair was merged. Other test sites touch or sit close to each other
   (six pairs under 600 m apart) and stay separate sites with their own dates.
6. **The test set is smaller than asked.** 12 positives, all Sentinel-era, none in the
   early group, against the 30 or more asked for. With 12 sites a perfect score has a 95
   percent Wilson interval of 76 to 100 percent, so the test set cannot show with
   confidence that an 80 percent target is met. No site has a day-precision
   groundbreaking date, so the date-error row of Section 7 has no sites under version 1's
   definition; 9 sites have a day-precision permit-type date, which version 1 scores as a
   lower bound.
7. **Tests written after the code, in two places.** `skip_inventory` was first written
   before its test; it was removed, the tests were written and seen failing, and it was
   written again. The network drivers (`sample_test_negatives.py` outside that function,
   `fetch_inventory_parcels.py`, the `main` of `build_test_set.py`) have no unit tests,
   as in version 1; the committed table is checked by `v2/tests/test_test_set_table.py`.

## 10. Reviews and limits of this memo

Checks of this work by other AI sessions are in-project readings, not outside reviews.
