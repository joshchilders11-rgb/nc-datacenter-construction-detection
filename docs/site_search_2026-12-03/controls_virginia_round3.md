# Virginia positive controls, round 3 (Loudoun County LandMARC records)

Date: 2026-12-03
Scope: dated approval and construction records for the Loudoun County data-center parcels listed in round 2 (PINs from the county Existing_Data_Center_Parcel layer). Read-only research; this file is the only file written.

Source of almost every record below: Loudoun County LandMARC, the public Tyler EnerGov "SelfService" portal (version string shown on the page: 2025.3.1.25). No login was needed for the public record search ("Search Public Records / Search for existing permits, plans, and inspections."). The portal is a single-page app; a search is reproduced by loading
`https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/home` and then
`https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=<PIN or case number>` (m=3 Plans, m=2 Permits). Below, "LandMARC Plans <PIN>" and "LandMARC Permits <PIN>" mean that URL with m=3 or m=2 and the PIN as `st`. Dates are copied as the portal shows them (MM/DD/YYYY) in the site sections and converted to ISO in the CSV rows. Field names on the result cards: Applied Date, Issued Date or Completion Date, Finalized Date, Status, Main Parcel, Address, Description. Descriptions are quoted exactly, including the portal's truncation and typos.

What LandMARC does not give: it never states land cover before construction. The only pre-construction fields are prior zoning in the rezoning description and a legacy "At Time of Application - Planned Use" value. Those are reported; pre-construction land use is otherwise left blank and must come from imagery.

## Summary

All ten target parcels now have at least one dated county record from 2017 or later, with a parcel PIN and a built or occupied status:

| # | Site | PIN | Earliest 2017+ clearing-type record | First building permit issued | Built evidence | Control quality |
|---|------|-----|-------------------------------------|------------------------------|----------------|-----------------|
| 1 | Microsoft Arcola Business Park (IAD11, IAD12, IAD13) | 203354208000 | GBOND-2021-0010 applied 04/30/2021 | B10394840200 issued 10/12/2021 | Certificate of Occupancy finalized 01/31/2024 | Good (first building 2021; two more 2024, still In Review) |
| 2 | Amazon ICSP @ Arcola | 162392026000 | GBOND-2015-0008 (2015), GBOND-2016-0195 (2016); 2017+ work is infill | B70267480100 issued 06/28/2017 (Building 2) | permits Finaled 2018 to 2021 | Weak: campus cleared 2015 to 2016, before Sentinel-2 L2A coverage |
| 3 | Microsoft Compass Creek (IAD01 to IAD05) | 235297431000 | CPAP-2019-0029 early grading approved 12/03/2019; GBOND-2019-0012 applied 12/09/2019 | B00227720100 issued 03/17/2020 | Finaled 10/22/2021 (first bldg), 03/01/2022 (second) | Good; multi-phase through 2024 |
| 4 | Waterside North (Land Bay B) | 034385918000 | GBOND-2019-0061 applied 03/13/2019 (Land Bay A-1); GBOND-2020-0041 applied 04/10/2020 (LB B) | B00228740100 issued 07/08/2020 | Finaled 11/05/2020; Building C finaled 07/20/2022 | Good; two land bays, staged |
| 5 | Project Nova / SDC Ashburn I | 062159785000 | GBOND-2020-0038 applied 01/23/2020 | B00254800100 issued 06/16/2020 | Finaled 04/02/2021 and 07/20/2021 | Good |
| 6 | Loudoun Gateway Center (Amazon IAD214) | 045195615000 | GBOND-2022-0024 applied 08/22/2022 | B20590530100 issued 03/20/2023 | Certificate of Occupancy 10/25/2024 | Good |
| 7 | Vantage VA2 (VA21, VA22) | 032155119000 | GBOND-2022-0028 applied 07/22/2022 | B20683790100 issued 04/11/2023 | Certificates of Occupancy 04/26/2024 and 02/18/2025 | Fair: parcel was an existing business park (ZMAP-1986-0046, guard house permit 2015), so change is redevelopment |
| 8 | Aligned IAD-03 | 045279612000 | GBOND-2022-0143 applied 05/17/2022 | B20579100100 issued 10/13/2022 | Finaled 05/16/2024; tenant fit-up CO 07/23/2026 | Good (rezoned from R-1) |
| 9 | True North / Compass Datacenters | 194103673000 | X20190350001 land disturbance issued 04/02/2019; developer release 05/14/2019 | B30554590100 issued 11/15/2023 is the first New Construction permit visible in the 30-result list; the 2019 building permit was not found | Certificate of Occupancy 07/20/2026 | Good for clearing date (2019); building-permit chain incomplete |
| 10 | ML-AI / Quarry Commerce Center | 097398776000 | GBOND-2018-0064 applied 02/07/2018 | B80278520100 issued 05/17/2018 | Finaled 01/02/2019, 04/01/2019 | Good (ZMAP approved 02/06/2018; prior zoning CLI and MR-HI, a quarry district) |

Counting: 10 of 10 parcels have a dated 2017+ record and a PIN. 8 of 10 are usable as clean positive controls where clearing of previously unbuilt or lightly built land should be visible in Sentinel-2 (sites 1, 3, 4, 5, 6, 8, 9, 10). Site 2 is excluded as a clearing control because the campus was graded in 2015 to 2016. Site 7 is kept as a redevelopment control only.

Sites 4 and 5 give the earliest clean two-year windows (grading early 2019 / early 2020, finaled 2020 to 2021); site 10 is earlier still (grading bond Feb 2018, finaled Jan 2019) but its pre-construction state was a quarry-adjacent industrial district.

## Microsoft Arcola Business Park (IAD11, IAD12, IAD13)

- name: Microsoft Arcola Business Park (county project names IAD11, IAD12 & IAD13)
- developer: Microsoft (named in the permit descriptions "IAD12 Data Center", "IAD13 Data Center"; applicant company not shown on result cards)
- county: Loudoun (Aldie, VA 20105)
- status: BUILT (county layer, round 2); first building has a Certificate of Occupancy; two 2024 permits still "In Review"
- announced_date: not found
- rezoning / approval: ZMAP-2005-0036, Applied 09/16/2005, Completion 11/09/2005, "ARCOLA INDUSTRIAL REZONING : Settlement of the Arcola Industrial cases. Board initiated rezoning from TR1UBF and PD-GI to R-1 and PD-IP". Site plan STMP-2021-0001 Applied 01/19/2021, Completion 04/26/2022, Approved; STMP-2023-0005 Applied 05/15/2023, Completion 03/26/2024.
- groundbreaking / construction start: GBOND-2021-0010 (Grading Bond) Applied 04/30/2021, Status Active Bond, address 24397 RACEFIELD LN. Building permit B10394840200 Applied 08/04/2021, Issued 10/12/2021. Second phase: GBOND-2024-0090 Applied 04/30/2024.
- construction_by_date: 2021-10-12 (permit issued) for building 1; 2024-06-25 and 2024-05-16 for IAD12 and IAD13
- operational date: Certificate of Occupancy status with Finalized 01/31/2024 (B10394840200). No developer statement found.
- MW: not found in primary sources
- PIN with acreage: 203354208000, 64.758 ac (county layer, round 2)
- pre-construction land use: not stated. Prior zoning per ZMAP-2005-0036: "from TR1UBF and PD-GI to R-1 and PD-IP". Legacy planned use field "SUBURBAN EMPLOYMENT". STMP-2023-0005 says the IAD12/13 land is in "PDIP AND SINGLE FAMILY RESIDENTIAL - 1(R1) ZONING DISTRICTS".
- location confidence: high (PIN plus street addresses 41840, 42031 and 42010 GROWTH MINDSET LN ALDIE VA 20105)
- primary sources:
  - LandMARC Permits 203354208000: "B10394840200 | Building Commercial - New Construction | Applied 08/04/2021 | Issued 10/12/2021 | Finalized 01/31/2024 | Issued Certificate of Occupancy | 41840 GROWTH MINDSET LN ALDIE VA 20105 | NEW CONST./CORE & SHELL" (fields joined; each value exact)
  - LandMARC Permits 203354208000: BLDC-2024-000500 "Building permit for core and shell buildout of the IAD12 Data Center", Applied 01/04/2024, Issued 06/25/2024, In Review, 42031 GROWTH MINDSET LN
  - LandMARC Permits 203354208000: BLDC-2024-000479 "Buiding permit for Core and Shell buildout of the IAD13 Data Center.", Applied 01/04/2024, Issued 05/16/2024, In Review, 42010 GROWTH MINDSET LN
  - LandMARC Plans 203354208000: STMP-2021-0001 "IAD11 DATA CENTER : REQUEST APPROVAL OF A MODIFIED PROCESS SITE PLAN (STMP) FOR THE CONSTRUCTION OF 1 DATA CENTER BUILDING, IN THE PLANNED DEVELOPMENT-INDUSTRIAL PARK (PDIP) ZONING DISTRICT. AM"
  - LandMARC Plans 203354208000: STMP-2023-0005 "IAD12 & IAD13 DATA CENTER" ... "TWO (2) DATA CENTER BUILDINGS" ... "PDIP AND SINGLE FAMILY RESIDENTIAL - 1(R1) ZONING DISTRICTS" (three excerpts from one description)
  - LandMARC Plans 203354208000: GBOND-2021-0010 Applied 04/30/2021 Active Bond; GBOND-2024-0090 Applied 04/30/2024 "Bond for Grading ... IAD 12-13 Data Centers in Aldie MD." (portal text says MD); DEDI-2021-0017 Applied 06/08/2021 "IAD 11"; PBOND-2021-0097 Applied 09/09/2021 "IAD 11 DATA CENTER (SMRA)"
  - LandMARC Plans 203354208000: ZMAP-2005-0036 quoted above
  - Related: NOVEC Northstar substation CMPT-2021-0012 / SPEX-2021-0047, Completion 02/21/2023 (same search)
- leads not usable: none beyond the above
- not found: announcement date, MW, developer operational statement, a parcel-level land cover description

## Amazon ICSP @ Arcola

- name: ICSP @ Arcola (county project name); Amazon per county layer (round 2)
- developer: Amazon (county layer); applicant not shown on cards
- county: Loudoun (Sterling, VA 20166)
- status: BUILT
- announced_date: not found
- rezoning / approval: STMP-2015-0006 Applied 06/23/2015, Completion 11/20/2015, "ICSP @ ARCOLA : ... 5 DATA CENTER BUILDINGS AND 2 GUARD HOUSES" (paraphrase of middle, exact at ends); STMP-2020-0003 Applied 03/17/2020, Completion 11/09/2020, "(2) PROPOSED BUILDINGS"; STMP-2021-0014 Applied 11/01/2021, Completion 10/11/2022, "ADD A 15,000 SF DATA CENTER BUILDING"
- groundbreaking / construction start: GBOND-2015-0008 Applied 10/20/2015 (Completed); GBOND-2016-0195 Applied 12/02/2016 (Completed); GBOND-2022-0022 Applied 07/21/2022. First building permit B50456040100 Applied 10/20/2015, Issued 12/08/2015, Finaled 03/22/2017, "DATA CENTER". So the campus was cleared before 2017.
- construction_by_date: 2015-12-08 (campus); later buildings: B70267480100 Issued 06/28/2017 "BUILDING 2 / DATA CENTER" (42948 FADELEY LN); B80220930100 Issued 03/29/2018 "DATA CENTER" (24178 UPPER WOODSIDE LN); B00261830100 Issued 09/28/2020 "SHELL BUILDING" (24185 UPPER WOODSIDE LN); B00327600100 Issued 12/11/2020 "NEW CONSTRUCTION" (24141 UPPER WOODSIDE LN); B10481290100 Addition Issued 10/17/2022 "BUILDING ADDITION PER PLAN"
- operational date: permits Finaled 03/08/2018, 07/09/2019, 06/03/2021, 06/07/2021 respectively
- MW: not found
- PIN with acreage: 162392026000, 63.539 ac. Confirmed by PMTG-2026-0080 description: "...63.539-acre data center campus south of Arcola Boulevard between Arcola Mills Drive and Loudoun County Parkway (PIN 162-39-2026) in the General Industry (GI) Zoning District."
- pre-construction land use: not stated; legacy planned use "INDUSTRIAL PLANNED"
- location confidence: high
- primary sources: LandMARC Permits 162392026000 (998 results, first 50 shown per page; the permit numbers above were also searched individually with m=2) and LandMARC Plans 162392026000 (39 results). Quotes as above.
- leads not usable: none
- not found: B90305250100 (listed in round 2) returned no result card in the permit search; announcement; MW
- assessment: not a clearing control for Sentinel-2. The 2020 buildings are infill on a campus graded in 2015 and 2016. It could serve as a "built-up before 2017, infill after" negative or stability control.

## Microsoft Compass Creek (IAD01 to IAD05)

- name: Compass Creek (county project names IAD001 / IAD01, IAD 02, IAD04, IAD05 Microsoft Data Center)
- developer: Microsoft (named in WAIV-2020-0021 "MICROSOFT IAD01" and GBOND-2024-0205 "IAD05 Microsoft Data Center")
- county: Loudoun, parcel annexed into the Town of Leesburg. County records carry the note (PBOND-2020-0018): "****ANNEXED TO TOWN OF LEESBURG ****IAD 01 PHASE 1 (BONDS TO BE TRANSFERED TO TOWN OF LEESBURG". County permit records nevertheless continue through 2025.
- status: BUILT / UNDER CONSTRUCTION (county layer); first two buildings Finaled 2021 and 2022
- announced_date: not found
- rezoning / approval: no ZMAP on this PIN in the 2017+ window. Early grading plan CPAP-2019-0029 Applied 10/01/2019, Completion 12/03/2019, Approved. Site plans: STMP-2019-0010 Applied 10/18/2019, Completion 06/25/2020 ("IAD01 : ... TWO (2) DATA CENTER BUILDINGS"); STMP-2020-0018 Applied 12/21/2020, Completion 12/14/2023 ("IAD 02 ... TWO DATA CENTER BUILDINGS"); STMP-2022-0002 Applied 03/16/2022, Completion 03/01/2023 ("IAD04 ... 1 DATA CENTER BUILDING"); STMP-2023-0004 Applied 03/08/2023, Completion 03/20/2024 ("IAD05 ... ONE (1) DATA CENTER"). Town of Leesburg approval dates (search summary only, document itself returned 403): "Microsoft Phase 1 – November 26, 2019; Phase 2 – May 26, 2020; Increase – February 19, 2024".
- groundbreaking / construction start: GBOND-2019-0012 Applied 12/09/2019 (Completed); GBOND-2020-0019 Applied 03/13/2020; GBOND-2023-0107 Applied 09/08/2023 "DATA CENTER, BONDED GRADING, 0.75MI S OF BATTLEFIELD PKWY, 0.2MI E OF DULLES GREENWAY"; GBOND-2024-0205 Applied 10/01/2024 "IAD05 Microsoft Data Center" (41785 INCLUSION LN)
- construction_by_date: 2020-03-17 (B00227720100 Issued) for building 1; 2020-08-24 (B00263240100) for building 2; 2022-03-17 (B10443020100 and the COLO 1 to 5 series) for the next phase
- operational date: B00227720100 Finaled 10/22/2021 ("NEW DATA CENTER", 19515 COMPASS CREEK PKWY); B00263240100 Finaled 03/01/2022 ("NEW DATA CENTER", 19525 COMPASS CREEK PKWY); B10443020100 Finaled 06/23/2023 ("NEW CONSTRUCTION / COLO 1/ADMIN.", 41720 INCLUSION LN); B10443030100 to B10443060100 (COLO 2 to 5) Finaled 07/2023; ELECC-2025-032007 "Electrical Service for IAD01 UMS01."
- MW: not found
- PIN with acreage: 235297431000, 311.384 ac (county layer). Note the parcel is far larger than any single building pad; clearing was staged 2019 to 2024.
- pre-construction land use: not stated; legacy planned use "LEESBURG JLMA" (Joint Land Management Area)
- location confidence: high (19515, 19525, 19540 COMPASS CREEK PKWY LEESBURG VA 20175; 41720 and 41785 INCLUSION LN)
- primary sources:
  - LandMARC Plans 235297431000 (45 results): CPAP-2019-0029 "IAD001 : REQUEST APPROVAL OF CONSTRUCTION PLANS AND PROFILES (CPAP) FOR EARLY GRADING OF COMMERCIAL/INDUSTRIAL PAD SITE, IN THE PLANNED DEVELOPMENT-INDUSTRIAL PARK (PDIP) ZONING DISTRICT. HV", 19540 COMPASS CREEK PKWY LEESBURG VA 20175
  - LandMARC Plans 235297431000: STMP, GBOND, FPST-2019-0014 (10/17/2019, "IAD01"), WAIV-2020-0021, PBOND-2020-0018 as quoted
  - LandMARC Permits 235297431000 and single-permit searches for B00227720100, B00263240100, B00263150100 (Addition, Issued 05/04/2020, Finaled 12/06/2021), B10443020100 series
  - Town of Leesburg presentation https://leesburgva.gov/home/showpublisheddocument/41420/638487784977900000 : fetch returned 403; the dates above are from the search engine snippet only (marked as search summary)
- leads not usable: leesburgva.gov documents (403 on two fetches); Town of Leesburg Planning Commission minutes not reached
- not found: MW, announcement, Town site-plan case numbers (TLSP) from a primary page

## Waterside North (Land Bays A-1, B, C)

- name: Waterside North / Waterside LB B (county project names "WATERSIDE NORTH", "LANDBAY A-1", "LANDBAY B", "WATERSIDE LB B", "WS-C2")
- developer: not shown on cards; round 2 shortlist entry
- county: Loudoun (Sterling, VA 20166)
- status: BUILT
- announced_date: not found
- rezoning / approval: ZMAP-2018-0011 Applied 11/05/2018, Completion 12/11/2019, Approved: "WATERSIDE NORTH : A Zoning Map Amendment to rezone Land Bay B from PD-CC(SC) to the PD-IP and replace the Proffers and Concept Development Plan associatedwith ZMAP-2012-0006 for the development of Data Centers." ZCPA-2020-0014 Completion 12/07/2021. Site plans: STMP-2019-0003 Applied 02/06/2019, Completion 08/22/2019 ("LANDBAY A-1 : ... TWO (2) SINGLE-STORY DATA CENTERS"); STMP-2019-0014 Applied 12/23/2019, Completion 07/31/2020 ("LANDBAY B ... ONE (1) 15,000 S.F."); STMP-2020-0017 Applied 12/15/2020, Completion 10/18/2021 ("WATERSIDE LB B : ... TWO (2) TWO-STORY DATA CENTERS"); SPAM-2021-0072 "TOTALING 532,000 SF"; STMP-2021-0018 "WS-C2"
- groundbreaking / construction start: GBOND-2019-0061 Applied 03/13/2019; GBOND-2019-0063 Applied 05/10/2019; GBOND-2020-0041 Applied 04/10/2020; GBOND-2020-0047 Applied 09/04/2020
- construction_by_date: 2020-07-08 (B00228740100 Issued); 2021-06-07 (B10336680100 Issued)
- operational date: B00228740100 Finaled 11/05/2020 ("NEW WHITE BOX SHELL BUILDING", 22940 PLATFORM PLZ); B10336680100 Finaled 07/20/2022 ("BUILDING C SHELL", 45775 OPTICS PLZ)
- MW: not found
- PIN with acreage: 034385918000 (acreage not captured in this round; see round 2 layer)
- pre-construction land use: not stated. Prior zoning PD-CC(SC) (planned commercial center) per ZMAP-2018-0011; legacy planned use "ROUTE 28 BUSINESS". Note Land Bay A-1 grading (03/2019) predates the Land Bay B rezoning approval (12/2019), so A-1 was already PD-IP.
- location confidence: high (22900 and 22940 PLATFORM PLZ, 45775 OPTICS PLZ, STERLING VA 20166)
- primary sources: LandMARC Plans 034385918000; LandMARC Permits 034385918000; single searches for ZMAP-2018-0011, B00228740100, B10336680100. Quotes above are exact except where an ellipsis marks skipped text.
- leads not usable: none
- not found: B20499950100 (listed in round 2) was not searched; developer name on a primary page; announcement; MW

## Project Nova / SDC Ashburn I

- name: Project Nova (ZMAP name); SDC Ashburn I (site plan name); project record "SILVER DISTRICT WEST PROJECT"
- developer: not shown on cards (lead, search summary only: Sentinel Data Centers purchased a 280.78-acre tract in July 2018)
- county: Loudoun (Ashburn, VA 20147)
- status: BUILT
- announced_date: not found
- rezoning / approval: ZMAP-2019-0002 Applied 01/22/2019, Completion 10/10/2019, Approved: "PROJECT NOVA : A Zoning Map Amendment to rezone approximately 23.15 acres to be independent from the proffers and concept plan associated with ZMAP-1990-0015." Site plan STMP-2019-0011 Applied 11/12/2019, Completion 04/13/2020: "SDC ASHBURN I : ... FOUR (4) DATA CENTERS, ONE (1) GUARD HOUSE ... (PDOP)"
- groundbreaking / construction start: GBOND-2020-0038 Applied 01/23/2020; FPAL-2020-0019 Applied 10/22/2020. Adjacent parcel 062275493000: CPAP-2020-0022 Applied 07/10/2020 "PROJECT NOVA NORTHEAST EARLY GRADING : ... EARLY CLEARING, GRADING, AND EROSION CONTROLS"
- construction_by_date: 2020-06-16 (B00254800100 Issued); 2020-08-10 (B00317090100 Issued)
- operational date: B00254800100 Finaled 04/02/2021 ("NEW WHITE BOX SHELL BUILDING", 44254 IMPORT PLZ); B00317090100 Finaled 07/20/2021 ("NEW SHELL BUILDING", 44305 IMPORT PLZ)
- MW: not found
- PIN with acreage: 062159785000 (ZMAP says approximately 23.15 acres rezoned; parcel acreage per round 2 layer)
- pre-construction land use: not stated; legacy planned use "URBAN EMPLOYMENT"; zoning PD-OP
- location confidence: high (44254 and 44305 IMPORT PLZ ASHBURN VA 20147)
- primary sources: LandMARC Plans 062159785000; LandMARC Permits 062159785000; single searches ZMAP-2019-0002, B00254800100, B00317090100, CPAP-2020-0022
- leads not usable: Sentinel Data Centers land purchase (search summary only, no page opened with the figure)
- not found: B20481390100 (round 2 list) not searched; developer page; MW; announcement

## Loudoun Gateway Center (Amazon, IAD214)

- name: Loudoun Gateway Center (PSUB name); Darvish Properties / Darvish Data Center (ZRTD and STMP names); IAD214 (floodplain study name)
- developer: Amazon per county layer (round 2). Note: "Darvish" appears in county case titles as a property name; no individual is recorded here as owner.
- county: Loudoun (Sterling, VA 20166)
- status: BUILT; Certificate of Occupancy issued
- announced_date: not found
- rezoning / approval: ZRTD-2018-0008 Applied 11/05/2018, Completion 10/17/2019, Approved: "DARVISH PROPERTIES : A Zoning District Conversion from the Loudoun County 1993 Zoning Ordinance under the PD-IP Zoning District to PD-IP under the Loudoun County Revised 199" (portal truncation). PSUB-2020-0070 Applied 12/01/2020 "LOUDOUN GATEWAY CENTER : To construct a data center in PD-IP." STMP-2021-0020 Applied 12/28/2021, Completion 06/05/2023 ("DARVISH DATA CENTER : ... +/- 277,800 SF DATA CENTER BUILDING"); STMP-2022-0015 Applied 08/08/2022, Completion 04/10/2023 ("BUILDING B"); FPST-2021-0002 Applied 02/22/2021 "IAD214 FLOODPLAIN STUDY INDIAN CREEK"
- groundbreaking / construction start: GBOND-2022-0024 Applied 08/22/2022, Released 12/05/2025
- construction_by_date: 2023-03-20 (B20590530100 Issued; Applied 07/29/2022)
- operational date: B20590530100 Finalized 10/25/2024, Status "Issued Certificate of Occupancy", "NEW CONSTRUCTION", 22760 PACIFIC BLVD STERLING VA 20166; BLDC-2024-017294 CO 12/17/2024; BLDC-2024-017296 CO 01/21/2025
- MW: not found
- PIN with acreage: 045195615000 (acreage per round 2 layer)
- pre-construction land use: not stated; zoning PD-IP before and after (conversion only)
- location confidence: high (22760 PACIFIC BLVD STERLING VA 20166)
- primary sources: LandMARC Plans 045195615000; LandMARC Permits 045195615000; single search B20590530100
- leads not usable: none
- not found: announcement; MW; developer page

## Vantage VA2 (VA21, VA22)

- name: Vantage Data Center / VANTAGE VA21 / VANTAGE-VA22 (county names); Vantage "Ashburn II" page (vantage-dc.com)
- developer: Vantage Data Centers
- county: Loudoun (Sterling, VA 20164)
- status: BUILT; Certificates of Occupancy issued
- announced_date: not found on a primary page
- rezoning / approval: ZMAP-2022-0007 Applied 04/18/2022, Completion 02/22/2023, Approved: "VANTAGE DATA CENTER : A Zoning Map Amendment application to bring all seven parcels within the PD-IP district governed by the most updated ve" (portal truncation). SPEX-2022-0023 Completion 03/21/2023 (FAR .60 to 1.0, paraphrase). STMP-2022-0006 Applied 04/21/2022, Completion 05/05/2023 ("VANTAGE VA21"); STMP-2022-0023 Applied 10/31/2022, Completion 07/14/2023 ("VANTAGE-VA22", 22365 GLENN DR)
- groundbreaking / construction start: GBOND-2022-0028 Applied 07/22/2022, Completion 01/18/2024 (22330 GLENN DR); GBOND-2023-0012 Applied 02/24/2023, Released 11/24/2025
- construction_by_date: 2023-04-11 (B20683790100 Issued; Applied 12/28/2022); 2023-06-21 (B30565370100); 2023-07-10 (B30570710100)
- operational date: B20683790100 CO 04/26/2024 ("NEW DATA CENTER", 22435 GLENN DR); B30565370100 CO 04/26/2024 ("NEW CONSTRUCTION / VA21B"); B30570710100 CO 02/18/2025 ("NEW CONSTRUCTION / DATA CENTER", 22365 GLENN DR)
- MW: 96 MW appears only in a search-engine summary of https://vantage-dc.com/data-center-locations/north-america/ashburn-ii-virginia/ (18-acre, three buildings, about 800,000 sq ft, 22435 Glenn Drive). The fetched page itself returned portfolio boilerplate without these figures, so MW is left blank in the CSV.
- PIN with acreage: 032155119000 (acreage per round 2 layer)
- pre-construction land use: previously developed. Records on the same PIN: ZMAP-1986-0046 "REZONE 16 ACRES FROM R-1 TO PDIP" (1988 completion), STMP-2014-0009 (secure office), B50451390100 guard house (2015). So the 2022 to 2023 work is redevelopment of a business park, not clearing of open land.
- location confidence: high (22435, 22365, 22330 GLENN DR STERLING VA 20164)
- primary sources: LandMARC Plans 032155119000; LandMARC Permits 032155119000; single search ZMAP-2022-0007; https://vantage-dc.com/data-center-locations/north-america/ashburn-ii-virginia/ (opened; specs not present in fetched text)
- leads not usable: Vantage VA2 specs (search summary only); https://vantage-dc.com/.../northern-virginia (404)
- not found: groundbreaking press release on a primary page; announcement date

## Aligned IAD-03

- name: Aligned Energy Data Center (ZMAP name); Relocation Drive (STMP name); IAD-03 (developer name)
- developer: Aligned Data Centers
- county: Loudoun (Sterling, VA 20166)
- status: BUILT; shell Finaled; tenant fit-up CO
- announced_date: 2022-07-25 (press release page date; dateline reads "STERLING, VA – July 26, 2022 –")
- rezoning / approval: PRAP-2022-0010 Applied 02/15/2022 "Request for a ZMAP to rezone property from R-1 to PD-OP and a SPEX to allow increased FAR."; ZMAP-2022-0008 Applied 05/25/2022, Completion 12/13/2023, Approved: "ALIGNED ENERGY DATA CENTER : A Zoning Map Amendment to rezoning the Property from R-1 to PD-OP, which allows data center uses by-right". Site plan STMP-2022-0003 Applied 03/18/2022, Completion 09/19/2022 ("RELOCATION DRIVE : ... (1) ONE DATA CENTER", 22715 RELOCATION DR). Earlier withdrawn plan STPL-2019-0036 Applied 09/10/2019, Withdrawn 06/17/2022 ("WIL-JAC : ... TWO (2) STORY DATA CENTERBUILDING ... SINGLE FAMILY RESIDE"). Note the site plan and building permit were approved before the ZMAP completion date, which is consistent with by-right PD-OP use on part of the land; the record does not explain it.
- groundbreaking / construction start: GBOND-2022-0143 Applied 05/17/2022, Active Bond
- construction_by_date: 2022-10-13 (B20579100100 Issued; Applied 07/14/2022)
- operational date: B20579100100 Finaled 05/16/2024 ("NEW CONSTRUCTION. revisions. electronic copy"); BLDC-2025-040329 Tenant Fit-Up CO 07/23/2026. Developer target: "Phase one delivery of the campus’ first facility, IAD-03, is targeted for Fall 2023."
- MW: 72 MW (press release: "four-story, 72 MW," "430,000 sq. ft. hyperscale data center.")
- PIN with acreage: 045279612000 (acreage per round 2 layer); press release says "the 10-acre campus"
- pre-construction land use: not stated as land cover; rezoned "from R-1 to PD-OP" (R-1 is single-family residential); withdrawn 2019 plan mentions "SINGLE FAMILY RESIDE" (truncated)
- location confidence: high (22715 RELOCATION DR STERLING VA 20166)
- primary sources:
  - LandMARC Plans 045279612000; LandMARC Permits 045279612000; single search ZMAP-2022-0008
  - https://aligneddc.com/?p=3904 : "the development of a second hyperscale data center campus located in Sterling."; "Master-planned for two new buildings, the 10-acre campus will enable Aligned"; "Phase one delivery of the campus’ first facility, IAD-03, is targeted for Fall 2023."; "four-story, 72 MW," "430,000 sq. ft. hyperscale data center."
- leads not usable: https://aligneddc.com/?p=14163 (404); datacenterdynamics article (403)
- not found: operational announcement from the developer

## True North / Compass Datacenters

- name: True North Data (ZMAP and STMP name); Compass Datacenters Loudoun campus
- developer: Compass Datacenters
- county: Loudoun (Leesburg, VA 20175)
- status: BUILT; Certificate of Occupancy on the 2023 permit; Phase 2A plans In Review 2026
- announced_date: 2019-05-14 (construction-start press release date)
- rezoning / approval: ZMAP-2017-0003 Applied 04/17/2017, Completion 01/18/2018, Approved: "TRUE NORTH DATA : Rezone 105 acres to PD-OP to allow data center uses." Site plan STMP-2017-0009 Applied 08/28/2017, Completion 04/25/2018: "TRUE NORTH DATA PH 1 : ... OFFICE PARK FOR A DATA CENTER ... TRANSITIONAL RESIDENTIAL-10 (TR10) ZONING DISTRICT". ZCPA-2020-0003 referenced. VSMP-2019-0004 Applied 01/09/2019, Issued 08/09/2023: "TRUE NORTH DATA PH 2A REQUEST APPROVAL OF A VIRGINIA STORMWATER MANAGEMENT PROGRAM (VSMP) FOR THE DISTURBED AREA OF 16.50 ACRES, IN THE PLANNED DEVELOPMENT- OFFICE PARK (PDOP) ZONING DISTRICT. HV"
- groundbreaking / construction start: X20190350001 (Land Disturbance - Infrastructure/Commercial) Applied 02/19/2019, Issued 04/02/2019, Status Issued: "True North 2 3 DATA CENER BLDGS W/UTILITIES, BONDED GRADING, N 625 (VDOT 643) S DULLES GREENWAY" (42311 THUNDERBALL DR). Developer: "Compass Datacenters is beginning construction of its first data center in Loudoun County, Virginia." (release dated May 14, 2019). Also: "Over the past several months, we’ve been working diligently on the site preparing pads for the first building,"
- construction_by_date: 2019-04-02 (land disturbance permit issued); 2019-05-14 (developer statement). First-building permit from 2019 was not visible in the 30-result permit list for this PIN (the list is dominated by 2023 to 2026 records); B30554590100 New Construction Applied 05/08/2023, Issued 11/15/2023 is the earliest building permit seen.
- operational date: B30554590100 Finalized 07/20/2026, "Issued Certificate of Occupancy" (42370 THUNDERBALL DR); BLDC-2025-014407 to 014411 tenant fit-ups CO 01/2026. No primary record of the 2019 building's completion was captured.
- MW: 75 MW campus, 6 MW first building (press release: "The 6MW building is on Compass’ Loudoun campus, which is planned for 500,000 square feet and 75MW of critical IT capacity."); "Loudoun County is the home of Compass’ 75MW, 100-acre hyperscale campus." (why-northern-virginia page)
- PIN with acreage: 194103673000 (acreage per round 2 layer; ZMAP says 105 acres rezoned)
- pre-construction land use: not stated as land cover; prior zoning "TRANSITIONAL RESIDENTIAL-10 (TR10)" per STMP-2017-0009
- location confidence: high (42247, 42311, 42370 THUNDERBALL DR LEESBURG VA 20175)
- primary sources:
  - LandMARC Plans 194103673000; LandMARC Permits 194103673000 (30 results); single search ZMAP-2017-0003
  - https://www.compassdatacenters.com/news/compass-datacenters-begins-construction-on-75mw-data-center-campus-in-northern-virginia/ (dated May 14, 2019, Dallas dateline), quotes above; also "I’m thrilled to see Compass breaking ground on the first building of their Loudoun campus,"
  - https://www.compassdatacenters.com/why-northern-virginia/ quote above
- leads not usable: news summaries that the Board approved ZMAP-2017-0003 on 01/18/2018 by a 5 to 4 vote and that site work was planned for Feb 2018 (search summaries only; the county Completion date 01/18/2018 is the primary confirmation of the approval date)
- not found: 2019 building permit number; completion record for the first building

## ML-AI QCC / Quarry Commerce Center

- name: Quarry Commerce Center (ZMAP and STMP name); ML-AI QCC per county layer (round 2)
- developer: not shown on cards
- county: Loudoun (Chantilly, VA 20152)
- status: BUILT
- announced_date: not found
- rezoning / approval: PRAP-2017-0063 "rezone 43 acres from CLI and MR-HI to PD-GI" (paraphrase of excerpt); ZMAP-2017-0004 Applied 09/13/2017, Completion 02/06/2018, Approved: "QUARRY COMMERCE CENTER : ZMAP to convert form CLI and MR-HI zoning to PD-GI under the Revised 1993 ZO for data centers." Site plan STMP-2017-0012 Applied 11/21/2017, Completion 08/10/2018: "DATA CENTER AND GUARDHOUSE TOTALING FIVE HUNDRED THIRTEEN T" (truncated), 43956 JOHN MOSBY HWY CHANTILLY VA 20152
- groundbreaking / construction start: GBOND-2018-0064 Applied 02/07/2018, Completed (25800 SUTTON BAY PLZ)
- construction_by_date: 2018-05-17 (B80278520100 Issued; Applied 04/05/2018); 2018-07-11 (B80324090100); 2018-08-24 (B80357790100)
- operational date: B80278520100 Finaled 01/02/2019 ("SHELL BUILDING / WARM LIT", 25430 SUTTON BAY PLZ); B80324090100 Finaled 04/01/2019 (25420 SUTTON BAY PLZ); B80357790100 Finaled 04/01/2019 (25390 SUTTON BAY PLZ); tenant fit-ups Finaled 2019 to 2020
- MW: not found
- PIN with acreage: 097398776000 (acreage per round 2 layer; PRAP says 43 acres)
- pre-construction land use: not stated as land cover; prior zoning "CLI and MR-HI" (MR-HI is the county's mineral resource heavy industry district, so quarry-related use is likely but not stated in the record)
- location confidence: high (25390, 25420, 25430, 25800 SUTTON BAY PLZ CHANTILLY VA 20152)
- primary sources: LandMARC Plans 097398776000; LandMARC Permits 097398776000; single search ZMAP-2017-0004
- leads not usable: none
- not found: developer page; MW; announcement

## Proposed CSV rows

Header (same as round 2):

```
site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,construction_by_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes
```

Rows (groundbreaking_date = earliest grading bond, land disturbance permit or early-grading plan on the PIN in 2017+; construction_by_date = first building permit issued; operational_date = first New Construction permit Finaled or CO; source_url = LandMARC plan search for the PIN unless stated):

```
VA-LOU-01,Microsoft Arcola Business Park IAD11,Microsoft,VA,Loudoun,,built,,2005-11-09,2021-04-30,2021-10-12,2024-01-31,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=203354208000,county permit portal,"41840 Growth Mindset Ln Aldie VA 20105; PIN 203354208000 (64.758 ac)",high,county parcel polygon (not downloaded),yes,"GBOND-2021-0010 grading bond 2021-04-30; B10394840200 CO finalized 2024-01-31; IAD12/IAD13 permits issued 2024-05-16 and 2024-06-25 still In Review; rezoning is 2005 settlement ZMAP-2005-0036; pre-construction land cover not stated"
VA-LOU-02,Amazon ICSP @ Arcola,Amazon,VA,Loudoun,,built,,2015-11-20,2015-10-20,2015-12-08,2017-03-22,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=162392026000,county permit portal,"42911 Arcola Blvd Sterling VA 20166; PIN 162392026000 (63.539 ac)",high,county parcel polygon (not downloaded),no,"Campus graded 2015-2016 (GBOND-2015-0008, GBOND-2016-0195), before Sentinel-2 window; later permits 2017-06-28, 2018-03-29, 2020-09-28, 2020-12-11 are infill; use only as pre-2017 built control"
VA-LOU-03,Microsoft Compass Creek IAD01,Microsoft,VA,Loudoun,,built,,,2019-12-03,2020-03-17,2021-10-22,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=235297431000,county permit portal,"19515 Compass Creek Pkwy Leesburg VA 20175; PIN 235297431000 (311.384 ac)",high,county parcel polygon (not downloaded),yes,"CPAP-2019-0029 early grading approved 2019-12-03; GBOND-2019-0012 2019-12-09; second bldg B00263240100 issued 2020-08-24 finaled 2022-03-01; IAD02/04/05 phases 2022-2024; parcel annexed to Town of Leesburg; Town approval dates (search summary only) 2019-11-26 and 2020-05-26; parcel much larger than building pads"
VA-LOU-04,Waterside North Land Bay B,,VA,Loudoun,,built,,2019-12-11,2019-03-13,2020-07-08,2020-11-05,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=034385918000,county permit portal,"22940 Platform Plz Sterling VA 20166; PIN 034385918000",high,county parcel polygon (not downloaded),yes,"ZMAP-2018-0011 approved 2019-12-11 (PD-CC(SC) to PD-IP); grading bonds 2019-03-13, 2019-05-10, 2020-04-10, 2020-09-04; Building C B10336680100 issued 2021-06-07 finaled 2022-07-20; developer not on county cards"
VA-LOU-05,Project Nova / SDC Ashburn I,,VA,Loudoun,,built,,2019-10-10,2020-01-23,2020-06-16,2021-04-02,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=062159785000,county permit portal,"44254 Import Plz Ashburn VA 20147; PIN 062159785000",high,county parcel polygon (not downloaded),yes,"ZMAP-2019-0002 approved 2019-10-10 (approx 23.15 ac); STMP-2019-0011 approved 2020-04-13 (four data centers); GBOND-2020-0038 2020-01-23; second shell B00317090100 issued 2020-08-10 finaled 2021-07-20; Sentinel Data Centers purchase 2018 is a search-summary lead only"
VA-LOU-06,Loudoun Gateway Center (Amazon IAD214),Amazon,VA,Loudoun,,built,,2019-10-17,2022-08-22,2023-03-20,2024-10-25,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=045195615000,county permit portal,"22760 Pacific Blvd Sterling VA 20166; PIN 045195615000",high,county parcel polygon (not downloaded),yes,"ZRTD-2018-0008 zoning conversion approved 2019-10-17 (PD-IP to PD-IP); STMP-2021-0020 approved 2023-06-05 (+/- 277,800 SF); GBOND-2022-0024 2022-08-22 released 2025-12-05; B20590530100 CO 2024-10-25; further COs 2024-12-17 and 2025-01-21"
VA-LOU-07,Vantage VA2 (VA21 VA22),Vantage Data Centers,VA,Loudoun,,built,,2023-02-22,2022-07-22,2023-04-11,2024-04-26,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=032155119000,county permit portal,"22435 Glenn Dr Sterling VA 20164; PIN 032155119000",high,county parcel polygon (not downloaded),redevelopment only,"ZMAP-2022-0007 approved 2023-02-22; GBOND-2022-0028 2022-07-22; three New Construction permits issued 2023-04-11, 2023-06-21, 2023-07-10 with COs 2024-04-26 (x2) and 2025-02-18; parcel was an existing PD-IP business park (ZMAP-1986-0046, guard house 2015) so no open-land clearing; 96 MW and 18 ac are search-summary only"
VA-LOU-08,Aligned IAD-03,Aligned Data Centers,VA,Loudoun,72,built,2022-07-25,2023-12-13,2022-05-17,2022-10-13,2024-05-16,https://aligneddc.com/?p=3904,developer press release + county permit portal,"22715 Relocation Dr Sterling VA 20166; PIN 045279612000",high,county parcel polygon (not downloaded),yes,"ZMAP-2022-0008 (R-1 to PD-OP) completion 2023-12-13 but STMP-2022-0003 approved 2022-09-19 and permit B20579100100 issued 2022-10-13 preceded it; GBOND-2022-0143 2022-05-17; press release: 10-acre campus, 430,000 sq ft, four-story 72 MW, phase one targeted Fall 2023; tenant fit-up CO 2026-07-23; LandMARC search URL for PIN 045279612000 as second source"
VA-LOU-09,True North / Compass Datacenters Loudoun,Compass Datacenters,VA,Loudoun,75,built,2019-05-14,2018-01-18,2019-04-02,2019-05-14,2026-07-20,https://www.compassdatacenters.com/news/compass-datacenters-begins-construction-on-75mw-data-center-campus-in-northern-virginia/,developer press release + county permit portal,"42311 Thunderball Dr Leesburg VA 20175; PIN 194103673000",high,county parcel polygon (not downloaded),yes,"ZMAP-2017-0003 (105 ac to PD-OP from TR-10) approved 2018-01-18; STMP-2017-0009 approved 2018-04-25; land disturbance permit X20190350001 issued 2019-04-02 (bonded grading, 2 to 3 data center bldgs); developer says construction began May 2019 after months of pad preparation, first bldg 6 MW of 75 MW campus; operational_date is the CO of the 2023 permit B30554590100, the 2019 building's permit and completion were not found; LandMARC search URL for PIN 194103673000 as second source"
VA-LOU-10,Quarry Commerce Center (ML-AI QCC),,VA,Loudoun,,built,,2018-02-06,2018-02-07,2018-05-17,2019-01-02,https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd#/search?m=3&ps=50&pn=1&em=true&st=097398776000,county permit portal,"25430 Sutton Bay Plz Chantilly VA 20152; PIN 097398776000",high,county parcel polygon (not downloaded),yes,"ZMAP-2017-0004 (CLI and MR-HI to PD-GI, approx 43 ac) approved 2018-02-06; GBOND-2018-0064 2018-02-07; STMP-2017-0012 approved 2018-08-10; three shell permits issued 2018-05-17, 2018-07-11, 2018-08-24 finaled 2019-01-02 and 2019-04-01; prior MR-HI zoning suggests quarry-related land, not stated"
```

Note on the rezoning_date column: for sites 1 and 2 the value is the historic rezoning on record (2005, and the 2015 site plan approval for site 2 since no ZMAP is in the 2017+ window); for site 3 no ZMAP exists on the PIN and the cell is blank. The analyzable column uses "redevelopment only" for site 7 rather than yes/no; change to the project's own vocabulary when merging.

## Blocked URLs

Not retried, per round 1 and round 2 lists: henrico.gov, henrico.us, vedp.org, deq.virginia.gov, eservice.pwcgov.org, permits.performance.gov, businesswire.com, web.culpepercounty.gov.

New this round:

- https://leesburgva.gov/home/showpublisheddocument/41420/638487784977900000 : 403 (Town of Leesburg data center presentation; approval dates taken from search summary only)
- https://www.leesburgva.gov/ (second Town document URL attempted for Microsoft site plan) : 403
- https://www.dhcd.virginia.gov/ two document URLs : 404
- petersoncos.com two URLs : 404
- https://www.loudoun.gov/FAQ.aspx?QID=1800 : 404
- https://aligneddc.com/?p=14163 : 404
- https://vantage-dc.com/data-center-locations/north-america/northern-virginia/ : 404
- datacenterdynamics.com article on Aligned Sterling : 403
- LandMARC backend https://loudouncountyvaeg.tylerhost.net/prod/selfservice/LoudounCountyVAProd/api/energov/search/search : a direct POST was refused by the session's permission layer ("Unauthorized Access"); not retried. All LandMARC data above came from the public web UI in the built-in browser pane, with no login.

No CAPTCHA or login interstitial was met on LandMARC or any opened page.

## Queries run and not run

Web searches run (about 21):
1. Loudoun County LandMARC permit search data center
2. ZMAP-2019-0002 Loudoun Project Nova
3. ZMAP-2018-0011 Waterside Loudoun
4. Town of Leesburg TLSP Microsoft Compass Creek data center site plan
5. Vantage VA2 Sterling groundbreaking Glenn Drive
6. ZMAP-2017-0003 True North Loudoun approval
7. ZMAP-2017-0004 Quarry Commerce Center Loudoun
8. site:lfportal.loudoun.gov ZMAP-2017-0003 (and the other case numbers)
9. site:lfportal.loudoun.gov True North Data
10. Vantage Data Centers VA2 press release Sterling
11. Project Nova Sentinel Data Centers Ashburn SDC Ashburn I
12. Aligned ZMAP-2022-0008 Loudoun
13. Waterside North rezoning Loudoun data center 2019
14. leesburgva.gov Microsoft data center site plan approval
15. Compass Datacenters True North Loudoun construction begins
16. vantage-dc.com VA2 Ashburn II
17. Aligned Sterling Relocation Drive rezoning R-1
18. Leesburg Town Council minutes Microsoft Compass Creek dates
19. Loudoun Board of Supervisors January 18 2018 True North vote
20. Aligned IAD-03 Sterling campus page
21. aligneddc.com news IAD-03

Fetches: about 22 WebFetch calls (loudoun.gov landmarc page, Data Center Dashboard page, DocumentCenter 222193 and 167032, lfportal resolution index, Data Centers Land Use page, Compass press release and why-northern-virginia page, Aligned ?p=3904, Vantage Ashburn II page, plus the blocked ones above); 2 curl GETs of the LandMARC portal HTML and JS to learn the public search URL pattern; about 35 LandMARC searches in the browser pane (Plans and Permits for each of the ten PINs, plus single-number searches for ZMAP-2017-0003, ZMAP-2017-0004, ZMAP-2018-0011, ZMAP-2019-0002, ZMAP-2022-0007, ZMAP-2022-0008, ZRTD-2018-0008, B10394840200, BLDC-2024-000500, BLDC-2024-000479, B70267480100, B80220930100, B90305250100, B00261830100, B00327600100, B10481290100, B00227720100, B00263240100, B10443020100, B00228740100, B10336680100, B00254800100, B00317090100, B20590530100, CPAP-2020-0022).

Stopped with queries not run (budget and scope):
- LandMARC single searches for B20499950100 (Waterside), B20481390100 (Project Nova) listed in round 2
- LandMARC Permits for PIN 194103673000 filtered to 2018 to 2020 to find the first True North building permit (the 30-result list ended at 2019 land disturbance and VSMP records)
- LandMARC record detail pages and attachments (staff reports often describe existing conditions, which would fill the pre-construction land use field); only result cards were read
- Town of Leesburg Planning Commission or Town Council minutes for the Microsoft Compass Creek site plan approvals (TLSP case numbers), since leesburgva.gov returned 403
- Loudoun Board of Supervisors Granicus action items for ZMAP-2017-0003, ZMAP-2017-0004, ZMAP-2018-0011, ZMAP-2019-0002, ZMAP-2022-0007, ZMAP-2022-0008 (county Completion dates were accepted as the approval dates)
- Developer operational statements for Vantage VA2, Microsoft Compass Creek, Amazon Loudoun Gateway, Quarry Commerce Center and Waterside North
- Any Fairfax, Prince William or Henrico sites (out of this round's scope)
