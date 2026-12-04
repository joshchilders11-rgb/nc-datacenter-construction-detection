# Primary-source search, South Carolina positive controls, run 2026-12-03

## Summary

- Sites meeting all of (a) construction-start date from a primary record, (b) parcel or address from a primary record, (c) operating or finished: **1** (DC BLOX Greenville, 33 Global Drive; developer's own dated releases supply all three).
- Near-misses: **7** (Google St. George, Google Ridgeville, QTS York County, Google Berkeley County expansions, Meta Aiken County, Valara/NorthMark Spartanburg, Cielo Cherokee County).
- The two Google Dorchester County campuses have strong state permit records (SCDES air construction permits issued 2024-11-13 and 2024-12-19, the St. George one with a street address) but no primary record found that either is operating. If the project owner is willing to relax (c) for a clearing-detection control, those two are the best candidates in the state; see Near-misses.
- Budget used: 33 of about 35 searches, 42 of about 45 page fetches. Stopped on budget; unrun queries listed at the end.
- Dorchester County's website (dorchestercountysc.gov) returned HTTP 403 for every page tried, including the 2024 ordinance list and the county's data-center fact sheet, so Dorchester FILOT ordinances (which should carry TMS numbers) could not be read. This is the single biggest gap.
- Several SCDES PDFs could not be parsed by the fetch tool but were saved locally and read with pdftotext; quotes from them are exact. The Berkeley County ordinance PDF 23-07-40.pdf is a scanned image and no OCR tool was available, so its contents are unknown.
- Quotes marked "paraphrased; verify wording" came from search-engine result snippets, not from a page I opened.

Conventions: dates YYYY-MM-DD or YYYY-MM; blank where the record is silent. No person's name is recorded as a parcel owner. News, DataCenterMap, Baxtel, Cleanview, More Than Just Parks are leads only and are never the source of a value.

## Site 1: DC BLOX Greenville (meets a, b, c)

- name: DC BLOX Greenville data center (DC BLOX calls it "Greenville-Spartanburg, South Carolina data center")
- developer: DC BLOX
- county: Greenville
- status: operating (developer release 2022-01-04; developer page lists Tier III Certification of Constructed Facility for Data Hall 2)
- announced_date: 2020-09-09 (developer release dateline "GREENVILLE, S.C. – Sept. 9, 2020.")
- rezoning or approval date: not found (no Greenville County planning or permit record located within budget)
- groundbreaking or construction-start date: 2021-04-01 (developer release dateline ATLANTA, April 1, 2021: "announces it has initiated construction of its Greenville-Spartanburg, South Carolina data center.")
- operational date: 2022-01-04 (developer release dateline "ATLANTA – January 4, 2022": announces "the opening of its Greenville, South Carolina data center"; "is ready and open for business"). Ribbon cutting photo caption on developer page: "Greenville Ribbon Cutting Ceremony, April 2022".
- MW (primary record): developer page: "Up to 3MW critical load in phase 1; expandable up to 18MW"; headline figure 8 Critical MW committed and planned. 2022 release: initial 3 MW. 2021 release: "1MW of critical IT load" initial, 18MW at full build-out. 2020 release: 15 megawatts of critical power planned.
- parcel IDs (TMS) or address with acreage: address 33 Global Drive, Greenville, South Carolina 29607 (developer page). No TMS found. Acreage from developer releases: "Six-acre site in Global Business Park" (2020 release) and "8.5-acre campus" (2021 release); the two figures differ. Square footage: 36,493 sq ft (developer page headline); "Up to 54,000 sq. ft. of data hall space".
- pre-construction land use: not stated in any record opened. Site is "located in the Global Business Park off of I-85" (developer page); the 2020 release describes it as "Located in Global Business Park bordering I-85 and close by Clemson University's CU-ICAR campus". Whether the lot was a graded pad or wooded before April 2021 is unknown; check imagery.
- location confidence: address
- caution for the imagery test: 6 to 8.5 acres is a small footprint for 10 m Sentinel-2 pixels; still usable but expect a weak clearing signal.

Primary sources opened:
- https://www.dcblox.com/data-centers/greenville/ : "33 Global Drive, Greenville, South Carolina 29607"; "Up to 3MW critical load in phase 1; expandable up to 18MW"; "The DC BLOX Greenville data center is located in the Global Business Park off of I-85"; "Greenville Ribbon Cutting Ceremony, April 2022". (fetch tool summary; wording of quoted fragments as returned)
- https://www.dcblox.com/dc-blox-starts-construction-on-greenville-data-center/ : dateline ATLANTA, April 1, 2021; "announces it has initiated construction of its Greenville-Spartanburg, South Carolina data center."; "8.5-acre campus"; "is set to be completed by the third quarter of 2021"; Brasfield & Gorrie named as construction partner. Page header shows a later date (October 20, 2026), apparently a site update stamp.
- https://www.dcblox.com/greenville-data-center-open-for-business : dateline "ATLANTA – January 4, 2022"; announces "the opening of its Greenville, South Carolina data center"; "is ready and open for business"; "Greenville's Global Business Park off of Interstate 85"; initial 3 MW; initial facility 25,000 square feet; 54,000 square feet of white space at full build-out.
- https://www.dcblox.com/dc-blox-to-build-data-center-in-greenville-south-carolina/ : dateline "GREENVILLE, S.C. – Sept. 9, 2020."; "Six-acre site in Global Business Park"; 45,000 sq ft across five data halls; 15 megawatts; construction expected in the first quarter of 2021.

Leads not usable: BusinessWire copies of the 2021 and 2022 releases (403); news coverage (SC Biz News, Greenville Business Magazine, Baxtel) repeating the April 1, 2021 groundbreaking; one news source gives "28 Global Drive" which conflicts with the developer's 33 Global Drive (use the developer's).
Not found: Greenville County land-disturbance or building permit, planning commission record, TMS number, pre-construction land cover statement, Coordinating Council grant record ($50,000 Set-Aside grant mentioned only in news).

## Near-misses

### Google, St. George, Dorchester County (Winding Woods Commerce Park; permittee Gannett Enterprises LLC)
- Has (a) and (b); fails (c): no primary record of operation found.
- (a) SCDES air construction permit CP-50000227 v1.0. Statement of Basis dated December 19, 2024: "DATE APPLICATION RECEIVED: August 14, 2024"; "DATE ACCEPTED INTO EXPEDITED REVIEW: August 27, 2024"; "DATE OF CZC APPROVAL: December 16, 2024"; "The facility wishes to construct a new data center facility which will include emergency generators". Comment period "November 4, 2024 to December 3, 2024". Letter to citizens dated December 19, 2024: "SCDES's decision is to approve the above referenced permit for issuance on December 19, 2024."
- (b) Statement of Basis, section "ADDRESS CHANGE": "At the time of application submittal, the facility had a location of the facility but not a full physical address. The noticed draft permit had a street name of Pecan Road listed. The full physical street address is 550 Sugar Hill Road which has been added to the permit." Letter header: "St. George, South Carolina". No TMS. Location confidence: address.
- (c) Not found. News (DCD, lead only) says Google will expand to the Winding Woods site "as demand requires" (paraphrased; verify wording). Google's own location page lists St. George among its facility towns but gives no date.
- Pre-construction land use: not stated by a record. SCDES Response to Comments records that a commenter "stated a preference for the land remaining forested, providing critical habitat, green space, and leaving the land undisturbed." This is a public comment, not a county or state statement of land use; treat as a hint only.
- Link to Google: governor's release 2024-09-26 names "Winding Woods Commerce Park in St. George" as a Google campus; the SCDES record names only Gannett Enterprises LLC. No primary record ties the LLC to Google; news does (lead only).
- Sources: https://www.des.sc.gov/sites/des/files/Documents/BAQ/DepartmentDecisions/GannettEnterprises/StatementofBasis.pdf ; https://www.des.sc.gov/sites/des/files/Documents/BAQ/DepartmentDecisions/GannettEnterprises/ResponsetoComments.pdf ; https://www.des.sc.gov/sites/des/files/Documents/BAQ/DepartmentDecisions/GannettEnterprises/LettertoCitizens.pdf ; https://governor.sc.gov/node/4236
- Search for "550 Sugar Hill Road" returned only listing sites for other addresses on the road (not opened).

### Google, Ridgeville, Dorchester County (Pine Hill Business Campus; permittee Autumn Timber LLC)
- Has (a); fails (b) (no address or TMS from a primary record) and (c).
- (a) SCDES air construction permit CP-50000183 v1.0. Statement of Basis dated November 13, 2024: "DATE APPLICATION RECEIVED: March 22, 2024"; "DATE ACCEPTED INTO EXPEDITED REVIEW: March 28, 2024"; "DATE OF OCRM APPROVAL: June 20, 2024"; "The facility wishes to construct a new data center facility which will include emergency generators". Initial comment period "July 23, 2024 to August 21, 2024", extended "September 11, 2024 to October 17, 2024"; "A Public Hearing was held on October 15, 2024." Letter to citizens dated November 13, 2024: "SCDES's decision is to approve the above referenced permit for issuance on November 13, 2024." Response to Comments header: "Ridgeville, Dorchester County, South Carolina". Attached counsel letter: "new data center to be constructed in Dorchester County".
- County records (not opened; county site 403; from search snippets, paraphrased; verify wording): Dorchester County Ordinance 23-24 (2023) authorizing a fee-in-lieu-of-tax and incentive agreement with Autumn Timber LLC; Resolution 24-06 adopted 02/05/2024 approving a revised development and water supply and sewer agreement with Autumn Timber, LLC. The ordinance text should carry TMS numbers; it could not be read.
- (b) Not found in any record opened. News gives 268 acres sold by the county at Pine Hill Business Campus and a 231-acre parcel TMS 157-00-00-001 on Research Center Drive (the TMS came from a comprehensive plan amendment snippet, unverified and not tied to Google by a record). Location confidence: town (Ridgeville).
- (c) Not found. Google's own page https://datacenters.google/locations/berkeley-county-south-carolina/ carries a milestone "Google opens our newest data center in Dorchester County, South Carolina" under 2024 (fetch tool wording), which predates the air permit issuance and is unexplained; trackers disagree (under construction vs operational). Treat status as unknown.
- Pre-construction land use: not stated.
- Sources: https://www.des.sc.gov/sites/des/files/Documents/BAQ/Autumn%20Timber/Statement%20of%20Basis%20for%20AIR-Construction%20Permit%20-%20CP-50000183%20v1.0.pdf ; https://www.des.sc.gov/sites/des/files/Documents/BAQ/Autumn%20Timber/ResponsetoComments.pdf ; https://www.des.sc.gov/sites/des/files/Documents/BAQ/Autumn%20Timber/Citizen%20Letter%20for%20AIR-Construction%20Permit%20-%20CP-50000183%20v1.0.pdf ; https://governor.sc.gov/node/4236 ("located in the Pine Hill Business Campus in Ridgeville and Winding Woods Commerce Park in St. George"; "represent a $2 billion investment"; release dated September 26, 2024)

### QTS, York County (QTS York County Data Center)
- Has (b) from the developer; fails (a) (no primary dated approval or construction record opened) and (c).
- (b) Developer page: "2286 Guardian Road, Rock Hill, South Carolina 29732"; "During the first phase we expect to build four data center buildings across approximately 109 acres." Location confidence: address.
- (a) Governor's release 2023-09-19: "The QTS campus, which will be located near Hands Mill Highway and Campbell Road in unincorporated York County"; "The $1 billion investment is the company's first South Carolina facility"; "The Coordinating Council for Economic Development awarded a $200,000 Set-Aside grant to York County". No construction date. York County's September 2023 approval ("Project Cobra") is reported only by news. The county ordinance table at codelibrary.amlegal.com returned 403.
- (c) Developer page: "None of the buildings are completed or operational yet."; "The current project is 9 buildings, 2 of which are under construction with two more expected to break ground this year."; "plans to commence the second phase of building construction in early 2027". Not operating.
- MW: "While we don't disclose specific power capacity for security and confidentiality reasons".
- Sources: http://q.com/?p=1179 (redirect target of https://qtsdatacenters.com/?p=1179) ; https://governor.sc.gov/news/2023-09/qts-data-centers-establishing-first-south-carolina-operations-york-county
- Lead only: Commercial Property Executive 2026-07-01 gives "2143 Hands Mill Highway", "nearly 800 acres", first building topped out, York Electric Cooperative as supplier. Differs from the developer's Guardian Road address; the developer's address is retained.

### Google, Berkeley County (Mount Holly Commerce Park, Moncks Corner), post-2017 expansion buildings
- Operating campus (since 2007) but no primary record found for a post-2017 construction-start date or for the parcels of the expansion buildings. Fails (a) and (b).
- Announcements from state records: 2018-08-28, governor's release "Google Investing $600 Million in Its Berkeley County Operations", "approximately $600 million of additional capital investment", total "approximately $2.4 billion"; 2024-09-26 governor's release: Google will invest $1.3 billion to expand its existing campus "located in the Mount Holly Commerce Park in Moncks Corner"; 2021-03-18 SC Commerce release ($500 million) exists per search snippets but the page fetched (fr/node/7340) returned 404.
- Google's own page: data center "was built in 2007"; no addresses, acreage, MW or construction dates.
- Berkeley County: no council minutes, FILOT ordinance or planning record for Google located. https://berkeleycountysc.gov/wp-content/uploads/docs/23-07-40.pdf surfaced in search but is a scanned image (file created 2023-07-27); unreadable without OCR; relevance unknown.
- SCDES: no Google air permit found by search; the SCDES Air Permit Coverage search tool (https://apps.des.sc.gov/PermitCoverage) is interactive and was not used. DHEC groundwater permit (2019) exists per news and advocacy pages; the permit document was not located.
- Sources: https://governor.sc.gov/node/471 ; https://governor.sc.gov/node/4236 ; https://datacenters.google/locations/berkeley-county-south-carolina/

### Meta, Aiken County (Sage Mill Industrial Park)
- Fails (b) and (c). Governor's release 2024-08-29 "Meta selects Aiken County for first South Carolina data center": "Sage Mill Industrial Park in Aiken County"; "$800 million investment will support 100 new operational jobs"; "715,000-square-foot data center"; "expected to be operational in spring 2027". No address or TMS. County incentive deal of April 2023 reported by news only. Meta's own datacenters.atmeta.com page was not found by search.
- Source: https://governor.sc.gov/node/4121

### Valara Holdings / NorthMark Strategies, Spartanburg
- Fails (b) and (c), and the site is reported (news) as the former Kohler plant, so it would not be a clearing control. SCDES fact sheet: "Valara Holdings High Performance Compute Center ... is a data center located in Spartanburg, S.C."; generators "previously permitted under Air Permit No. CP-50000316 in September 2025"; 11 turbines requested under draft permit CP-50000422; "The facility is required to receive certain environmental permits from SCDES before it can begin operations". No address.
- Source: https://des.sc.gov/sites/des/files/2026-06/Valara%20Fact%20Sheet.pdf

### Cielo Digital Infrastructure, Cherokee County (Gaffney)
- Fails (c); future site. Governor's release 2025-06-24: "000 Ford Road in Gaffney"; "approximately $2.1 billion"; "Initial operations are presently expected to be online by year-end 2028." Could become a construction-period test site later (address is primary).
- Source: https://governor.sc.gov/node/5281

## Parcel geometry sources by county (no geometry downloaded)

### Greenville County
- Portal: https://www.gcgis.org/ (Greenville County Geographic Information Systems). Access & Distribution page https://www.gcgis.org/AccessDistribution.html: web map tool can "export and download most visible data layers within the current map extent as a compressed (.zip) file", "Maximum 5000 features per layer"; "Cadastral, Planimetric, Topographic, and Digital Orthophotography data can be purchased from the GIS Division."; countywide vector data $500; "ALL SALES ARE FINAL."; each order requires a signed release agreement; "Data is delivered via USB 3.0 flash drive."
- Exportable layers page https://www.gcgis.org/ExportableLayers.html lists "Tax Parcels & Ownership Information Updated Daily" under Land Records; "Data layers must be visible within the current map extent (view) to be exported."; "The maximum number of features (records) that can be exported is 5,000 per data layer."
- Terms: footer "© 2025 Greenville County Geographic Information Systems. All rights reserved." County legal notice https://www.greenvillecounty.org/LegalNotice.aspx: information provided "as is" without warranty of any kind; "nothing contained within this web site is an official record of the County". Data release agreement PDF (https://www.gcgis.org/website/Docs/CountyCity%20Data%20Release.pdf, not opened; search snippet, paraphrased; verify wording): data "does not constitute a land survey and is provided only for reference use purposes. Any other use is not authorized by either the County or the City".
- No public ArcGIS REST parcel endpoint identified for the county; the City of Greenville has citygis.greenvillesc.gov REST services (city limits only; DC BLOX site may be outside city limits; not checked).

### York County
- ArcGIS REST: https://maps.yorkcounty.gov/arcgis/rest/services/AGOservices/Landrecords_Service/MapServer ; service description "Various York County land Records layers."; layer 7 "Parcels" (esriGeometryPolygon; fields include GPIN, accountNumber, MAP, PID, GISacres, legalAcres, ownerName; MaxRecordCount 2000; Query listed under Supported Operations at the layer level); layer 26 "GIS_Parcels". Layer 9 "Site & Development Plans" may hold the QTS plan footprint.
- Copyright text field blank at both service and layer level. Layer description: "The parcel layer is continuously updated as new subdivision plats and surveys are recorded."
- County disclaimer (search snippet, paraphrased; verify wording): the County does not guarantee the positional or thematic accuracy of the GIS data. No licence statement found.

### Berkeley County
- Portal: https://gis.berkeleycountysc.gov/ ("© 2026 BCGIS Department. All rights reserved."); maps/data request form https://berkeleycountysc.gov/dept/gis/berkeley-county-gis-map-request-form/ ("Please use this form to make a request and pay for maps, order digital data, or purchase a street atlas").
- Bulk download (search snippet, paraphrased; verify wording): data download is a password-protected service for Berkeley County GIS Consortium members only and not intended for general public use. The pages consortium-access.html, prices.html and faq.html returned 404 when fetched.
- ArcGIS REST directory exists: https://gis.berkeleycountysc.gov/arcgis/rest/services (e.g. custom/New_Parcel_Zoning/MapServer, whose layers 3 and 4 carry TMS, ParcelID, GISACRE fields; desktop/internet_map/MapServer). A dedicated public parcel layer was not confirmed within budget; copyright text blank on the layers inspected. Terms for REST use not found.

### Dorchester County
- Entire county website returned HTTP 403 to the fetch tool (ordinance lists, data-center fact sheet, GIS pages, document downloads). GIS property search page: https://dorchestercountysc.gov/business/gis-property-search ; maps/GIS page: https://www.dorchestercountysc.gov/government/planning-development/maps-gis (not opened).
- Data policy (search snippet, paraphrased; verify wording): end users shall not resell or redistribute data provided or derived from Dorchester County data in digital form to third parties; parcel information not intended for engineering or land conveyance.
- No county ArcGIS REST endpoint found. SCDNR hosts https://arcweb.dnr.sc.gov/server/rest/services/Hosted/SC_County_Parcel_Viewers/FeatureServer, which is a table of links to county parcel viewers, not parcel geometry.

### Aiken, Spartanburg, Cherokee Counties
- Not researched (budget). Only state-level records were opened for these counties.

## Proposed CSV rows (one per usable site)

```
site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes
dcblox_greenville,DC BLOX Greenville data center,DC BLOX,SC,Greenville,3 (phase 1 critical; expandable to 18),operating,2020-09-09,,2021-04-01,2022-01-04,https://www.dcblox.com/dc-blox-starts-construction-on-greenville-data-center/,developer_press_release,"33 Global Drive, Greenville, South Carolina 29607",address,,yes,"groundbreaking_date is the dateline of the developer release stating construction 'has initiated'; address from https://www.dcblox.com/data-centers/greenville/; operational date from https://www.dcblox.com/greenville-data-center-open-for-business; site 6 to 8.5 acres (developer figures differ); pre-construction land use not stated; no county permit or TMS found"
```

Candidate rows if (c) is relaxed for construction-period controls (not written as CSV because they fail the stated criteria): google_dorchester_st_george (550 Sugar Hill Road; SCDES CP-50000227 issued 2024-12-19; application 2024-08-14; status unknown) and google_dorchester_ridgeville (Ridgeville, no address; SCDES CP-50000183 issued 2024-11-13; application 2024-03-22; status unknown).

## Blocked URLs

HTTP 403 (recorded as Blocked, no workaround attempted):
- https://www.dorchestercountysc.gov/government/county-council/ordinances-resolutions/2024-ordinances
- https://www.dorchestercountysc.gov/business/data-center-fact-sheet
- https://www.dorchestercountysc.gov/government/county-council/ordinances-resolutions/2025-ordinances
- https://dorchestercountysc.gov/home/showpublisheddocument/19128/636940448109700000
- https://www.businesswire.com/news/home/20210401005024/en/DC-BLOX-Starts-Construction-on-Its-Greenville-Data-Center
- https://www.datacenterdynamics.com/en/news/google-breaks-ground-on-two-data-center-campuses-in-south-carolina-at-33bn/
- https://codelibrary.amlegal.com/codes/yorkcounty/latest/yorkco_sc/0-0-0-35801

HTTP 404:
- https://gis.berkeleycountysc.gov/consortium-access.html
- https://gis.berkeleycountysc.gov/prices.html
- https://gis.berkeleycountysc.gov/faq.html
- https://sccommerce.com/fr/node/7340

Unreadable:
- https://berkeleycountysc.gov/wp-content/uploads/docs/23-07-40.pdf (scanned image PDF, no OCR tool available; contents unknown)
- https://des.sc.gov/programs/bureau-air-quality/air-quality-department-decisions (page text 144,180 characters; only the first 100,000 read; the decisions list itself was not reached)

Fetched as PDF, parsed locally with pdftotext (not blocked): the six SCDES documents cited above and the Valara fact sheet.

Redirects followed (each counted as a fetch): google.com/about/datacenters/locations/berkeley-county/ to datacenters.google/locations/berkeley-county-south-carolina/ ; qtsdatacenters.com/?p=1179 to q.com/?p=1179.

## Queries run (exact text) and pages opened

Web searches (33):
1. Dorchester County Council Google Ridgeville data center fee in lieu of tax ordinance TMS
2. Berkeley County Council Google Mount Holly data center expansion ordinance fee in lieu 2019 minutes
3. SC DHEC air construction permit Google LLC Moncks Corner data center generators
4. Spartanburg County data center rezoning approved 2024 2025 council minutes
5. York County South Carolina data center Fort Mill Rock Hill approved site plan 2023 2024 council
6. Santee Cooper Google data center Ridgeville Dorchester County board agreement 2024
7. site:berkeleycountysc.gov council minutes Google fee in lieu of tax expansion Mount Holly
8. "Autumn Timber" data center South Carolina county
9. "Gannett Enterprises" data center South Carolina
10. QTS York County data center Hands Mill Highway groundbreaking construction 2024 operational 2025
11. Berkeley County Council agenda ordinance Google LLC "fee in lieu" OR "special source" Mount Holly Commerce Park 2018 OR 2021 OR 2024
12. Google Moncks Corner "Mt Holly" OR "Mount Holly" DHEC OR SCDES permit "Google" generators Berkeley County data center address Patriot
13. DC BLOX Greenville South Carolina data center opened 2024 2025 address
14. Meta data center Aiken County South Carolina county council fee in lieu ordinance 2026 Sage Mill
15. Berkeley County planning commission Google site plan "Mount Holly Commerce Park" data center building minutes
16. York County Council "Project Cobra" QTS fee in lieu ordinance minutes 2023 TMS Hands Mill
17. site:qtsdatacenters.com York County South Carolina campus groundbreaking OR "broke ground" OR opens
18. Berkeley County SC GIS parcel data download ArcGIS REST open data terms of use
19. Greenville County SC GIS parcel shapefile download terms of use gcgis
20. Dorchester County SC GIS parcels ArcGIS REST service open data
21. York County SC GIS open data parcels ArcGIS download terms
22. "Google" Berkeley County "Title V" air permit "0420" Moncks Corner data center SCDES OR DHEC
23. site:dcblox.com Greenville "construction" groundbreaking 2021
24. site:yorkcounty.gov council agenda 2023 "Project Cobra" OR QTS fee agreement ordinance
25. Dorchester County ordinance 2024 "Autumn Timber" OR "Project Dawson" fee in lieu agreement TMS Pine Hill 268 acres
26. Google Pine Hill Business Campus Ridgeville construction status 2026 operational "St. George" Winding Woods first building online
27. "550 Sugar Hill Road" St. George South Carolina
28. Greenville County planning commission OR "land disturbance" OR "building permit" "Global Drive" DC BLOX data center 2021
29. Dorchester County ordinance "23-24" "Autumn Timber" fee in lieu TMS acres Pine Hill 2023
30. datacenters.atmeta.com Aiken South Carolina data center groundbreaking address Sage Mill
31. Google Berkeley County expansion "$500 million" March 2021 site:governor.sc.gov OR site:sccommerce.com
32. Google groundwater withdrawal permit Berkeley County DHEC 2019 Mount Holly data center address "Google" permit document
33. (search 21 was executed twice by the tool; counted once)

Pages fetched (42, in order; result in parentheses):
1. dorchestercountysc.gov 2024 ordinances (403)
2. dorchestercountysc.gov data-center-fact-sheet (403)
3. SCDES Autumn Timber Statement of Basis PDF (saved; read with pdftotext)
4. SCDES Gannett Enterprises Response to Comments PDF (saved; pdftotext)
5. https://governor.sc.gov/node/4236 (read)
6. https://governor.sc.gov/news/2023-09/qts-data-centers-establishing-first-south-carolina-operations-york-county (read)
7. https://des.sc.gov/programs/bureau-air-quality/air-quality-department-decisions (truncated)
8. dorchestercountysc.gov 2025 ordinances (403)
9. SCDES Autumn Timber Response to Comments PDF (saved; pdftotext)
10. SCDES Gannett Enterprises Statement of Basis PDF (saved; pdftotext)
11. https://www.google.com/about/datacenters/locations/berkeley-county/ (redirect)
12. https://governor.sc.gov/node/5281 (read; Cielo, Cherokee County)
13. DCD "google-breaks-ground" article (403)
14. https://datacenters.google/locations/berkeley-county-south-carolina/ (read)
15. https://berkeleycountysc.gov/wp-content/uploads/docs/23-07-40.pdf (scanned; unreadable)
16. https://www.dcblox.com/data-centers/greenville/ (read)
17. BusinessWire 2021-04-01 release (403)
18. https://www.dcblox.com/greenville-data-center-open-for-business (read)
19. SCDES Autumn Timber Citizen Letter PDF (saved; pdftotext)
20. SCDES Gannett Enterprises Letter to Citizens PDF (saved; pdftotext)
21. codelibrary.amlegal.com York County ordinance table (403)
22. https://gis.berkeleycountysc.gov/consortium-access.html (404)
23. https://www.gcgis.org/ExportableLayers.html (read)
24. https://maps.yorkcounty.gov/arcgis/rest/services/AGOservices/Landrecords_Service/MapServer/7 (read)
25. https://gis.berkeleycountysc.gov/arcgis/rest/services/custom/New_Parcel_Zoning/MapServer/layers (read)
26. https://www.dcblox.com/dc-blox-to-build-data-center-in-greenville-south-carolina/ (read)
27. https://qtsdatacenters.com/?p=1179 (redirect)
28. dorchestercountysc.gov showpublisheddocument/19128 (403)
29. https://www.commercialsearch.com/news/qts-advances-8b-data-center-project/ (read; news lead only)
30. https://www.dcblox.com/dc-blox-starts-construction-on-greenville-data-center/ (read)
31. http://q.com/?p=1179 (read; QTS developer page)
32. https://gis.berkeleycountysc.gov/prices.html (404)
33. https://gis.berkeleycountysc.gov/faq.html (404)
34. https://governor.sc.gov/node/471 (read)
35. https://sccommerce.com/fr/node/7340 (404)
36. https://governor.sc.gov/node/4121 (read; Meta)
37. https://maps.yorkcounty.gov/arcgis/rest/services/AGOservices/Landrecords_Service/MapServer (read)
38. https://www.gcgis.org/ (read)
39. https://gis.berkeleycountysc.gov/ (read)
40. https://des.sc.gov/sites/des/files/2026-06/Valara%20Fact%20Sheet.pdf (saved; pdftotext)
41. https://www.gcgis.org/AccessDistribution.html (read)
42. https://www.greenvillecounty.org/LegalNotice.aspx (read)

Queries not run (budget):
- Dorchester County Council minutes 2023 Autumn Timber ordinance 23-24 (alternative hosts: Municode, Legistar, Granicus, or a cached PDF) to recover TMS numbers for the Ridgeville campus
- Dorchester County Council 2024 ordinance for Gannett Enterprises LLC / Winding Woods (FILOT with TMS)
- SCDES NPDES construction stormwater permits (SCR100000 coverage) for Autumn Timber LLC, Gannett Enterprises LLC, DC BLOX, QTS, which list TMS numbers and land-disturbance dates
- SCDES Air Permit Coverage search (apps.des.sc.gov/PermitCoverage) for Google LLC in Berkeley County (interactive form)
- York County AgendaCenter September 2023 agenda packet for the QTS fee agreement (ordinance number and TMS exhibit)
- Greenville County permit portal search for 33 Global Drive (land disturbance / building permit dates)
- Berkeley County council agenda packets 2018 to 2024 for Google fee agreement amendments (exhibit TMS lists)
- Spartanburg County, Aiken County and Cherokee County GIS parcel terms
- Any Microsoft, Flexential, Digital Realty, or Segra South Carolina site (no leads surfaced in the searches run; Microsoft and Flexential were not searched directly)
