# Cross-check of the site table against the search logs, 2026-12-04

Before step 2, a fresh session (a separate Claude session in this project, briefed only with the memo, the table, the build script and the logs; not an outside review) read memo Section 2 and `data/sites.csv` against the eleven search logs and listed mismatches. It checked all 54 rows and found that every PIN, parcel number, acreage and source URL matched its log, that no individual's name appears in the table or memo, and that the confidence counts and the "four day-precision start dates" statement hold. It reported 16 mismatches, four ambiguities and three facts the table leaves blank. Each is listed below with what was done.

## Mismatches and fixes

1. Memo count table, VA and GA watch and not_analyzable cells were wrong (totals were right). Fixed to VA watch 3, VA not_analyzable 1, GA watch 5, GA not_analyzable 1.
2. Memo placed meta_henrico_white_oak in GA. Fixed to VA.
3. Eight Loudoun `permit_date` values are the dates grading bonds were applied for, which is what the LandMARC portal shows; the memo had said "issue date". Fixed the definition in memo Section 2 and the Section 7 rule wording, and the row notes now say "grading bond applied". The dates themselves are unchanged and remain lower bounds. No threshold changed.
4. microsoft_arcola_business_park: IAD12 and IAD13 permit dates were swapped in status_detail. Fixed (IAD13 issued 2024-05-16, IAD12 issued 2024-06-25).
5. amazon_icsp_arcola: the address 42911 Arcola Blvd was not in any record. Replaced with the county plan description of the campus and the building addresses on the permit records.
6. ntt_gainesville_i66_rt29: the applicant was attributed to the county FAQ; the log has it from a search summary of an unopened agenda item. Fixed the developer cell to say so.
7. switch_douglas_the_keep: construction_by_date 2017-12-31 is the last day of the quarter the 10-K names, not a date in the record. Kept as the upper bound (construction began inside that quarter, so it was under way by its last day) and said so in status_detail and in memo Sections 2 and 7.
8. microsoft_fulton_atl06_east_point: an expected restart date was written as a fact. Fixed the wording.
9. amazon_richmond: planned foundations were written as an event. Fixed the wording.
10. newhill_apex: the moratorium adoption vote is news only. Fixed the wording.
11. edged_long_ferry_rowan: the moratorium adoption month came from news. Fixed to what the notices show.
12. ironspur_forsyth: the final denial is news only, so the controlled status is now "rezoning pending" (Planning Board recommended denial 2026-06-11 is the record). Stays a negative control because no approval is on record.
13. tract_mooresville: the withdrawal is news only, so the controlled status is now "unknown" (never heard by the Town Board). Stays a negative control for the same reason.
14. google_dorchester_st_george: status changed from "permitted" to "under construction" to match the Google statement of 2025-10-13 that the row's own construction_by_date rests on.
15. google_dorchester_ridgeville: the log calls operating status conflicting. Kept "under construction", because the same 2025-10-13 Google statement covers both Dorchester sites and the conflict is about operation, which the status_detail records.
16. dcblox_rockdale_atlanta_east: the 154 MW figure was a paraphrase by the fetch tool. mw_stated is now blank and the figure is in the notes as unverified.

## Ambiguities, and what was done

- aligned_iad03_sterling: the release page date is 2022-07-25 and its dateline July 26, 2022. announced_date now uses the dateline, with the page date in the notes.
- flexential_salisbury: the log quotes the 55 MW sentence two ways. mw_stated now carries the direct quote from the city page as first read.
- qts_york_rock_hill: construction_by_date 2026-01-29 is an inspection date on an active construction coverage. Kept; the status_detail says what it is.
- dcblox_douglas_atlanta_west: dates and MW come from release text the log marks as fetch-tool quotes to verify. Kept as a watch row; nothing is scored on it.

## Facts the table leaves blank, and why

- enovum_nc1_madison operational_date: the 10-Q gives a quarter, not a date; left blank (watch row, not scored).
- amazon_richmond permit_date: a DEQ erosion-control permit was reported received on 2025-09-09 but the permit was not opened; left blank.
- meta_henrico_white_oak construction_by_date: a 2022 footprint attribution by proximity only; left blank.

The build script applies the North Carolina text fixes as exact substring replacements that must match one cell each (`NC_TEXT_FIXES` in `src/build_sites.py`); the out-of-state rows were corrected in `data/sites_out_of_state.csv`. Tests: 34 passing after the fixes.
