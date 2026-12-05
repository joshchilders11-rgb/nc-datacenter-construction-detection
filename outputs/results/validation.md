| Quantity | Result | Target | Met? |
|---|---|---|---|
| Detection rate on positive controls (headline, Quarry excluded) | 4 of 13 (31 percent) | at least 80 percent | no |
| Detection rate, all positive controls | 4 of 14 (29 percent) | (reported beside the headline) | |
| False-alarm rate on negative controls | 3 of 32 (9 percent); 4 uncertain | at most 10 percent | yes |
| Date error, day-precision controls (indicative, n = 2) | median 167 days; 50 percent within 92 days | median at most 45 days; 80 percent within 92 days | no |
| Area error | not scored at this step (NAIP digitizing is Step 5) | within 25 percent for two thirds | not yet |

Per positive control:

| Site | Rule | Accept window | Result | Break date | NDVI break | BSI break | Sentinel-1 | Detected | Note |
|---|---|---|---|---|---|---|---|---|---|
| amazon_richmond | day | 2025-07-30 to 2026-01-30 | uncertain |  | 2025-12-05 | 2025-10-21 | disagree | no | uncertain |
| microsoft_boyd_farms | day | 2023-12-31 to 2024-07-02 | yes | 2024-04-17 | 2024-04-20 | 2024-04-13 | disagree | yes | break inside the accept window |
| microsoft_lyle_creek | month | 2023-11-30 to 2024-07-01 | yes | 2023-12-22 | 2024-01-04 | 2023-12-09 | disagree | yes | break inside the accept window |
| dcblox_greenville | day | 2020-12-30 to 2021-07-02 | uncertain |  | 2021-04-03 | 2021-11-24 | disagree | no | uncertain |
| iron_mountain_manassas_va2 | upper_bound | 2018-10-03 to 2020-04-04 | no |  | 2020-03-21 | 2020-03-21 | disagree | no | no |
| switch_douglas_the_keep | upper_bound | 2016-09-30 to 2018-04-02 | no |  | 2018-09-19 | 2018-07-21 | disagree | no | no |
| microsoft_compass_creek_leesburg | lower_bound | 2019-11-03 to 2020-12-03 | no |  | 2020-07-06 | 2018-12-14 | disagree | no | no; fragile across the threshold band |
| microsoft_arcola_business_park | lower_bound | 2021-03-31 to 2022-04-30 | uncertain |  | 2021-09-13 | 2020-12-18 | agree | no | uncertain |
| waterside_north_sterling | lower_bound | 2019-02-11 to 2020-03-13 | yes | 2019-06-19 | 2019-06-17 | 2019-06-21 | disagree | yes | break inside the accept window |
| project_nova_sdc_ashburn | lower_bound | 2019-12-24 to 2021-01-23 | yes | 2020-04-22 | 2020-04-22 | 2020-04-22 | agree | yes | break inside the accept window |
| loudoun_gateway_amazon_iad214 | lower_bound | 2022-07-23 to 2023-08-22 | uncertain |  | 2022-02-05 | 2022-12-05 | disagree | no | uncertain |
| aligned_iad03_sterling | lower_bound | 2022-04-17 to 2023-05-17 | uncertain |  | 2021-10-29 | 2022-10-06 | disagree | no | uncertain |
| true_north_compass_leesburg | day | 2019-02-11 to 2019-08-14 | yes | 2018-06-30 | 2018-06-29 | 2018-07-01 | disagree | no | break outside the accept window |
| quarry_commerce_center_chantilly | lower_bound | 2018-01-08 to 2019-01-02 | uncertain |  | 2018-04-30 | 2018-01-07 | agree | no | uncertain; excluded from headline |

Negative controls scored: 32 (2 withdrawn or denied sites, 30 random parcels from the evaluation half; 32 calibration parcels excluded).

Not scored: tarboro_netzero (no series); ironspur_forsyth (no series); dcblox_north_augusta (no series); meta_newton_stanton_springs (no series); dcblox_greenville_r3 (no series); aligned_iad03_sterling_r3 (no series).

Post-hoc diagnostic, not a result: with the overlap rule relaxed to break dates within 92 days of each other, 5 of 13 headline positives would count as detected and 3 of 32 negatives would be false alarms. No threshold was changed.
