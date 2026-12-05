# Primary-source search, Virginia positive controls, run 2026-12-03

## Summary

- Sites meeting all of (a) dated primary record, (b) parcel or address from a primary record, (c) operating evidence: **1** (Iron Mountain VA-2, Manassas, Prince William County). Caveat: the construction-start date is bounded, not pinned. A county economic-development release dated 2020-01-03 states construction was "underway" with first-phase completion expected in Q1 2020, so clearing must have started in 2019; the exact start date is not in any record opened.
- Near-misses: **8** (Meta Henrico; Iron Mountain VA-1; Amazon/Marvell Culpeper Stevensburg; Microsoft Boydton; Google Loudoun Arcola; Microsoft Leesburg Compass Creek; QTS Henrico expansion; Amazon Gainesville East SUP2023-00006).
- Main obstacle: the county and state hosts that hold the primary records for Henrico (henrico.gov, henrico.us, portal.henrico.us, gis.henrico.us), Prince William land-use documents (eservice.pwcgov.org), VEDP (vedp.org), DEQ (deq.virginia.gov and its govaccess mirror) and the federal permitting dashboard (permits.performance.gov) returned 403, 404, timeouts or did not resolve to the fetch tool. These are recorded under Blocked URLs and were not worked around.
- Budget used: 27 web searches of about 40; 45 page fetches of about 50 (plus 3 local text extractions of PDFs the fetch tool had saved). Stopped because remaining leads required the blocked hosts; unrun queries are listed at the end.
- Quoting convention: text in double quotes is copied from the fetch tool's output. Where the fetch tool returned a summary rather than page text, the item is marked "paraphrased; verify wording". Facts that appear only in search-engine result summaries are marked "search summary only; not opened" and are treated as leads, not values.

## Iron Mountain VA-2, Manassas (Prince William County)

- name: Iron Mountain Data Centers VA-2
- developer: Iron Mountain Data Centers (Iron Mountain Incorporated)
- county: Prince William County, VA (Manassas postal address)
- status: operating (developer page lists VA-2 among "seven operational facilities")
- announced_date: 2020-01-03 (expansion release; the campus itself was announced 2016)
- rezoning or approval date: not found in records opened (Data Center Opportunity Zone overlay in Prince William makes data centers by-right in the overlay; no BOCS action located)
- groundbreaking or construction-start date: not pinned. Construction "underway" as of 2020-01-03, with "first phase of VA-2" expected complete "in the first quarter of 2020". Treat start as 2019 (unknown month).
- operational date: not stated in records opened. VA-2 is listed as operational on the developer page (page copyright 2026).
- MW: "36 MW total capacity" (developer page)
- square footage: "221,578 square feet on a 142-acre secure campus" and "221,500 gross square feet" (developer page; two figures given)
- parcel IDs or address with acreage:
  - Address (developer page): "11660 Hayden Road, Manassas, VA 20109"
  - Address (SEC filing, XBRL member name only): `irm:A11660HaydenRoadManassasVirginiaMember` in Iron Mountain 10-K for FY2020
  - Prince William County parcel layer (GTS/Cadastral MapServer layer 2, attribute query on StreetName = HAYDEN, geometry not requested). The query did not return a parcel with situs number 11660; the Hayden Rd parcels returned were:
    - GPIN 7596-47-5780, TaxMapNumber A2, 11680 Hayden Rd, Manassas, Acreage 12.0, RecordedDate 2016-08-31 (epoch 1472601600000), DeedInstrument 201608310070087 (this is the VA-1 address per leads)
    - GPIN 7596-47-9737, TaxMapNumber A1A3, 11650 Hayden Rd, Manassas, Acreage 35.8622, RecordedDate 2025-12-18 (epoch 1766016000000), DeedInstrument 202512180072492
    - GPIN 7596-56-1578, TaxMapNumber A1A2, 11630 Hayden Rd, Manassas, Acreage 11.8235, RecordedDate 2023-06-20 (epoch 1687219200000), DeedInstrument 202306200031041
    - GPIN 7596-66-0725, TaxMapNumber A1A1, 11560 Hayden Rd, Manassas, Acreage 16.72164, RecordedDate 2021-07-02 (epoch 1625184000000), DeedInstrument 202107020078938
    - The VA-2 building at 11660 Hayden Rd most likely sits on one of the adjacent parcels above (candidate: GPIN 7596-47-9737, 35.86 ac, or GPIN 7596-47-5780). Confirm by geocoding 11660 Hayden Rd against the parcel layer before use. The county parcel layer has no owner field.
- pre-construction land use: not stated in any record opened (blank)
- location confidence: address
- primary sources opened:
  - https://www.ironmountain.com/data-centers/locations/na/virginia/va-2 (developer page). Quotes: "11660 Hayden Road, Manassas, VA 20109"; "currently includes seven operational facilities, including VA-2"; "the second of multiple planned data centers"; "36 MW total capacity"; "221,578 square feet on a 142-acre secure campus"; "221,500 gross square feet"; "Situated on a 142-acre, highly secure Northern Virginia data center campus". No VA-2 dates on page.
  - https://www.ironmountain.com/data-centers/locations/virginia-data-center (developer campus page). Quotes: "with seven operational data centers and over 2 million square feet"; "VA-1 and VA-2 are the first two facilities on this multi data center campus"; "Our 142-acre Manassas data center campus features single and multi-tenant facilities"; "We recently acquired an adjacent 40-acre site that will enable two additional data center buildings"; "an 83-acre highly secure campus in Prince William County" (older video card; conflicts with 142 acres); "more than 400 MW of total IT capacity". No street address, no dates.
  - https://www.pwcded.org/news/storage-and-information-management-leader-iron-mountain-expands-data-center-campus-in-northern-virginia (Prince William County Department of Economic Development, copy of the Iron Mountain release). Quotes: "JAN 3, 2020" (page header); "the expansion of Iron Mountain's Manassas data center campus"; "construction of VA-2 underway"; "expects to complete development on the first phase of VA-2 in the first quarter of 2020"; VA-1 "investing approximately $100 million"; campus "expected to invest over $350 million in the campus"; VA-2 "represents an incremental $225 million when fully built out"; "will employ nearly 50 people at the campus". No street address, no MW, no acreage on page.
  - https://www.sec.gov/Archives/edgar/data/1020569/000102056921000067/irm-20201231.htm (Iron Mountain 10-K FY2020, filed 2021-02-24). Quote: "Manassas, Virginia; Edison, New Jersey; Columbus, Ohio" in the sentence beginning "As of December 31, 2020, our Global Data Center Business footprint spans nine markets in the United States". XBRL tag `irm:A11660HaydenRoadManassasVirginiaMember` appears in the document header. Item 2 property table was truncated by the fetch tool before the Virginia rows (paraphrased; verify wording).
  - https://efts.sec.gov/LATEST/search-index?q=%22Manassas%22&ciks=0001020569&forms=10-K (EDGAR full-text index). Nine 10-K hits FY2017 to FY2025; accession numbers listed in the Queries section. No snippets returned.
  - https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2?f=pjson (county parcel layer schema). Layer name "Parcel"; fields include GPIN, TaxMapNumber, Acreage, StreetNumber, StreetName, StreetType, City, DeedInstrument, RecordedDate; copyrightText empty; no owner field.
  - https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2/query?where=StreetName%3D%27HAYDEN%27&outFields=GPIN,TaxMapNumber,StreetNumber,StreetName,StreetType,City,Acreage,RecordedDate,DeedInstrument&returnGeometry=false&f=json (attribute query, four features, values listed above).
- leads not usable (news or directories): WTOP 2019-12 "started construction on phase two, called VA-2" (search summary only; not opened); DatacenterHawk and DatacenterMap VA-2 listings (search summary only); Data Center Frontier tour article (search summary only).
- not found: exact VA-2 construction-start date; any county permit or site plan number for VA-2; pre-construction land use; a parcel with situs 11660 Hayden Rd in the county layer.

## Near-misses

### Meta (Facebook) Henrico Data Center, White Oak Technology Park, Sandston (Henrico County)

- Why near-miss: (a) and (c) partly met from the developer's own info sheet; (b) fails. No parcel ID or street address was obtained from a primary record. The county hosts that would supply the GPIN were blocked or did not resolve.
- developer: Meta Platforms (Facebook); entity named in Henrico records per leads: Scout Development LLC (lead only, not opened)
- announced_date: 2017-10 (Henrico and VEDP releases dated October 2017 exist per search results, but both hosts returned 403; date not confirmed from an opened primary record)
- groundbreaking date: 2017 (year only). Meta info sheet: "$1B+ 2017 200+" header row with labels "Data center investment in Virginia", "Broke ground on the Henrico Data Center", "Operational jobs supported"; and on the US locations page "2017 break ground".
- operational date: not stated. Info sheet: "Our operational data center buildings achieve LEED Gold certification"; "Since 2019, the Henrico Data Center has supported organizations and projects that meet community needs."
- location from a primary record: Commonwealth Transportation Board resolution, 2017-09-20: "Henrico County plans to facilitate the development of two parcels totaling approximately 231 acres within the 2,278-acre White Oak Technology Park owned by the County, located off of Engineered Wood Way in Sandston, Virginia." The resolution does not name the company. Road and park only; no parcel IDs.
- pre-construction land use: not stated in records opened. The CTB record establishes the land was county-owned, undeveloped industrial-park land ("eligible property"), but does not say farm or forest.
- location confidence: town (White Oak Technology Park, off Engineered Wood Way, Sandston)
- primary sources opened:
  - https://ctb.virginia.gov/media/ctb/agendas-and-meeting-minutes/2017/sept/reso/resolution_10_eda_white_oak.pdf (text extracted locally with pdftotext). Quotes: "September 20, 2017"; "Economic Development Access to White Oak Technology Park Project ECON-043-930 - Henrico County" (hyphen in original is a dash); "requested Economic Development Access Program funds to serve eligible property off of Engineered Wood Way, within White Oak Technology Park, and said access is estimated to cost approximately $2.8 million"; "two parcels totaling approximately 231 acres within the 2,278-acre White Oak Technology Park owned by the County, located off of Engineered Wood Way in Sandston, Virginia"; "extending southeast from the end of Engineered Wood Way approximately 0.37 mile in length"; "Qualifying capital investment of $3,250,000 or appropriate bonding from the County will be required."
  - https://datacenters.atmeta.com/us-locations/ (developer page). Quotes: "Henrico"; "$1 billion+ investment"; "2017 break ground"; "1,500 skilled trade workers on site at peak construction"; "200+ operational jobs supported once completed". Link to info sheet: https://datacenters.atmeta.com/asset/henrico-data-center-info-sheet/
  - https://datacenters.atmeta.com/asset/henrico-data-center-info-sheet/ (developer PDF; text extracted locally). Quotes: "Meta Henrico Data Center"; "Broke ground on the Henrico Data Center" (under "2017"); "Skilled trade workers on site at peak construction" (under "1,500"); "Our operational data center buildings achieve LEED Gold certification"; "Since 2019, the Henrico Data Center has supported organizations and projects that meet community needs."; "Meta worked with Dominion Energy to plan for our energy needs". No address, no acreage, no building count.
  - https://datacenters.atmeta.com/ (developer root). Only used to find the US locations path "/us-locations/".
- leads not usable: 6200 Technology Blvd address (Baxtel, DatacenterMap, bldup; directories); "Scout Development LLC" and Plan of Development for five buildings (Henrico Citizen 2021-06-24 article, paywalled); 326 acres bought 2017 and 2020 (Richmond BizSense); 2.4 to 2.5 million sq ft, five buildings (Baxtel); "initial buildings coming online in 2020" (Baxtel).
- not found / blocked: Henrico 2017-10 release (403); Henrico 2018-09 expansion release (403); Henrico BOS special meeting minutes 2019-10-22 (403); Henrico parcel GIS (gis.henrico.us and portal.henrico.us did not resolve; portal.henrico.gov REST requires a token per search result). To complete (b): query the Henrico parcel layer for owner "SCOUT DEVELOPMENT LLC" or situs "6200 TECHNOLOGY BLVD" from a client that the county permits.

### Iron Mountain VA-1, 11680 Hayden Rd, Manassas (Prince William County)

- Why near-miss: construction began 2016 (fails the 2017-or-later rule).
- Parcel from county record: GPIN 7596-47-5780, TaxMapNumber A2, 11680 Hayden Rd, 12.0 acres, deed recorded 2016-08-31 (county parcel layer query above).
- Construction start: Iron Mountain investor release titled "Construction Begins on Iron Mountain's Northern Virginia Data Center Campus" dated 2016 (search summary only; URL https://investors.ironmountain.com/news/news-details/2016/Construction-Begins-on-Iron-Mountains-Northern-Virginia-Data-Center-Campus/default.aspx not opened).
- Use: could serve as a pre-Sentinel-2 negative check (clearing before the archive begins) rather than a positive control.

### Amazon Data Services (Marvell Developments LLC), 20420 Germanna Highway, Stevensburg (Culpeper County)

- Why near-miss: every value is from news or advocacy sources; the county minutes for 2022-04-05 were not located in three searches, and operating status is unknown.
- Lead values (news only, not usable as values): rezoning approved 2022-04-05 by the Board of Supervisors, 4 to 3; 243 acres (also reported as 230 and 250) of A-1 agricultural land, former Magnolia Equestrian Center, rezoned to LI; two buildings up to about 430,000 sq ft and a substation; neighbors sued. Pre-construction land use per news: farmland and equestrian center (strong clearing signal if confirmed).
- Primary records needed: Culpeper County BOS minutes 2022-04-05 and the rezoning case file (not found on web.culpepercounty.gov via search; the only culpepercounty.gov documents surfaced were Electoral Board minutes); Culpeper GIS parcel for 20420 Germanna Hwy; DEQ air permit for the site (DEQ list blocked).

### Microsoft, Boydton campuses (Mecklenburg County)

- Why near-miss: the DEQ "Issued Air Permits for Data Centers" page, which lists addresses and permit dates, returned 403 on both hosts; no Mecklenburg BOS record was located. All values below are search summary only, not opened, paraphrased; verify wording.
- Lead values from the DEQ list as summarised by the search engine: East Coast Data Center, Reg. No. 21527, "101 Herbert Drive" near Boydton, Title V permit effective 2024-04-24; LVL Datacenter (52820) permit 2023-09-05; Timber Datacenter (52903) permit 2023-09-19; AVC01 Datacenter (52949) permit 2023-09-28; DCS-East (52973); LYH10 at US Highway 58 and Ridge Road, permit 2023-07-13; LYH03 (53198) at 101 Herbert Drive. DEQ page "updated" 2026-09-08 per search summary.
- Developer page opened: https://local.microsoft.com/wp-content/uploads/2024/04/Microsoft-datacenters-in-Virginia.pdf (text extracted locally). Quotes: "Published December 2024."; "Microsoft datacenters in Virginia currently employ 684 people."; "Microsoft has invested in Virginia local priorities since 2016"; "a large plot of land Microsoft has purchased for a new datacenter facility south of Chase City, Virginia"; "Microsoft is designating over 230 acres of rural landscape in Virginia for restoration and conservation." No site addresses, no construction dates.
- Other developer pages: https://local.microsoft.com/communities/us/boydton/ returned 404; the live page per search is https://local.microsoft.com/communities/americas/southern-virginia/ (not opened; search summary says Boydton operations marked 10 years in 2020-08).
- Operating status of the 2023-permitted campuses (LVL, Timber, AVC01): unknown; Cleanview lists Timber as under construction (directory, lead only).

### Google, Arcola (Loudoun County)

- Why near-miss: developer page gives years but no address or parcel; no Loudoun record opened.
- Developer page opened: https://datacenters.google/locations/northern-virginia/ (redirect target of google.com/about/datacenters/locations/loudoun-county/). Quotes: "Google has proudly called Virginia home since 2009."; 2017: "Google purchases land in Northern Virginia for data centers."; 2019: "Google opens our first data center in Northern Virginia."; 2021: "Google announces expansion of our second data center in Loudoun County."; 2023: "Google opens a third data center facility in nearby Prince William County, Virginia."; "Google is investing $9 billion in Virginia through 2026 in cloud and AI infrastructure." No address, no acreage.
- Lead values (news only): 91-acre Arcola site bought 2017 for about $58 million; Building 1 operational 2019 and Building 2 operational 2022 (Cleanview directory).
- Primary records needed: Loudoun parcel (Loudoun Parcels layer at https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5, not queried; identifier field PA_MCPI or PIN), Loudoun LandMARC site plan record, DEQ air permit address.

### Microsoft, Compass Creek, Leesburg (Loudoun County / Town of Leesburg)

- Why near-miss: no primary record opened. Leads only: 332 acres bought 2018 for about $73 million from a Peterson Cos. affiliate; Town of Leesburg NDA authorised 2020-01; county "fast-track development application" approved 2020-08 (DCD, news). Peterson Cos. portfolio page https://www.petersoncos.com/portfolio/data-center/compass-creek-microsoft-campus/ (developer side, not opened). Land was part of the planned Compass Creek mixed-use site (pre-construction use not confirmed).

### QTS Richmond (RIC) expansion, White Oak Technology Park (Henrico County)

- Why near-miss: the SEC filing confirms an expansion was initiated but gives no date, parcel or acreage; county records blocked; the federal permitting dashboard entry for "QTS Richmond Technology Park Data Center 5 (RIC5)" returned 403.
- SEC filing opened: https://www.sec.gov/Archives/edgar/data/1577368/000162828021003456/qts-20201231.htm (QTS Realty Trust 10-K FY2020, filed 2021-02-26). Quotes: Richmond listed among owned "mega" data centers: "Piscataway, Princeton, Richmond, Hillsboro and Manassas"; "initiated or is contemplating the expansion or redevelopment of multiple of our existing data center properties including: Richmond"; "including our Irving and Richmond data center properties, which were previously used as semiconductor plants." Note the last quote: the original RIC site is a former semiconductor plant, so the original footprint is not undeveloped land; only the later 210-acre expansion tract (lead) would be.
- Leads: development plan filed 2019-03 for two buildings totalling 710,500 sq ft; 210 acres at 6020 Technology Blvd (Richmond BizSense); construction "underway in earnest" 2022-07 (Richmond BizSense).
- Blocked: https://www.permits.performance.gov/permitting-project/qts-richmond-technology-park-data-center-5-(ric5)/agency-postings?pid=124556 (403).

### Amazon Data Services, Gainesville East, SUP2023-00006 (Prince William County)

- Why near-miss: approval is recent (conditions dated 2024-11-10 per search summary) and the site is not shown to be operating; the county PDF host blocked the fetch.
- Lead values (search summary only; not opened): applicant and owner Amazon Data Services; GPIN 7497-41-7199; SUP area about 58.53 acres; https://eservice.pwcgov.org/planning/documents/SUP2023-00006.pdf. Useful as a future positive control once built.
- Related blocked: https://eservice.pwcgov.org/documents/bocs/agendas/2021/1207/14-D.pdf (BOCS 2021-12-07 item; content unknown).

### Not pursued this run (budget and operating-status rules)

- Amazon in Louisa County (2024 to 2025 approvals), Amazon in Spotsylvania and Stafford (2023 to 2024 approvals), Copper Ridge (Town of Culpeper; site plan "yet to be approved" per advocacy source), Vantage and CloudHQ (Loudoun and Prince William): not operating or not yet verified as operating, so they cannot meet (c). No queries were spent on them.

## Parcel geometry sources by county, with terms

Nothing was downloaded. Attribute-only queries (returnGeometry=false) were run against the Prince William layer.

- Prince William County
  - Service: https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2 (layer "Parcel"; fields GPIN, TaxMapNumber, Acreage, StreetNumber, StreetName, StreetType, City, DeedInstrument, RecordedDate; copyrightText empty; no owner field). Public read confirmed by a successful anonymous query.
  - Terms: https://www.pwcva.gov/disclaimer (GTS disclaimer). Quotes: not to be construed or used as a "legal description"; "Information is believed to be accurate, but accuracy is not guaranteed."; "In no event will Prince William County be liable for any damages"; topography and boundaries are "for general information only and shall not be used for the design modification or construction of improvements". Redistribution not addressed.
  - GPIN definition (county GIS FAQ, search summary only): "unique 10-digit number that represents an x, y coordinate on the Prince William County proprietary grid".
- Loudoun County
  - Service: Loudoun Parcels, https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5 (owner LoudounCounty, ArcGIS Online item 940679f5fe8444699893a1ed7bb7c2c6); also Existing_Data_Center_Parcel, https://services1.arcgis.com/MxjRokvPm7bjslyR/arcgis/rest/services/Existing_Data_Center_Parcel/FeatureServer (county GIS account; a subset layer that may itself help locate operating data centers).
  - Terms (metadata https://logis.loudoun.gov/metadata/Parcels.html): "This data layer contains all parcel boundaries for Loudoun County, VA."; identifier "PA_MCPI", "9 digit unique parcel ID that is a combination of: MAP, CELL, and PARCEL."; update "Daily"; access constraints "None"; "These data were generated for use by Loudoun County and are available to the public."; "These data are intended for use at 1:2400 scale or smaller."; "Acknowledgement of Loudoun County would be appreciated in products derived from this data."
- Henrico County
  - County-hosted services did not resolve for the fetch tool (gis.henrico.us, portal.henrico.us); portal.henrico.gov REST directory shows a login prompt per search result. Open-data landing page https://henrico.gov/public-data/gis-open-data/ and Terms of Use https://henrico.gov/transparency/terms-of-use/ returned 403 (the terms text seen only in search summaries: data governed by Virginia law; the County "does not warrant that the information is accurate, complete, or timely"; a Code of Virginia section 54.1-402 restriction is cited on some layers; search summary only; verify wording).
  - ArcGIS Online items found: "Henrico County Tax Parcels 0322", owner [a Henrico County ArcGIS Online account, id withheld], https://services.arcgis.com/LxWK4CxNTBBlLshT/arcgis/rest/services/Henrico_County_Tax_Parcels_0322/FeatureServer, snippet "County Owned parcels" (county-owned subset only; licenseInfo empty). Third-party re-hosts of VGIN data covering Henrico also exist (not county-published).
  - Fallback: VGIN statewide parcels (below).
- Culpeper County and Mecklenburg County
  - Not reached this run. Use VGIN statewide parcels as fallback.
- Virginia statewide (VGIN, Virginia Department of Emergency Management)
  - Services (from search results; not opened): https://gismaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/MapServer/0 and https://vginmaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/FeatureServer. The VGIN parcels landing page https://vgin.vdem.virginia.gov/pages/parcels rendered only the word "VGIN" to the fetch tool (JavaScript application).
  - Terms (search summary only; verify wording on the REST item page): copyright VGIN and local government GIS; "Attribution for these Virginia parcels is limited to locality identification and parcel id."; "The boundaries are intended for cartographic use and spatial analysis only, and not for use as legal descriptions or property surveys."; "Not all localities within the Commonwealth of Virginia have confirmed a digital record for parcel geography or submit data with a bi-annual frequency."; VGIN states statewide layers are "updated quarterly" and "openly available without charge through the Virginia GIS Clearinghouse".
  - The ArcGIS Online items re-hosting VGIN data carry licenseInfo beginning "The Virginia Base Data layers are intended for cartographic use and spatial analysis only..." and accessInformation "Virginia Geographic Information Network (VGIN), Virginia local government GIS" (seen in ArcGIS Online search results).

## Proposed CSV rows

Header:

site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes

Row (one usable site):

iron_mountain_manassas_va2,Iron Mountain VA-2,Iron Mountain Data Centers,VA,Prince William,36,operating,2020-01,,,,https://www.pwcded.org/news/storage-and-information-management-leader-iron-mountain-expands-data-center-campus-in-northern-virginia,county economic development release (copy of developer release) plus developer page https://www.ironmountain.com/data-centers/locations/na/virginia/va-2,"11660 Hayden Road, Manassas, VA 20109",address,,yes,"Construction 'underway' per release dated 2020-01-03; first phase expected complete Q1 2020; start therefore 2019 (month unknown), groundbreaking_date left blank. Operational per developer page (2026). County parcel layer did not return situs 11660; candidate GPINs 7596-47-9737 (35.86 ac) and 7596-47-5780 (12.0 ac, VA-1). Pre-construction land use not stated. Campus acreage 142 (developer) vs 83 (older developer text)."

Near-miss rows are not proposed as CSV rows because each fails (a), (b) or (c); see the Near-misses section for what is needed to promote them. If a non-analyzable row is wanted for Meta Henrico:

meta_henrico_white_oak,Meta Henrico Data Center,Meta Platforms,VA,Henrico,,operating,,,2017,,https://datacenters.atmeta.com/asset/henrico-data-center-info-sheet/,developer info sheet; CTB resolution 2017-09-20 for location,"White Oak Technology Park, off Engineered Wood Way, Sandston (two county parcels totalling about 231 acres per CTB)",town,,no,"Groundbreaking year only. No parcel or street address from a primary record; Henrico hosts blocked. Operational year not stated (community support 'since 2019')."

## Blocked URLs

- https://henrico.gov/news/2017/10/henrico-va-governor-announce-facebook-facility/ (HTTP 403)
- https://henrico.us/news/2018/09/henrico-officials-governor-announce-major-expansion-of-facebook-data-center/ (HTTP 403)
- https://henrico.gov/pdfs/manager/meetings2019/102219spmins.pdf (HTTP 403)
- https://henricocitizen.com/henrico-supervisors-authorize-planned-improvements-to-facebook-site (subscription wall; only headline and date "June 24, 2021" visible)
- https://vedp.org/press-release/2017-10/virginia-facebook-invest-1-billion (HTTP 403)
- https://www.governor.virginia.gov/newsroom/all-releases/2018/september/headline-831213-en.html (HTTP 404)
- https://www.permits.performance.gov/permitting-project/qts-richmond-technology-park-data-center-5-(ric5)/agency-postings?pid=124556 (HTTP 403)
- https://eservice.pwcgov.org/documents/bocs/agendas/2021/1207/14-D.pdf (HTTP 403)
- https://www.businesswire.com/news/home/20191231005197/en/Storage-Information-Management-Leader-Iron-Mountain-Expands (HTTP 403; the same release was read from pwcded.org)
- https://deq.virginia.gov/permits/air/issued-air-permits-for-data-centers (HTTP 403)
- https://www.deq.virginia.gov/news-info/shortcuts/permits/air/issued-air-permits-for-data-centers (HTTP 403)
- https://virginiadeq.prod.govaccess.org/permits/air/issued-air-permits-for-data-centers (timeout, no response in 30 s)
- https://gis.henrico.us/arcgis/rest/services/OpenData/MapServer?f=pjson (DNS: host not found)
- https://portal.henrico.us/mapping/rest/services/GISViewerExternal/RealEstate/MapServer?f=pjson (DNS: host not found)
- https://datacenters.atmeta.com/datacenter/henrico/ (HTTP 404; correct path found later)
- https://local.microsoft.com/communities/us/boydton/ (HTTP 404; live path per search is /communities/americas/southern-virginia/)
- https://vgin.vdem.virginia.gov/pages/parcels (loaded but rendered only "VGIN"; JavaScript app)
- https://data-henrico.opendata.arcgis.com/ (loaded but rendered only the title; JavaScript app); its /api/v3/datasets search returned non-Henrico datasets

## Queries run (numbered) and queries not run

Web searches (27):

1. Henrico County Board of Supervisors Facebook data center White Oak Technology Park 2017 approval parcel
2. Henrico EDA minutes Facebook White Oak Technology Park land sale acres
3. Iron Mountain Manassas data center Prince William County special use permit Technology Park groundbreaking
4. QTS Henrico White Oak data center site plan approval Henrico County 2019 2020
5. Mecklenburg County Virginia Board of Supervisors Microsoft Boydton data center expansion 2019 2020 2021 parcel acres
6. Culpeper County Board of Supervisors Copper Ridge data center site plan approval Technology Zone Amazon Stevensburg parcel
7. datacenters.atmeta.com Henrico data center Sandston Virginia "broke ground"
8. Culpeper County Board of Supervisors April 5 2023 Marvell Developments LLC data center Stevensburg approval minutes site plan acres (results showed the vote was 2022, not 2023)
9. Loudoun County Google data center Arcola Loudoun County Parkway 2019 site plan PIN Google "Loudoun County" data center first building operational
10. Prince William Board of County Supervisors special use permit data center "Amazon Data Services" approved 2019 2020 GPIN acres
11. Henrico County parcels open data ArcGIS REST FeatureServer GPIN terms of use
12. site:datacenters.atmeta.com Henrico (site operator not honoured by the search tool)
13. site:culpepercounty.gov Board of Supervisors minutes April 5 2022 Marvell rezoning Germanna Highway data center (site operator not honoured)
14. Mecklenburg County Virginia Board of Supervisors minutes Microsoft rezoning data center Boydton acres parcel 2019 OR 2020 OR 2021 OR 2022 site:mecklenburgva.com
15. Town of Leesburg Microsoft data center Compass Creek site plan approval 2019 2020 Battlefield Parkway acres parcel
16. data-henrico.opendata.arcgis.com parcels dataset Henrico County GIS Open Data
17. "local.microsoft.com" Boydton Virginia datacenter community
18. Culpeper County Board of Supervisors meeting minutes April 5 2022 pdf rezoning R-22 Marvell Developments 20420 Germanna Highway tax map
19. Loudoun County GeoHub parcels open data ArcGIS PIN terms of use
20. Prince William County open data parcels GPIN ArcGIS Hub gisdata-pwcgov terms of use
21. Virginia DEQ air permit Microsoft Boydton data center emergency generators permit address Mecklenburg
22. Loudoun County Microsoft Compass Creek data center site plan STPL 2020 approved Leesburg Microsoft "Compass Creek" PIN acres loudoun.gov
23. web.culpepercounty.gov Board of Supervisors minutes 2022 "Marvell" rezoning Stevensburg data center approved tax map 51
24. VGIN Virginia Parcels statewide dataset ArcGIS Hub vgin.vdem.virginia.gov "Virginia Parcels" terms of use disclaimer REST service
25. "Culpeper County" "Board of Supervisors" "April 5, 2022" minutes fileattachments Marvell OR "Germanna Highway" rezoning
26. ironmountain.com Manassas data center VA-1 VA-2 11680 Hayden Road campus commissioned
27. Iron Mountain press release Manassas "VA-2" data center construction begins OR groundbreaking OR "broke ground" Hayden Road 2018 OR 2019 OR 2020

Pages opened successfully (fetch tool), 23 of 45 attempts:

- https://ctb.virginia.gov/media/ctb/agendas-and-meeting-minutes/2017/sept/reso/resolution_10_eda_white_oak.pdf (PDF saved; text extracted with pdftotext)
- https://datacenters.atmeta.com/
- https://datacenters.atmeta.com/us-locations/
- https://datacenters.atmeta.com/asset/henrico-data-center-info-sheet/ (PDF saved; text extracted)
- https://local.microsoft.com/wp-content/uploads/2024/04/Microsoft-datacenters-in-Virginia.pdf (PDF saved; text extracted)
- https://datacenters.google/locations/northern-virginia/ (via redirect from google.com/about/datacenters/locations/loudoun-county/)
- https://www.ironmountain.com/data-centers/about/news-and-events/news/2025/january/data-centers-iron-mountain-files-to-expand-manassas-data-center-campus (release dated "November 2, 2025" on page; "Submitted to the US Army Corps of Engineers Norfolk District on December 16"; "west of Route 234 and east and north of Wellington Road"; "400+ MW across 142 acres")
- https://www.ironmountain.com/data-centers/locations/virginia-data-center (via redirect)
- https://www.ironmountain.com/data-centers/locations/na/virginia/va-2 (via redirect)
- https://www.pwcded.org/news/storage-and-information-management-leader-iron-mountain-expands-data-center-campus-in-northern-virginia
- https://logis.loudoun.gov/metadata/Parcels.html
- https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2?f=pjson
- https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2/query?where=StreetName%3D%27HAYDEN%27&outFields=GPIN,TaxMapNumber,StreetNumber,StreetName,StreetType,City,Acreage,RecordedDate,DeedInstrument&returnGeometry=false&f=json
- https://www.pwcva.gov/disclaimer
- https://data-henrico.opendata.arcgis.com/api/v3/datasets?q=parcels&fields[datasets]=name,url,license,licenseInfo,itemId,server&page[size]=10 (returned datasets from other states; not useful)
- https://services.arcgis.com/seTexOicoRXDvRsJ/arcgis/rest/services/Parcels_Enriched/FeatureServer/0?f=pjson (turned out to be a Colorado layer; discarded)
- https://www.arcgis.com/sharing/rest/search?q=Henrico%20parcels%20type%3A%22Feature%20Service%22&f=pjson&num=15
- https://www.arcgis.com/sharing/rest/search?q=Loudoun%20parcels%20owner%3ALoudoun_GIS%20OR%20Loudoun%20County%20parcels%20type%3A%22Feature%20Service%22&f=pjson&num=15
- https://efts.sec.gov/LATEST/search-index?q=%22Manassas%22&ciks=0001020569&forms=10-K (Iron Mountain 10-K accessions: 0001020569-18-000006, -19-000018, -20-000029, -21-000067, -22-000035, -23-000043, -24-000040, -25-000040, -26-000013)
- https://efts.sec.gov/LATEST/search-index?q=%22Richmond%22%20%22acres%22&ciks=0001577368&forms=10-K (QTS 10-K accessions include 0001558370-18-001207, 0001558370-19-000991, 0001558370-20-001789, 0001628280-21-003456)
- https://www.sec.gov/Archives/edgar/data/1020569/000102056921000067/irm-20201231.htm (read characters 0 to 200000 of 194369; property table truncated before Virginia rows)
- https://www.sec.gov/Archives/edgar/data/1577368/000162828021003456/qts-20201231.htm (read characters 0 to 200000 of 267251; final 67251 not read)

Queries not run (budget preserved for later; all target hosts that blocked this run unless noted):

- Henrico BOS minutes 2017-10 to 2017-12 for the Facebook/Scout Development land sale and Plan of Development (henrico.gov; blocked)
- Henrico EDA minutes 2017 and 2020 land sales to Scout Development LLC (henrico.com PDFs may be open; untested)
- Henrico parcel owner query for SCOUT DEVELOPMENT LLC and situs 6200 Technology Blvd (county GIS; blocked or token-gated)
- Henrico Plan of Development numbers for QTS RIC expansion 2019 (henrico.gov; blocked)
- Culpeper County BOS minutes 2022-04-05 and rezoning case file for 20420 Germanna Highway (web.culpepercounty.gov; untested direct URL)
- Culpeper County GIS parcel lookup for 20420 Germanna Highway (untested)
- Mecklenburg County BOS minutes and site plan approvals for Microsoft LVL, Timber, AVC01 campuses 2022 to 2023 (mecklenburgva.com; untested)
- DEQ individual air permit PDFs for Microsoft Boydton registrations 52820, 52903, 52949 (virginiadeq.prod.govaccess.org showpublisheddocument links; host timed out once)
- DEQ air permit entries for Meta Henrico, QTS Henrico, Google Loudoun, Iron Mountain VA-2 (DEQ list; blocked)
- Loudoun LandMARC record and parcel PIN for Google Arcola and for Microsoft Compass Creek (loudoun.gov; untested)
- Loudoun Parcels REST attribute query at https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5/query (untested; service appeared public)
- Prince William SUP2023-00006 (Amazon Gainesville East) and BOCS 2021-12-07 item 14-D on www.pwcva.gov/assets (alternate host; untested)
- Iron Mountain 10-K FY2019 (irm201910k.htm) Item 2 for VA-2 "under construction" wording (sec.gov; open)
- Iron Mountain 2016 investor release for VA-1 construction start (investors.ironmountain.com; untested)
- Amazon Louisa, Spotsylvania, Stafford: skipped because not operating
