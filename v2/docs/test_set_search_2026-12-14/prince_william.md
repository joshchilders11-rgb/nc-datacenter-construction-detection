# Prince William County, Virginia: test-set record search, 2026-12-14

Area: Prince William County VA (City of Manassas and Manassas Park were in scope but were not reached, see "Not reached").
Rules followed: AGENT_RULES.md in this folder. No imagery or map imagery was opened. No geometry was requested from any GIS layer. No owner-name field was requested. No personal names are written here.

## Summary

- Usable sites (read-directly start date AND read-directly parcel or address): **6** rows, on 4 campuses (Corscale Gainesville Crossing buildings 1, 2 and 3; Microsoft Hansen Farm; Iron Mountain VA-1; QTS Manassas DC1). Two of the six carry cautions that the owner should rule on (Iron Mountain VA-1 shares a campus with the version 1 site VA-2; QTS DC1 has a bounded date, not a pinned one).
- Near-misses: **7** named rows, plus a block of 30 county-listed completed or under-construction buildings that have a county GPIN, address and occupancy date but no start date that I could read.
- No day-precision land-disturbance permit date was found. The county permit portal was not reached: `www.pwcva.gov/robots.txt` returned HTTP 403, so that host was dropped under rule 5 before any county Development Services page was read.
- Main new resource: the county GIS layer "Data Center Buildings" (CountyMapper/LandDevelopment MapServer layer 10) answers attribute queries and gives, per building, GPIN, address, building status, building permit case number, permit status and occupancy date. It has no permit issue date and no land-disturbance date.

## How each value is labelled

- `read-directly`: I fetched the page or JSON with curl (user agent `research-client/1.0`) and read the text myself.
- `search-summary`: a search engine or a summarising fetch said it. Not used for any value in the tables.
- County layer dates (`OCCDate`) are epoch milliseconds in the JSON. I converted them to UTC calendar dates. That conversion is mine, not the county's.
- Building permit case numbers such as `BLD2021-08185` are copied as given. I did not turn the number into a date.

## Usable sites

### 1. Corscale Gainesville Crossing, building 1 (GCDC1)

- Operator as the record gives it: "Corscale, the exclusive data center platform of the Patrinely Group, together with its capital partner, USAA Real Estate" (2022 release); county layer name "Corscale Gainesville Crossing 1".
- State, county: VA, Prince William (Gainesville).
- Start record: Corscale press release dated February 22, 2022, https://corscale.com/press-releases/corscale-announces-launch-of-300mw-data-center-campus-in-northern-virginia/ (read-directly). Headline: "Corscale Breaks Ground on 300MW Northern Virginia Data Center". Quote: "Gainesville, VA – (February 22, 2022) – Corscale ... has broken ground on the first building of a 300+MW, 130-acre data center campus in Northern Virginia." (the ellipsis stands for the ownership clause quoted above).
- Date: 2022-02-22 is the release date. The release says ground "has broken", so the groundbreaking is on or before 2022-02-22. The release gives no earlier day.
- Date type: groundbreaking (announced; on or before).
- Parcel and address: county layer row (read-directly): GPIN 7497-46-2858, Address "13760 UNIVERSITY BLVD", BuildingName "Corscale Gainesville Crossing 1", BuildingID GCDC1, BuildingStatus Completed, YearBuilt 2024, PermitCase BLD2021-08185, PermitStatus Finaled, PlanningCaseNumber REZ2018-00008, PlanningCaseName "GAINESVILLE CROSSING". URL in the request log (layer 10 query).
- Operational: county OCCDate 2024-05-24 (read-directly, converted). Corscale 2024 release: "The first building at the campus was completed in May 2024." (read-directly, URL under site 2).
- Earlier grading or building record seen: none seen. Unknown whether mass grading came before the release.
- Land before: not stated in any record read.
- Link between the two records: the Corscale releases name the campus "Gainesville Crossing Campus" (2024 and 2025 releases) and the county layer names the buildings "Corscale Gainesville Crossing 1" to "5". The 2022 release itself does not give an address or the words "Gainesville Crossing"; the 2024 release ties "the first building at the campus" to the same campus.
- Not found: a county land-disturbance or site permit date; the day of the groundbreaking.

### 2. Corscale Gainesville Crossing, building 2 (GCDC2)

- Start record: Corscale release dated July 29, 2024, https://corscale.com/press-releases/corscale-begins-construction-on-its-second-building-at-gainesville-crossing-campus/ (read-directly). Headline: "Corscale Breaks Ground on Second Gainesville Crossing Data Center". Quote: "Gainesville, VA – (July 29, 2024) – Corscale, an affiliate of Patrinely and Affinius Capital specializing in hyperscale data center development, has commenced construction of its second building at the Gainesville Crossing Campus."
- Date: on or before 2024-07-29 (the release date; no earlier day is given). Date type: construction under way by 2024-07-29.
- Parcel and address (county layer, read-directly): GPIN 7497-45-3874, "13710 UNIVERSITY BLVD", "Corscale Gainesville Crossing 2", BuildingStatus Completed, YearBuilt 2026, PermitCase BLD2023-02498, PermitStatus Finaled.
- Operational: county OCCDate 2026-02-11. Corscale release: "expected completion date of mid-2025" (an expectation, not a record of completion).
- Earlier grading on the same land: unknown. The campus broke ground in 2022 (site 1). Whether the building 2 parcel was cleared or graded in 2022 is not stated in any record read. Treat as a risk.

### 3. Corscale Gainesville Crossing, building 3 (GCDC3)

- Start record: Corscale release, page date "January 29, 2025", https://corscale.com/press-releases/corscale-is-under-construction-on-its-third-building-at-gainesville-crossing/ (read-directly). Headline: "Corscale Breaks Ground on Third Data Center at Gainesville Crossing". Quote: "Corscale, an affiliate of Patrinely and Affinius Capital specializing in hyperscale data center development, has commenced construction of its third building at the Gainesville Crossing Campus."
- Date type: construction under way by 2025-01-29 (page date; the body has no dateline date).
- Parcel and address (county layer, read-directly): GPIN 7497-45-9757, "13720 UNIVERSITY BLVD", "Corscale Gainesville Crossing 3", BuildingStatus Completed, YearBuilt 2026, PermitCase BLD2024-07030, PermitStatus Finaled.
- Operational: county OCCDate 2026-07-01.
- Earlier grading on the same land: unknown, same risk as site 2.
- Also in the county layer, not started: building 4 (GPIN 7497-55-7796, 13746 UNIVERSITY BLVD, Planned, BLD2026-04211 Pending) and building 5 (GPIN 7497-57-7904, 13750 UNIVERSITY BLVD, Planned).

### 4. Microsoft Hansen Farm (county name "Microsoft Azure MNZ03")

- Operator as the record gives it: Microsoft. General contractor named on the page: Clark Technologies, a division of Clark Construction.
- Start record: Microsoft page https://local.microsoft.com/blog/hansen-farm-datacenter-construction-update/ (read-directly; no publish date shown). Under the heading "September 2024: Construction update": "Datacenter construction began in May 2024. The general contractor, Clark Technologies, a division of Clark Construction, is preparing the site by excavating and crushing rock." Also: "Early earthworks construction will continue through Fall 2024." Page opening: "Microsoft is building a datacenter on Hansen Farm Road located in Manassas, Virginia. Construction is expected to continue for 18-24 months."
- Date: 2024-05 (month precision only). Date type: construction began (operator statement).
- Parcel and address (county layer, read-directly): GPIN 7496-88-1217, "13060 HANSEN FARM RD", BuildingName "Microsoft Azure MNZ03", BuildingStatus "Under Construction", PermitCase BLD2023-07492, PermitStatus Issued, YearBuilt empty, OCCDate empty.
- Operational: none recorded. Microsoft page, "January 2025: Construction update": "Building enclosure will be complete in the Summer of 2025." (an expectation).
- Earlier grading or building record: none seen. Unknown.
- Link: Microsoft page names "Hansen Farm Road"; the county row is the only Microsoft row on Hansen Farm Rd. The Microsoft page gives no street number.
- Caution: the county layer also lists "Hansen Farm North" (GPIN 7597-11-2534, 7751 WELLINGFORD DR, Planned) and "Hansen Farm South" (GPIN 7497-80-5986, 7800 PINEY BRANCH LN, Planned). These are different rows with no operator named; they are not this site.

### 5. Iron Mountain VA-1, Manassas (caution: same campus as version 1 site VA-2)

- Operator as the record gives it: Iron Mountain Incorporated.
- Start record: Iron Mountain investor release dated October 20, 2016, https://investors.ironmountain.com/news/news-details/2016/Construction-Begins-on-Iron-Mountains-Northern-Virginia-Data-Center-Campus/default.aspx (read-directly). Title: "Construction Begins on Iron Mountain’s Northern Virginia Data Center Campus". Quote: "today announced that construction has begun at its 83-acre data center campus in Manassas, Virginia". Also: "The first building, expected to open in summer 2017".
- Date: on or before 2016-10-20. Date type: construction under way by (announced).
- Parcel and address (county layer, read-directly): GPIN 7596-47-5780, "11680 HAYDEN RD", "Iron Mountain Data Center VA-1", BuildingStatus Completed, YearBuilt 2017, PermitCase BLD2017-00581, PermitStatus Finaled.
- Operational: county OCCDate 2017-09-24.
- Earlier grading or building record: none seen. Unknown.
- Problems: VA-2 (11660 Hayden Rd) is in version 1 as a development site and sits on the same campus. VA-1 is returned because the rules say to return when unsure. The 2016 release does not give a street address; the tie to 11680 Hayden Rd is the county layer's building name "VA-1" plus the release calling it "the first" data center.

### 6. QTS Manassas DC1 (bounded date)

- Operator as the record gives it: QTS Realty Trust.
- Start records (both read-directly on prnewswire.com, QTS releases):
  - March 2, 2018, https://www.prnewswire.com/news-releases/qts-announces-24-megawatt-lease-with-global-cloud-based-software-company-300607406.html : "QTS has closed on the acquisition of 61 acres of undeveloped land in Manassas, VA, that will support this deployment." and "The initial lease is expected to commence in the first quarter of 2019."
  - Feb. 25, 2019, https://www.prnewswire.com/news-releases/qts-and-alinda-capital-partners-announce-formation-of-240-million-joint-venture-300801510.html : "QTS contributed a 118,000 square foot hyperscale data center under development in Manassas, VA to the venture." and "The first phase, representing the powered shell and five gross megawatts of turn-key data center capacity, commenced in the first quarter of 2019".
- Date: land "undeveloped" as of 2018-03-02; data center "under development" as of 2019-02-25. Start lies between those two dates. No record read gives the start itself. Date type: construction under way by 2019-02-25 (lower bound 2018-03-02).
- Parcel and address: county layer (read-directly): GPIN 7695-48-1668, "9400 GODWIN DR", "QTS Manassas DC1", BuildingStatus Completed, YearBuilt 2019, PermitCase BLD2018-06634, PermitStatus Finaled, PlanningCaseNumber REZ1980-0030, PlanningCaseName "IBM". Operator page https://q.com/data-centers/manassas/ (read-directly): "DC1 – 9400 Godwin Dr, Manassas, Virginia 20110".
- Operational: county OCCDate 2019-03-28.
- Land before: QTS says "undeveloped land" (2018 release). The county planning case name on the row is "IBM" (REZ1980-0030); what that implies for prior use is not stated.
- Problems: the releases do not name "DC1" or Godwin Drive. The tie is that DC1 is the only QTS Manassas building the county lists as built in 2019, and the 2019 release describes one building under development. "Under development" is the release's phrase, not "under construction". Treat as bounded, like VA-2 in version 1.

## Near-misses

### N1. Microsoft Jacksonville Avenue, Manassas (date read, no parcel or address tied)

- Microsoft page https://local.microsoft.com/blog/jacksonville-road-datacenter-project-updates/ (read-directly): "Microsoft is building a datacenter on Jacksonville Avenue in Manassas, Virginia." Under "January 12, 2024: Site preparation update": "In January 2024, Microsoft’s general contractor, Lemartec, began site preparation work on Jacksonville Avenue in Manassas." Under "September 2024: Construction updates": "In September 2024, Lemartec began rock removal as part of the preparation work on Jacksonville Avenue in Manassas. Earthworks include excavating and crushing rock. We anticipate completion by early 2025."
- Date: 2024-01 (site preparation began). Month precision; the heading date 2024-01-12 is the date of the update, not of the start.
- Missing: no street number or GPIN on the page. The county layer has no row with a Jacksonville address. It has "Microsoft Azure MNZ01", GPIN 7597-85-1215, "11320 BALLS FORD RD", BuildingStatus Planned, PermitCase BLD2024-06291, PermitStatus Pending. I have no record that says MNZ01 is the Jacksonville Avenue site, so I did not join them.

### N2. STACK "100MW" campus, Prince William County (date read, no parcel or address tied)

- STACK release https://www.stackinfra.com/about/news-press/press-releases/stack-infrastructure-breaks-ground-on-100mw-data-center-campus-in-northern-virginia/ (read-directly), dateline "November 30 , 2022": "announced the groundbreaking of STACK’s latest hyperscale campus in the center of Prince William County"; "Delivery of the first building on the campus is targeted for Q1 2024."; "the 40-acre site will add nearly 100MW"; "Construction will begin with a 36MW facility".
- Date: groundbreaking announced 2022-11-30 (on or before).
- Missing: no address, no campus code. Trade directories (leads only, search-summary) call this NVA05 on Freedom Center Blvd. The county layer has "Stack Northern Virginia NVA05A", GPIN 7696-30-4783, "9101 FREEDOM CENTER BLVD", Completed, YearBuilt 2025, BLD2023-00562, OCCDate 2025-07-07. STACK's own NVA05 page (read-directly) says "NVA05 – Manassas", "150 MW", "54 Acres" and gives no address or date. No primary record read ties the 2022 groundbreaking to NVA05A.

### N3. STACK NVA02, Hornbaker Road campus (address read, start not dated)

- STACK and Peterson Companies release, "JANUARY 22, 2020", https://www.stackinfra.com/about/news-press/press-releases/stack-infrastructure-and-peterson-companies-announce-development-of-125-acre-hyperscale-data-center-campus-in-prince-william-county-va/ (read-directly): "today announced plans to develop a data center campus in Manassas, Virginia"; "we already have four pad sites cleared and graded"; "four pad-ready sites in the Prince William County data center overlay zone".
- What it gives: clearing and grading of four pads had already happened by 2020-01-22. It does not say when it began. So an earlier grading record exists (yes) and the start is not dated.
- County layer rows (read-directly): NVA02A GPIN 7595-85-6929, 9750 HORNBAKER RD, Completed, BLD2021-02881, OCC 2025-10-31; NVA02B GPIN 7595-85-3742, 9740 HORNBAKER RD, Completed, BLD2022-07412, OCC 2025-07-16; NVA02C GPIN 7595-85-6929, 9730 HORNBAKER RD, Completed, BLD2022-01720, OCC 2025-11-04; NVA02D GPIN 7595-76-6544.00, 9590 HORNBAKER RD, Completed, YearBuilt 2023, BLD2022-00534, OCC 2023-06-09; NVA02E GPIN 7595-65-9789.00, 9570 HORNBAKER RD, Completed, BLD2023-03853, OCC 2024-08-30; NVA02F GPIN 7595-75-3611, 9640 HORNBAKER RD, Under Construction, BLD2025-01136; NVA02G GPIN 7595-76-2590, 9530 HORNBAKER RD, Under Construction, BLD2024-05348; NVA02H, I, J GPIN 7595-54-7478, 10161 / 10167 / 10155 LINTON HALL RD, Under Construction, BLD2025-06092 / BLD2025-03391 / BLD2026-01905, planning case REZ2019-00034 "Youth for Tomorrow".
- Other STACK releases read: December 13, 2022 ("announced the purchase of 74 additional acres in the center of Prince William County", "the now 250MW campus"); December 7, 2023 (expansion on land "purchased from, and located adjacent to the property of Youth For Tomorrow", "adds three new data centers"); August 5, 2025 (cement pilot pour "at a STACK Prince William County, Virginia campus"). None gives a construction start date.
- The 2020 release does not say "NVA02" or "Hornbaker". The tie to NVA02 is not made by a record I read.

### N4. Yondr Bristow Campus (parcel read, no Prince William start date)

- County layer (read-directly): Building 1 GPIN 7496-47-2405, 13051 ROLLINS FORD RD, Completed, YearBuilt 2025, BLD2022-03616, OCC 2025-06-24; Building 2 same GPIN, 13085 ROLLINS FORD RD, Completed, BLD2023-01345, OCC 2025-06-24; Building 3 same GPIN, 13040 ROLLINS FORD RD, Completed, YearBuilt 2026, BLD2023-04428, OCC 2026-09-17; Building 4, 13080 ROLLINS FORD RD, Planned. Planning case REZ2017-00023 "AURA DEVELOPMENT".
- Yondr releases read directly (yondrgroup.com): 13 October 2022 "announced it has broken ground on the first phase of its data center project in Loudoun, Northern Virginia"; 18 December 2023 "Having broken ground, in partnership with JK Land Holdings, LLC (JKLH) in late October 2022, the two-building campus is set to deliver 96MW"; 12 February 2024 "has broken ground on its second 48MW data center in Loudoun County, Northern Virginia". All three say Loudoun, not Prince William or Bristow. I did not apply them to the Bristow parcel.

### N5. Iron Mountain VA-3, VA-4, VA-5, VA-6, VA-7, VA-10 (parcel and occupancy read, no start date)

- County layer (read-directly): VA-3 GPIN 7596-56-1578, 11640 HAYDEN RD, YearBuilt 2024, BLD2023-00509, OCC 2024-09-25. VA-4 GPIN 7596-66-0725, 11600 HAYDEN RD, YearBuilt 2024, BLD2023-03506, OCC 2025-06-11. VA-5 GPIN 7596-66-0725, 11580 HAYDEN RD, YearBuilt 2025, BLD2023-03508, OCC 2025-06-11. VA-6 GPIN 7596-64-9220, 7745 WELLINGTON RD, YearBuilt 2025, BLD2023-05363, OCC 2025-06-18. VA-7 GPIN 7596-66-8266, 8330 BETHLEHEM RD, YearBuilt 2025, BLD2024-02971, OCC 2025-11-19. VA-10 GPIN 7596-64-6285, 11451 ELEVATE DR, YearBuilt 2025, BLD2024-02696, OCC 2025-06-26. All Completed, Finaled.
- No Iron Mountain page or release read gives a construction start for any of these. The November 2024 Iron Mountain release read directly covers a land purchase only ("acquisition of a 40-acre development site in Manassas, VA enables two planned new data center buildings").
- Same campus as version 1 site VA-2.

### N6. QTS Manassas DC2, DC3, DC5 and CloudHQ MCC1, MCC2 (parcel and occupancy read, no start date)

- County layer (read-directly): QTS DC2 GPIN 7695-48-5650, 9420 GODWIN DR, YearBuilt 2025, BLD2023-04643, OCC 2025-12-29. QTS DC3 GPIN 7695-58-1491, 9450 GODWIN DR, YearBuilt 2024, BLD2022-06119, OCC 2024-07-11. QTS DC5 GPIN 7695-39-0644, 9301 FREEDOM CENTER BLVD, YearBuilt 2023, BLD2021-04300, OCC 2023-04-28. QTS DC4 GPIN 7695-38-4851, 9351 FREEDOM CENTER BLVD, Under Construction, BLD2025-03459. QTS DC6 GPIN 7695-47-3376, 9540 GODWIN DR, Under Construction, BLD2024-06788.
- CloudHQ MCC1 GPIN 7694-85-3066, 10880 AIRMAN AVE, YearBuilt 2017, BLD2016-05888, OCC 2017-09-14. MCC2 GPIN 7694-87-3694, 10100 HARRY J PARRISH BLVD, YearBuilt 2021, BLD2019-02023, OCC 2021-01-05. MCC6A GPIN 7694-95-7303.00, 10900 AIRMAN AVE, Under Construction, BLD2020-04041. MCC7 GPIN 7694-87-2108, 10105 HARRY J PARRISH BLVD, Under Construction, BLD2026-04432. MDC1, MDC2, MDC3 at 10430 / 10450 / 10470 HARRY J PARRISH BLVD (GPIN 7695-50-9420, 7695-50-2882, 7695-41-6086), Under Construction, BLD2025-04928 / BLD2026-01701 / BLD2026-02951.
- QTS operator page read directly gives addresses for DC1, DC2 and DC5 only and no dates. cloudhq.com site search returned no result links; no CloudHQ release was read.

### N7. Microsoft Wellington site, Gainesville (not started)

- Microsoft page https://local.microsoft.com/blog/environmental-planning-update-for-proposed-wellington-datacenter-site/ (read-directly): "In 2024, Microsoft purchased land in Prince William County, Virginia"; "While datacenter development has yet to commence, we have started the process of applying for permits."; "The approximately 124-acre property is located on Wellington Road in Gainesville, Virginia, and has a history of industrial use".
- No construction. Possibly useful as a "not yet built" site. No GPIN tied.

### Other county-listed buildings, 2014 or later, with GPIN, address and occupancy date but no start date read

All from the county layer, read-directly, attribute query in the request log. Format: name | GPIN | address | status | YearBuilt | permit case | OCCDate.

- Amazon AWS IAD-55 | 7298-51-5907 | 15395 JOHN MARSHALL HWY | Completed | 2014 | BLD2014-01766 | 2014-07-29
- Amazon AWS IAD-74 Manassas | 7596-17-3979 | 7070 WELLINGTON RD | Completed | 2016 | BLD2015-22325 | 2016-01-22
- Amazon AWS IAD-73 Manassas | 7596-17-3979 | 7060 WELLINGTON RD | Completed | 2016 | BLD2015-23921 | 2016-07-22
- Amazon Bethlehem Technology Park DC19 | 7596-58-8732 | 8200 BETHLEHEM RD | Completed | 2017 | BLD2016-06361 | 2017-06-01
- Amazon Bethlehem Technology Park DC20 | 7596-58-8732 | 8210 BETHLEHEM RD | Completed | 2017 | BLD2017-01263 | 2017-08-04
- Amazon Bethlehem Technology Park DC18 | 7596-58-8732 | 8180 BETHLEHEM RD | Completed | 2017 | BLD2017-02845 | 2017-10-22
- Amazon Bethlehem Technology Park DC23 | 7596-58-8732 | 8190 BETHLEHEM RD | Completed | 2020 | BLD2018-03269 | 2020-05-14
- Amazon AWS IAD-64 | 7298-41-4524 | 15465 JOHN MARSHALL HWY | Completed | 2017 | BLD2016-04280 | 2017-10-26
- Amazon AWS IAD-64 Ext | 7298-41-4524 | 15475 JOHN MARSHALL HWY | Completed | 2021 | BLD2020-04888 | 2021-11-26
- Amazon AWS IAD-84 | 7298-41-4524 | 15455 JOHN MARSHALL HWY | Completed | 2023 | BLD2018-06209 | 2023-07-11
- Amazon AWS IAD 15445 John Marshall | 7298-41-4524 | 15445 JOHN MARSHALL HWY | Completed | 2024 | BLD2022-07765 | 2024-11-05
- Manassas Amazon AWS 139 | 7595-95-6147 | 11200 THOMASSON BARN RD | Completed | 2019 | BLD2019-02581 | 2019-11-15
- Manassas Amazon AWS 140 | 7595-95-6147 | 11150 THOMASSON BARN RD | Completed | 2020 | BLD2019-01459 | 2020-02-05
- Amazon AWS IAD-130 | 7696-21-7764 | 9040 FREEDOM CENTER BLVD | Completed | 2020 | BLD2019-01155 | 2020-09-16
- Amazon AWS IAD-131 | 7696-21-7764 | 9020 FREEDOM CENTER BLVD | Completed | 2020 | BLD2019-04018 | 2020-12-02
- Amazon AWS IAD-100 | 7695-62-8723 | 10321 TANNER WAY | Completed | 2021 | BLD2020-00115 | 2021-10-14 (planning case REZ2018-00002 BRICKYARD)
- Amazon AWS IAD-101 | 7695-62-8723 | 10301 TANNER WAY | Completed | 2022 | BLD2020-04380 | 2022-03-08
- Amazon AWS IAD-102 | 7695-62-8723 | 10281 TANNER WAY | Completed | 2022 | BLD2020-05182 | 2020-07-14 (as given; the occupancy date is earlier than YearBuilt, so one of the two county values looks wrong)
- Amazon AWS IAD-103 | 7695-62-8723 | 10261 TANNER WAY | Completed | 2023 | BLD2021-00330 | 2023-03-13
- Amazon AWS IAD-104 | 7695-17-9607 | 9680 INNOVATION DR | Completed | 2024 | BLD2022-01092 | 2024-01-22
- Amazon AWS IAD-105 | 7695-26-4469 | 9700 INNOVATION DR | Completed | 2024 | BLD2022-03130 | 2024-07-29
- Amazon AWS IAD-106 | 7695-26-7645 | 9720 INNOVATION DR | Completed | 2025 | BLD2022-04680 | 2025-02-20
- Amazon AWS IAD-107 | 7695-36-1324 | 9740 INNOVATION DR | Completed | 2025 | BLD2023-00752 | 2025-05-28
- Amazon AWS IAD A, B, C, D | 7497-41-7199 | 7725, 7751, 7701, 7675 DEACON FALLS DR | Under Construction | | BLD2022-05922, BLD2024-05622, BLD2026-00592, BLD2026-00593 (Issued) | none. (GPIN 7497-41-7199 is the parcel the round 1 log listed as a search-summary lead for SUP2023-00006 Gainesville East.)
- DLR IAD-51 | 7695-53-9602.00 | 10051 BRICKYARD WAY | Completed | 2026 | BLD2024-02491 | none given
- DLR IAD-50 | 7695-53-6537.00 | 10050 BRICKYARD WAY | Under Construction | | BLD2025-02545 | none
- TPC Data Centers | 7696-42-1559 | 8819 WELLINGTON RD | Completed | 2026 | BLD2024-04783 | 2026-07-02
- South Point Phase II Building A | 7596-27-0053 | 8300 BUCKEYE TIMBER DR | Completed | 2026 | BLD2024-01532 | 2026-01-08; Building B | 7596-16-5979 | 8400 BUCKEYE TIMBER DR | Under Construction | BLD2025-00827
- Stack Northern Virginia NVA05A | 7696-30-4783 | 9101 FREEDOM CENTER BLVD | Completed | 2025 | BLD2023-00562 | 2025-07-07; NVA05B | 7696-31-9262 | 9001 FREEDOM CENTER BLVD | Under Construction | BLD2025-03129 | OCCDate 2025-05-09 as given (odd for an Under Construction row); NVA05C | 7696-41-6854 | 8930 WELLINGTON RD | Completed | 2026 | BLD2025-03019 | 2026-11-13
- Village Place Technology Park Bldg 1 to 4 | 7397-35-8363, 7397-35-5597, 7397-36-2834, 7397-36-1468 | 14435, 14455, 14475, 14495 JOHN MARSHALL HWY | Under Construction | BLD2024-03062, BLD2023-07720, BLD2023-04861, BLD2023-01296 (Issued)
- Manassas Tech Center Building A | 7596-61-8378.00 | 8890 MIKE GARCIA DR | Under Construction | BLD2025-00144
- NTT Grove at Gainesville VA10, VA11, VA12 | 7397-56-8403 | 7253, 7251, 7250 GROVE HILL BLVD | Under Construction | BLD2023-05471, BLD2025-04670, BLD2026-05831. This is the version 1 watch row (I-66 and Route 29 Technology Park). Note the GPIN here differs from the two GPINs in the round 2 log (7397-65-0884 and 7397-65-5355).

The layer returned 229 rows for `YearBuilt >= 2014 OR YearBuilt IS NULL` (53 Completed, 28 Under Construction, 80 Planned, 68 Pending). Planned and Pending rows are not listed here.

## Request log (UTC times on 2026-12-14; tool is curl with user agent research-client/1.0 unless noted)

| time | host | URL or path | outcome |
|---|---|---|---|
| 20:25:59 | www.pwcva.gov | /robots.txt | HTTP 403, body titled "404 Redirect Page". Host dropped. |
| 20:26:02 | gisweb.pwcva.gov | /robots.txt | 404 (no robots file) |
| 20:26:04 | www.pwcded.org | /robots.txt | 301 to pwcded.org |
| 20:26:06 | www.manassasva.gov | /robots.txt | 302 to cms9files.revize.com/manassasva/robots.txt |
| 20:26:09 | www.ironmountain.com | /robots.txt | 200; `User-agent: *` blocks only system folders and utility pages; Scrapy and BoogleBot2 blocked by name |
| 20:26:20 | www.pwcded.org, pwcded.org | /robots.txt (HEAD, then GET) | 301 to pwcded.org/?robots=1 |
| 20:26:22 | cms9files.revize.com | /manassasva/robots.txt | 404 |
| 20:26:28 | pwcded.org | /?robots=1 | 200; `Disallow: /wp-admin/` only |
| search 1 | WebSearch | pwcded.org data center groundbreaking "broke ground" Prince William County | leads: STACK, Corscale, Microsoft pages |
| search 2 | WebSearch | Prince William County Manassas data center "breaks ground" OR "groundbreaking" press release campus 2021 2022 2023 2024 | leads: same, plus Iron Mountain |
| 20:26:40 | local.microsoft.com | /robots.txt | 200; `Disallow:` empty; Crawl-delay 10 |
| 20:26:43 | www.globenewswire.com | /robots.txt | HTTP 403 "Access Denied". Host dropped. |
| 20:26:45 | www.stackinfra.com | /robots.txt | 200; `Disallow: /wp-admin/`; Crawl-delay 10 |
| 20:26:47 | corscale.com | /robots.txt | 200; blocks /wp-content/plugins/ and /wp-admin/ |
| 20:26:49 | www.qtsdatacenters.com | /robots.txt | 301 to http://q.com/robots.txt |
| 20:26:52 | www.cloudhq.com | /robots.txt | 301 to cloudhq.com |
| 20:26:54 | investors.ironmountain.com | /robots.txt | 200; `Allow: /`; Crawl-delay 10 |
| (WebFetch x2) | local.microsoft.com | the two blog pages below, summarising fetch | used as leads only, then re-read with curl |
| 20:27:19 | local.microsoft.com | /blog/jacksonville-road-datacenter-project-updates/ | 200, read |
| 20:27:29 | local.microsoft.com | /blog/hansen-farm-datacenter-construction-update/ | 200, read |
| 20:27:37 | local.microsoft.com | /communities/americas/northern-virginia/ | 200, read |
| 20:27:40 | www.stackinfra.com | /?s=Prince+William | 200, link list |
| 20:27:46 | www.stackinfra.com | press release "breaks ground on 100MW" | 200, read |
| 20:27:56 | www.stackinfra.com | press release "125-acre hyperscale campus" | 200, read |
| 20:28:09 | www.stackinfra.com | /locations/americas/northern-virginia/ | 200, read |
| 20:28:22 | www.stackinfra.com | /locations/americas/northern-virginia/nva02/ | 200, read |
| 20:28:32 | www.stackinfra.com | /locations/americas/northern-virginia/nva05/ | 200, read |
| 20:28:36 | corscale.com | /?s=Gainesville | 200, link list |
| 20:28:45 | corscale.com | press release (2022) | 200, read |
| 20:28:49 | corscale.com | press release (2024) | 200, read |
| 20:28:53 | corscale.com | press release (2025) | 200, read |
| 20:29:00 | corscale.com | /experience/ | 200, no address found |
| 20:29:06 | gisweb.pwcva.gov | /arcgis/rest/services?f=json | 200, folder list |
| 20:29:11 to 20:29:19 | gisweb.pwcva.gov | folders Planning, EGov, OpenData, CountyMapper, GTS (?f=json) | 200 each |
| 20:29:24 to 20:29:29 | gisweb.pwcva.gov | Planning/Land_Development, CountyMapper/LandDevelopment, EGov/EGov_ePortal MapServer?f=json | 200 each |
| 20:29:34, 20:29:36 | gisweb.pwcva.gov | CountyMapper/LandDevelopment/MapServer/10?f=json and /11?f=json | 200, schemas |
| 20:29:46 | gisweb.pwcva.gov | https://gisweb.pwcva.gov/arcgis/rest/services/CountyMapper/LandDevelopment/MapServer/10/query with where=`YearBuilt >= 2014 OR YearBuilt IS NULL`, outFields=GPIN,BuildingName,PID,Address,BuildingID,BuildingStatus,YearBuilt,PermitCase,PermitStatus,GFA,DCOOD,OCCDate,EnergovID,PlanningCaseNumber,PlanningCaseName,CreateDate,LastEditDate, returnGeometry=false, f=json | 200, 229 rows. User fields (CreateUser, LastEditUser) were not requested. |
| 20:30:07 to 20:30:18 | cloudhq.com, qtsdatacenters.com, www.yondrgroup.com, www.digitalrealty.com, www.nttdata.com, www.petersoncos.com | /robots.txt | 200 for all but qtsdatacenters.com (301 to q.com). None blocks all agents or names AI crawlers. yondrgroup blocks a list of hidden pages only. digitalrealty blocks /taxonomy/ and /node/. nttdata blocks SemrushBot and media paths. petersoncos blocks /stores/ pages. |
| search 3 | WebSearch | Iron Mountain Manassas "VA-3" OR ... construction | no primary start date |
| search 4 | WebSearch | Yondr Bristow Prince William County data center "broke ground" ... | directories only |
| 20:30:32, 20:30:38 | www.ironmountain.com | /data-centers/locations/virginia-data-center | 301 then 200 at /data-centers/locations/na/northern-virginia, read |
| search 5 | WebSearch (ironmountain.com, investors.ironmountain.com, pwcded.org) | Iron Mountain Manassas campus "VA-3" construction ... | 2016 release URL found |
| search 6 | WebSearch (pwcded.org) | data center construction or groundbreaking, operators named | only the Iron Mountain item |
| 20:30:52 | investors.ironmountain.com | 2016 release "Construction Begins on..." | 200, read |
| 20:30:56 | www.ironmountain.com | November 2024 news item "expands planned data center capacity" | 200, read |
| 20:31:06 | qtsdatacenters.com, www.qtsdatacenters.com | / (HEAD) | 301 to http://q.com/ |
| search 7 | WebSearch | CloudHQ Manassas MCC1 ... "broke ground" | directories only |
| search 8 | WebSearch | QTS Manassas data center Godwin Drive ... press release 2018 DC1 | q.com page found |
| 20:31:26, 20:31:58 | gisweb.pwcva.gov | folders AGOL and Web (?f=json) | timed out after 30 s, 0 bytes, both. Not retried. |
| 20:32:30 | gisweb.pwcva.gov | folder Maps (?f=json) | 200 |
| 20:32:33 | gisweb.pwcva.gov | OpenData/OpenData/MapServer?f=json | 200, layer list; no permit or site-plan layer |
| 20:32:45 | q.com | /robots.txt | 200; only one PDF path disallowed |
| 20:32:47 | pwcded.org | /?s=data+center | 200; result list held only the Iron Mountain success story link |
| 20:32:54 | q.com | /data-centers/manassas/ | 200, read |
| 20:32:59 | www.yondrgroup.com | /?s=Virginia | 200, empty body |
| 20:33:03 | cloudhq.com | /?s=Manassas | 200, no result links |
| search 9 | WebSearch (yondrgroup.com) | Yondr Northern Virginia "broke ground" ... | three release URLs |
| search 10 | WebSearch | Digital Realty Manassas Brickyard Way IAD50 OR IAD51 ... | directories only |
| search 11 | WebSearch | STACK NVA05 Manassas Freedom Center Boulevard NVA13 ... | directories only |
| 20:33:21 to 20:33:31 | www.yondrgroup.com | three press releases (2022-10-13, 2023-12-18, 2024-02-12) | 200 each, read |
| 20:33:44 | local.microsoft.com | /blog/environmental-planning-update-for-proposed-wellington-datacenter-site/ | 200, read |
| 20:33:49 to 20:34:09 | www.stackinfra.com | three press releases (2022-12-13, 2023-12-07, 2025-08-05) | 200 each, read |
| 20:34:31 | echodata.epa.gov | /robots.txt | 200; `User-agent: *` then `Disallow: *`. Stay off. |
| 20:34:34 | echo.epa.gov | /robots.txt | 200; Crawl-delay 10; not used because its data comes from echodata.epa.gov |
| search 12 | WebSearch (prnewswire.com, q.com, qtsdatacenters.com) | QTS press release Manassas "under construction" ... | two prnewswire URLs |
| search 13 | WebSearch (ironmountain hosts, prnewswire) | Iron Mountain earnings Manassas VA-3 ... | nothing new |
| search 14 | WebSearch | Prince William data center developer press release "broke ground" ... | lead: COPT Innovation Park, December 2018 |
| 20:35:02 | www.prnewswire.com | /robots.txt | 200; `User-Agent: *` blocks only /templates/, /widget-landing-page.html, /multivu/ |
| search 15 | WebSearch | COPT Innovation Park Prince William data center shells construction 2018 | news only |
| search 16 | WebSearch (pwcded.org, copt.com, investors.copt.com) | COPT two data centers Innovation Park December 2018 | county release not found |
| 20:35:16 | www.prnewswire.com | QTS and Alinda joint venture release (2019-02-25) | 200, read |
| 20:35:20 | www.prnewswire.com | QTS 24 megawatt lease release (2018-03-02) | 200, read |

Counts: 16 web searches; about 80 fetches including robots.txt requests (2 with the summarising fetch tool, the rest curl). Per host, the most was gisweb.pwcva.gov at 18 requests (2 of them timeouts). No host passed 25.

## Stay off list (with the evidence)

- www.pwcva.gov (and I treated the bare pwcva.gov as the same site and did not contact it): `https://www.pwcva.gov/robots.txt` returned HTTP 403 with an HTML body titled "404 Redirect Page". It may be the site's way of serving a missing file, but rule 5 says any 403 ends use of the host, so I stopped. Consequence: no county Development Services page, no permit portal link, no county PDF was read this round. The owner may want to rule on whether this 403 counts, since the round 2 log read a PDF from pwcva.gov.
- www.globenewswire.com: `/robots.txt` returned HTTP 403, "Access Denied ... You don't have permission to access".
- echodata.epa.gov: robots.txt says `User-agent: *` / `Disallow: *`.
- Already off limits and not contacted: eservice.pwcgov.org, pwcgov.org, sec.gov, deq.virginia.gov, businesswire.com, vedp.org.
- gisweb.pwcva.gov folders AGOL and Web: two 30 second timeouts. Not a block, but not retried.

## Not reached

- Any Prince William County permit portal (land development, site plan, land disturbance, building permit issue dates). The host that would link to it was dropped at robots.txt. This is the single biggest gap: every building in the county layer has a permit case number whose issue date would give day precision.
- County Board minutes, agenda packets and the county data center pages (same host, or hosts already off limits).
- City of Manassas and Manassas Park records. Only the robots.txt redirect was checked (www.manassasva.gov sends robots.txt to cms9files.revize.com, which returned 404). No city page was read. GTS/Manassas_Park MapServer on the county GIS host was seen in the folder list and not opened.
- The county "Data Center Campuses" layer (layer 11) rows, the "Use Permits" layer (23) and "Impact Conditions" layer (25) on CountyMapper/LandDevelopment. Only the schema of layer 11 was read.
- The county parcel layer (GTS/Cadastral layer 2) was not queried this round. GPINs above come from the Data Center Buildings layer, not the parcel layer. Acreage and RecordedDate were not pulled.
- COPT Innovation Park, December 2018: news leads say a county release stated construction of the first building had begun. The county release itself was not found on pwcded.org and investors.copt.com was not opened (robots.txt not checked). Which county-listed Amazon buildings this refers to is unknown.
- Digital Realty, NTT, CloudHQ, Amazon, TPC, Village Place Technology Park and South Point Phase II: no operator release with a start date was found or read. digitalrealty.com, nttdata.com and petersoncos.com passed the robots check but no page was read.
- Iron Mountain quarterly results and 10-K filings (sec.gov is off limits) for VA-3 to VA-7 start dates.
- Army Corps Norfolk District public notices and Virginia State Corporation Commission dockets: not tried.
- DEQ construction stormwater coverage dates: host off limits; the EPA mirror (echodata.epa.gov) disallows all agents.
- Contractor and architect pages (leads only under rule 2) were not opened.

## Candidate table

Usable rows first, then near-misses. "County layer" means https://gisweb.pwcva.gov/arcgis/rest/services/CountyMapper/LandDevelopment/MapServer/10 (attribute query in the request log).

| site name | operator as the record gives it | GPIN(s) or address and the record giving it | start date | date type | exact quote | URL | access label | earlier grading/building record seen | operational or CO date | problems |
|---|---|---|---|---|---|---|---|---|---|---|
| Corscale Gainesville Crossing building 1 (GCDC1) | Corscale (Patrinely Group, with USAA Real Estate) | GPIN 7497-46-2858; 13760 UNIVERSITY BLVD; county layer | on or before 2022-02-22 | groundbreaking (announced) | "has broken ground on the first building of a 300+MW, 130-acre data center campus in Northern Virginia" | https://corscale.com/press-releases/corscale-announces-launch-of-300mw-data-center-campus-in-northern-virginia/ | read-directly (date and parcel) | unknown | county OCCDate 2024-05-24; Corscale: "completed in May 2024" | release date is an upper bound, day of groundbreaking not given; 2022 release has no address, tie is the campus name |
| Corscale Gainesville Crossing building 2 (GCDC2) | Corscale, an affiliate of Patrinely and Affinius Capital | GPIN 7497-45-3874; 13710 UNIVERSITY BLVD; county layer | on or before 2024-07-29 | construction under way by | "has commenced construction of its second building at the Gainesville Crossing Campus" | https://corscale.com/press-releases/corscale-begins-construction-on-its-second-building-at-gainesville-crossing-campus/ | read-directly | unknown (campus broke ground 2022; this parcel's earlier grading not stated) | county OCCDate 2026-02-11 | same campus as row above; possible earlier campus-wide grading |
| Corscale Gainesville Crossing building 3 (GCDC3) | Corscale, an affiliate of Patrinely and Affinius Capital | GPIN 7497-45-9757; 13720 UNIVERSITY BLVD; county layer | on or before 2025-01-29 | construction under way by | "has commenced construction of its third building at the Gainesville Crossing Campus" | https://corscale.com/press-releases/corscale-is-under-construction-on-its-third-building-at-gainesville-crossing/ | read-directly | unknown (same risk) | county OCCDate 2026-07-01 | date is the page date; body has no dateline date |
| Microsoft Hansen Farm (Microsoft Azure MNZ03) | Microsoft | GPIN 7496-88-1217; 13060 HANSEN FARM RD; county layer | 2024-05 | construction began (operator statement) | "Datacenter construction began in May 2024." | https://local.microsoft.com/blog/hansen-farm-datacenter-construction-update/ | read-directly | unknown | none; county status Under Construction, permit BLD2023-07492 Issued | month precision; Microsoft page has no street number, tie is the road name and the single Microsoft row on that road |
| Iron Mountain VA-1 | Iron Mountain Incorporated | GPIN 7596-47-5780; 11680 HAYDEN RD; county layer | on or before 2016-10-20 | construction under way by (announced) | "today announced that construction has begun at its 83-acre data center campus in Manassas, Virginia" | https://investors.ironmountain.com/news/news-details/2016/Construction-Begins-on-Iron-Mountains-Northern-Virginia-Data-Center-Campus/default.aspx | read-directly | unknown | county OCCDate 2017-09-24 | same campus as version 1 site VA-2 (11660 Hayden Rd); release gives no street address |
| QTS Manassas DC1 | QTS Realty Trust | GPIN 7695-48-1668; 9400 GODWIN DR; county layer; also q.com: "DC1 – 9400 Godwin Dr, Manassas, Virginia 20110" | between 2018-03-02 and 2019-02-25 | construction under way by 2019-02-25 (bounded) | 2018-03-02: "closed on the acquisition of 61 acres of undeveloped land in Manassas, VA"; 2019-02-25: "a 118,000 square foot hyperscale data center under development in Manassas, VA" | https://www.prnewswire.com/news-releases/qts-announces-24-megawatt-lease-with-global-cloud-based-software-company-300607406.html and https://www.prnewswire.com/news-releases/qts-and-alinda-capital-partners-announce-formation-of-240-million-joint-venture-300801510.html | read-directly | no (land "undeveloped" at 2018-03-02 per QTS) | county OCCDate 2019-03-28 | start not pinned; releases do not name DC1 or the street; "under development" not "under construction" |
| NEAR-MISS: Microsoft Jacksonville Avenue | Microsoft (contractor Lemartec) | none tied. Page says "Jacksonville Avenue in Manassas" only | 2024-01 | site preparation began | "In January 2024, Microsoft’s general contractor, Lemartec, began site preparation work on Jacksonville Avenue in Manassas." | https://local.microsoft.com/blog/jacksonville-road-datacenter-project-updates/ | read-directly (date); parcel missing | unknown | none | no street number or GPIN; county row MNZ01 (GPIN 7597-85-1215, 11320 BALLS FORD RD) not shown to be this site |
| NEAR-MISS: STACK 100MW campus, Prince William | STACK Infrastructure | none tied | on or before 2022-11-30 | groundbreaking (announced) | "announced the groundbreaking of STACK’s latest hyperscale campus in the center of Prince William County" | https://www.stackinfra.com/about/news-press/press-releases/stack-infrastructure-breaks-ground-on-100mw-data-center-campus-in-northern-virginia/ | read-directly (date); parcel missing | unknown | release: first building "targeted for Q1 2024" | no address or campus code; likely NVA05 per directories only (county NVA05A: GPIN 7696-30-4783, 9101 FREEDOM CENTER BLVD, OCC 2025-07-07) |
| NEAR-MISS: STACK NVA02 Hornbaker Road campus | STACK Infrastructure and Peterson Companies | county layer: NVA02A to G at 9750, 9740, 9730, 9590, 9570, 9640, 9530 HORNBAKER RD (GPINs in the text above) | not given | grading done by 2020-01-22, start unknown | "we already have four pad sites cleared and graded" | https://www.stackinfra.com/about/news-press/press-releases/stack-infrastructure-and-peterson-companies-announce-development-of-125-acre-hyperscale-data-center-campus-in-prince-william-county-va/ | read-directly | yes (pads graded before 2020-01-22) | NVA02D OCC 2023-06-09; NVA02E 2024-08-30; NVA02B 2025-07-16; NVA02A 2025-10-31; NVA02C 2025-11-04 | start of grading undated; release does not name NVA02 or Hornbaker |
| NEAR-MISS: Yondr Bristow Campus buildings 1 to 3 | county layer name "Yondr Bristow Campus" | GPIN 7496-47-2405; 13051, 13085, 13040 ROLLINS FORD RD; county layer | none | none | none for this site | county layer | read-directly (parcel) | unknown | OCC 2025-06-24 (buildings 1 and 2), 2026-09-17 (building 3) | Yondr releases read (2022-10-13, 2023-12-18, 2024-02-12) all say Loudoun, not applied |
| NEAR-MISS: Iron Mountain VA-3, VA-4, VA-5, VA-6, VA-7, VA-10 | county layer name "Iron Mountain Data Center" | GPINs 7596-56-1578; 7596-66-0725 (VA-4 and VA-5); 7596-64-9220; 7596-66-8266; 7596-64-6285; addresses in text above | none | none | none | county layer | read-directly (parcel) | unknown | 2024-09-25; 2025-06-11; 2025-06-11; 2025-06-18; 2025-11-19; 2025-06-26 | no start date read; same campus as version 1 site VA-2 |
| NEAR-MISS: QTS DC2, DC3, DC5; CloudHQ MCC1, MCC2 | county layer names | see N6 | none | none | none | county layer | read-directly (parcel) | unknown | QTS 2025-12-29, 2024-07-11, 2023-04-28; CloudHQ 2017-09-14, 2021-01-05 | no start date read |
| NEAR-MISS: Microsoft Wellington site, Gainesville | Microsoft | none tied; "approximately 124-acre property ... on Wellington Road in Gainesville" | none (not started) | none | "While datacenter development has yet to commence, we have started the process of applying for permits." | https://local.microsoft.com/blog/environmental-planning-update-for-proposed-wellington-datacenter-site/ | read-directly | page says prior industrial use | none | not under construction; no parcel |
