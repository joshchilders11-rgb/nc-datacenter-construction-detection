# Primary-source search, South Carolina positive controls, round 2, run 2026-12-03

Companion to controls_south_carolina.md (round 1, same folder; not modified). This round went after the records round 1 did not reach: NPDES construction stormwater (SCR100000) coverage for the named sites, Dorchester FILOT ordinances on other hosts, Berkeley and York County agenda hosts, and new developer pages.

## Summary

- Sites now meeting all of (a) construction-start date from a primary record, (b) parcel or address from a primary record, (c) operating or finished: **2**. DC BLOX Greenville (round 1 control, now with a state-issued stormwater coverage date of 2021-02-04 for 33 Global Drive) and **DC BLOX North Augusta, Aiken County** (new: stormwater coverage issued 2025-05-15 for "EARLY SITEWORKS PACKAGE OF DC BLOX AGS01", 0 Atomic Road, North Augusta; developer page gives 11144 Atomic Rd, Beech Island, and the status word "Operational"). Both are small footprints (37,000 sq ft building at North Augusta; 6 to 8.5 acres at Greenville).
- Construction-period controls (meet (a) and (b), fail or unresolved on (c)): **3**. QTS York County (coverage SCR10ZFU3 issued 2024-08-09 at 2143 Hands Mill Highway, Rock Hill; developer says no building is operational); Google Ridgeville / "PROJECT DAWSON" (coverage SCR10ZEHD issued 2024-01-24 at 1020 Research Center Dr; phase 2 SCR10ZJ70 issued 2025-08-20 at 1055 Research Center Drive; status conflicting between two Google pages); Google St. George (no stormwater coverage found under any name tried; address 550 Sugar Hill Road from the SCDES air permit; Google's 2025-10-13 post says both Dorchester sites were still under construction).
- The key new source is the EPA ECHO facility search (echodata.epa.gov REST services), which mirrors SCDES-issued SCR100000 coverages in ICIS-NPDES with coverage ID, facility name, street, city, county, lat/long, issue date, effective date, expiration and termination dates. It does not carry TMS numbers, disturbed acreage, or the NOI itself; those remain only in SCDES ePermitting (login) or the delegated county program. The project owner should decide whether a federal mirror of a state coverage counts as the state record; it is a government database, not a news site, and the values below are exact field values as returned.
- SCDES's own Air Permit Coverage search (apps.des.sc.gov/PermitCoverage) is an interactive form for air permits only; no GET query interface was visible. Recorded as not usable.
- Still blocked: Berkeley County agendas host (agendas.berkeleycountysc.gov, HTTP 403), York County SC Agenda Center (yorkcountysc.gov/AgendaCenter, HTTP 403), Dorchester County site (not retried). Dorchester FILOT ordinance 23-24 (Autumn Timber LLC) was not found on Municode, Legistar, Granicus, SC Commerce or the Secretary of State; the Wayback Machine availability API was not fetched because the tool permission was denied. No TMS numbers were recovered for any site this round.
- Google Berkeley County expansion buildings: no SCR100000 coverage naming Google was found in Moncks Corner (all 214 rows read) or Goose Creek (about 171 of 197 rows read). Two code-named coverages sit at the Mount Holly Commerce Park entrance on US 52 (PROJECT MAVERICK, issued 2021-01-06, 2486 US Highway 52; and the park's own MOUNT HOLLY COMMERCE PARK IMPROVEMENTS PHASE 1, issued 2020-07-17, 2482 HWY 52) but nothing ties them to Google. Still fails (a) and (b).
- Meta Aiken County: no coverage found in Graniteville under Meta, Facebook, Sage Mill data center, or the tracker code name; fails (b) and (c).
- Budget used: 27 web searches of about 40; 43 fetch attempts of about 50 (3 returned 403, 2 returned 404, 1 denied by tool permission, 1 was a wrong-county host).

Conventions: dates YYYY-MM-DD; blank where the record is silent. Quotes are exact unless marked "fetch tool summary" (wording as returned by the fetch tool's summary of the page) or "paraphrased; verify wording" (search-engine snippet, page not opened). ECHO field values are quoted exactly as returned. No person's name is recorded as a parcel owner. News, DataCenterMap, Baxtel, Cleanview, More Than Just Parks and Law Insider are leads only.

ECHO query form used (GET): https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_ct=CITY&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON (or p_fn=NAME in place of p_ct). Column IDs from https://echodata.epa.gov/echo/cwa_rest_services.metadata?output=JSON: 58 CWP_ISSUE_DATE "Date the permit was issued"; 59 CWP_EFFECTIVE_DATE; 60 CWP_TERMINATION_DATE; 61 CWP_EXPIRATION_DATE; 53 CWP_PERMIT_STATUS_DESC; 26/27 FAC_LAT/FAC_LONG (NAD83). All SCR10 records below carry MasterExternalPermitNmbr "SCR100000" and CWPPermitTypeDesc "General Permit Covered Facility". SCDES guidance (search snippet of des.sc.gov stormwater pages, paraphrased; verify wording) is that land-disturbing activity must wait for the SCDES NPDES permit letter, so the coverage issue date is the earliest lawful land-disturbance date, not proof that clearing began that day.

## Site 1: DC BLOX Greenville (meets a, b, c; upgraded with a state record)

- name: DC BLOX Greenville data center
- developer: DC BLOX
- county: Greenville
- status: operating (round 1: developer release 2022-01-04)
- announced_date: 2020-09-09 (round 1)
- rezoning or approval date: not found
- groundbreaking or construction-start date: 2021-02-04 (ECHO: coverage SCR10Z7F5, "DC BLOX DATA CENTER - GREENVILLE", CWPIssueDate "02/04/2021", CWPEffectiveDate "02/04/2021"). Developer release 2021-04-01 "has initiated construction" (round 1). The two dates are consistent (coverage first, construction announced eight weeks later).
- construction_by_date: 2021-04-01 (developer release, round 1)
- operational date: 2022-01-04 (round 1)
- MW: round 1 values (3 MW phase 1, expandable to 18)
- TMS or address with acreage: "33 GLOBAL DRIVE", "CITY OF GREENVILLE", county "Greenville" (ECHO record SCR10Z7F5); FacLat "34.80699", FacLong "-82.344807". A second coverage on the same site: "DC BLOX GSP - 5 MW EXPANSION", "33 GLOBAL DRIVE", "GREENVILLE", 29607, NPDESIDs "SCR10Z7F5 SCR10ZL6F", CWPIssueDate "06/11/2026", status "Effective", expiration "06/10/2031". The 2021 coverage shows CWPPermitStatusDesc "Terminated", CWPTerminationDate "02/05/2026", CWPExpirationDate "02/03/2026". No TMS. Acreage from round 1 developer releases (6 or 8.5 acres).
- pre-construction land use: not stated in any record.
- location confidence: address (plus ECHO point coordinates)
- Primary sources opened this round:
  - https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_fn=BLOX&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON : values quoted above.
- Leads not usable: none new.
- Not found: Greenville County land-disturbance permit (the county is a delegated program; its permit would carry the TMS), TMS, pre-construction land cover statement.
- Note for the imagery test: a 2026-06-11 coverage for a 5 MW expansion means new disturbance on the same parcel in mid-2026; keep the test window before that.

## Site 2: DC BLOX North Augusta, Aiken County (meets a, b, c; new)

- name: DC BLOX North Augusta data center (developer page heading "DATA CENTER North Augusta"; ECHO names "EARLY SITEWORKS PACKAGE OF DC BLOX AGS01" and "DC BLOX AGS1-A OFFSITE SANITARY SEWER EXTENSION")
- developer: DC BLOX
- county: Aiken
- status: operating (developer page status word "Operational" under the Building label; "1.25 MW currently installed critical IT load; designed for up to 5MW at full design")
- announced_date: 2024-11-14 (BusinessWire release "DC BLOX to Develop Four Southeastern Hyperscale Edge Node Data Centers", https://www.businesswire.com/news/home/20241114197600/en, not opened; BusinessWire returned 403 in round 1. A dcblox.com copy was not found: the guessed URL returned 404 and page 1 of 13 of the dcblox.com news archive had no South Carolina item. Date from search results only; verify.)
- rezoning or approval date: not found
- groundbreaking or construction-start date: 2025-05-15 (ECHO: "EARLY SITEWORKS PACKAGE OF DC BLOX AGS01", NPDESIDs "SCR10ZHM9", CWPIssueDate "05/15/2025", CWPEffectiveDate "05/15/2025", CWPPermitStatusDesc "Effective", CWPExpirationDate "05/14/2030"). Related: "DC BLOX AGS1-A OFFSITE SANITARY SEWER EXTENSION", "SCR10ZHXK", "AUGUSTA RD", "BEECH ISLAND", Aiken, 29842, CWPIssueDate "07/08/2025".
- construction_by_date: 2025-05-15 (coverage issue date; no record says when clearing began)
- operational date: not dated. Developer page shows "Operational" with no opening date; page copyright "Copyright © 2026 DC BLOX". Treat as operating by 2026-12-03 (date read).
- MW (primary): "5 Critical MW (Committed & Planned)"; "1.25 MW currently installed critical IT load; designed for up to 5MW at full design" (developer page)
- TMS or address with acreage: developer page "11144 Atomic Rd" / "Beech Island, South Carolina 29842"; ECHO "0 ATOMIC ROAD", "NORTH AUGUSTA", county "Aiken", 29841, FacLat "33.49526", FacLong "-81.94567". Building "37,000 sq. ft. total building, 16,200 sq. ft. of data hall space". No TMS, no acreage.
- pre-construction land use: not stated. Developer page: DC BLOX is "excited to become part of this community as we develop our North Augusta data center".
- location confidence: address (two addresses on the same road from two records; the ECHO point should be checked against the Aiken County parcel layer)
- Primary sources opened:
  - https://www.dcblox.com/data-centers/north-augusta/ : "DATA CENTER North Augusta"; "11144 Atomic Rd"; "Beech Island, South Carolina 29842"; "Operational"; "37,000 Square Feet"; "1.25 MW currently installed critical IT load; designed for up to 5MW at full design"; "5 Critical MW (Committed & Planned)" (fetch tool summary; fragments as returned)
  - https://www.dcblox.com/data-centers/ : lists "North Augusta" with detail URL above; page gives aggregate status only, "(Operational & in Development)" for 15 campuses (fetch tool summary)
  - ECHO p_fn=BLOX query (URL under Site 1): values quoted above.
- Leads not usable: Cleanview "DC Blox North Augusta Data Center Campus (Project Wisteria)" (status "under construction"); DataCenterMap (status "Planned", 11144 Atomic Rd); Baxtel; Bisnow; datacenterhawk "Atomic Road". Trackers disagree with the developer; the developer's page is used.
- Not found: Aiken County Council FILOT ordinance or "Project Wisteria" record (search found none on aikencountysc.gov), TMS, opening date, pre-construction land use.
- Caution: 37,000 sq ft building is a very small footprint for 10 m pixels; the site pad and parking may still read as a clearing.

## Site 3: QTS York County (meets a, b; fails c; construction-period control)

- name: QTS York County Data Center (ECHO names "PROJECT MCFLY - QTS CLT 1 - PH01", "PROJECT MCFLY- QTS CLT 1- PHPC", "QTS CLT1 CAMPUS")
- developer: QTS
- county: York
- status: under construction (round 1 developer page: "None of the buildings are completed or operational yet.")
- announced_date: 2023-09-19 (round 1, governor's release)
- rezoning or approval date: not found. York County's September 2023 fee agreement ordinance remains unread: yorkcountysc.gov Agenda Center returned 403; codelibrary.amlegal.com returned 403 in round 1; no yorkcountysc.gov document surfaced in search.
- groundbreaking or construction-start date: 2024-08-09 (ECHO: "PROJECT MCFLY- QTS CLT 1- PHPC", NPDESIDs "SCR10ZFU3", CWPIssueDate "08/09/2024", CWPEffectiveDate "08/09/2024", CWPExpirationDate "08/08/2029", status "Effective"). "PHPC" is not expanded in the record. Later coverages: "PROJECT MCFLY - QTS CLT 1 - PH01", "SCR10ZH99", CWPIssueDate "03/28/2025", CWPEffectiveDate "10/27/2026", CWPExpirationDate "03/28/2030"; "QTS CLT1 CAMPUS", NPDESIDs "SCR10ZJ27 SCR10ZKWN", CWPIssueDate "07/29/2025" and "04/30/2026". ECHO detailed report for SCR10ZH99: one inspection "01/29/2026" (Base Program - Evaluation), "Notice of Noncompliance Issued" dated "02/05/2026", current status "No Violation Identified"; for SCR10ZFU3: inspection "02/19/2026".
- construction_by_date: 2026-01-29 (state inspection of an active construction stormwater site; ECHO DFR). The developer page (round 1) also said two buildings under construction, undated.
- operational date: blank
- MW: not disclosed (round 1)
- TMS or address with acreage: ECHO "2143 HANDS MILL HIGHWAY", "ROCK HILL", county "York", 29732 (also "2143 HANDS MILL HWY", 29745 on the PHPC record); FacLat "35.035371", FacLong "-81.103412" (PH01); "35.034778", "-81.104783" (campus). Developer page (round 1): "2286 Guardian Road, Rock Hill, South Carolina 29732"; "approximately 109 acres" phase 1. The two addresses differ; both are primary; the ECHO point can be checked against York County's Parcels layer (layer 7 of the Landrecords_Service, round 1). No TMS.
- pre-construction land use: not stated.
- location confidence: address (with coordinates)
- Primary sources opened:
  - https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_fn=QTS&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON : values quoted above.
  - https://echodata.epa.gov/echo/dfr_rest_services.get_dfr?p_id=SCR10ZH99&output=JSON : "Construction Stormwater"; status "Effective"; expiration "03/28/2030"; inspection "01/29/2026"; "Notice of Noncompliance Issued" "02/05/2026"; "No Violation Identified".
  - https://echodata.epa.gov/echo/dfr_rest_services.get_dfr?p_id=SCR10ZFU3&output=JSON : expiration "08/08/2029"; inspection "02/19/2026".
- Leads not usable: WRHI, WSOC, WBTV, Herald/Yahoo articles on "Project Cobra" (approval September 2023; land at 2107 and 2157 Hands Mill Highway; all news); Commercial Property Executive (round 1).
- Not found: York County ordinance number and TMS exhibit, building permits for Guardian Road, any record that a building is finished.

## Site 4: Google Ridgeville, Dorchester County (Pine Hill Business Campus; ECHO "PROJECT DAWSON"; meets a, b; c unresolved)

- name: Google Ridgeville campus (SCDES permittee Autumn Timber LLC; stormwater coverage names "PROJECT DAWSON" and "PROJECT DAWSON PHASE 2")
- developer: Google (per governor's release 2024-09-26, round 1). The link from "Project Dawson" and Autumn Timber LLC to Google rests on news (DCD: Google confirmed it is behind Project Dawson; lead only). The geographic tie is primary: the SCDES air permit to Autumn Timber LLC is addressed "Research Center Drive, Ridgeville, South Carolina 29472" and the PROJECT DAWSON coverages are at 1020 and 1055 Research Center Drive.
- county: Dorchester
- status: conflicting. Google's South Carolina page lists under 2024: "Google opens our newest data center in Dorchester County, South Carolina." Google's 2025-10-13 blog post says the investment will "support the continued construction of two new sites in Dorchester County". The same Google page names the state's locations as "Moncks Corner, Summerville, and St. George" and does not mention Ridgeville. Which Dorchester facility "opened" in 2024 is not stated. Treat operating status as unknown.
- announced_date: 2024-09-26 (round 1, governor's release)
- rezoning or approval date: Ordinance 23-24 (FILOT with Autumn Timber LLC) listed on the county's 2023 ordinances page; Resolution 23-30 adopted 10/02/2023 giving preliminary approval of incentives to "Autumn Timber LLC"; Resolution 24-06 adopted 02/05/2024 (revised development and water supply and sewer agreement); Ordinance 24-05 amending the 2018 Comprehensive Plan future land use map for about 231 acres at Research Center Drive near Ridgeville, TMS 157-00-00-001, from East Edisto Overlay to Employment; Planning Commission agenda 2023-12-14 with the same TMS and rezoning request "RR #909" on Research Center Drive. All from search snippets of dorchestercountysc.gov pages (paraphrased; verify wording); the host was not retried. No ordinance text, adoption date for 23-24, or TMS exhibit was read. Whether TMS 157-00-00-001 is the Project Dawson parcel is not shown by any record opened.
- groundbreaking or construction-start date: 2024-01-24 (ECHO: "PROJECT DAWSON", "1020 REASEARCH CENTER DR" (spelling as in source), "RIDGEVILLE", county "Dorchester", 29472, NPDESIDs "SCR10ZEHD", CWPIssueDate "01/24/2024", CWPEffectiveDate "01/24/2024", status "Effective", CWPExpirationDate "01/23/2029", FacLat "32.962676", FacLong "-80.305935"). Phase 2: "PROJECT DAWSON PHASE 2", "1055 RESEARCH CENTER DRIVE", "SCR10ZJ70", CWPIssueDate "08/20/2025", FacLat "32.9623", FacLong "-80.305884". SCDES air construction permit CP-50000183 v1.0 to Autumn Timber LLC issued 2024-11-13 (round 1; application received 2024-03-22).
- construction_by_date: 2025-10-13 (Google blog: "continued construction of two new sites in Dorchester County")
- operational date: blank (see status)
- MW: not in any primary record (Cleanview "80 MW", lead only)
- TMS or address with acreage: 1020 and 1055 Research Center Drive, Ridgeville 29472 (ECHO); "Research Center Drive, Ridgeville, South Carolina 29472" (SCDES Department Decision header). No TMS from an opened record; TMS 157-00-00-001 and 231 acres from county snippets (paraphrased; not tied to this project by a record). Neighbouring county-park coverages at the same road for context: "MASS GRADING AT PARCEL P-1 OF PINE HILL BUSINESS CAMPUS", "INTERSECTION OF BROADBANK CT. AND RESEARCH CENTER", NPDESIDs "SCR10ZADC SCR10ZHR2 SCR10ZHVB", issue dates "05/02/2022", "06/04/2025", "06/25/2025", FacLat "32.958691", FacLong "-80.300231"; "PINE HILL BUSINESS PARK - PHASE I", "RESEARCH CENTER DRIVE", "SCR10ZK7N", "01/28/2026". These are a different point (about 0.6 km east-southeast of the Dawson point) and are not assumed to be Google.
- pre-construction land use: not stated by any record. Bridge Commercial offering (lead only, not opened) describes the park as purchased by the county in 2019.
- location confidence: address (with coordinates)
- Primary sources opened:
  - https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_ct=Ridgeville&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON : values quoted above (82 facilities, not truncated).
  - https://www.des.sc.gov/sites/des/files/Documents/BAQ/Autumn%20Timber/Department%20Decision%20for%20AIR-Construction%20Permit%20-%20CP-50000183%20v1.0.pdf (saved, read with pdftotext): header "Autumn Timber LLC / Research Center Drive / Ridgeville, South Carolina 29472"; "Permit Number: CP-50000183 v1.0"; "Agency Air Number: 0900-0144"; "Issue Date: November 13, 2024"; "A public hearing was held by SCDES's Bureau of Air Quality on October 15, 2024".
  - https://www.datacenters.google/locations/south-carolina/ : "Our three facilities in South Carolina (across Berkeley and Dorchester counties)"; "including at our South Carolina locations in Moncks Corner, Summerville, and St. George."; 2024 milestone "Google opens our newest data center in Dorchester County, South Carolina."; "Since the Berkeley County, South Carolina data center was built in 2007, Google has invested more than $13 billion" (fetch tool summary; quoted fragments as returned)
  - https://blog.google/company-news/inside-google/company-announcements/google-american-innovation-south-carolina/ : dated "Oct 13, 2025"; "Google is announcing a new $9 billion investment in South Carolina through 2027."; "This funding will expand our Berkeley County data center campus"; "support the continued construction of two new sites in Dorchester County" (fetch tool summary)
- Leads not usable: DCD articles (Google confirms Project Dawson; construction to begin 2024-08-09; 1055 Research Center Drive; 230 or 231 acres; $510 million); Charleston Digital Corridor; Cleanview "Project Dawson/Mallard"; DataCenterMap; Baxtel; More Than Just Parks.
- Not found: Ordinance 23-24 text and TMS exhibit on any non-county host; a primary record tying Project Dawson or Autumn Timber LLC to Google; a dated primary record that this campus is operating; pre-construction land use.
- Blocked or not attempted: dorchestercountysc.gov (not retried); archive.org Wayback availability API (tool permission denied; not fetched).

## Site 5: Google St. George, Dorchester County (Winding Woods Commerce Park; permittee Gannett Enterprises LLC; meets a from the air permit, b; fails c)

- name: Google St. George campus (SCDES permittee Gannett Enterprises LLC)
- developer: Google (governor's release 2024-09-26 names Winding Woods Commerce Park; the SCDES record names only Gannett Enterprises LLC; round 1)
- county: Dorchester
- status: under construction as of 2025-10-13 (Google blog, "continued construction of two new sites in Dorchester County"). Google's South Carolina page lists "St. George" among its locations without a date.
- announced_date: 2024-09-26 (round 1)
- rezoning or approval date: not found (the Gannett / Winding Woods FILOT ordinance was not found on any non-county host; search 21 returned only dorchestercountysc.gov pages)
- groundbreaking or construction-start date: blank from stormwater records. No SCR100000 coverage in ECHO for St. George, Reevesville, or statewide name searches for "Gannett Enterprises" or "Evergreen" matches this site. The only coverage on Sugar Hill Road is a utility line: "INDIAN FIELD - SUGAR HILL #1 AND #2 230KV LINE PROJECT", "SCR10ZKMC", "INDIAN FIELD CIRCLE AND HWY 15 NORTH", CWPIssueDate "03/23/2026" (a transmission line, not the site). A county-park grading coverage exists: "MASS GRADING AT PARCEL P-20 AT THE WINDING WOODS COMMERCE PARK", "SCR10ZCNB", "0.7 MILES FROM THE INTERSECTION OF HWY 76 AND WIND" (truncated in source), CWPIssueDate "04/03/2023", FacLat "33.181944", FacLong "-80.526944"; no record ties Parcel P-20 to Google. Air construction permit CP-50000227 v1.0 issued 2024-12-19 (application received 2024-08-14) remains the only dated state construction approval (round 1).
- construction_by_date: 2025-10-13 (Google blog)
- operational date: blank
- MW: blank
- TMS or address with acreage: "550 Sugar Hill Road / St. George, South Carolina 29477 / Dorchester County" (SCDES permit header). No TMS, no acreage.
- pre-construction land use: not stated by a record (round 1 notes a public comment preferring the land remain forested; hint only).
- location confidence: address
- Primary sources opened this round:
  - https://www.des.sc.gov/sites/des/files/Documents/BAQ/DepartmentDecisions/GannettEnterprises/Permit.pdf (saved, read with pdftotext): "Synthetic Minor Construction Permit"; "Gannett Enterprises LLC / 550 Sugar Hill Road / St. George, South Carolina 29477 / Dorchester County"; "the Bureau of Air Quality authorizes the construction of this facility and the equipment specified herein in accordance with the plans, specifications, and other information submitted in the construction permit application received on August 14, 2024, as amended."; "Permit Number: CP-50000227 v1.0"; "Agency Air Number: 0900-0145"; "Issue Date: December 19, 2024".
  - ECHO St. George query: https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_ct=St.%20George&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON (36 facilities, not truncated; "No matches were found for EVERGREEN, GANNETT, or PECAN").
  - ECHO Reevesville query (0 facilities); ECHO p_fn=EVERGREEN statewide (16 facilities, none in Dorchester related to a data center); ECHO p_fn=Gannett Enterprises (0).
  - Google blog 2025-10-13 and Google South Carolina page (URLs under Site 4).
- Leads not usable: Cleanview "Google St. George Campus (Project Evergreen)" (under construction); DCD.
- Not found: stormwater coverage for the site (possibly filed under a code name not tried, or through the county's delegated program), FILOT ordinance, TMS, operating record.

## Site 6: Google Berkeley County (Mount Holly Commerce Park) expansions (fails a and b)

- name: Google Berkeley County data center campus
- developer: Google
- county: Berkeley
- status: operating campus since 2007 (Google page); expansion buildings undated
- announced_date: 2018-08-28, 2021-03-18, 2024-09-26, 2025-10-13 (state and Google records; round 1 and this round)
- rezoning or approval date: not found. agendas.berkeleycountysc.gov returned 403 for both the home page and an agenda attachment (an "AMENDMENT TO FEE IN LIEU OF TAX AND COUNTY OF BERKELEY ) INCENTIVE AGREEMENT" indexed by Law Insider with no company named). The scanned PDF 23-07-40.pdf from round 1 remains unreadable (no OCR tool on this machine: tesseract and ocrmypdf absent).
- groundbreaking or construction-start date: blank. No SCR100000 coverage naming Google in Moncks Corner (214 rows, all read) or Goose Creek (about 171 of 197 rows read; the remainder not read). Coverages at the Mount Holly Commerce Park entrance, for context only, no tie to Google: "MOUNT HOLLY COMMERCE PARK IMPROVEMENTS PHASE 1", "2482 HWY 52", "SCR10Z65N", CWPIssueDate "07/17/2020", status "Terminated", CWPTerminationDate "07/18/2025", FacLat "33.103522", FacLong "-80.029612"; "PROJECT MAVERICK", "2486 US HIGHWAY 52", "SCR10Z78W", CWPIssueDate "01/06/2021", status "Terminated", CWPTerminationDate "01/06/2026", FacLat "33.105439", FacLong "-80.028629"; "PROJECT METALLICA", "EAST SIDE U.S. HIGHWAY 52 2700 LF SOUTH OF INTERSE" (truncated in source), "SCR10ZD3S", CWPIssueDate "06/09/2023", FacLat "33.051944", FacLong "-80.032778" (about 5.7 km south of the park entrance point). A search for the two code names returned nothing.
- construction_by_date: blank
- operational date: campus 2007; buildings undated
- MW: blank
- TMS or address with acreage: none from a primary record
- pre-construction land use: blank
- location confidence: town (Moncks Corner, Mount Holly Commerce Park)
- Primary sources opened: ECHO Moncks Corner and Goose Creek queries (URLs in the query log); https://www.datacenters.google/locations/south-carolina/ ; Google blog 2025-10-13 ("This funding will expand our Berkeley County data center campus").
- Leads not usable: CoStar (county approved incentive package, 2018); Baxtel (a Google affiliate bought 143 acres in 2023); Cleanview "Building 10"; Law Insider index entry.
- Not found: Berkeley County fee agreement amendment text, TMS exhibits, building permits, Santee Cooper board minutes naming buildings (search 12 found only board pages and rate-dispute news).

## Site 7: Meta, Aiken County (Sage Mill Industrial Park) (fails b and c)

- No SCR100000 coverage in Graniteville matches Meta, Facebook or a data center; the five Sage Mill coverages are a water main, Central States Manufacturing, Gateway Tire, "SA-183 LOT1 GIANT TIRE PARKWAY" and park wastewater improvements. A statewide name search for the tracker code name "CLOP" returned 0. No aikencountysc.gov page surfaced for a Meta ordinance.
- announced_date 2024-08-29 (round 1). Expected operational spring 2027 (round 1). Nothing else new. News photo caption (SC Daily Gazette, 2024-08-29, lead only) says construction was under way that day; not a primary record.
- Source opened: https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_ct=Graniteville&p_st=SC&output=JSON ; https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_fn=CLOP&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON (0).

## Other sites surfaced (target 5), not researched further

- DC BLOX Myrtle Beach cable landing station, Horry County: ECHO "DC BLOX MYRTLE BEACH CLS", "1401 HOWARD AVENUE", "SCR10ZB4T", CWPIssueDate "08/24/2022"; "DC BLOX PHASE 4 PROJECT AZALEA", "SCR10ZF5R", CWPIssueDate "05/02/2024". A cable landing station, not a data center build on open land; recorded for completeness.
- Camp Hall Commerce Park, Ridgeville (Berkeley County): many SCR10 coverages (Volvo, Redwood, "SC RIDGEVILLE INDUSTRIAL"); none named as a data center. Cleanview lists a "DC Blox Camp Hall Berkeley County Cloud Center" (lead only; not in ECHO under BLOX).
- Flexential, Digital Realty, Segra, Microsoft, Spartanburg, Anderson, Lexington, Richland: not searched (budget).

## Parcel geometry sources with terms (no geometry downloaded)

- Round 1 covers Greenville, York, Berkeley and Dorchester counties; nothing new was opened on those portals this round.
- ECHO points: every SCR10 record above carries FacLat/FacLong (NAD83) from ICIS-NPDES. These are site reference points, not parcel centroids, and can seed a point-in-polygon lookup against each county's parcel layer (York: Landrecords_Service layer 7 "Parcels" with GPIN/PID fields, round 1).
- Aiken County (new need, DC BLOX North Augusta): not researched. The county GIS portal and its terms were not opened; no ArcGIS REST endpoint identified. Add to the next round.
- EPA ECHO data terms: ECHO is a public federal database; no licence text was opened this round. Record the query URLs and retrieval date (2026-12-03) with any values reused.

## Proposed CSV rows

analyzable: "yes" = meets a, b, c; "construction_only" = meets a and b, operating status missing or conflicting (usable to test clearing detection, not completion).

```
site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,construction_by_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes
dcblox_greenville,DC BLOX Greenville data center,DC BLOX,SC,Greenville,3 (phase 1 critical; expandable to 18),operating,2020-09-09,,2021-02-04,2021-04-01,2022-01-04,https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_fn=BLOX&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON,state_npdes_construction_stormwater_coverage_via_EPA_ECHO,"33 GLOBAL DRIVE, CITY OF GREENVILLE, Greenville County; lat 34.80699 long -82.344807",address,,yes,"groundbreaking_date is CWPIssueDate of coverage SCR10Z7F5 (DC BLOX DATA CENTER - GREENVILLE); construction_by_date and operational_date from developer releases (round 1); second coverage SCR10ZL6F issued 2026-06-11 for a 5 MW expansion, keep test window before it; no TMS; pre-construction land use not stated"
dcblox_north_augusta,DC BLOX North Augusta data center,DC BLOX,SC,Aiken,1.25 installed; 5 designed,operating,2024-11-14,,2025-05-15,2025-05-15,,https://www.dcblox.com/data-centers/north-augusta/,developer_page,"11144 Atomic Rd, Beech Island, South Carolina 29842 (developer); 0 ATOMIC ROAD, NORTH AUGUSTA, Aiken County (ECHO); lat 33.49526 long -81.94567",address,,yes,"groundbreaking_date is CWPIssueDate of coverage SCR10ZHM9 (EARLY SITEWORKS PACKAGE OF DC BLOX AGS01); status word Operational on developer page read 2026-12-03, no opening date; announced_date from BusinessWire listing not opened, verify; 37,000 sq ft building, very small footprint; no TMS; pre-construction land use not stated"
qts_york,QTS York County Data Center,QTS,SC,York,,under_construction,2023-09-19,,2024-08-09,2026-01-29,,https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_fn=QTS&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON,state_npdes_construction_stormwater_coverage_via_EPA_ECHO,"2143 HANDS MILL HIGHWAY, ROCK HILL, York County (ECHO); 2286 Guardian Road, Rock Hill, SC 29732 (developer); lat 35.035371 long -81.103412",address,,construction_only,"groundbreaking_date is CWPIssueDate of SCR10ZFU3 (PROJECT MCFLY- QTS CLT 1- PHPC); later coverages SCR10ZH99 2025-03-28, SCR10ZJ27 2025-07-29, SCR10ZKWN 2026-04-30; construction_by_date is the state inspection date in the ECHO detailed report for SCR10ZH99; developer says no building operational (round 1); county ordinance and TMS not read (agenda host 403)"
google_dorchester_ridgeville,Google Ridgeville campus (Project Dawson; Autumn Timber LLC),Google,SC,Dorchester,,conflicting,2024-09-26,2023-10-02,2024-01-24,2025-10-13,,https://echodata.epa.gov/echo/cwa_rest_services.get_facility_info?p_ct=Ridgeville&p_st=SC&qcolumns=1,3,4,12,26,27,33,53,56,58,59,60,61&output=JSON,state_npdes_construction_stormwater_coverage_via_EPA_ECHO,"1020 Research Center Dr (SCR10ZEHD) and 1055 Research Center Drive (SCR10ZJ70), Ridgeville 29472; lat 32.962676 long -80.305935",address,,construction_only,"rezoning_date is Resolution 23-30 adoption from a county snippet, paraphrased, unverified; tie of PROJECT DAWSON to Google is news only, geographic tie to the Autumn Timber air permit address (Research Center Drive) is primary; Google SC page says a Dorchester data center opened in 2024 while Google blog 2025-10-13 says both Dorchester sites under continued construction; Ordinance 23-24 text and TMS not read"
google_dorchester_st_george,Google St. George campus (Gannett Enterprises LLC),Google,SC,Dorchester,,under_construction,2024-09-26,,2024-12-19,2025-10-13,,https://www.des.sc.gov/sites/des/files/Documents/BAQ/DepartmentDecisions/GannettEnterprises/Permit.pdf,state_air_construction_permit,"550 Sugar Hill Road, St. George, South Carolina 29477, Dorchester County",address,,construction_only,"groundbreaking_date is the air construction permit issue date (CP-50000227 v1.0), not a land-disturbance record; no SCR100000 coverage found under Gannett, Evergreen, Sugar Hill or St. George; construction_by_date from Google blog 2025-10-13; no TMS"
```

## Blocked URLs

HTTP 403 (recorded as Blocked, no workaround attempted):
- https://agendas.berkeleycountysc.gov/
- https://agendas.berkeleycountysc.gov/filedownload.php?type=agendaattachment&fileid=0972B922-2704-48B4-AD17-1EE13383523A
- http://www.yorkcountysc.gov/AgendaCenter/Search/?term=Cobra&CIDs=all&startDate=&endDate=&dateRange=&dateSelector= (reached by 301 redirect from www.yorkcountygov.com)

HTTP 404:
- https://datacenters.google/locations/dorchester-county-south-carolina/
- https://www.dcblox.com/dc-blox-to-develop-four-southeastern-hyperscale-edge-node-data-centers/ (guessed URL)

Denied by the fetch tool's permission classifier (not fetched, not retried):
- https://archive.org/wayback/available?url=dorchestercountysc.gov/government/county-council/ordinances-resolutions/2023-ordinances

Not usable:
- https://apps.des.sc.gov/PermitCoverage : interactive air-permit search form (Facility Name, County, City, Permit Type; advanced: Permit Number, SIC, NAICS, map radius); no GET query interface visible; covers air permits only.
- https://www.yorkcounty.gov/... : York County, Virginia (CivicEngage), not South Carolina; two fetches wasted (Development Activity Report June 2025 PDF and AgendaCenter search).

Not retried per instructions: dorchestercountysc.gov (all pages), codelibrary.amlegal.com York County table, BusinessWire, DCD.

Truncated: ECHO Moncks Corner (214 rows; read in two parts, complete) and Goose Creek (197 rows; about 171 read, remainder not read). ECHO Moncks Corner default-column query also read in two parts.

Fetched as PDF and read locally with pdftotext: SCDES Autumn Timber Department Decision; SCDES Gannett Enterprises Permit. No OCR tool available (tesseract, ocrmypdf absent), so the Berkeley scanned PDF from round 1 was not re-fetched.

## Queries run and not run

Web searches (27, exact text):
1. SCDES NPDES construction stormwater SCR100000 "Autumn Timber" Dorchester County notice of intent coverage
2. "Gannett Enterprises" St. George South Carolina stormwater OR "land disturbance" OR NPDES OR SCR10
3. Dorchester County South Carolina ordinance "23-24" "Autumn Timber" fee in lieu of tax -site:dorchestercountysc.gov
4. Berkeley County Council agenda packet Google fee agreement amendment "Mount Holly" OR "Mt. Holly" TMS exhibit ordinance 2019 OR 2021 OR 2024
5. York County SC council September 2023 ordinance fee agreement QTS "Project Cobra" agenda packet TMS
6. site:des.sc.gov "Autumn Timber" OR "Pine Hill Business Campus" Ridgeville
7. site:berkeleycountysc.gov ordinance "Google LLC" OR "Google Inc" fee agreement amendment exhibit
8. York County SC council agenda September 18 2023 "fee in lieu" ordinance third reading data center Hands Mill yorkcountygov.com
9. site:yorkcounty.gov QTS OR "Project Cobra" OR "Guardian Road" data center fee agreement ordinance 2023
10. site:agendas.berkeleycountysc.gov Google OR "fee in lieu" data center Mount Holly
11. "Autumn Timber LLC" Dorchester County TMS OR "Research Center Drive" OR deed OR acres
12. Santee Cooper board of directors minutes Google Berkeley County data center expansion building Mt. Holly 2019 OR 2021 OR 2023 OR 2025
13. Dorchester County planning commission "157-00-00-001" OR "Pine Hill" comprehensive plan amendment Ridgeville data center TMS
14. site:yorkcountygov.com QTS OR "Project Cobra" OR "fee in lieu" ordinance 2023 Hands Mill data center agenda
15. "Project Dawson" Dorchester County South Carolina data center Ridgeville Google OR "Autumn Timber" ordinance OR resolution
16. DC BLOX Aiken County South Carolina data center AGS01 Atomic Road North Augusta OR "Beech Island" construction groundbreaking site:dcblox.com
17. site:dcblox.com North Augusta OR Aiken OR "Beech Island" data center campus
18. Berkeley County Council Google data center expansion "Project" code name fee agreement ordinance 2018 OR 2021 OR 2024 Moncks Corner "Mt. Holly Commerce Park" minutes
19. site:datacenters.google Dorchester OR Ridgeville OR "St. George" South Carolina data center
20. site:yorkcountysc.gov QTS OR "Project Cobra" OR "Hands Mill" fee agreement ordinance 2023 council
21. "Autumn Timber" OR "Project Dawson" Dorchester site:municode.com OR site:legistar.com OR site:granicus.com OR site:sccommerce.com OR site:sos.sc.gov
22. Aiken County Council Meta data center fee agreement ordinance Sage Mill 2023 "Project" TMS agenda site:aikencountysc.gov
23. "Project Maverick" OR "Project Metallica" Berkeley County Moncks Corner Google OR "data center" OR "Mt. Holly Commerce Park"
24. Berkeley County Council approves Google "fee in lieu" OR "incentive" ordinance data center Moncks Corner 2024 OR 2023 OR 2021 "Project" code name council vote
25. "DC BLOX" North Augusta data center opens OR operational OR "ribbon cutting" OR "breaks ground" 2025 OR 2026 press release
26. site:governor.sc.gov Google "$9 billion" Berkeley Dorchester 2025
27. "Project Wisteria" Aiken County South Carolina ordinance OR "fee in lieu" OR council DC BLOX data center North Augusta TMS

Fetches (43 attempts, in order; result in parentheses):
1. https://apps.des.sc.gov/PermitCoverage (read; interactive air-permit form; not usable)
2. ECHO get_facilities p_fn=Autumn Timber p_st=SC (0 rows)
3. ECHO get_facilities p_fn=Gannett Enterprises p_st=SC (0 rows)
4. SCDES Autumn Timber Department Decision PDF (saved; pdftotext)
5. SCDES Gannett Enterprises Permit.pdf (saved; pdftotext)
6. https://www.lawinsider.com/contracts/9trmPWSl2u8 (read; title only; links to agendas.berkeleycountysc.gov)
7. https://www.yorkcounty.gov/DocumentCenter/View/64931/Development-Activity-Report---June-2025 (saved; York County, Virginia; irrelevant)
8. ECHO get_facilities p_fn=Google p_st=SC (0 rows)
9. ECHO get_facilities p_fn=QTS p_st=SC (4 rows; QueryID 60)
10. ECHO get_qid qid=60 (4 facilities; names, IDs, addresses)
11. agendas.berkeleycountysc.gov filedownload attachment (403)
12. https://agendas.berkeleycountysc.gov/ (403)
13. yorkcounty.gov AgendaCenter search term=Cobra (York County, Virginia; no results)
14. ECHO get_facility_info p_ct=Ridgeville p_st=SC (82 facilities)
15. ECHO get_facility_info p_ct=St. George p_st=SC (36 facilities)
16. ECHO get_facility_info p_ct=Moncks Corner p_st=SC (214 rows; first 160 read)
17. ECHO get_facility_info p_fn=BLOX p_st=SC (6 facilities)
18. ECHO get_facility_info p_ct=Graniteville p_st=SC (23 SCR10 facilities)
19. ECHO dfr_rest_services.get_dfr p_id=SCR10ZH99 (read)
20. ECHO dfr_rest_services.get_dfr p_id=SCR10ZFU3 (read)
21. archive.org Wayback availability API for the Dorchester 2023 ordinances page (denied by tool permission; not fetched)
22. ECHO cwa_rest_services.metadata (read; column IDs)
23. ECHO Moncks Corner default columns, offset 100000 (read; rest of rows)
24. ECHO get_facility_info p_ct=Goose Creek p_st=SC (197 rows; first about 159 read)
25. yorkcountygov.com AgendaCenter search (301 redirect to yorkcountysc.gov)
26. ECHO p_fn=QTS with qcolumns (4 facilities with dates)
27. ECHO p_ct=Ridgeville with qcolumns (82; complete)
28. ECHO p_ct=St. George with qcolumns (36; complete)
29. ECHO p_fn=BLOX with qcolumns (6 with dates)
30. ECHO p_ct=Moncks Corner with qcolumns (truncated at ObjectId 173)
31. ECHO p_ct=Goose Creek with qcolumns (truncated at ObjectId 171)
32. yorkcountysc.gov AgendaCenter search term=Cobra (403)
33. ECHO p_fn=EVERGREEN with qcolumns (16; none relevant)
34. ECHO p_fn=CLOP with qcolumns (0)
35. ECHO p_ct=Moncks Corner with qcolumns, offset 100000 (ObjectIds 172 to 214 read)
36. ECHO p_ct=Reevesville with qcolumns (0)
37. https://datacenters.google/locations/dorchester-county-south-carolina/ (404)
38. https://www.dcblox.com/data-centers/ (read)
39. https://www.datacenters.google/locations/south-carolina/ (read)
40. https://www.dcblox.com/data-centers/north-augusta/ (read)
41. https://www.dcblox.com/news/ (read; page 1 of 13; no SC item)
42. https://blog.google/company-news/inside-google/company-announcements/google-american-innovation-south-carolina/ (read)
43. dcblox.com guessed release URL (404)

Queries not run (budget or blocked):
- ECHO Goose Creek with qcolumns, offset 100000 (remaining about 26 rows; a Google-related coverage could hide there)
- ECHO statewide name searches for other possible Google code names in Berkeley and Dorchester (e.g. "MALLARD"), and for Meta under "META PLATFORMS" or a city of "Aiken" or "Warrenville"
- ECHO p_fn searches for Flexential, Digital Realty, Segra, Microsoft in SC; Spartanburg, Anderson, Lexington, Richland city queries
- Aiken County GIS parcel layer and terms; Aiken County Council agendas for the DC BLOX North Augusta FILOT ("Project Wisteria" per tracker) and Meta
- dcblox.com news archive pages 2 to 13 for the 2024-11-14 release and any North Augusta opening release
- Greenville County delegated stormwater or land-disturbance permit for 33 Global Drive (would carry TMS)
- SCDES OCRM Coastal Zone Consistency certification for Autumn Timber (OCRM approval 2024-06-20 per round 1) and Gannett (CZC approval 2024-12-16), which may list TMS and acreage; no public URL located
- Dorchester County ordinances 23-24 and 24-05 and the Gannett / Winding Woods FILOT on any host other than the county (none found by search; Wayback not fetched)
- York County SC ordinance index on a non-blocked host; York County building permits for Guardian Road
- Berkeley County agenda packets on a non-blocked host; OCR of 23-07-40.pdf once an OCR tool is available
- Santee Cooper board minutes 2024 to 2026 for Google building names
