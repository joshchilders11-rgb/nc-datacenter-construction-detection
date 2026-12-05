# Primary-source search, Virginia positive controls, round 2, run 2026-12-03

Second round. Scope: convert the first round's near-misses into usable controls and find new ones, using sources the first round did not reach (county ArcGIS layers, VGIN statewide parcels, county assessor pages, county agenda centers, developer pages). The first-round log (controls_virginia.md) was read but not edited. Hosts the first round listed as Blocked were not retried.

## Summary

- Sites meeting all of (a) dated approval 2017 or later from a primary record, (b) parcel or address from a primary record, (c) primary record of operation: **0 new**. The first round's one usable site (Iron Mountain VA-2) stands.
- Near-misses promoted on one or two criteria but not all three:
  - **Microsoft Compass Creek, Leesburg (Loudoun)**: (b) and (c) now met from the county's Existing_Data_Center_Parcel layer (PIN 235297431000, 311.384 legal acres, owner MICROSOFT CORP, Built_Status "BUILT/UNDER CONSTRUCTION"). (a) still open: the parcel is inside the Town of Leesburg ("TOWNS" zoning), so the dated approval sits in Town of Leesburg records, not reached this round.
  - **Meta Henrico**: (b) partly improved. VGIN statewide parcels (county-sourced) give 13 candidate Henrico parcel IDs within 600 m of the geocoded address 6200 Technology Blvd, the largest about 172 acres; the county's Building_2022 planimetric layer shows five large building footprints with source "Eagleview 2022 update" near that point, which is a county record that large buildings existed by the 2022 flight. The link from parcel ID to Meta still rests on a directory address, so (b) is not closed.
  - **I-66 and Route 29 Technology Park, Gainesville (Prince William), now NTT Global Data Centers**: NEW. (a) met: county FAQ dated 4/19/2022 lists REZ2021-00001 / SUP2021-00002 as "Board Approved (12/7/21)", 102.38 acres. (b) met from the county parcel layer: GPIN 7397-65-0884 (7251 Grove Hill Blvd, 20.54 ac) and 7397-65-5355 (7253 Grove Hill Blvd, 22.26 ac), recorded 2026-06-16; NTT's own page puts VA11 at 7251 Grove Hill Blvd. (c) fails: NTT page says VA11 is "Opening in early 2027"; VA10 operation is reported by directories only.
  - **Microsoft Arcola Business Park (Loudoun)**: NEW site from the county layer (PIN 203354208000, 64.758 ac, MICROSOFT CORP, "BUILT"). (a) open: zoning case ZMAP-2005-0036 predates 2017; building permit numbers are listed but undated in the layer.
  - **Amazon ICSP @ Arcola (Loudoun)**: NEW from the county layer (PIN 162392026000, 63.539 ac, AMAZON DATA SERVICES INC, "BUILT"). (a) open.
- Not promoted: Google Arcola (no feature in the 139-feature county data-center layer carries Google as owner or project; Google's holding entity is unknown, so the site cannot be identified from the layer); Amazon/Marvell Culpeper (county web host returned 403; the county assessor's street list has no 20420 Germanna Hwy entry); Microsoft Boydton (Mecklenburg Agenda Center found, but 2022 to 2023 lists are script-driven and the term search did not filter; county GIS viewer refused the client; Microsoft's October 2025 Virginia PDF has no site dates).
- New leads with county-dated approvals (a) that need (b) and (c) next round, all from the Prince William FAQ dated 4/19/2022: Gainesville Crossing REZ2018-00008 "Board Approved (12/10/2019)" 129.7 ac; Village Place Technology Park REZ2020-00024 "(6/15/2021)" 45.46 ac; Hunter Property REZ2020-00022 / DPA2021-00014 "(9/7/2021)" 109.2 ac; Youth for Tomorrow REZ2019-00034 "(11/26/2019)" 77 ac.
- Loudoun layer schema recorded below: it carries owner, project name, PIN (PA_MCPI), legal and GIS acreage, associated building permit numbers, zoning case number, zoning, built status, square feet, election district and planning subarea. It carries no street address, no permit dates and no year built.
- Budget used: 16 web searches of about 40; 49 fetches of about 50 (WebFetch calls plus 7 curl downloads of REST JSON, each counted as one fetch; local pdftotext extractions not counted). Stopped at the fetch budget; unrun queries are listed at the end.
- Quoting convention: text in double quotes is copied from the fetch tool's output or from JSON downloaded with curl. Where the fetch tool returned a summary rather than page text, the item is marked "paraphrased; verify wording". Facts seen only in search-engine result summaries are marked "search summary only; not opened" and treated as leads, not values. Epoch dates from REST layers were converted locally (UTC).

## Loudoun County Existing_Data_Center_Parcel layer (schema and contents)

- Service root: https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer?f=pjson (opened). serviceDescription begins "Parcels are used to support a variety of services including assessment, permitting, subdivision review"; description begins "A parcel is a tract or plot of land surveyed and defined by legal ownership."; copyrightText "" (empty); one layer, id 1, name "Existing_DC_Parcels_March1"; spatialReference wkid 2924; capabilities "Query"; editorTrackingInfo allowAnonymousToQuery true. Layer 0 does not exist (request returned code 400, "The requested layer (layerId: 0) was not found.").
- Layer 1: https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1?f=pjson (opened). name "Existing_DC_Parcels_March1"; description begins "This data layer contains all parcel boundaries for Loudoun County, VA."; geometryType "esriGeometryPolygon"; maxRecordCount 2000; editingInfo.lastEditDate 1788454893098 (2026-09-03 17:01 UTC); capabilities "Query".
- Fields (name, alias where different): OBJECTID_1; Data_Center_Status; PA_GIS_ACRE; PA_LEGAL_ACRE; Existing_Acres; PA_MCPI; CONCATENATE_Permit_Number ("Associated Permit Number"); Overall_SQ_FT; LU_DISPLAY ("Use Display"); LU_MULTI_USE_SUBCD2 ("Parcel Use Subcode 2"); LU_MULTI_USE_SUBCD1 ("Parcel Use Subcode 1"); Project; Owner; Ownership_Category; CONCATENATE_Permit_Square_Feet ("Sq Ft per Permit"); ZONING_ACRES; Proposed_SQ_FT; Built_Status; PLACE_TYPE; PLACE_TYPE_ACRES; POLICY_AREA; POLIICY_SUB_AREA (sic); POLICY_ACRES; ZONING; ORDINANCE; Zoning_Case_Number; ELECTION_DISTRICT; ELEC_ACRES; PLANNING_SUBAREA; PLANN_ACRES; Source; Shape__Area; Shape__Length. No address field, no date field other than the layer edit date, no year-built field.
- Distinct values (query with returnDistinctValues=true, opened): Data_Center_Status is "Existing" for every feature; Built_Status takes "BUILT", "BUILT/UNDER CONSTRUCTION", "BULT/UNDER CONSTRUCTION" (sic) and "UNDER CONSTRUCTION"; Ownership_Category "Private" for every feature.
- Full attribute download (curl, returnGeometry=false, saved locally only): 139 features, exceededTransferLimit not set. Owner is null for 9 features. Project is null for 7 features.
- No feature has an Owner or Project value containing GOOGLE, ARCOLA (other than the three listed below), or COMPASS other than the two Compass Creek parcels and "TRUE NORTH" owned by COMPASS DATACENTERS IAD I LLC.
- Features with zoning case numbers from 2017 or later and Built_Status "BUILT" (candidate controls; the case-number year is the application year, not the approval date, which must come from Board records):
  - WATERSIDE NORTH, WATERSIDE I LLC, PIN 034385918000, 73.903 ac, ZMAP-2018-0011, Sterling, permits B10336680100, B10412110100, B90253890001, B90239840001, B00228740100, B20499950100
  - LOUDOUN GATEWAY CENTER, AMAZON DATA SERVICES INC, PIN 045195615000, 17.09 ac, ZRTD-2018-0008, Sterling, permit B20590530100
  - PROJECT NOVA, SDC ASHBURN ALPHA I LLC, PIN 062159785000, 50 ac, ZMAP-2019-0002, Sterling, permits B00317090100, B00254800100, B20481390100
  - BEAUMEADE, BEAUMEADE DC BUILDING LLC, PINs 061407107000 (9.558 ac) and 061303369000 (8.679 ac), ZRTD-2019-0007, Sterling
  - DIGITAL STERLING PREMEIRE (sic), DIGITAL STERLING PREMIER LLC, PIN 045299249000, 13.8 ac, ZRTD-2019-0006, Sterling
  - JK CORPORATE CAMPUS, DULLES NCP LLC, PIN 034365461000, 13.001 ac, ZRTD-2018-0002, Sterling
  - LOUDOUN CENTER - WORLDCOM/UUNET, LOHRASP VENTURES LLC, PIN 061285496000, 15.375 ac, ZRTD-2018-0001, Broad Run
  - VANTAGE DATA CENTER - STERLING, VANTAGE DATA CENTERS VA2 LLC, PIN 032155119000, 18.44 ac, ZMAP-2022-0007, Sterling
  - ALIGNED ENERGY, ALIGNED DATA CENTERS RELO PROPCO LLC, PIN 045279612000, 9.874 ac, ZMAP-2022-0008, Sterling
  - ML-AI QCC OWNER LLC (project null), PIN 097398776000, 43.405 ac, ZMAP-2017-0004, Dulles
  - ASHBURN NEXUS/PROJECT VIPER, VANTAGE DATA CENTERS VA11 LLC, PIN 044288975000, 19.041 ac, ZRTD-2017-0010, Sterling
  - BROAD RUN TECHNOLOGY PARK, GI TC LOUDOUN LLC, PIN 044282013000, 23.84 ac, ZRTD-2017-0010; VANTAGE DATA CENTERS VA13 LLC, PIN 044381108000, 17.683 ac, ZRTD-2017-0010
  - TALL OAKS, MARIES TECH PARK LLC, PIN 030382006000, 19.5 ac, ZRTD-2017-0009
  - ASHBURN CORPORATE CENTER, FOX PROPERTIES LLC 060170268000 (32.112 ac), ALSHAIN VENTURES LLC 061467942000 (25.409 ac), GRIZZLY VENTURES LLC 060178810000 (18.562 ac), all ZRTD-2017-0008
  - TRUE NORTH, COMPASS DATACENTERS IAD I LLC, PIN 194103673000, 97.116 ac, ZMAP-2017-0003, Little River, Built_Status "BULT/UNDER CONSTRUCTION"
- Permit-number format note (inference, not from a record): numbers of the form B#########0100 appear alongside BLDC-2023-###### and BLDC-2024-###### numbers; the leading digit after B may be the year's last digit (B7 = 2017 through B3 = 2023). Treat as a lead only; LandMARC holds the issue dates.
- Loudoun open-data check: an ArcGIS Online search for owner Loudoun_GIS with "permit" or "data center" returned 0 items; a search for Loudoun "building permits" feature services returned no county building-permit layer (results were Loudoun County Public Schools residential development layers, a Northern Virginia Regional Commission "Data Centers" layer at https://services5.arcgis.com/6MUPhDX27Ne3DNOw/arcgis/rest/services/Data_Centers/FeatureServer, snippet "Data centers existing or under construction in Northern Virginia.", not opened, regional not county). LandMARC (https://www.loudoun.gov/landmarc) is the county's record system; per the county's own alert "members of the public can search for and access public records related to permits and plans without an account" (search summary only; not opened). LandMARC was not queried (fetch budget).
- County summary table: https://www.loudoun.gov/DocumentCenter/View/222160 (PDF saved by the fetch tool; text extracted locally). Title "Table: Data Center Buildings and Square Footage (SF)1 by Election District and Status, As of September 1, 2026". Countywide "Data Centers Currently Built and Under Construction" 245 buildings, "58,333,856 SF"; Leesburg district 18 buildings "5,020,837 SF"; Little River 21 buildings "4,176,620 SF". Footer: "This table was created by the Department of Planning and Zoning on August 28, 2026." and "data in the County's LandMARC land management system".

## Microsoft, Compass Creek, Leesburg (Loudoun County / Town of Leesburg)

- name: Microsoft Compass Creek campus (project "COMPASS CREEK" in the county layer)
- developer: Microsoft Corp (owner of record in the county layer "MICROSOFT CORP")
- county: Loudoun; parcel lies within the Town of Leesburg (ZONING "TOWNS", ELECTION_DISTRICT "LEESBURG", PLANNING_SUBAREA "LEESBURG")
- status: county layer Built_Status "BUILT/UNDER CONSTRUCTION", Data_Center_Status "Existing", LU_DISPLAY "Data Center"
- announced_date: blank (Town NDA 2020-01 and county fast-track approval 2020-08 are news leads from round 1)
- rezoning or approval date: blank; Zoning_Case_Number null in the county layer
- groundbreaking or construction-start date: blank
- construction_by_date: blank from a dated record. The layer lists associated permits "BLDC-2024-000861,B20615360100,B00263240100,B00263150100,B10443020100,B00227720100,B10442950100,B10443010100,B10442990100,B10442980100,B10442960100,B10443050100,B10443060100,B10443040100,B10443030100" without dates.
- operational date: blank
- MW: blank
- parcel: PIN (PA_MCPI) 235297431000; PA_LEGAL_ACRE 311.384; Existing_Acres 324.009944561718; Overall_SQ_FT 1289688. Adjacent Compass Creek parcel: PIN 234371847000, owner "SI NVA06B LLC", 33.176 legal acres, "BUILT/UNDER CONSTRUCTION", permits "BLDC-2024-011260,BLDC-2024-032400", Overall_SQ_FT 621036.
- pre-construction land use: not stated in records opened (round 1 lead: part of the planned Compass Creek mixed-use site)
- location confidence: parcel
- primary sources opened:
  - County layer query (owner/project filter), https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1/query?where=UPPER(Owner)+LIKE+%27%25MICROSOFT%25%27...&returnGeometry=false&f=pjson. Values as listed above (JSON attribute values, copied).
  - Microsoft, "Microsoft datacenters in Virginia", https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Virginia.pdf (PDF saved; text extracted locally). Quotes: "Published October 2025."; "We currently operate and are building datacenters in Mecklenburg and Loudoun Counties, and are constructing another datacenter in Prince William County."; "As of 2025, these facilities currently employ approximately 1,180 people." No site names, addresses or dates.
- leads not usable: 332 acres bought 2018 for about $73M from Leesburg Commercial LLC, a Peterson Cos. affiliate (Bisnow, search summary); two further buildings IAD02 and IAD03 at 19540 Compass Creek Parkway (DCD, search summary); "the site is partially in the town of Leesburg and partially in Loudoun County" (search summary, paraphrased).
- not found: Town of Leesburg site plan (TLSP) approval record and date; county LandMARC permit dates.

## Microsoft, Arcola Business Park (Loudoun County)

- name: project "ARCOLA BUSINESS PARK" in the county layer (new this round)
- developer: Microsoft Corp (owner "MICROSOFT CORP")
- county: Loudoun; ELECTION_DISTRICT "LITTLE RIVER"; PLANNING_SUBAREA "DULLES"; ZONING "IP"
- status: Built_Status "BUILT"
- announced_date: blank
- rezoning or approval date: Zoning_Case_Number "ZMAP-2005-0036" (a 2005 case; not a 2017-or-later approval)
- groundbreaking or construction-start date: blank
- construction_by_date: blank from a dated record; permits "BLDC-2024-000500,B10394840200,BLDC-2024-000479" (undated in layer)
- operational date: blank
- MW: blank
- parcel: PIN 203354208000; PA_LEGAL_ACRE 64.758; Existing_Acres 64.757554417994626; Overall_SQ_FT 735117
- pre-construction land use: not stated
- location confidence: parcel
- primary sources opened: the county layer query above.
- not found: dated site plan approval or building permit issue date (LandMARC not queried).

## Amazon Data Services, ICSP @ Arcola (Loudoun County)

- name: project "ICSP @ ARCOLA" (new this round)
- developer: Amazon Data Services Inc (owner "AMAZON DATA SERVICES INC")
- county: Loudoun; ELECTION_DISTRICT "LITTLE RIVER"; ZONING "GI"
- status: Built_Status "BUILT"
- rezoning or approval date: Zoning_Case_Number null
- construction_by_date: blank; permits "B70267480100,B80220930100,B00261830100,B50456040100,B90305250100,B00327600100,B10481290100" (undated)
- parcel: PIN 162392026000; PA_LEGAL_ACRE 63.539; Overall_SQ_FT 710921
- pre-construction land use: not stated
- location confidence: parcel
- primary sources opened: the county layer query above.
- not found: dated approvals.

## Google, Arcola (Loudoun County)

- Why still a near-miss: no feature in the county's 139-feature Existing_Data_Center_Parcel layer carries "GOOGLE" in Owner or Project. Features with Project containing ARCOLA are: "ICSP @ ARCOLA" (Amazon, above), "ARCOLA CENTER" (owner "WHEELER SURVEY COMPANY LLC", PIN 162176713000, 135.314 ac, "BUILT/UNDER CONSTRUCTION", ZMAP-2016-0013, Dulles district), and "ARCOLA BUSINESS PARK" (Microsoft, above). Nine features have a null Owner; none is in the Little River or Dulles districts with acreage near the 91 acres reported for Google (null-owner PINs and acres: 044292829000 4.782; 113162785000 21.573; 088381462000 15.21; 060182916000 22.62; 089374763000 16.449; 061177666000 29.959; 030393965000 14.34; 113272390000 29.745; 062492829000 is not present). Google's holding entity is not known from any primary record, so no parcel can be assigned without inventing.
- primary sources opened this round: none new for Google. The county layer download is the negative finding.
- leads not usable: 91-acre Arcola site, $58M, 2017 (DCK, DCF, Bisnow, search summaries); 57-acre second site in Stonewall Business Park outside Leesburg (search summary). The county layer's Stonewall Secure Business Park parcels are owned by NOVA BUILDING 1 through 4 LLC (PINs 193276668000 built; 193274995000, 193178229000, 193281883000 under construction; ZMAP-2008-0017).
- not found: LandMARC site plan record and PIN for Google.

## I-66 and Route 29 Technology Park, Gainesville (Prince William County), NTT Global Data Centers Gainesville campus

- name: I-66 and Route 29 Technology Park (county case name); NTT Gainesville campus, buildings VA10 and VA11 (developer naming)
- developer: applicant Southview 66, LLC (Lerner) per the 2021-12-07 agenda item (search summary only; not opened, host blocked in round 1); NTT Global Data Centers (purchase 2022-06 per news); NTT's own page confirms "Gainesville, Virginia is home to our second data center campus in the high-demand Northern Virginia market."
- county: Prince William; Gainesville Magisterial District
- status: VA11 not open ("Opening in early 2027"); VA10 reported operational by directories only
- announced_date: blank
- rezoning or approval date: 2021-12-07. County FAQ: "Board Approved (12/7/21)" for "I-66 & Route 29 Technology Park", "REZ2021-00001", "SUP2021-00002", site acreage "102.38", approx. maximum gross floor area "2,957,680", FAR "0.66".
- groundbreaking or construction-start date: blank
- construction_by_date: blank from a primary record (the county parcel layer shows the two Grove Hill Blvd parcels recorded 2026-06-16, which is a subdivision record, not a construction record)
- operational date: blank. NTT page for VA11: "Opening in early 2027, it's purpose-built for hyperscale infrastructure."; "VA11 will deliver 96MW of critical IT load and over 300,000 square feet of IT space."
- MW: 96 (VA11 only, developer page, planned not operating)
- parcel: county parcel layer, GPIN 7397-65-0884, 7251 GROVE HILL BLVD, Gainesville, 20.5379 ac, RecordedDate 1781568000000 (2026-06-16); GPIN 7397-65-5355, 7253 GROVE HILL BLVD, 22.2642 ac, RecordedDate 1781568000000 (2026-06-16). Also returned by the same prefix query: GPIN 7397-65-9830, 13800 DAVES STORE LN, 12.718 ac, RecordedDate 1753747200000 (2025-07-29), relation to the campus unknown. The 2021 GPINs "7397-65-0198 & 7397-55-1465" (search summary of the agenda attachment; not opened) returned no features from the current layer, consistent with resubdivision. NTT's address for VA11, "7251 Grove Hill Blvd, Gainesville, VA 20155, United States", matches GPIN 7397-65-0884.
- pre-construction land use: not stated in records opened
- location confidence: parcel (for VA11); the full 102.38-acre campus extent is not established from the current layer
- primary sources opened:
  - Prince William County, "Frequently Asked Questions" data center FAQ, https://pwcva.gov/assets/2022-01/Frequently%20Asked%20Questions.1.20.22.pdf (PDF saved by the fetch tool; text extracted locally). Quotes: "Updated 4/19/2022"; "As of April 19, 2022, and based on the most recent information from Economic Development, Prince William County has 33 existing data centers that make up 5,491,575 square feet and are built on approximately 523 acres. There are also 13 data centers currently under construction."; question 10 table header "Status Case Name Case Number Site Acreage Approx. Maximum Gross Floor Area (Square Feet) Gross Floor Area Per Acre Floor Area Ratio (FAR)"; row "Board Approved (12/7/21) I-66 & Route 29 Technology Park REZ2021-00001 SUP2021-00002 102.38 2,957,680 28,889 0.66"; "The below list only includes applications accepted for review as of the March 24, 2022."
  - Prince William parcel layer query, https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2/query?where=GPIN+LIKE+%277397-65-%25%27+OR+GPIN+LIKE+%277397-55-%25%27&outFields=GPIN,StreetNumber,StreetName,StreetType,City,Acreage,RecordedDate&returnGeometry=false&f=json (3 features, values above). The exact-GPIN query for 7397-65-0198 and 7397-55-1465 returned an empty features array.
  - NTT DATA, VA11 page, https://www.nttdata.com/en-us/services/global-data-centers/global-locations/americas/northern-virginia-data-centers/ashburn-va11-data-center (quotes above).
  - NTT DATA, Northern Virginia data centers page, https://www.nttdata.com/en-us/services/global-data-centers/global-locations/americas/northern-virginia-data-centers: lists VA1, VA2, VA3, VA4, VA5, VA7, VA11; "Explore our 224MW data center campus located in the heart of 'Data Center Alley'"; no Gainesville or VA10 text (paraphrased; verify wording).
- leads not usable: 6 to 2 vote (DCD, search summary); NTT bought the land 2022-06 for $257.4M from Southview 66 LLC and Southview Adjacent LLC (dgtlinfra, search summary); VA10 at "14300 John Marshall Highway", 84 MW, 295,000 sq ft, in operation (Baxtel/DataCenterMap, search summaries); 336 MW campus announced 2022-06 (DCF, search summary).
- not found: BOCS 2021-12-07 adopted resolution text (eservice.pwcgov.org, blocked in round 1, not retried); an NTT release stating VA10 is operational; pre-construction land use.

## Other Prince William approvals dated in the county FAQ (leads with (a) met, (b) and (c) open)

From the same FAQ table (all quotes copied): "Board Approved (11/26/2019) Youth for Tomorrow REZ2019-00034 77 (limited to Land bay 2) 637,282 8,276 0.18"; "Board Approved (12/10/2019) Gainesville Crossing REZ2018-00008 129.7 (limited to Land bay B, C-1, C-2) 3,000,000 23,130 0.53"; "Board Approved (6/15/2021) Village Place Technology Park REZ2020-00024 45.46 1,188,143 26,136 0.60"; "Board Approved (9/7/2021) Hunter Property* REZ2020-00022 DPA2021-00014 109.2 4,756,752 43,560 1.0". Footnote: "*The Hunter Property was partially located within the Data Center Overlay when it was initially submitted." Pending at the time: John Marshall Commons Technology Park REZ2021-00003 / SUP2021-00004 (22.72 ac); Compton Property REZ2021-00019 / SUP2021-00030 (77.916 ac); Potomac Technology Park REZ2022-00015 / SUP2022-00016 (51.67 ac). No GPINs, addresses or operating status in the FAQ. Gainesville Crossing (Corscale per news, search summary) is the strongest candidate for a next round: query the county parcel layer by street once an address is found in a county record.

## Meta (Facebook) Henrico Data Center, White Oak Technology Park, Sandston (Henrico County)

- Why still a near-miss: (b) is improved but not closed. Candidate parcel IDs now come from a state layer built from county data, and a county planimetric layer shows large 2022-sourced buildings near the site, but the step that ties those records to Meta (the 6200 Technology Blvd address) is from directories, not a primary record. (a) remains year-only (2017 groundbreaking, developer page, round 1).
- developer: Meta Platforms
- county: Henrico
- status: operating (developer info sheet, round 1)
- construction_by_date: 2022 (county planimetric layer Building_2022 shows building footprints with Data_Source "Eagleview 2022 update" within 1,200 m of the geocoded address; attribution to Meta by proximity only). Flight date within 2022 not stated in the layer attributes.
- parcel candidates (VGIN statewide parcels, LOCALITY "Henrico County", FIPS "51087", within 600 m of the geocoded point -77.240523, 37.490309; LASTUPDATE 1788393600000 = 2026-09-03; Shape__Area is in Web Mercator square metres, acres below are computed locally by dividing by 1.5884 for latitude 37.49 and by 4046.856, approximate): 849-701-2260 (about 172 ac); 847-705-8696 (about 68 ac); 849-706-0950 (about 65 ac); 850-704-1193 (about 53 ac); 846-703-0495 (about 46 ac); 846-707-8635 (about 42 ac); 849-704-5300 (about 41 ac); 846-704-9972 (about 40 ac); 847-703-4371 (about 34 ac); 848-703-6374 (about 22 ac); 848-703-3326, 848-702-0588, 847-702-7947 (about 16 ac each). PARCELID equals PTM_ID for every feature. The CTB resolution (round 1) said "two parcels totaling approximately 231 acres"; 849-701-2260 plus either 847-705-8696 or 849-706-0950 would be about 237 to 240 acres, which is close but not a match and is not asserted. A point-intersect query at the geocoded coordinate returned no parcel (the Census geocode falls on the street centerline side, probably in right of way).
- location confidence: town (park and road from the CTB record); parcel candidates listed but unassigned
- primary sources opened:
  - U.S. Census Bureau geocoder, https://geocoding.geo.census.gov/geocoder/locations/onelineaddress?address=6200+Technology+Blvd%2C+Sandston%2C+VA+23150&benchmark=Public_AR_Current&format=json: one match "6200 TECHNOLOGY BLVD, SANDSTON, VA, 23150", x -77.240522947131, y 37.490309028039, tigerLine side "R". (Used only to build spatial queries; the address itself is a directory lead.)
  - VGIN, Virginia Parcels FeatureServer root and layer 0 metadata (see Parcel geometry sources) and the two spatial queries above (13 features and 0 features).
  - Henrico County (ArcGIS Online account [a Henrico County ArcGIS Online account, id withheld]), services directory https://services.arcgis.com/LxWK4CxNTBBlLshT/arcgis/rest/services?f=pjson: 215 FeatureServer services including "Building_1998", "Building_2003", "Building_2008", "Building_2011", "Building_2013", "Building_2017", "Building_2022", "Building_2025", "Henrico_County_Tax_Parcels_0322", "WOTP_Private_TaxOutline", "WOTP_Sites_TaxOutline", "County_facilities_Sandston".
  - Henrico Building_2017 layer 0, point query distance 700 m, resultRecordCount 5: fields "OBJECTID, Type_, Map_Scale, Map_Standard, Creation_Method, Data_Source, Shape__Area, Shape__Length"; features have Type_ "Building", Map_Scale "1:1200 (1\"=100')", Creation_Method "Digital Photgrammetry" (sic), Data_Source "Fugro, 2017 update"; the five returned footprints had Shape__Area 90 to 3,488 (units not stated; exceededTransferLimit true).
  - Henrico Building_2022 layer 0, point query distance 1,200 m, where Shape__Area > 50000, ordered by area descending: 14 features. Data_Source and Shape__Area: "Fugro, 2017 update" 1003199.1953125; "Merrick & Co. 2003 update" 816335.96875; "Fugro, 2017 update" 715417.04296875; "Merrick & Co. 2003 update" 649930.890625; "Eagleview 2022 update" 637512.58203125; "Eagleview 2022 update" 602089.30078125; "Eagleview 2022 update" 569737.21875; "Eagleview 2022 update" 337142.36328125; "Eagleview 2022 update" 201030.77734375; "Fugro, 2017 update" 198195.29296875; "Eagleview 2022 update" 124117.3984375; "Merrick & Co. 2008 update" 89909.17578125; "Eagleview 2022 update" 54015.0390625; "Merrick & Company, 1998" 52906.08984375. Interpretation (mine, not a record): the 2003-sourced footprints are consistent with the former semiconductor plant now QTS; the 2022-sourced footprints are new between the 2017 and 2022 flights; the 2017-sourced footprints over 700,000 units near this point could not be assigned to a site without geometry.
  - Henrico WOTP_Private_TaxOutline (layer 31) and WOTP_Sites_TaxOutline (layer 18), full attribute queries (curl): no owner, GPIN or name fields. WOTP_Private_TaxOutline fields "FID, Id, Area, Shape__Area, Shape__Length", 9 features with Area values 209.481986939, 65.3057779101, 79.9972506629, 236.782150758, 22.7443376589, 4.25580605562, 16.4706065533, 172.781386732, 129.258686471 (units not stated, consistent with acres). WOTP_Sites_TaxOutline fields add "Site_Numbe"; 10 features, Site_Numbe 1 to 6, 10, 11, 12 and 0 with Area 70.1, 68.5, 17.3, 55.0, 55.4, 207.4, 221.1, 311.7, 172.2, 38.4. Service roots carry empty serviceDescription, description and copyrightText. Not usable to name a site.
  - Henrico_County_Tax_Parcels_0322 (from the round-1 ArcGIS Online search; re-confirmed by an owner search for [a Henrico County ArcGIS Online account, id withheld] returning exactly one Feature Service result, snippet "County Owned parcels", licenseInfo "", accessInformation ""). Not queried this round.
- not found: owner names for the candidate parcels (VGIN carries none); a Henrico record naming the Meta parcels; EDA sale record (search for "Scout Development" EDA sale returned only a 2017 news item: "Delaware-based Scout Development LLC is listed on the application as the developer" for "two data center buildings totaling 974,000 square feet on county-owned land at 5900 Elko Road", Richmond BizSense 2017-08-17, search summary only; not opened; note the address 5900 Elko Road differs from the directory address 6200 Technology Blvd).

## Amazon Data Services (Marvell Developments LLC), 20420 Germanna Highway, Stevensburg (Culpeper County)

- Why still a near-miss: no primary record opened. The county web host returned 403 to the home page; two web searches for the 2022-04-05 Board minutes again surfaced only Electoral Board minutes on web.culpepercounty.gov; a search for a court opinion in the neighbors' suit found news only ("suit was filed in the Culpeper County Circuit Court", DCD, search summary).
- County assessor (Vision Government Solutions, county-contracted; a primary record for parcel identity) was reached: https://gis.vgsi.com/culpeperva/ ("Real Estate Assessment Data (Updated through June 2026)"; "Real Estate Ownership and property data updated as of May 2026."; links to county GIS "http://www.onlinegis.net/CulpeperCountyVA/Map.html" and Town GIS). Street listing https://gis.vgsi.com/culpeperva/Streets.aspx?Name=GERMANNA%20HWY shows, in the 20000 to 20999 range, only "20193 GERMANNA HWY" (PID 2887, Mblu 53/ / 79/ A /), "20262 GERMANNA HWY" (PID 22129, Mblu 54/ / 14/ C1 /), "20336 GERMANNA HWY" (PID 2100, Mblu 54/ / 14/ /) and "20485 GERMANNA HWY" (PID 9792, Mblu 53/ / 74/ /). No 20420 entry. Parcel cards opened: PID 2100, "20336 GERMANNA HWY", Parcel ID "54/ / 14/ /", owner "BRIGHT STARWORKS LLC", use "SFD - Suburban", zoning "A1", 4.66 acres, house built 1960, sold 04/02/2024; PID 9792, "20485 GERMANNA HWY", Parcel ID "53/ / 74/ /", owner "HURTCO LLC", "SFD - Suburban", zoning "A1", 6.56 acres, house built 1944. Both are small residential parcels, so the Marvell tract is listed under another address or street name. The Vision owner search is a form and was not submitted.
- Other hosts: the Orange County, Virginia ArcGIS server folder "Hosted" (https://gis.orangecountyva.gov/server/rest/services/Hosted?f=pjson) that a search result suggested held Culpeper services lists 17 Orange County services and none with Culpeper in the name.
- leads (unchanged, news only): approval 2022-04-05, 4 to 3; 230 to 250 acres; A-1 to LI; former Magnolia Equestrian Center; "the Marvell data center campus in Stevensburg will also be exempt because it is already under construction" (PEC, 2025, search summary).
- not found: BOS minutes 2022-04-05; rezoning case number; tax map numbers for the tract.

## Microsoft, Boydton campuses (Mecklenburg County)

- Why still a near-miss: no dated county record opened; DEQ hosts not retried (blocked in round 1).
- County records located but not reached in content: Mecklenburg County Agenda Center https://www.mecklenburgva.com/AgendaCenter/ (opened). Categories "Board of Building Code Appeals", "Board of Supervisors Monthly Meetings", "Board of Zoning Appeals", "Industrial Development Authority", "Planning Commission". Minutes URL pattern "/AgendaCenter/ViewFile/Minutes/_MMDDYYYY-ID" (examples "/AgendaCenter/ViewFile/Minutes/_09142026-237"). The 2022 and 2023 year lists are JavaScript calls ("javascript:changeYear(2023, 2,'anchYearDD3')") with no direct URLs exposed. A term search https://www.mecklenburgva.com/AgendaCenter/Search/?term=Microsoft&CIDs=2,... returned the default 2026 listing ("You searched for _Microsoft_" banner, no filtering). Not pursued further (fetch budget); the "Industrial Development Authority" category is a likely place for Microsoft land and incentive records.
- County GIS: https://meck.southsidegis.org/ (from the county home page link "GIS Mapping") returned a browser-compatibility error page ("Your browser is currently not supported."); no REST URL exposed. Treated as Blocked for the fetch tool.
- Developer pages opened: https://local.microsoft.com/communities/americas/southern-virginia/: "Microsoft operates a datacenter in Boydton."; "Our community development work supports projects in the counties of Halifax, Charlotte, Lunenburg, Brunswick, and Mecklenburg."; no dates, acreage or addresses; links to https://local.microsoft.com/wp-content/uploads/2024/11/SoVA-Infographic-Final.pdf (not opened) and the October 2025 Virginia PDF (opened; quotes under Compass Creek; no Boydton dates).
- leads (search summaries, not opened): three further campuses filed 2022 to 2023 (369 acres north of Butler Farm Road; 132 acres at 210 Tunstall Road; 259 acres at Lakeside Commerce Park) (DCD); 2016 expansion $251.6M (Area Development); 2026 filings for a 490-acre campus adjacent to AVC17 and a 316.7-acre five-building campus (LVL-16) with an Army Corps comment period to 2026-12-19 (Baxtel, Blackridge).
- not found: BOS or Planning Commission minutes naming a Microsoft site plan with a date; parcel IDs on Herbert Drive or US 58 / Ridge Road.

## QTS Richmond expansion (Henrico) and other round-1 near-misses not advanced

- QTS Richmond: the Henrico Building_2022 query above returned 2003-sourced footprints of 816,336 and 649,931 (units not stated) near the geocoded point, consistent with the former semiconductor plant; no new dated record. Not advanced.
- Iron Mountain VA-1: no new work (construction 2016, out of range).
- Amazon Gainesville East SUP2023-00006: not operating; no new work. The pwcva.gov host served a county PDF this round, so the SUP conditions may also be reachable at a pwcva.gov/assets path (untested).

## Parcel geometry sources with terms (no geometry downloaded)

- Loudoun County, Existing_Data_Center_Parcel (county GIS account on ArcGIS Online): https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1. copyrightText empty; anonymous query allowed ("allowAnonymousToQuery": true); wkid 2924. The layer description reuses the Parcels metadata ("This data layer contains all parcel boundaries for Loudoun County, VA."), so the Parcels terms from round 1 apply by inference: access constraints "None", "Acknowledgement of Loudoun County would be appreciated in products derived from this data." (https://logis.loudoun.gov/metadata/Parcels.html, opened in round 1).
- Loudoun County, Parcel Boundaries: https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5 (opened). name "Parcel Boundaries"; geometryType "esriGeometryPolygon"; maxRecordCount 3000; capabilities "Map,Query,Data"; fields OBJECTID, SHAPE, PA_TYPE, PA_UNITS, PA_PLAT_NUM ("PLAT NUMBER"), PA_PLAT_LOT, PA_LEGAL_ACRE ("LEGAL ACREAGE"), PA_SUBD_NAME ("SUBDIVISION NAME"), PA_SUBD_PHASE, PA_SUBD_SECT, PA_SUBD_BLOCK, PA_LEGAL_SQFT, PA_UPD_DATE, PA_MCPI ("PIN NUMBER"), SHAPE_Length, SHAPE_Area. No owner or address fields. MapServer root https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer: serviceDescription "Loudoun County, Virginia Land Records Data"; copyrightText "Loudoun County, Virginia"; layers 0 "Tile Boundaries", 1 "ZIP Codes", 2 "Address Points", 3 "Road Centerline", 4 "Parcel Boundaries: Labels", 5 "Parcel Boundaries", 6 "Subdivisions: Labels", 7 "Subdivisions". Geometry for the PINs above can be pulled from layer 5 with where=PA_MCPI IN (...).
- Prince William County, Parcel layer: https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2 (terms in round 1 log; attribute queries succeeded again this round).
- Virginia statewide (VGIN / VDEM), Virginia Parcels: https://vginmaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/FeatureServer (opened). serviceDescription begins "These parcel boundaries represent legal descriptions of property ownership, as recorded in various public documents"; layer 0 "Virginia Parcels"; copyrightText "Virginia Geographic Information Network (VGIN)"; maxRecordCount 2000; capabilities "Query"; fields Shape__Area, Shape__Length, OBJECTID, VGIN_QPID, FIPS, LOCALITY, PARCELID ("Parcel ID"), PTM_ID ("Parcel Tax Map ID"), LASTUPDATE. Layer description: "The boundaries are" "intended for cartographic use and spatial analysis only, and not for use as legal descriptions or property surveys."; "Tax parcel boundaries have not been edge-matched across municipal boundaries." Query responses are in wkid 102100 (3857). No owner or address fields, so site lookups need coordinates or a known parcel ID.
- Henrico County (ArcGIS Online account [a Henrico County ArcGIS Online account, id withheld]): services directory https://services.arcgis.com/LxWK4CxNTBBlLshT/arcgis/rest/services (opened; 215 services). Relevant: Henrico_County_Tax_Parcels_0322 (county-owned parcels only per snippet), Building_1998 through Building_2025 planimetric footprints (fields listed above; licence text not present on the services opened), WOTP_Private_TaxOutline and WOTP_Sites_TaxOutline (no identifiers). Terms: the county Terms of Use page was blocked in round 1; serviceDescription and copyrightText were empty on the WOTP services opened. Treat as county-published for location, licence unverified.
- Culpeper County: parcel geometry is served through a contractor viewer (onlinegis.net, MSAG Data Consultants per county page in search summary); no REST endpoint found. Assessor cards (Vision) give Parcel ID in map/block/lot form. Fallback: VGIN layer with FIPS 51047.
- Mecklenburg County: viewer at meck.southsidegis.org refused the client; no REST endpoint found. Fallback: VGIN layer with FIPS 51117.

## Proposed CSV rows

Header:

site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,construction_by_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes

Rows (none is analyzable yet; each row states what is missing):

microsoft_compass_creek_leesburg,Microsoft Compass Creek,Microsoft Corp,VA,Loudoun,,built/under construction,,,,,,https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1,county GIS layer (owner, PIN, acreage, built status),"PIN 235297431000, 311.384 legal acres, Town of Leesburg (zoning TOWNS)",parcel,,no,"County layer Built_Status 'BUILT/UNDER CONSTRUCTION' (lastEditDate 2026-09-03). No dated approval: parcel is in the Town of Leesburg, so site plan approval is a Town record (not reached). Permits listed undated (earliest-looking B00227720100). Adjacent parcel PIN 234371847000 owner SI NVA06B LLC 33.176 ac. Pre-construction land use not stated."

microsoft_arcola_business_park,Microsoft Arcola Business Park,Microsoft Corp,VA,Loudoun,,built,,,,,,https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1,county GIS layer,"PIN 203354208000, 64.758 legal acres, Little River district",parcel,,no,"Built_Status 'BUILT'. Zoning case ZMAP-2005-0036 predates 2017; permits B10394840200, BLDC-2024-000500, BLDC-2024-000479 undated in layer. Needs LandMARC permit or site plan dates."

amazon_icsp_arcola,Amazon ICSP @ Arcola,Amazon Data Services Inc,VA,Loudoun,,built,,,,,,https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/1,county GIS layer,"PIN 162392026000, 63.539 legal acres, Little River district",parcel,,no,"Built_Status 'BUILT'. No zoning case number; permits B70267480100 through B10481290100 undated. Needs LandMARC dates."

ntt_gainesville_i66_rt29,I-66 and Route 29 Technology Park (NTT Gainesville campus),Southview 66 LLC (Lerner) applicant; NTT Global Data Centers owner since 2022 per news,VA,Prince William,96,under construction,,2021-12-07,,,,https://pwcva.gov/assets/2022-01/Frequently%20Asked%20Questions.1.20.22.pdf,county FAQ (Updated 4/19/2022) plus county parcel layer plus developer page https://www.nttdata.com/en-us/services/global-data-centers/global-locations/americas/northern-virginia-data-centers/ashburn-va11-data-center,"7251 Grove Hill Blvd, Gainesville (GPIN 7397-65-0884, 20.54 ac) and 7253 Grove Hill Blvd (GPIN 7397-65-5355, 22.26 ac); campus 102.38 ac per county FAQ",parcel,,no,"REZ2021-00001 and SUP2021-00002 'Board Approved (12/7/21)'. MW is VA11 planned (96 MW), not operating: NTT page 'Opening in early 2027'. VA10 operation reported by directories only. Pre-construction land use not stated. Parcels recorded 2026-06-16 (resubdivision); 2021 GPINs 7397-65-0198 and 7397-55-1465 not in current layer."

meta_henrico_white_oak,Meta Henrico Data Center,Meta Platforms,VA,Henrico,,operating,,,2017,2022,,https://datacenters.atmeta.com/asset/henrico-data-center-info-sheet/,developer info sheet (round 1); CTB resolution 2017-09-20 (round 1); Henrico Building_2022 planimetric layer and VGIN parcels (round 2),"White Oak Technology Park off Engineered Wood Way, Sandston; candidate VGIN parcel IDs near 6200 Technology Blvd: 849-701-2260 (about 172 ac), 847-705-8696 (about 68 ac), 849-706-0950 (about 65 ac)",town,,no,"Groundbreaking year only. construction_by_date 2022 rests on county Building_2022 footprints sourced 'Eagleview 2022 update' within 1,200 m of a geocoded directory address; attribution by proximity. Parcel IDs unassigned to Meta by any primary record. Acreages computed from Web Mercator areas, approximate."

## Blocked URLs (this round; round-1 blocked hosts were not retried)

- https://datacenterdynamics.com/en/news/data-center-granted-rezoning-and-special-use-permission-in-prince-william-county-virginia (HTTP 403; news, lead only)
- https://www.pwcgov.org/assets/2022-08/Frequently%20Asked%20Questions.5.12.22%28updated.8.23.22%29_0.pdf (HTTP 403; the January 2022 version on pwcva.gov was served)
- https://web.culpepercounty.gov/ (HTTP 403)
- https://meck.southsidegis.org/ (loaded but served only a browser-compatibility error page; no data)
- https://www.mecklenburgva.com/AgendaCenter/Search/?term=Microsoft&CIDs=2,... (loaded; search term not applied, default 2026 listing returned)
- https://nominatim.openstreetmap.org/search?q=Engineered+Wood+Way%2C+Sandston%2C+Virginia&format=json&limit=3 (loaded; empty result)
- https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer/0 (HTTP 400; layer id is 1, corrected)
- https://services.arcgis.com/LxWK4CxNTBBlLshT/arcgis/rest/services/WOTP_Private_TaxOutline/FeatureServer/0/query and .../WOTP_Sites_TaxOutline/FeatureServer/0/query (code 400 "Invalid URL"; layer ids are 31 and 18, corrected)
- https://www.loudoun.gov/DocumentCenter/View/222160 and https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Virginia.pdf and https://pwcva.gov/assets/2022-01/Frequently%20Asked%20Questions.1.20.22.pdf (served as PDF binaries; text extracted locally with pdftotext; not blocked)

## Queries run and not run

Web searches (16):

1. Culpeper County Board of Supervisors minutes April 5 2022 Marvell Developments rezoning Germanna Highway Stevensburg
2. Loudoun LandMARC site plan STPL Google data center Arcola "Loudoun County Parkway" OR "Arcola Mills" OR "Evergreen Mills" Google LLC PIN
3. Mecklenburg County Virginia Board of Supervisors minutes Microsoft data center site plan "Herbert Drive" OR "Ridge Road" OR "Highway 58" 2022 OR 2023
4. web.culpepercounty.gov "Board of Supervisors" minutes 2022 pdf fileattachments board_of_supervisors
5. Culpeper County Virginia GIS parcel viewer ArcGIS REST services tax map real estate
6. Mecklenburg County Virginia GIS parcel ArcGIS REST OR "mecklenburgva.com" Board of Supervisors minutes Microsoft site plan approved data center campus
7. Henrico EDA "Scout Development" White Oak Technology Park acres sale data center Facebook minutes OR resolution
8. Prince William County Board of County Supervisors agenda archive Legistar OR Granicus OR "pwcva.gov" data center special use permit approved 2019 OR 2020 OR 2021 resolution GPIN
9. "SUP2021-00002" OR "I-66 and Route 29 Technology Park" Prince William data center resolution approved GPIN 7397-65-0198
10. Culpeper County Virginia Board of Supervisors meeting minutes archive 2022 agenda packet rezoning "R-21" OR "REZ" Stevensburg data center Marvell
11. "I-66 and Route 29 Technology Park" Gainesville data center developer applicant
12. "Marvell Developments" Culpeper circuit court OR "Court of Appeals" OR "Supreme Court of Virginia" opinion rezoning Stevensburg data center spot zoning
13. NTT Global Data Centers Gainesville Virginia campus VA3 OR "Grove Hill" operational OR "now open" OR "construction" 2024 2025
14. Town of Leesburg Microsoft Compass Creek data center site plan TLSP approved 2020 OR 2021 council OR "planning commission" Compass Creek Parkway
15. Loudoun County LandMARC public portal search building permit site plan record lookup URL
16. pwcva.gov "SUP2021-00002" OR "REZ2021-00001" resolution "December 7, 2021" Lerner "Technology Park" data center approved 6-2

Fetches (49; F = WebFetch, C = curl download of REST JSON saved to the scratchpad only):

1. F Loudoun Existing_Data_Center_Parcel FeatureServer root ?f=pjson
2. F same, layer 0 (400)
3. F same, layer 0 query (400)
4. F Loudoun LandRecords MapServer/5 ?f=pjson
5. F VGIN VA_Parcels FeatureServer root ?f=pjson
6. F VGIN VA_Parcels layer 0 ?f=pjson
7. F https://local.microsoft.com/communities/americas/southern-virginia/
8. F Loudoun data-center layer 1 ?f=pjson
9. F Loudoun data-center layer 1 query, first 10 features
10. F https://www.loudoun.gov/DocumentCenter/View/222160 (PDF)
11. F https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Virginia.pdf (PDF)
12. F arcgis.com search owner:[account id withheld] Feature Service
13. F Loudoun data-center layer query, Google/Microsoft/Compass/Arcola filter
14. F Loudoun data-center layer distinct Data_Center_Status, Built_Status, Ownership_Category
15. C Loudoun data-center layer, all 139 features, attributes only
16. F datacenterdynamics.com Prince William article (403)
17. F https://gis.vgsi.com/culpeperva/
18. F https://www.mecklenburgva.com/
19. F Nominatim Engineered Wood Way (empty)
20. F https://gis.orangecountyva.gov/server/rest/services/Hosted?f=pjson
21. F pwcgov.org FAQ 2022-08 (403)
22. F Prince William parcel query GPIN = 7397-65-0198 or 7397-55-1465 (empty)
23. F https://www.mecklenburgva.com/AgendaCenter/
24. F https://meck.southsidegis.org/
25. F https://gis.vgsi.com/culpeperva/Streets.aspx?Name=GERMANNA%20HWY
26. F https://web.culpepercounty.gov/ (403)
27. F Census geocoder 6200 Technology Blvd Sandston
28. F arcgis.com search owner:Loudoun_GIS permit or data center (0 results)
29. F Loudoun LandRecords MapServer root ?f=pjson
30. F arcgis.com search Loudoun "building permits" Feature Service
31. F pwcva.gov FAQ 2022-01 (PDF)
32. F Prince William parcel query GPIN LIKE 7397-65-% or 7397-55-%
33. F Mecklenburg AgendaCenter search term Microsoft
34. F https://gis.vgsi.com/culpeperva/Parcel.aspx?pid=2100
35. F https://gis.vgsi.com/culpeperva/Parcel.aspx?pid=9792
36. F VGIN parcels, point query 600 m around 6200 Technology Blvd (13 features)
37. F Henrico ArcGIS Online services directory
38. C Henrico WOTP_Private_TaxOutline layer 0 query (400)
39. C Henrico WOTP_Sites_TaxOutline layer 0 query (400)
40. F Henrico Building_2017 point query 700 m
41. F Henrico Building_2022 point query 700 m
42. C Henrico WOTP_Private_TaxOutline service root
43. C Henrico WOTP_Sites_TaxOutline service root
44. F Henrico Building_2022, area > 50000 within 1,200 m
45. F NTT VA11 page
46. C Henrico WOTP_Private_TaxOutline layer 31 query
47. C Henrico WOTP_Sites_TaxOutline layer 18 query
48. F NTT Northern Virginia data centers page
49. F VGIN parcels, point intersect at the geocoded coordinate (0 features)

Queries not run (next round):

- Loudoun LandMARC public record search for permits B00227720100 (Compass Creek), B10394840200 (Arcola Business Park), B70267480100 (ICSP @ Arcola) and the 2017-plus zoning cases listed above, to obtain issue dates and site plan approval dates (loudoun.gov/landmarc; portal URL not captured).
- Loudoun Parcel Boundaries layer 5 query where PA_MCPI IN ('235297431000','234371847000','203354208000','162392026000') for PA_UPD_DATE and PA_LEGAL_SQFT (service public; not needed yet).
- Town of Leesburg Planning Commission and Town Council agendas 2020 to 2021 for the Compass Creek Microsoft site plan (leesburgva.gov; untested).
- Loudoun Board of Supervisors action items for ZMAP-2018-0011 (Waterside North), ZMAP-2019-0002 (Project Nova), ZRTD-2018-0008 (Loudoun Gateway Center, Amazon), ZMAP-2022-0007 (Vantage Sterling), ZMAP-2022-0008 (Aligned) to get approval dates (loudoun.gov; untested).
- Loudoun LandRecords Address Points layer 2 query by street for Compass Creek Parkway to get the Microsoft site address from a county record (service public; untested).
- Prince William: pwcva.gov/assets search for the BOCS 2021-12-07 resolutions for REZ2021-00001 and SUP2021-00002, for Gainesville Crossing REZ2018-00008 (2019-12-10), Village Place REZ2020-00024 (2021-06-15), Hunter Property REZ2020-00022 (2021-09-07) and Youth for Tomorrow REZ2019-00034 (2019-11-26); then parcel-layer queries by street for each (gisweb.pwcva.gov; open).
- Prince William parcel layer query for StreetName = 'JOHN MARSHALL' and StreetNumber 14300 (NTT VA10 directory address) to test whether it falls in the campus GPINs.
- NTT Global Data Centers press release for VA10 opening (nttdata.com or services.global.ntt; untested).
- Henrico: Henrico_County_Tax_Parcels_0322 layer attribute query near the geocoded point (county-owned parcels; may show remaining EDA parcels and thus, by exclusion, the sold tract); Building_2022 and Building_2025 queries with returnGeometry=true to assign the 2022-sourced footprints to VGIN parcels (county services; open).
- Henrico EDA board minutes 2017 and 2020 (henrico.com or henricoeda; untested).
- Culpeper: Vision assessor owner search for MARVELL DEVELOPMENTS or AMAZON DATA SERVICES (form submission; not attempted); Culpeper BOS minutes 2022-04-05 via any non-403 path on web.culpepercounty.gov or a document-management subdomain (untested); Culpeper County Circuit Court case index for the Stevensburg rezoning suit (untested).
- Mecklenburg: Agenda Center year pages for Board of Supervisors 2022 and 2023 and the Industrial Development Authority category (URL pattern /AgendaCenter/ViewFile/Minutes/_MMDDYYYY-ID; IDs for those years not exposed to the fetch tool); SoVA infographic PDF https://local.microsoft.com/wp-content/uploads/2024/11/SoVA-Infographic-Final.pdf (not opened).
- NVRC "Data Centers" regional layer https://services5.arcgis.com/6MUPhDX27Ne3DNOw/arcgis/rest/services/Data_Centers/FeatureServer (regional commission, not county; may carry names and status for cross-checking only).
