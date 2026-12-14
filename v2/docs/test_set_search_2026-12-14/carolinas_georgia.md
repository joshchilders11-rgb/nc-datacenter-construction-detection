# Test-set record search, 2026-12-14: North Carolina, South Carolina, Georgia

Run on 2026-12-14 (UTC times in the request log). Rules followed: AGENT_RULES.md in this folder.
All page and file reads were made with `curl -A "research-client/1.0"`. Web searches were used for
leads only; nothing in the tables rests on a search summary unless it is labelled `search-summary`.
No imagery or map tiles were opened. Parcel lookups asked for attributes only (`returnGeometry=false`).
No person's name is recorded. Where a state record gives an individual as permittee, the name is withheld.
In quotes, long dashes and curly apostrophes in the source are written as plain hyphens and straight
apostrophes; no other character is changed.

## Summary

- Usable sites (start date read directly from a primary record AND parcel or address read directly): 8
  - North Carolina 5, Georgia 2, South Carolina 1
- Borderline: 1 (Compute North, Pitt County NC: dated state record and coordinates, but the address is a
  street name with no number and no parcel was found)
- Near-misses: 8
- Day-precision start dates: 8 of the 8 usable (5 are state stormwater coverage dates, 3 are developer
  release dates)

The most productive source was one file on the North Carolina DEQ site: the "Construction NPDES Permit
List (Active/Expired)" spreadsheet (NCG01 certificates of coverage). It gives permit number, permittee,
project name, original issued date, county, full address, latitude and longitude. It covers coverage
numbers NCC19xxxx onward (2019 and later), so it cannot date anything that started before 2019.
No equivalent open list was reached for South Carolina or Georgia (see "Stay off" and "Not reached").

Two mistakes of mine, recorded so they can be judged:

1. echodata.epa.gov: I sent the robots.txt request and one query in the same command. The robots file
   says `User-agent: *` / `Disallow: *`. The query returned HTTP 429 with no data. Nothing was read and
   nothing is used. Host is now on the stay-off list. Note for the project owner: version 1 took South
   Carolina stormwater dates from this host; under rule 4 as written it should not be read.
2. maps.douglascountyga.gov: I sent robots.txt and two directory-listing requests in the same command.
   The robots file disallows `/arcgis/*`. The two responses were service folder names only. Nothing from
   them is used. Host path is now on the stay-off list. Note: version 1 used this parcel service.

After those two, every robots.txt was read before any other request to the host.

## Source notes

### NC DEQ construction stormwater list (state record)

- Page: https://www.deq.nc.gov/about/divisions/energy-mineral-and-land-resources/stormwater/stormwater-program/npdes-construction-program
  Link text on the page: "Construction NPDES Permit List (Active/Expired) as of 5/2/2025, prior to
  transition to AccessDEQ".
- File: https://www.deq.nc.gov/energy-mineral-and-land-resources/stormwater/active-permits/activeexpired-construction-npdes-sw-cocs/download?attachment
  (xlsx, 4,229,517 bytes, sha256 74e5fb2f48dde13be932aa2be54ca23233238d51e74ffa6181623835ee8680e9,
  14,046 data rows). robots.txt for www.deq.nc.gov does not disallow these paths.
- Problem: the caption says "as of 5/2/2025" but the file holds rows with original issued dates through
  2026-11-02 and "Modified On" values in 2026. The file appears to be refreshed; the caption is stale.
- Columns used: "Permit Number", "Primary Permittee", "Environmental Interest" (project name),
  "Issued Date", "Effective Date", "Expiration Date", "Version", "Original Issued Date",
  "County (Environmental Interest)", "Status", "Status Reason", "Full Address (Environmental Interest)",
  "Latitude", "Longitude".
- Dates are stored as Excel serial numbers. I converted them (1899-12-30 base) and dropped the time of
  day. The serial is given with each date below so the conversion can be checked.
- Date type for these rows: stormwater coverage issued (NCG01 certificate of coverage, original issue).
  It is permission to disturb land, not proof that grading began that day.
- Rows whose "Issued Date" is 2024-04-01 with an earlier "Original Issued Date" are renewals under the
  reissued general permit; the original date is the one used.
- Three keyword passes were run over permittee and project name (data center, operator names, crypto
  terms, "Project", "DC", "CLT", and others). A site filed under an unrelated LLC or code name would be
  missed.

### NC OneMap parcels (state compilation of county parcel records)

- https://services.nconemap.gov/secure/rest/services/NC1Map_Parcels/FeatureServer/1 (robots.txt: 404,
  none published). Attribute queries only. Fields read: parno, altparno, ownname, siteadd, gisacres,
  cntyname, landval, improvval.

### Fulton County GA tax parcels (county record)

- https://gismaps.fultoncountyga.gov/arcgispub/rest/services/OpenData/Tax_Parcels/MapServer/0
  (robots.txt: 404, none published). One attribute query by street number and street name. Fields read:
  ParcelID, TaxYear, Address, Owner, LandAcres. TaxYear in the returned rows is 2027.

## Usable sites

### 1. Microsoft CLT17 Stover Data Center, Newton / Hickory area (Catawba County, NC)

- Operator as the record gives it: "MICROSOFT CORPORATION" (state list); Microsoft (developer page).
- Start record: NCG01 coverage NCC240760, project "CLT17 STOVER DATA CENTER", "Original Issued Date"
  serial 45366.3958 = 2024-03-15. Status "Active". `read-directly` (state list file above).
- Second start record: developer page https://local.microsoft.com/blog/stover-datacenter-construction-update/
  "Datacenter construction began in July 2024." (month precision, `read-directly`). Same page,
  "February 2026: Construction update": "the general contractor Clayco will begin initial site setup and
  earthwork activities. This phase focuses on preparing the site for future construction and does not
  involve vertical building at this time." "May 2026: Construction update": "Foundation work is also in
  progress. The project remains on track to begin steel structure installation at the end of June".
- Address: "3820 HICKORY LINCOLNTON HWY NEWTON,  28658" with latitude 35.6226, longitude -81.3117
  (state list, `read-directly`).
- Parcel: NC OneMap parno 361801187760, ownname "MICROSOFT CORPORATION", siteadd "1881 STOVER CT",
  gisacres 157.92, improvval 268100.0 (`read-directly`, owner query). The tie between the coverage and
  this parcel is by owner and by the version 1 log docs/site_search_2026-12-03/catawba_parcels.md, whose
  bounding box for the parcel (-81.32060, 35.61447, -81.30843, 35.62390) contains the state point. That is
  a box check, not a point-in-polygon test.
- Earlier grading or building record seen: none. The parcel has a small improvement value (268100.0),
  which the record does not explain.
- Operational date: none; developer page shows it still under construction in May 2026.
- Not in version 1: sites.csv has Boyd Farms and Lyle Creek only. The parcel is listed in the version 1
  Catawba parcel log as "outside the scope of this log (Hickory sites)".
- Problems: work appears to have stopped and restarted (rock excavation in 2024 under one contractor,
  "initial site setup and earthwork" again in February 2026 under another). Two valid start dates of
  different types: 2024-03-15 (coverage) and 2024-07 (developer). "3778 Hickory Lincolnton Hwy" on the
  developer page is a meeting venue, not the site.

### 2. Microsoft CLT40 Data Center, Hickory (Catawba County, NC)

- Operator as the record gives it: "Microsoft Corporation".
- Start record: NCG01 coverage NCC261063, project "CLT40 Data Center", "Original Issued Date" serial
  46142.4271 = 2026-04-30; "Issued Date" and "Effective Date" serial 46325.4181 = 2026-10-30; "Version"
  1.01; "Created On" 2026-04-30; Status "Active". `read-directly` (state list).
- Address: "3020 Tate Blvd SE Hickory,  28602", latitude 35.718386, longitude -81.275779 (state list).
- Parcels: NC OneMap, ownname "MICROSOFT CORPORATION": parno 372214445073, siteadd "3020 TATE BLVD SE",
  gisacres 8.98, improvval 0.0; parno 372214349561, siteadd " TATE BLVD SE", gisacres 6.52, improvval
  0.0; parno 372214437724, no site address, gisacres 0.11 (`read-directly`). The first matches the
  coverage address exactly. Whether all three are in the project is not stated by any record.
- Related coverage, same area: NCC262277, permittee "Neill Properties LLC", project "Microsoft Waste
  Area", "109 31st Street Pl SE Hickory,  28602", original issued 2026-08-13.
- Earlier grading or building record seen: none (improvval 0.0 on both Tate Blvd parcels).
- Operational date: none.
- Problems: very recent (coverage 7.5 months before this search). The 2026-10-30 reissue (version 1.01)
  is not explained by the list. No developer page for this site was opened. Small land area (about 15.6
  acres across the three parcels) for a Microsoft site; I did not confirm what is being built beyond the
  project name. Not in version 1 sites.csv; the two Tate Blvd parcels appear in the version 1 Catawba
  parcel log as out of scope.

### 3. Duke University GPU Data Center, Durham (Durham County, NC)

- Operator as the record gives it: "Duke University".
- Start record: NCG01 coverage NCC261159, project "Duke University GPU Data Center", "Original Issued
  Date" serial 46150.4541 = 2026-05-08. Status "Active". `read-directly` (state list).
- Address: "1911 Yearby Ave Durham,  27705", latitude 36.004651, longitude -78.928341 (state list).
- Parcel: NC OneMap point query at that latitude and longitude returns parno 0822102850, altparno 108809,
  ownname "DUKE UNIVERSITY", siteadd "1811 ERWIN RD", gisacres 12.86, improvval 0.0, parusedesc
  "CMNTY SVC/ COLLEGE" (`read-directly`). The parcel's site address differs from the coverage address.
- Earlier grading or building record seen: unknown. improvval 0.0, but a university parcel is tax exempt
  and the value may not reflect buildings.
- Operational date: none.
- Problems: campus site inside a built-up university district; the disturbed area is not given and may be
  small. Very recent. No university page was opened.

### 4. T5@Charlotte II, Kings Mountain (Cleveland County, NC)

- Operator as the record gives it: project name "T5@Charlotte II" (state list); the permittee on the
  state list is an individual, name withheld. NC OneMap owner: "T5@CHARLOTTE II LP".
- Start record: NCG01 coverage NCC241586, "Original Issued Date" serial 45440.5160 = 2024-05-28. Status
  "Active". `read-directly` (state list).
- Address: "121 Riverside Ct Kings Mountain,  28086", latitude 35.2511, longitude -81.3956 (state list).
- Parcel: NC OneMap point query returns parno 60666, ownname "T5@CHARLOTTE II LP", siteadd "131 RIVERSIDE
  CT", gisacres 0.0 (blank in the county data), landval 518340.0, improvval 30300730.0 (`read-directly`).
- Earlier grading or building record seen: yes. The parcel already carries an improvement value of
  30300730.0, so a building stood on it before or apart from the 2024 coverage. The T5 Kings Mountain
  campus dates from about 2011 to 2016 per search summaries (not read in a primary record).
- Operational date: none read.
- Problems: the 2024 coverage may be an addition or site work on an already built parcel rather than a
  first disturbance. What was built in 2024 is not stated. Street numbers differ (121 in the state list,
  131 in the parcel record). A T5 release about a 2016 build-to-suit groundbreaking exists per a search
  summary (dated 2016-01-06) but was not found on the T5 site and was not read.

### 5. American Tower edge data center, Raleigh (Wake County, NC)

- Operator as the record gives it: "American Tower Management, LLC"; project "Unmanned Data Storage
  Facility".
- Start record: NCG01 coverage NCC241977, "Original Issued Date" serial 45471.4278 = 2024-06-28. Status
  "Active". `read-directly` (state list).
- Address: "6011 Chapel Hill Road Raleigh,  27607", latitude 35.788, longitude -78.7264 (state list).
- Parcel: NC OneMap point query returns parno 0784111869, altparno 0121258, ownname "AMERICAN TOWER
  MANAGEMENT INC", siteadd "6011 CHAPEL HILL RD", gisacres 2.78304447, landval 1162531.0, improvval
  1195235.0 (`read-directly`).
- Earlier grading or building record seen: yes in the sense that the parcel already carries an
  improvement value (1195235.0); what that improvement is, the record does not say.
- Operational date: search summaries say opened 2025-05-21 (news, `search-summary`, not usable).
- Problems: a very small facility (search summary of the company release: 4,000 square feet, 1 megawatt),
  on a 2.78 acre parcel that was already improved. The company's own release says it "broke ground" in
  June 2024 per a search summary, but the release URL returned 404 on www.americantower.com and was not
  read. Likely too small a footprint for 10 m imagery.

### 6. QTS Atlanta-Metro Data Center 2 (DC2), Atlanta (Fulton County, GA)

- Operator as the record gives it: "QTS Realty Trust".
- Start record: developer release dated "(November 4, 2019)",
  https://q.com/news/qts-announces-expansion-of-atlanta-metro-mega-data-center-campus/ :
  "today announced it has commenced an expansion of its Atlanta-Metro mega data center campus. The
  expansion will include the development of a new data center totaling more than 250,000 square feet of
  leasable capacity and 72 critical megawatts of incremental power capacity, adjacent to QTS' existing
  mega data center." Date type: construction under way by 2019-11-04 (release date; the release does not
  give the day work began). `read-directly`.
- Operational: developer release "ATLANTA, Oct. 22, 2020",
  https://www.prnewswire.com/news-releases/qts-announces-official-opening-of-second-mega-data-center-on-atlanta-metro-campus-301158307.html :
  "today announced the official opening of a new 495,000 gross square foot mega data center on its
  Atlanta Metro campus." Subheading: "Groundbreaking to commissioned data center in less than 10 months".
  Operational date 2020-10-22 (`read-directly`).
- Address: developer page https://q.com/data-centers/atlanta-1/ "DC2 - 1025 Jefferson St NW, Atlanta, GA
  30318" (`read-directly`).
- Parcels: Fulton County Tax Parcels, Address "1025 JEFFERSON ST NW": ParcelID "14 011300010251", Owner
  "DEVELOPMENT AUTHORITY OF FULTON COUNTY", LandAcres 6.1; ParcelID "14 011300010269", same owner,
  LandAcres null (`read-directly`). Neighbouring DC1: ParcelID "14 0113  LL0105", "1033 JEFFERSON AVE",
  Owner "QUALITY INVESTMENT PROPERTIES METRO LLC", 25.44 acres.
- Earlier grading or building record seen: unknown. The campus (DC1) is an older industrial site; what
  stood on the DC2 parcel before 2019 was not found in a record.
- Problems: "commenced an expansion" is the developer's wording and may include design or site
  preparation. "less than 10 months" from groundbreaking to commissioning before 2020-10-22 would put the
  groundbreaking no earlier than late December 2019, which sits after the 2019-11-04 release; the two
  statements do not agree exactly. Urban infill next to an existing large building. Not in version 1
  (version 1 noted QTS Atlanta-Metro as not pursued).

### 7. DataBank ATL4, 200 Selig Drive (Fulton County, GA)

- Operator as the record gives it: "DataBank"; parcel owner "DATA CENTER FULTON LLC".
- Start record: developer release "Dallas, TX - April 28, 2023",
  https://www.databank.com/resources/press-releases/databank-breaks-ground-for-new-campus-data-center-near-atlanta/ :
  "announced today the groundbreaking of its ATL4 data center." Date type: groundbreaking (announced
  2023-04-28; the day of the ceremony or first work is not given). `read-directly`.
- Address: same release: "Located at 200 Selig Drive in Atlanta, ATL4 is adjacent to the Georgia Power
  substation" (`read-directly`).
- Parcel: Fulton County Tax Parcels, Address "200 SELIG DR SW", ParcelID "14F0083  LL0204", Owner "DATA
  CENTER FULTON LLC", LandAcres 17.92 (`read-directly`).
- Earlier grading or building record seen: yes. Developer release "Dallas, TX - May 17, 2022",
  https://www.databank.com/resources/press-releases/databank-acquires-land-in-atlanta-for-new-data-center-campus/ :
  "it has purchased 18 acres of land and an existing building located at 200 Selig Drive in suburban
  Atlanta GA." A DataBank video titled "Demolition Phase of DataBank's New ATL4 Data Center Construction
  in Atlanta" exists per a search result (title only, `search-summary`).
- Operational date: none read (a search summary says expected Q3 2024).
- Problems: redevelopment of a parcel that already had a building, so the before state is built, not
  bare land. Demolition may have begun before the 2023-04-28 release.

### 8. DC BLOX Myrtle Beach Cable Landing Station (Horry County, SC)

- Operator as the record gives it: "DC BLOX".
- Start record: developer page dated "October 10, 2022",
  https://www.dcblox.com/dc-blox-myrtle-beach-cable-landing-station-groundbreaking/ : "The DC BLOX Myrtle
  Beach Cable Landing Station groundbreaking was held on October 4, 2022." Also the release "ATLANTA -
  October 4, 2022", https://www.dcblox.com/dc-blox-breaks-ground-myrtle-beach-cable-landing-station-dark-fiber-route/ :
  "announces today the groundbreaking on its new international subsea cable landing station (CLS) in
  Myrtle Beach, SC." Date type: groundbreaking, 2022-10-04. `read-directly`.
- Operational: release "MYRTLE BEACH, SC - October 10, 2023",
  https://www.dcblox.com/dc-blox-opens-myrtle-beach-cable-landing-station/ : "today announced the opening
  of its Cable Landing Station (CLS) in Myrtle Beach, S.C." Operational date 2023-10-10 (`read-directly`).
- Address: developer page https://www.dcblox.com/data-centers/myrtle-beach-sc-cable-landing-station/ :
  "1401 Howard Road" / "Myrtle Beach, South Carolina 29577" (`read-directly`). County not stated on the
  page; Horry is my own placement of Myrtle Beach and should be confirmed against a county record.
- Parcel: not looked up.
- Earlier grading or building record seen: unknown. The version 1 log
  (docs/site_search_2026-12-03/controls_south_carolina_round2.md) records, from EPA ECHO, a state
  stormwater coverage "DC BLOX MYRTLE BEACH CLS", "1401 HOWARD AVENUE", SCR10ZB4T, issue date 2022-08-24,
  and a later "DC BLOX PHASE 4 PROJECT AZALEA", SCR10ZF5R, 2024-05-02. I did not re-read those (host is
  now stay-off); they are quoted from the project's own log only. If accepted, the coverage date
  2022-08-24 is six weeks before the ceremony.
- Problems: a cable landing station with colocation space (developer page: "Type: Cable Landing Station,
  Colocation", "40,000 Square Feet", "19 Critical MW (Committed & Planned)"), not a large campus. Street
  name differs between the developer page ("Howard Road") and the ECHO value in the version 1 log
  ("HOWARD AVENUE"). A second phase in 2024 on the same land. Version 1 mentioned this site in a log
  "for completeness" but it is not a row in sites.csv.

## Borderline

### 9. Compute North NC08, Greenville area (Pitt County, NC)

- Operator as the record gives it: "Compute North NC08, LLC"; project "Compute North".
- Start record: NCG01 coverage NCC221208, "Original Issued Date" serial 44650.3542 = 2022-03-30;
  "Expiration Date" 2024-03-31; Status "Inactive", Status Reason "Expired". `read-directly` (state list).
- Address: "Sugg Parkway Pactolus,  27834" (no street number), latitude 35.6615, longitude -77.3422
  (state list, `read-directly`).
- Parcel: none found. NC OneMap point query at the state coordinates returned no feature; an owner query
  in Pitt County for names beginning "COMPUTE NORTH" or containing "NC08" returned no feature.
- Earlier grading or building record seen: unknown.
- Operational date: none read.
- Problems: no street number and no parcel, so it fails a strict reading of the address test; the state
  coordinates are the only precise location. Use (bitcoin mining or data hosting) is not stated in the
  state list. The company's later history and current owner were not researched. Coordinates in this list
  are rounded to four decimals and the point fell on no parcel, so it may sit in a road right of way.

## Near-misses

1. Edged Atlanta (ATL01), former Tilford Yard, Atlanta, Fulton County GA. Operator "Edged Energy" /
   "Edged Data Centers". Operational and address read directly: release "ATLANTA, Aug. 22, 2024"
   (https://www.prnewswire.com/news-releases/edged-data-centers-celebrates-grand-opening-of-new-ultra-efficient-sustainable-data-center-in-atlanta-302228778.html):
   "marked a significant milestone yesterday with the grand opening of its first North American data
   center. The state-of-the-art facility is strategically located at 1800 Thomas Street NW in Atlanta, the
   site of the formerly vacant and unused Tilford Yard." Opening 2024-08-21. Parcels (Fulton, read
   directly): "17 0244  LL0530", "1800 THOMAS ST NW", 16.638 acres; "17 0229  LL6148", "1740 THOMAS ST
   NW", 18.35 acres; both Owner "DEVELOPMENT AUTHORITY OF FULTON COUNTY". Missing: a primary start date.
   The groundbreaking was announced on LinkedIn per trade press, and a tracker says 2023-07-01; both
   `search-summary`. Land before: rail yard (developer wording above).
2. QTS Fayetteville campus, Fayette County GA. Operator QTS. City page
   https://www.fayetteville-ga.gov/746/Data-Center-Discussion : "There is one data center campus in
   Fayetteville, QTS Data Centers, and it is located along Highway 54 West between Veteran's Parkway and
   Tyrone Road." and "includes 13 buildings for a total of approximately 6.2 million square feet."
   Missing: any primary start date and any street address or parcel. "1435 Highway 54 West" and "broke
   ground in 2023" are news only (`search-summary`). The developer page
   https://q.com/data-centers/fayetteville/ gives no date. The city's rock-blasting notice is under
   /CivicAlerts.aspx, which the city robots.txt disallows for the named AI crawlers; not read.
3. QTS Atlanta-Metro DC3 and DC4, Fulton County GA. Addresses from the developer page: "DC3 - 953 Herndon
   St NW", "DC4 - 1103 Herndon St NW". Parcels (Fulton, read directly): "17 018900040920", "953 HERNDON
   ST", Owner "QTS ATLANTA I DC3 LLC", 12.344 acres; "17 018900040938", "1103 HERNDON ST", same owner,
   9.224 acres; "17 018900040888", "1103 HERNDON ST", Owner "WEST MIDTOWN ACQUISITION COMPANY LLC", 3.691
   acres. Missing: any primary start date. Same campus as usable site 6 but different parcels.
4. DataBank ATL5, Lithia Springs Campus, South Fulton GA. Developer page
   https://www.databank.com/data-centers/atlanta/lithia-springs/4764-bakers-ferry-rd/ : "4764 Bakers Ferry
   Rd. SW, South Fulton, GA 30336"; "ATL5 is DataBank's first facility deployed on the new Lithia Springs
   Campus". Missing: start date; parcel not looked up. DataBank's own pages use "Lithia Springs Campus"
   for both 200 Selig Drive (2022 release) and 4764 Bakers Ferry Rd, which needs sorting out before use.
5. Meta Aiken Data Center, Sage Mill Industrial Park, Aiken County SC. Governor's release dated "August
   29, 2024" (https://governor.sc.gov/news/2024-08/meta-selects-aiken-county-first-south-carolina-data-center):
   "the 715,000-square-foot data center, located in the Sage Mill Industrial Park in Aiken County";
   "It is expected to be operational in spring 2027." Meta page of the same date and the Meta info sheet
   (https://datacenters.atmeta.com/wp-content/uploads/2026/09/Meta_s-Aiken-Data-Center.pdf) give no
   groundbreaking date and no address. Missing: start date, address, parcel.
6. QTS Augusta, Richmond County GA. Developer page https://q.com/data-centers/augusta/ : "3925
   Harper-Franklin Avenue Augusta, GA 30909"; "The project is now in the site plan phase"; "the first
   building expected to be completed in spring 2028". Not started per the developer; no start date.
7. CleanSpark Washington GA expansion (bitcoin mining). A company release of 2023-01-19 about breaking
   ground on a 50 megawatt expansion exists per search results, but the company URL redirected to the
   home page and the text was not read. No address. `search-summary` only.
8. Microsoft Rome (Floyd County GA), Vantage Douglasville (Douglas County GA): searched, no primary record
   with a start date found; nothing opened.

Also seen, not candidates: QTS Suwanee page link (older site, not opened).

## Dates found for sites already in version 1 (not candidates; passed on in case they help)

All from the NC DEQ list, "Original Issued Date", read directly:

| Version 1 site | Coverage | Project name in list | Original issued | Address in list |
|---|---|---|---|---|
| Microsoft Lyle Creek | NCC240427 | CLT04 Lyle Creek Data Center | 2024-02-15 | 1521 N NC 16 Hwy Conover, 28613 |
| Microsoft Boyd Farms | NCC240803 | CLT10 BOYD FARMS DATA CENTER | 2024-03-21 | 1260 OLD MAIDEN ROAD MAIDEN, 28650 |
| Core Scientific Marble | NCC250242 | Core Scientific Marble | 2025-01-23 | 155 Palmer Lane Marble, NC 28905 |
| Apple Maiden | NCC250817 | MDN.06 | 2025-03-20 | 2435 Elbow Road and 2235 Elbow Road Maiden, 28658 |
| PowerHouse Charlotte | NCC252214 | AREP Data Center (permittee TL PH Charlotte Data Center Campus LP) | 2025-07-28 | 10864 University City Boulevard Charlotte, 28213 |
| PowerHouse Charlotte | NCC260774 | AREP Data Center | 2026-04-07 | same |
| Amazon Richmond County | NCC252814 | Project Blue Marlin | 2025-09-23 | Airport Road Ghio Road Hamlet, 28345 |
| Amazon Richmond County | NCC261662 | Project Blue Marlin - Phase 2 | 2026-06-19 | 1761 Airport Road Hamlet, 28345 |
| Digital Realty Moores Chapel | NCC253620 | DLR Moores Chapel Substation (Digital Moores Chapel 2, LLC) | 2025-12-02 | 13101 Moores Chapel Rd Charlotte, 28214 |
| Digital Realty Moores Chapel | NCC261202 | DLR Moores Chapel (Digital Moores Chapel, LLC) | 2026-05-12 | 9499 N Lakebrook Rd Charlotte, 28214 |
| Digital Realty Moores Chapel | NCC263202 | DLR Moores Chapel | 2026-11-02 | same |
| Digital Realty Moores Chapel | NCC263965 | DLR Moores Chapel | 2026-01-07 as listed (number is out of sequence for that date) | same |
| Edged / EDC Charlotte, Long Ferry Road | NCC260718 | Carlton Farms Substation Mass Grading | 2026-04-03 | Long Ferry Road Salisbury, 28146 |
| Enovum NC-1 Madison | NCC261509 | ENOVUM NC-1 BIDCO, LLC | 2026-06-08 | 805 Island Dr Madison, 27025 |
| Digital Realty CLT16 | NCC261782 | CLT 16 12MW Data Center (Digital Trade Street 2, LLC) | 2026-07-01 | 712 E 5th St Charlotte, 28202 |
| Compass Statesville | NCC263112 | CLT 1 (Compass Datacenters CLT I, LLC) | 2026-10-26 | 307 Stamey Farm Rd Statesville, 28677 |

## Stay off (with evidence)

| Host or path | Evidence |
|---|---|
| echodata.epa.gov | robots.txt: `User-agent: *` / `Disallow: *`. One query also returned HTTP 429: "If your requests exceed 300 per hour or 1,500 per day, we will throttle your request." Nothing read. |
| maps.douglascountyga.gov/arcgis/ | robots.txt: `User-agent: *` / `Disallow: /arcgis/*` / `Disallow: /image/*` / `Disallow: /portal/*`. Two folder listings were fetched before I read the file; not used. |
| services5.arcgis.com | https://services5.arcgis.com/robots.txt returned HTTP 403 "Invalid URL". Wanted: City of Atlanta building permit feature service (Building_Permit_Tracker) for dated permits at the QTS and Edged addresses. Not retried. Other servicesN.arcgis.com hosts were not tried. |
| www.fayetteville-ga.gov /CivicAlerts.aspx | robots.txt lists ClaudeBot, GPTBot, CCBot and others with `Disallow: /CivicAlerts.aspx`. The rock-blasting notice (CivicAlerts.aspx?AID=720) was not read. Other paths on the host are allowed and were read. |
| edged.us /blog, /about | robots.txt: `Disallow: /blog`, `Disallow: /about`. No page on the host was read. |
| Hosts named in rule 7 | not contacted (sec.gov, epd.georgia.gov, businesswire.com, flexential.com, dorchestercountysc.gov, agendas.berkeleycountysc.gov, yorkcountysc.gov, meckgis.mecklenburgcountync.gov, edocs.deq.nc.gov and the rest). The sec-edgar connector was not used either. |

Not blocked, listed as not found: https://www.americantower.com/us/media-hub/american-tower-breaks-ground-new-edge-data-center-raleigh-north-carolina
(HTTP 404); https://www.cleanspark.com/blog/cleanspark-breaks-ground-on-50-megawatt-bitcoin-mining-expansion
(302 to the home page); https://qtsdatacenters.com/ (301 to q.com, followed);
https://local.microsoft.com/communities/americas/north-carolina (301, not followed).

robots.txt read and found to allow the paths used: www.dcblox.com (`Disallow:` empty), q.com (one PDF path
disallowed), local.microsoft.com (`Disallow:` empty, crawl-delay 10), www.americantower.com (system paths
only), governor.sc.gov (system paths only), datacenters.atmeta.com (`Disallow:` empty), www.deq.nc.gov
(system paths only), www.databank.com (ClaudeBot and others: `Disallow: /wp-json/`, `Allow: /`),
www.cleanspark.com (`Allow: /`), t5datacenters.com (`Disallow:` empty; no page read), www.prnewswire.com
(template and multivu paths only), www.fayetteville-ga.gov (see above). No robots.txt published (404):
services.nconemap.gov, gismaps.fultoncountyga.gov, des.sc.gov.

## Not reached

- Georgia state stormwater notices of intent (Georgia EPD and its GEOS system): off limits; nothing tried.
- South Carolina state stormwater coverages: the only open copy known is EPA ECHO (now stay-off). The
  SCDES "Permitting Dashboard" page (https://des.sc.gov/permits-regulations/permit-central/permitting-dashboard-and-resources)
  embeds an ArcGIS Experience (https://experience.arcgis.com/experience/f208b665ce8f4128b716b16b93abda4e)
  that is script-rendered; it was not opened and its data service was not looked for.
- City of Atlanta dated building permits for 1025 Jefferson St NW, 953 and 1103 Herndon St NW, 1800 and
  1740 Thomas St NW (blocked at services5.arcgis.com).
- Fulton County or City of South Fulton permits for 200 Selig Dr SW and 4764 Bakers Ferry Rd SW.
- City of Fayetteville GA council minutes, development agreement and land disturbance permit for the QTS
  campus; Fayette County parcel layer.
- Aiken County SC council records and parcel layer for Meta at Sage Mill.
- Horry County SC parcel (TMS) for 1401 Howard Road / Howard Avenue.
- Pitt County NC parcel and permit records for the Compute North site (a county permitting map service
  at gis.pittcountync.gov surfaced in a search but was not opened).
- Cleveland County NC records for what the 2024 T5 coverage built; T5's own releases.
- Duke University and Microsoft pages for the Durham GPU data center and CLT40.
- The Laserfiche copies of the NC certificates of coverage (edocs.deq.nc.gov, off limits), which would
  show disturbed acreage and the signed dates.
- Google Douglas County GA and Google Berkeley County SC expansions; Microsoft Rome GA; Switch, Stack,
  EdgeConneX, Digital Realty, Equinix, Vantage and Amazon sites in Georgia; Bartow, Coweta, Floyd, Butts,
  Troup, Monroe county records (one search each at most, no primary record opened).
- NC sites that began before 2019 (outside the DEQ list): T5 Kings Mountain first buildings, AT&T, Wipro,
  Disney at Kings Mountain, older Charlotte and Triangle buildings.
- NC OneMap point-in-polygon check tying the Stover coverage point to parcel 361801187760 (only a
  bounding-box check against the version 1 log was done).

## Budget used

- Web searches: 28 (budget about 45).
- curl requests: 71 (budget about 90), including 21 robots.txt requests and 7 header-only requests to
  resolve redirects. Most to one host: www.dcblox.com 9, q.com 7, services.nconemap.gov 7.
- The project instruction to build a graphify map before exploring a project folder was not followed
  here because rule 11 allows writing only this log file; no graph was built and no project file other
  than this one was written.

## Web searches (leads only)

1. local.microsoft.com Georgia datacenter construction update "construction began" Rome OR Fayetteville OR "Floyd County"
2. QTS Fayetteville Georgia data center campus groundbreaking date Fayette County Development Authority Tyrone Road address
3. DC BLOX Myrtle Beach cable landing station "broke ground" OR groundbreaking site:dcblox.com
4. Meta Aiken County South Carolina data center "broke ground" OR groundbreaking Sage Mill Graniteville datacenters.atmeta.com
5. Vantage Data Centers Atlanta Douglasville GA1 campus "broke ground" OR "breaks ground" press release address
6. American Tower Raleigh edge data center "broke ground" OR "breaks ground" press release address 2024
7. NC DEQ NCG01 construction stormwater certificate of coverage list download OR map ArcGIS "NCG01" e-NOI public data project name issue date
8. QTS "broke ground" OR "breaks ground" Atlanta-Metro DC2 OR Fayetteville OR Suwanee data center press release date
9. Fayetteville Georgia city council QTS "land disturbance permit" OR "grading" Project Excalibur annexation rezoning parcel 2022 fayetteville-ga.gov
10. "breaks ground" OR "broke ground" data center Georgia press release Stack Infrastructure OR EdgeConneX OR T5 OR DataBank OR "Digital Realty" Atlanta Lithia Springs OR Douglasville OR Alpharetta address
11. local.microsoft.com Stover datacenter construction update Newton Catawba County "construction began"
12. DataBank ATL4 "200 Selig Drive" groundbreaking press release databank.com date
13. South Carolina DES construction stormwater NPDES permits issued list OR spreadsheet OR "open data" SCR100000 coverage project name issue date public
14. databank.com "ATL4" groundbreaking "Selig" press release May 2023 (databank.com only)
15. Edged Atlanta data center groundbreaking press release 180MW "Atlanta" campus address edged.us
16. City of Atlanta building permits open data ArcGIS FeatureServer "Building Permits" dpcd accela permit issued date address query
17. CleanSpark "broke ground" OR "breaks ground" OR "began construction" Sandersville OR Washington OR Dalton OR Norcross Georgia press release expansion date acres
18. City of Fayetteville Georgia QTS data center project page OR council minutes "land disturbance" OR "groundbreaking" 2023 "1435 Highway 54"
19. Atlanta Department of City Planning "Building Permit" FeatureServer "statusP" OR "TypeCombo" arcgis rest services
20. SCDES GIS layer "construction stormwater" permits ArcGIS REST services gis.dhec.sc.gov OR des.sc.gov ePermitting NOI coverage points
21. data center Georgia developer press release "broke ground" 2024 OR 2025 campus address Stream OR Corscale OR "Prime Data Centers" OR CloudHQ OR "Related Digital" OR Serverfarm OR Aligned OR EdgeConneX
22. T5 Data Centers Kings Mountain "T5@Charlotte" second building OR "Charlotte II" construction groundbreaking 2024 t5datacenters.com
23. T5 Data Centers breaks ground build-to-suit data center Kings Mountain campus 2016 (t5datacenters.com only)
24. QTS Fayetteville campus construction began OR "broke ground" 2023 first building (q.com, qtsdatacenters.com, fayetteville-ga.gov, fayettecountyga.gov only)
25. QTS Atlanta DC3 Herndon Street new data center construction "DC3" announcement commenced OR "broke ground"
26. DataBank Lithia Springs OR "ATL5" OR "ATL6" data center campus groundbreaking OR "breaks ground" Georgia press release (databank.com only)
27. South Carolina data center "broke ground" OR "groundbreaking" 2023 OR 2024 OR 2025 developer announces construction started campus Spartanburg OR Lancaster OR Orangeburg OR Florence OR Colleton OR Marion OR Chester
28. "data center" Georgia "land disturbance permit" issued county commission minutes OR development authority 2023 OR 2024 Bartow OR Coweta OR Floyd OR Monroe OR Butts OR Troup

## Request log (UTC, tool curl, user agent research-client/1.0)

Outcome is HTTP status. "HEAD" means headers only, to see a redirect target.

| Time | Host | URL or path | Outcome |
|---|---|---|---|
| 20:26:37 | echodata.epa.gov | /robots.txt | 200 (disallow all) |
| 20:26:40 | echodata.epa.gov | /echo/cwa_rest_services.get_facility_info?p_fn=DATA CENTER&p_st=NC,SC,GA (sent in the same command as robots; my error) | 429, no data |
| 20:27:27 | www.dcblox.com | /robots.txt | 200 |
| 20:27:29 | qtsdatacenters.com | /robots.txt | 301 to q.com |
| 20:27:30 | local.microsoft.com | /robots.txt | 200 |
| 20:27:33 | qtsdatacenters.com | /robots.txt (HEAD) | 301 to http://q.com/robots.txt |
| 20:27:36 | www.dcblox.com | /dc-blox-myrtle-beach-cable-landing-station-groundbreaking/ | 200 |
| 20:27:42 | www.dcblox.com | /data-centers/myrtle-beach/ | 301 |
| 20:27:45 | www.dcblox.com | /dc-blox-breaks-ground-myrtle-beach-cable-landing-station-dark-fiber-route | 301 |
| 20:27:48 | www.dcblox.com | /dc-blox-opens-myrtle-beach-cable-landing-station/ | 200 |
| 20:27:52 | www.dcblox.com | the two redirecting URLs (HEAD, 2 requests) | 301, targets read |
| 20:27:59 | www.dcblox.com | /data-centers/myrtle-beach-sc-cable-landing-station/ | 200 |
| 20:28:02 | www.dcblox.com | /dc-blox-breaks-ground-myrtle-beach-cable-landing-station-dark-fiber-route/ | 200 |
| 20:28:14 | q.com | /robots.txt | 200 |
| 20:28:16 | q.com | /data-centers/fayetteville/ | 200 |
| 20:28:28 | americantower.com | /robots.txt | 301 |
| 20:28:30 | governor.sc.gov | /robots.txt | 200 |
| 20:28:32 | datacenters.atmeta.com | /robots.txt | 200 |
| 20:28:36 | www.americantower.com | /robots.txt | 200 |
| 20:28:38 | governor.sc.gov | /node/4121 | 301 |
| 20:28:40 | datacenters.atmeta.com | /sitemap.xml | 200 |
| 20:28:44 | governor.sc.gov | /news/2024-08/meta-selects-aiken-county-first-south-carolina-data-center | 200 |
| 20:28:47 | www.americantower.com | /us/media-hub/american-tower-breaks-ground-new-edge-data-center-raleigh-north-carolina | 404 |
| 20:28:51 | datacenters.atmeta.com | /sitemap-1.xml | 200 |
| 20:28:53 | www.americantower.com | /us/aggregation-edge-data-center-raleigh-nc | 301 |
| 20:28:58 | datacenters.atmeta.com | /2024/08/hello-south-carolina/ | 200 |
| 20:29:00 | www.americantower.com | /us/aggregation-edge-data-center-raleigh-nc (HEAD) | 301 to /us/archived-edge-data-center-raleigh-nc-t1, not followed |
| 20:29:03 | datacenters.atmeta.com | /asset/aiken-data-center-info-sheet/ | 302 |
| 20:29:06 | datacenters.atmeta.com | /asset/aiken-data-center-info-sheet/ (HEAD) | 302, target read |
| 20:29:09 | datacenters.atmeta.com | /wp-content/uploads/2026/09/Meta_s-Aiken-Data-Center.pdf | 200, text read with pdftotext |
| 20:29:46 | maps.douglascountyga.gov | /robots.txt | 200 (disallows /arcgis/*) |
| 20:29:48 | maps.douglascountyga.gov | /arcgis/rest/services?f=json (same command as robots; my error) | 200, not used |
| 20:29:50 | maps.douglascountyga.gov | /arcgis/rest/services/CountyLayers?f=json (same command; my error) | 200, not used |
| 20:30:04 | q.com | /news/qts-announces-expansion-of-atlanta-metro-mega-data-center-campus/ | 200 |
| 20:30:14 | q.com | /data-centers/atlanta-1/ | 200 |
| 20:30:17 | q.com | /data-centers/augusta/ | 200 |
| 20:30:22 | q.com | /?p=1500 (HEAD) | 301 |
| 20:30:27 | q.com | /news/southern-telecom-joins-qts-expanding-connectivity-ecosystem-in-atlanta/ | 200 |
| 20:30:36 | www.deq.nc.gov | /robots.txt | 200 |
| 20:30:52 | www.deq.nc.gov | /about/divisions/energy-mineral-and-land-resources/stormwater/stormwater-program/npdes-construction-program | 200 |
| 20:30:56 | www.deq.nc.gov | /energy-mineral-and-land-resources/stormwater/active-permits/activeexpired-construction-npdes-sw-cocs/download?attachment | 200, xlsx read locally |
| 20:32:19 | local.microsoft.com | /blog/stover-datacenter-construction-update/ | 200 |
| 20:32:31 | www.databank.com | /robots.txt | 200 |
| 20:32:32 | edged.us | /robots.txt | 200 |
| 20:32:44 | www.databank.com | /resources/press-releases/databank-breaks-ground-for-new-campus-data-center-near-atlanta/ | 200 |
| 20:33:14 | www.cleanspark.com | /robots.txt | 200 |
| 20:33:19 | services5.arcgis.com | /robots.txt | 403 "Invalid URL"; host dropped |
| 20:33:22 | www.cleanspark.com | /blog/cleanspark-breaks-ground-on-50-megawatt-bitcoin-mining-expansion | 302 |
| 20:33:26 | www.cleanspark.com | same URL (HEAD) | 302 to home page |
| 20:34:09 | t5datacenters.com | /robots.txt | 200 |
| 20:34:10 | www.prnewswire.com | /robots.txt | 200 |
| 20:34:32 | www.prnewswire.com | /news-releases/edged-data-centers-celebrates-grand-opening-of-new-ultra-efficient-sustainable-data-center-in-atlanta-302228778.html | 200 |
| 20:34:35 | local.microsoft.com | /communities/americas/north-carolina | 301, not followed |
| 20:34:45 | www.fayetteville-ga.gov | /robots.txt | 200 |
| 20:34:49 | www.fayetteville-ga.gov | /746/Data-Center-Discussion | 200 |
| 20:35:06 | www.fayetteville-ga.gov | /DocumentCenter/View/4480/Fayette-County-QTS-Water-Bill-Clarification-2026-05-13 | 200, PDF, no start date in it |
| 20:35:20 | services.nconemap.gov | /robots.txt | 404 |
| 20:35:21 | gismaps.fultoncountyga.gov | /robots.txt | 404 |
| 20:35:41 | services.nconemap.gov | NC1Map_Parcels/FeatureServer/1/query, Catawba, ownname LIKE 'MICROSOFT%' | 200, 8 features |
| 20:35:44 | services.nconemap.gov | same layer, point -81.3956,35.2511 | 200, 1 feature |
| 20:35:48 | services.nconemap.gov | same layer, point -78.7264,35.7880 | 200, 1 feature |
| 20:35:52 | services.nconemap.gov | same layer, point -77.3422,35.6615 | 200, 0 features |
| 20:35:55 | services.nconemap.gov | same layer, point -78.928341,36.004651 | 200, 1 feature |
| 20:36:08 | gismaps.fultoncountyga.gov | /arcgispub/rest/services/OpenData/Tax_Parcels/MapServer/0?f=json | 200 |
| 20:36:13 | gismaps.fultoncountyga.gov | same layer /query by AddrStreet and AddrNumber (Jefferson 1025, 1033; Herndon 953, 1103; Selig 200; Thomas 1800, 1740; Marietta 1986) | 200, 10 features |
| 20:36:45 | services.nconemap.gov | same layer, Pitt, ownname LIKE 'COMPUTE NORTH%' or '%NC08%' | 200, 0 features |
| 20:36:48 | des.sc.gov | /robots.txt | 404 |
| 20:36:59 | www.prnewswire.com | /news-releases/qts-announces-official-opening-of-second-mega-data-center-on-atlanta-metro-campus-301158307.html | 200 |
| 20:37:01 | des.sc.gov | /permits | 301 |
| 20:37:06 | des.sc.gov | /permits-regulations/permit-central/permitting-dashboard-and-resources | 200 |
| 20:37:42 | www.databank.com | /data-centers/atlanta/lithia-springs/4764-bakers-ferry-rd/ | 200 |
| 20:37:46 | www.databank.com | /resources/press-releases/databank-acquires-land-in-atlanta-for-new-data-center-campus/ | 200 |

Times for the header-only requests and the two ECHO requests are approximate to a few seconds (they were
not written to the timing file).

## Candidate table

Usable first (rows 1 to 8), then borderline (9), then near-misses. "Access" is the label for the start
date; parcel and address labels are in the sections above.

| # | Site name | Operator as the record gives it | State | County | Parcel number(s) or address and the record giving it | Start date | Date type | Exact quote | URL | Access label | Earlier grading or building record seen | Operational or CO date | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Microsoft CLT17 Stover Data Center | MICROSOFT CORPORATION | NC | Catawba | "3820 HICKORY LINCOLNTON HWY NEWTON, 28658", lat 35.6226, long -81.3117 (NC DEQ list); parcel 361801187760, "1881 STOVER CT", 157.92 acres, owner MICROSOFT CORPORATION (NC OneMap) | 2024-03-15 (also 2024-07 per developer) | stormwater coverage issued (developer: construction began) | List row NCC240760: "CLT17 STOVER DATA CENTER", Original Issued Date serial 45366.3958. Developer: "Datacenter construction began in July 2024." | https://www.deq.nc.gov/energy-mineral-and-land-resources/stormwater/active-permits/activeexpired-construction-npdes-sw-cocs/download?attachment ; https://local.microsoft.com/blog/stover-datacenter-construction-update/ | read-directly | no | none; under construction May 2026 per developer | Work stopped and restarted (new earthwork February 2026). Parcel tie is by owner and a bounding-box check. |
| 2 | Microsoft CLT40 Data Center | Microsoft Corporation | NC | Catawba | "3020 Tate Blvd SE Hickory, 28602", lat 35.718386, long -81.275779 (NC DEQ list); parcels 372214445073 (8.98 acres, "3020 TATE BLVD SE"), 372214349561 (6.52 acres), 372214437724 (0.11 acres), owner MICROSOFT CORPORATION (NC OneMap) | 2026-04-30 | stormwater coverage issued | List row NCC261063: "CLT40 Data Center", Original Issued Date serial 46142.4271; Issued Date serial 46325.4181 (2026-10-30), Version 1.01 | same DEQ file | read-directly | no | none | Very recent. Reissued 2026-10-30 for a reason the list does not give. About 15.6 acres. No developer page read. |
| 3 | Duke University GPU Data Center | Duke University | NC | Durham | "1911 Yearby Ave Durham, 27705", lat 36.004651, long -78.928341 (NC DEQ list); parcel 0822102850, "1811 ERWIN RD", 12.86 acres, owner DUKE UNIVERSITY (NC OneMap point query) | 2026-05-08 | stormwater coverage issued | List row NCC261159: "Duke University GPU Data Center", Original Issued Date serial 46150.4541 | same DEQ file | read-directly | unknown | none | Campus infill; disturbed area not given; very recent. |
| 4 | T5@Charlotte II | "T5@Charlotte II" (project name; permittee is an individual, name withheld); parcel owner T5@CHARLOTTE II LP | NC | Cleveland | "121 Riverside Ct Kings Mountain, 28086", lat 35.2511, long -81.3956 (NC DEQ list); parcel 60666, "131 RIVERSIDE CT", owner T5@CHARLOTTE II LP (NC OneMap point query) | 2024-05-28 | stormwater coverage issued | List row NCC241586: "T5@Charlotte II", Original Issued Date serial 45440.5160 | same DEQ file | read-directly | yes (parcel improvement value 30300730.0) | none read | Parcel already built; the 2024 work may be an addition. Street numbers 121 and 131 differ. |
| 5 | American Tower edge data center, Raleigh | American Tower Management, LLC | NC | Wake | "6011 Chapel Hill Road Raleigh, 27607", lat 35.788, long -78.7264 (NC DEQ list); parcel 0784111869, "6011 CHAPEL HILL RD", 2.78304447 acres, owner AMERICAN TOWER MANAGEMENT INC (NC OneMap point query) | 2024-06-28 | stormwater coverage issued | List row NCC241977: "Unmanned Data Storage Facility", Original Issued Date serial 45471.4278 | same DEQ file | read-directly | yes (parcel improvement value 1195235.0) | none read (2025-05-21 is news only) | Very small facility on an already improved 2.78 acre parcel. Company release returned 404. |
| 6 | QTS Atlanta-Metro Data Center 2 (DC2) | QTS Realty Trust | GA | Fulton | "DC2 - 1025 Jefferson St NW, Atlanta, GA 30318" (QTS page); ParcelID "14 011300010251" (6.1 acres) and "14 011300010269", Address "1025 JEFFERSON ST NW", Owner DEVELOPMENT AUTHORITY OF FULTON COUNTY (Fulton Tax Parcels) | 2019-11-04 | construction under way by (release date) | "today announced it has commenced an expansion of its Atlanta-Metro mega data center campus. The expansion will include the development of a new data center" | https://q.com/news/qts-announces-expansion-of-atlanta-metro-mega-data-center-campus/ | read-directly | unknown | 2020-10-22 ("today announced the official opening") | "commenced an expansion" may not mean ground was broken; the opening release implies groundbreaking less than 10 months before commissioning. Urban infill. |
| 7 | DataBank ATL4 | DataBank; parcel owner DATA CENTER FULTON LLC | GA | Fulton | "Located at 200 Selig Drive in Atlanta" (DataBank release); ParcelID "14F0083  LL0204", "200 SELIG DR SW", 17.92 acres (Fulton Tax Parcels) | 2023-04-28 | groundbreaking (announced) | "Dallas, TX - April 28, 2023 - DataBank ... announced today the groundbreaking of its ATL4 data center." | https://www.databank.com/resources/press-releases/databank-breaks-ground-for-new-campus-data-center-near-atlanta/ | read-directly | yes ("18 acres of land and an existing building", DataBank release 2022-05-17) | none read | Redevelopment of a built parcel; demolition may predate the release. |
| 8 | DC BLOX Myrtle Beach Cable Landing Station | DC BLOX | SC | Horry (my placement; not on the page) | "1401 Howard Road", "Myrtle Beach, South Carolina 29577" (DC BLOX page); no parcel | 2022-10-04 | groundbreaking | "The DC BLOX Myrtle Beach Cable Landing Station groundbreaking was held on October 4, 2022." | https://www.dcblox.com/dc-blox-myrtle-beach-cable-landing-station-groundbreaking/ | read-directly | unknown (version 1 log holds an ECHO coverage date of 2022-08-24 for "1401 HOWARD AVENUE"; not re-read) | 2023-10-10 ("today announced the opening") | Cable landing station with colocation, 40,000 square feet. Road versus Avenue differs between sources. Second phase in 2024 on the same land. |
| 9 (borderline) | Compute North | Compute North NC08, LLC | NC | Pitt | "Sugg Parkway Pactolus, 27834" (no number), lat 35.6615, long -77.3422 (NC DEQ list); no parcel found | 2022-03-30 | stormwater coverage issued | List row NCC221208: "Compute North", Original Issued Date serial 44650.3542; Status "Inactive", Status Reason "Expired" | same DEQ file | read-directly | unknown | none read | No street number and no parcel. Use not stated in the record. |
| N1 | Edged Atlanta (ATL01) | Edged Energy | GA | Fulton | "1800 Thomas Street NW in Atlanta" (Edged release); ParcelID "17 0244  LL0530" (16.638 acres) and "17 0229  LL6148" ("1740 THOMAS ST NW", 18.35 acres) (Fulton Tax Parcels) | blank | none from a primary record | none | https://www.prnewswire.com/news-releases/edged-data-centers-celebrates-grand-opening-of-new-ultra-efficient-sustainable-data-center-in-atlanta-302228778.html | start: search-summary only | yes (former rail yard, "formerly vacant and unused Tilford Yard") | 2024-08-21 (release of 2024-08-22: "grand opening" "yesterday") | No primary start date. |
| N2 | QTS Fayetteville campus | QTS Data Centers | GA | Fayette | "along Highway 54 West between Veteran's Parkway and Tyrone Road" (City of Fayetteville page); no number, no parcel | blank | none | none | https://www.fayetteville-ga.gov/746/Data-Center-Discussion | start: search-summary only | unknown | none read | No primary start date or address. |
| N3 | QTS Atlanta-Metro DC3 and DC4 | QTS (parcel owner QTS ATLANTA I DC3 LLC) | GA | Fulton | "DC3 - 953 Herndon St NW", "DC4 - 1103 Herndon St NW" (QTS page); ParcelID "17 018900040920" (12.344 acres), "17 018900040938" (9.224 acres) (Fulton Tax Parcels) | blank | none | none | https://q.com/data-centers/atlanta-1/ | n/a | unknown | none read | No start date. |
| N4 | DataBank ATL5, Lithia Springs Campus | DataBank | GA | Fulton | "4764 Bakers Ferry Rd. SW, South Fulton, GA 30336" (DataBank page); no parcel | blank | none | none | https://www.databank.com/data-centers/atlanta/lithia-springs/4764-bakers-ferry-rd/ | n/a | unknown | none read | No start date. Campus naming overlaps with 200 Selig Drive. |
| N5 | Meta Aiken Data Center | Meta | SC | Aiken | "located in the Sage Mill Industrial Park in Aiken County" (governor's release); no address, no parcel | blank (announced 2024-08-29) | none | none | https://governor.sc.gov/news/2024-08/meta-selects-aiken-county-first-south-carolina-data-center | n/a | unknown | "expected to be operational in spring 2027" | No start date, no address. |
| N6 | QTS Augusta | QTS Data Centers | GA | Richmond | "3925 Harper-Franklin Avenue Augusta, GA 30909" (QTS page) | blank | none | "The project is now in the site plan phase" | https://q.com/data-centers/augusta/ | read-directly (status only) | unknown | "first building expected to be completed in spring 2028" | Not started. |
| N7 | CleanSpark Washington GA expansion | CleanSpark | GA | not read | none | 2023-01-19 per search results | groundbreaking release | not read | company URL redirected to home page | search-summary | unknown | none | Release text not read; no address; bitcoin mining. |
| N8 | Microsoft Rome; Vantage Douglasville | Microsoft; Vantage Data Centers | GA | Floyd; Douglas | none | blank | none | none | none opened | search-summary | unknown | none | Nothing primary found. |
