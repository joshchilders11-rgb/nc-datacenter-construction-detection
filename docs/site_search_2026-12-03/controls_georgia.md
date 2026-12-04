# Primary-source search, Georgia positive controls, run 2026-12-03

Purpose: find operating hyperscale or large colocation data-center sites in Georgia with (a) a primary-record construction-start, groundbreaking or approval date of 2017 or later, (b) a primary-record parcel ID or street address, and (c) primary-record evidence the site is operating. Tool: WebSearch plus WebFetch with a generic client; PDFs that WebFetch could not read were saved locally and converted with pdftotext (quotes below from those PDFs are exact text-layer extracts). News, Baxtel, Cleanview, DataCenterMap and similar were used as leads only and never as a source for a value.

## Summary

- Sites meeting all of (a), (b) and (c): 2
  - Switch, The Keep Campus, Douglas County (parcel confidence)
  - Meta Stanton Springs Data Center, Newton County (address confidence; groundbreaking is year-only, 2018)
- Near-misses: 6
  - DC BLOX Atlanta East, Rockdale County: strong (a) and (b), operating status not confirmed by a primary record
  - Microsoft FTY01, Douglasville, Douglas County: (a) and (b) met, operating status not confirmed
  - Microsoft ATL06, East Point, Fulton County: (a) and address met, not operating per developer
  - Microsoft CCO06, Palmetto, Fulton County: (a) and a nominal address, not operating per developer
  - DC BLOX Atlanta West, Lithia Springs, Douglas County: developer-dated construction start and parcel, operating not confirmed
  - Flexential Atlanta-Douglasville 1, Douglas County: parcel and address, no primary construction date, operating not confirmed
- Leads dropped or not pursued: Google Douglas County (only a 2015 expansion found, too early), QTS Atlanta-Metro (not pursued, budget), Meta Stanton Springs North / Baymare LLC (not pursued), Amazon (no primary record searched), Coweta / Fayette / Bartow / Cherokee / Henry (not searched).
- Budget: 35 web searches and 47 page fetches (plus 3 redirects) were used. The target of 3 to 5 fully usable sites was not reached; the shortfall is on criterion (c) for sites that broke ground 2022 to 2024, and on (b) parcel IDs for Newton County, whose parcel values for Stanton Springs are non-disclosed on qPublic by intergovernmental agreement (see Meta section).

Formatting note: no em dashes are used in this file. Where a quoted source contained one, the quote is cut before it or the character is rendered as "...".

## Switch, The Keep Campus (Douglas County)

- name: The Keep Campus
- developer: Switch, Inc. (land held by Development Authority of Douglas County per county parcel record)
- county: Douglas
- status: operating (first data center opened Q1 2020 per SEC 10-K)
- announced_date: 2017-05-25
- rezoning or approval date: not found (no county zoning record opened)
- groundbreaking or construction-start date: 2017-Q4 (SEC 10-K: "began construction in the fourth quarter of 2017"); campus development began June 2017
- operational date: 2020-Q1 (first data center)
- MW stated: "up to 35 MW" for the first data center; "110 MW" campus at full build-out (SEC 10-K)
- parcel IDs or address with acreage: ParcelNo 08631820001 (PARCEL 0001), property address "1 SWITCH WAY", 68.17 acres, zoning LI-R, future land use "Commerce Center" (Douglas County Parcels REST layer). EPD facility address: "1-4 Switch Way, Lithia Springs, 30122".
- pre-construction land use: not stated in any record opened
- location confidence: parcel
- primary sources opened:
  1. https://nathandeal.georgia.gov/press-releases/2017-05-25/deal-global-technology-company-invest-25-billion-douglas-county/ (Governor's office release). Quotes (as returned by the fetch tool, which selected them from the page): "May 25, 2017"; "The Keep"; "along with its clients, invest $2.5 billion in a Switch PRIME data center in Douglas County"; "more than 1-million-square-foot metro Atlanta campus". Marked paraphrased; verify wording for the surrounding text.
  2. https://www.sec.gov/Archives/edgar/data/1710583/000171058319000010/swch12311810-k.htm (Switch, Inc. Form 10-K, fiscal year ended December 31, 2018). Quotes: "The Keep Campus is our Southeastern Prime under development and located in Atlanta, Georgia."; "We began developing the campus in June 2017 and began construction in the fourth quarter of 2017,"; "with data center space currently planned to be available in late 2019."; portfolio table "The Keep Campus" ... "1,100,000" GSF (up to), "110 MW" (up to). Only the first 100,000 characters of the filing were read.
  3. https://www.sec.gov/Archives/edgar/data/1710583/000171058320000007/swch12311910-k.htm (Switch, Inc. Form 10-K, fiscal year ended December 31, 2019). Quotes: "our fourth Prime, The Keep Campus in Atlanta, Georgia, opened during the first quarter of 2020."; "We began construction of the campus in the fourth quarter of 2017"; "our first data center opened during the first quarter of 2020."; "up to approximately 310,000 GSF of space and have up to 35 MW of 100% renewable power"; footnote "Our first data center in The Keep Campus opened during the first quarter of 2020." Only the first 100,000 characters were read.
  4. https://epd.georgia.gov/document/document/pa0225-1/download (Georgia EPD Public Advisory, Air Protection Branch; "Deadline: Any comments should be received by March 7, 2025"). Exact text: "DOUGLAS COUNTY / Facility Name: The Keep Campus / Application No: 29449 / Facility Address: 1-4 Switch Way, Lithia Springs, 30122 / EPD Notice Type: Proposed Permit / Description of Operation: Communications Data Center / Reason for Application: Plans to install new additional emergency generators that will provide back-up power to The Keep Campus. / Comment period expires on: March 07, 2025".
  5. https://maps.douglascountyga.gov/arcgis/rest/services/CountyLayers/Parcels/MapServer/15/query?where=UPPER(PropertyAddress)%20LIKE%20%27%25SWITCH%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25MICROSOFT%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25BLOX%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25SWITCH%25%27%20OR%20UPPER(Owner)%20LIKE%20%27DCB%25%27&outFields=ParcelNo,PARCEL,Owner,PropertyAddress,totalacres,yr_built,ZONING_GIS,FLU_GIS&returnGeometry=false&f=json (Douglas County GIS, attributes only, no geometry). One feature: ParcelNo "08631820001", PARCEL "0001", Owner "DEVELOPMENT AUTH. OF DOUGLAS COUNTY", PropertyAddress "1 SWITCH WAY", totalacres 68.17, yr_built null, ZONING_GIS "LI-R", FLU_GIS "Commerce Center".
- leads not usable: AJC and Data Center Frontier articles (2017) on the announcement; Baxtel campus page (97 acres, conflicting build years). News only.
- not found: a Douglas County zoning or land-disturbance record for the campus; Development Authority of Douglas County bond or PILOT document (search 22 returned Douglasville city documents whose relevance could not be confirmed without opening them; not opened); pre-construction land use.
- caution for the imagery test: construction began in Q4 2017, before Sentinel-2 L2A coverage of the US is dense (December 2018 onward). L1C scenes from 2017 would be needed to see the clearing. The 10-K also says development began June 2017, so some disturbance may predate Q4 2017.

## Meta Stanton Springs Data Center (Newton County)

- name: Stanton Springs Data Center (formerly Newton Data Center); permitted entity Morning Hornet, LLC
- developer: Meta (Facebook); "Facebook (aka Morning Hornet, LLC)" per 2021 intergovernmental contract
- county: Newton (the Stanton Springs park spans Morgan, Newton and Walton; Newton County's Board of Tax Assessors is the assessing BOA for Facebook)
- status: operating (Meta info sheet refers to "Our operational data center buildings"; no operational date given)
- announced_date: 2018-03-07
- rezoning or approval date: not confirmed from a primary record. News (Covington News) reports the JDA approved bonds and a land purchase agreement for Morning Hornet LLC on Jan. 23, 2018 and that the Newton County BOC approved a development agreement in January 2018; the JDA and BOC minutes were not found online.
- groundbreaking or construction-start date: 2018 (year only; Meta's own info sheet and locations page)
- operational date: blank. The 2018 Governor's release said "fully operational in 2020"; no primary record opened states the actual date.
- MW stated: not stated in any primary record opened
- parcel IDs or address with acreage: address "100 Move Fast Way, Social Circle, 30025" (two EPD advisories). Parcel ID not found. Stanton Springs as a whole is "approximately 1,635 acres" (2021 contract). The 416-acre sale figure appears only in news.
- pre-construction land use: not stated in any record opened (Stanton Springs is described in the 2021 contract as a "research park" assembled from 2000; the condition of the Meta tract before 2018 is not stated)
- location confidence: address
- primary sources opened:
  1. https://nathandeal.georgia.gov/press-releases/2018-03-07/deal-facebook-invest-750-million-stanton-springs-data-center (Governor's office release). Quotes as returned by the fetch tool: "March 7, 2018"; "$750 million"; "970,000 square feet"; "two buildings"; "fully operational in 2020"; "at least 100 full-time jobs". Location given as Stanton Springs, Newton County. Marked paraphrased; verify wording.
  2. https://datacenters.atmeta.com/us-locations/ (Meta's own locations page). Fetch tool reported the Stanton Springs, Georgia entry with "2018" break ground, "$1.5 billion+" investment, "1,300" skilled trade workers at peak construction, "200+" operational jobs once completed, linking to the info sheet below. Paraphrased; verify wording.
  3. https://datacenters.atmeta.com/asset/stanton-springs-data-center-info-sheet/ (Meta info sheet PDF, text extracted). Exact text: "Meta Stanton Springs Data Center"; "$2B+ Data center investment in Georgia"; "2018 Broke ground on the Stanton Springs Data Center"; "400 Operational jobs supported once completed"; "1,300 Skilled trade workers on site at peak construction"; "Meta has also worked with Newton County Water and Sewerage Authority to pay the full cost of water and wastewater service for our data center. Our operational data center buildings achieve LEED(R) Gold certification". PDF metadata last modified 2026-09-02.
  4. https://epd.georgia.gov/document/document/pa1221-4/download (Georgia EPD Public Advisory; "Any comments should be received by January 21, 2022."). Exact text: "NEWTON COUNTY / Facility Name: Morning Hornet, LLC / Application No: 28220 / Facility Address: 100 Move Fast Way, Social Circle, 30025 / EPD Notice Type: Permit Application / Description of Operation: Data Center / Reason for Application: Installation of 36 emergency generators and one fire pump."
  5. https://epd.georgia.gov/document/document/pa1123-2/download (Georgia EPD Public Advisory; "Any comments should be received by December 8, 2023."). Exact text: "NEWTON COUNTY / Facility Name: Morning Hornet, LLC / Application No: 28974 / Facility Address: 100 Move Fast Way, Social Circle, 30025 / EPD Notice Type: Proposed Permit / Description of Operation: Data Center / Reason for Application: plans to install eighteen (18) additional emergency generators and install SCR control device on one currently permitted generator. / Comment period expires on: December 08, 2023".
  6. https://mccmeetingspublic.blob.core.usgovcloudapi.net/waltonco-meet-e23d6b3159fd457f93f2e05d62720ab4/ITEM-Attachment-001-85963c52b5e94e6eaa088e54aec9e16e.pdf (Walton County Board of Commissioners agenda attachment: "AMENDED AND RESTATED INTERGOVERNMENTAL CONTRACT RE: REVENUE SHARING AGREEMENT FOR STANTON SPRINGS AND STANTON SPRINGS NORTH", dated "the ____ day of _________________, 2021"). Exact text: "on October 18, 2000, the Authority acquired an approximately 1,528-acre site which has been expanded to now total approximately 1,635 acres, which site is located in Morgan, Newton, and Walton Counties, in order to proceed with the development of a research park known as Stanton Springs"; "Newton County's BOA is the Assessing BOA for Facebook (aka Morning Hornet, LLC) and any projects with 51% or more land in Newton County."; "Facebook (aka Morning Hornet, LLC) is structured in this way. PILOT payments are made to the JDA"; "on May 27, 2021, the Authority acquired an approximately 665-acre site located north of Interstate 20 ... to proceed with the development of an industrial park known as Stanton Springs North"; "Morgan County's BOA is the Assessing BOA for Baymare, LLC"; "Each BOA shall remove the valuation of property in Stanton Springs and Stanton Springs North from its QPublic website."; "the inspection and building-permit function for development within Stanton Springs and Stanton Springs North shall be handled by the planning and zoning department so designated by the Authority".
- leads not usable: Covington News articles (JDA bond approval Jan. 23, 2018; BOC development agreement; 416-acre sale; bonds validated in Morgan County Superior Court); Cleanview building list (Building 2 2020 through Building 8 2025, 48 MW each); Baxtel; gem.wiki; Fast Company. News and aggregator only.
- not found: Newton County parcel number for 100 Move Fast Way (no county ArcGIS REST service found; qPublic not queried; the 2021 contract directs assessors to remove Stanton Springs valuations from qPublic, so the parcel page may be non-disclosed); JDA minutes of Jan. 23, 2018; Newton County BOC minutes of January 2018; a dated groundbreaking or land-disturbance permit (building permits for Stanton Springs are issued by the JDA-designated planning department, not the county, per the contract); Meta's "datacenter/newton" and "datacenter/stanton-springs" pages (404).
- caution: groundbreaking is known only to the year (2018) from Meta's own page; Sentinel-2 L2A over the US is thin before December 2018, so 2018 L1C scenes may be needed to bracket the clearing.

## Near-misses

### DC BLOX Atlanta East (Conyers, Rockdale County): dates and parcels found, operating status not confirmed

- developer: DC BLOX, Inc.; permit applicant "DCB Atlanta East, LLC"; project also labelled "ATL3 Pippin" / "ATL03 (Pippin) Datacenter" in the 401 certification request
- status: under construction per the 2025 EPD notice ("construction of a data center facility"); the developer page uses a campus label "Operational & in Development" and says site preparation was underway as of September 2024 (fetch tool paraphrase; verify wording). No primary record opened says a building is operating.
- announced_date: blank (DC BLOX press release on dcblox.com listed in search results but not opened; news dates it to late 2023)
- rezoning date: Planning Commission public hearing 2023-09-14 (county agenda). The county calendar sets the Board of County Commissioners zoning public hearing for September 14 PC cases on 2023-09-28; the BOC decision record was not found (minutes folders on the county site did not render).
- construction start: site preparation "September 2024" (developer page, paraphrased); 401 WQC request dated 2025-11-11 for stream and wetland impacts from "the construction of a data center"
- MW: "154 critical MW" (developer page, paraphrased; verify)
- parcels: "Tax Parcel #0210010004 and #0210010004A", "1726 and 1830 Farmer Road", "71.5-acre parcels" (county agenda). Project study limits "approximately 52.84 acres" at "(33.687913, -84.051218)" (EPD 401 notice). Developer address "1726 Farmer Road Conyers, Georgia 30012".
- pre-construction land use: the 401 request describes "five wetlands, six streams, and one pond" on site and current zoning before rezoning was "R-1 (Single Family Residential District)"; vegetation cover not quoted in full. Treat as partly undeveloped; not stated as farm or forest.
- location confidence: parcel
- primary sources opened:
  1. https://rockdalecountyga.gov/wp-content/uploads/2023/09/Planning-Commission-Agenda-Sep-14-.pdf ("CONYERS/ROCKDALE PLANNING COMMISSION MEETING / September 14, 2023, at 6:00 PM"). Exact text: "ITEM R-1: FLU Case #2023-04/REZ Case #2023-012/SUP Case#2023-04"; "A request by DC Blox, Inc. ... to rezone 71.5-acre parcels on 1726 and 1830 Farmer Road, N, Tax Parcel #0210010004 and #0210010004A, from R-1 (Single Family Residential District) to O-I (Office Institutional), for the construction of Data Center."; "for a Special Use Permit to allow for the installation of an electrical substation located on 1726 and 1830 Farmer Road, Tax Parcels #0210010004 and #0210010004A."; "PARCEL: # 0210010004 and # 0210010004A / SIZE: 71.5-acre parcel / APPLICANT: DC Blox, Inc." (agent name omitted).
  2. https://rockdalecountyga.gov/wp-content/uploads/2023/06/Rockdale-County-Planning-and-Development-PC-Calendar-Online.pdf (county planning calendar). Exact text: "Thursday September 14, 2023 ... Board of County Commissioner's Zoning Public Hearing: September 28, 2023"; "Thursday October 12, 2023 ... Board of County Commissioner's Zoning Public Hearing: October 26, 2023".
  3. https://epd.georgia.gov/document/document/public-notice-sec-401-water-quality-certification-atl3-pippin-data-center/download (Georgia EPD Watershed Protection Branch public notice). Exact text: "November 18, 2025 / Notice Issue Date"; "December 18, 2025 / Notice Close Date"; "SAS-2024-00075 / Control Number"; "ATL3 Pippin ... US Army Corps of Engineers Sec. 404 Permit Application"; "DC Blox Inc. is seeking a Section 401 Water Quality Certification for aquatic resource impacts associated with the construction of a data center facility"; "The 52.84-acre project site is located west of the intersection of Farmer Road NW and Lester Road NW in Conyers, Rockdale County, Georgia (33.687913, -84.051218)."; "the proposed project includes the construction of a data center, including three buildings, a substation, five detention ponds, and associated roads and parking."; applicant "DCB Atlanta East, LLC / 1040 Crown Pointe Parkway, Suite 560 / Atlanta, Georgia 30338"; attached request letter dated "November 11, 2025", "RE: Request for Section 401 Water Quality Certification for ATL03 (Pippin) Datacenter"; "Onsite, there are five wetlands, six streams, and one pond."
  4. https://www.dcblox.com/data-center-map/rockdale-county-ga-hyperscale-data-center-campus/ (developer page; fetch tool paraphrase, verify wording): campus "Atlanta East", "1726 Farmer Road Conyers, Georgia 30012", "154 critical MW", four data centers "(1) 10MW and (3) 48MW buildings" totalling "747,787 square feet", label "Operational & in Development", site preparation underway as of September 2024, no groundbreaking or operational date.
  5. https://www.dcblox.com/wp-content/uploads/2026/03/DC-BLOX-Conyers-Rockdale-Community-Overview.pdf (developer PDF, text extracted). Exact text: "DC BLOX is developing a state-of-the-art data center campus in Conyers, Georgia, referred to as Atlanta East." No dates, acreage or status.
  6. https://www.dcblox.com/data-center-map/atlanta/ (developer page, paraphrased): "Atlanta East: Rockdale County, GA", "DC BLOX is developing a state-of-the-art hyperscale data center campus in Conyers, Georgia"; company-wide "7" data centers "Operational & in Development".
- why near-miss: no primary record states that any building is operating. The November 2025 EPD notice still describes the data center as proposed construction requiring a 404 permit.
- not found: BOC vote record for REZ 2023-012 (Rockdale minutes pages are JavaScript folders; direct PDF not indexed); a DRI filing; the Rockdale parcel geometry service.

### Microsoft FTY01 (Douglasville, Douglas County): permit date and parcel found, operating not confirmed

- developer: Microsoft Corporation (land owner of record: Development Authority of the City of Douglasville)
- status: under construction per Microsoft's October 2025 fact sheet ("We currently are building new datacenters in Douglasville, Palmetto, and East Point")
- approval / construction-start record: EPD proposed air permit, advisory of September 2022; application No. 28295; later applications 29231 (2024, "Building 2", per search snippet, document not opened) and 29541 (2025, expansion, document not opened)
- parcel: ParcelNo 01660150010 (PARCEL 0010), "1601 N RIVER RD", 92.83 acres, Owner "DEVELOPMENT AUTHORITY OF THE CITY OF" (truncated in the county field), zoning and FLU fields "city" (inside Douglasville city limits). Adjacent ParcelNo 01660150009, "1651 N RIVER RD", 66.61 acres, Owner "DEVELOPMENT AUTH OF CITY OF DVILLE" (relationship to Microsoft not established).
- location confidence: parcel
- primary sources opened:
  1. https://content.govdelivery.com/accounts/GADNR/bulletins/32bb8a1 ("EPD Public Advisory for the Week of September 5, 2022 (PA0922-1)", sent 09/07/2022). Quotes: "Microsoft Corporation - FTY01 Facility"; "28295"; "1601 North River Road, Douglasville, 30122"; "Proposed Permit"; "Data Center with Emergency Generators"; "Install and operate twenty 3,000 kW emergency generators and one 500 kW emergency generator."; "October 07, 2022".
  2. https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Georgia.pdf (Microsoft, "Published October 2025"). Exact text: "We currently are building new datacenters in Douglasville, Palmetto, and East Point, located in the vicinity of Atlanta."; "In Georgia, Microsoft purchases water from the City of East Point, the City of Atlanta, and the Douglasville-Douglas County Water and Sewer Authority."
  3. Douglas County Parcels REST query (attributes only): https://maps.douglascountyga.gov/arcgis/rest/services/CountyLayers/Parcels/MapServer/15/query?where=UPPER(PropertyAddress)%20LIKE%20%27%25N%20RIVER%20R%25%27%20AND%20(UPPER(Owner)%20LIKE%20%27%25DEVELOPMENT%20AUTH%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25LLC%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25CORP%25%27%20OR%20UPPER(Owner)%20LIKE%20%27%25INC%25%27)&outFields=ParcelNo,PARCEL,Owner,PropertyAddress,totalacres,yr_built,ZONING_GIS,FLU_GIS&returnGeometry=false&f=json
- leads not usable: Georgia Trend (Microsoft bought 93 acres in 2021; 250,000 sq ft first phase on 160 acres); Azure blog on the East US 3 region. News and developer marketing without dates for this site.
- why near-miss: no primary record states the facility is operating; Microsoft's own October 2025 document says it is being built. No construction-start date more precise than the 2022 permit application.

### Microsoft ATL06 (East Point, Fulton County): construction dates found, not operating

- status: under construction (Microsoft, October 2025)
- construction start: site preparation under way in 2022 (Microsoft project page); EPD narrative dated 2022-09-19: "Microsoft Corporation is constructing a new datacenter, identified as ATL06 Facility, to be located at 4165 Ben Hill Road, East Point, Georgia 30349."; "Application No. 28513 was dated August 18, 2022, and received on August 24, 2022"; equipment table installation and construction date "2023" for GN1 to GN21.
- restart: "Datacenter construction is expected to restart on February 1, 2024." (Microsoft project page; pause date and reason not stated on the page)
- address: 4165 Ben Hill Road, East Point 30349 (EPD). Parcel not queried (Fulton OpenData Tax_Parcels service is available, see geometry section).
- location confidence: address
- primary sources opened:
  1. https://epd.georgia.gov/document/document/28513-narrative/download (EPD Air Protection Branch narrative, "DATE: September 19, 2022", text extracted; author names omitted).
  2. https://local.microsoft.com/blog/east-point-georgia-datacenter-project-update/ (Microsoft). Quotes: "Microsoft is building a datacenter campus in East Point."; "The first phase of construction is underway with site preparation activities."; "We anticipate site preparation work to be completed by December 2022."; "Datacenter construction is expected to restart on February 1, 2024."; "The work going on now is the first phase of development, which includes one datacenter building"; "Reducing site capacity from three to two datacenter buildings to accommodate moving the substation." Most recent dated entry on the page: "April 11, 2024".
  3. https://content.govdelivery.com/accounts/GADNR/bulletins/32bb8a1: "Microsoft Corporation - ATL06 Facility", "28513", "4165 Ben Hill Road, East Point, 30349", "Construction and operating permit for a datacenter".
- why near-miss: not operating per the developer; parcel not retrieved.

### Microsoft CCO06 (Palmetto, Fulton County): construction record found, not operating, nominal address only

- EPD narrative dated 2022-07-25: "Microsoft Corporation is constructing a new datacenter, identified as CCO06 Facility, to be located at 0 Williams Road, Palmetto, Georgia 30268."; "Application No. 28510 was dated July 12, 2022, and received on July 18, 2022"; generators GN1 to GN21 installation and construction "2023". Source: https://epd.georgia.gov/document/document/28510-narrative/download (text extracted).
- Later: https://epd.georgia.gov/document/document/pa0225-1/download: "FULTON COUNTY / Facility Name: Microsoft Corporation- CCO06 Facility / Application No: 29582 / Facility Address: 0 Williams Road, Palmetto, 30268 / EPD Notice Type: Permit Application / Description of Operation: Data Center with Emergency Generators / Reason for Application: The construction and operation of emergency generators in Buildings 3, 4, and 5."
- The narrative for 29582 (https://epd.georgia.gov/document/document/sip-29582-nar/download) returned HTTP 403.
- why near-miss: "0 Williams Road" is a placeholder address; no parcel; not operating per Microsoft's October 2025 document.

### DC BLOX Atlanta West (Lithia Springs / Douglasville, Douglas County): developer-dated start and parcel, operating not confirmed

- developer release dated "October 31, 2023" on dcblox.com (the page also showed a later date "September 16, 2026", possibly an update): "the recent purchase and commencement of construction of a cutting-edge data center campus"; "on 55 acres"; "180 MW of power has been committed for the campus"; "750,000 square feet of gross space"; "initial customer move-in expected Q3 2025". Source: https://www.dcblox.com/dc-blox-acquires-55-acres-construction-180mw-data-center-douglasville-ga (fetch tool quotes; verify wording).
- developer campus page: "Atlanta West Hyperscale Data Center"; "1701 North River Road"; "Lithia Springs, Georgia 30122"; "Douglas County, GA"; acreage stated inconsistently ("on 100 acres" and "situated on 54 acres"); "200 critical MW" (Committed & Planned); 3 data centers "Operational & in Development"; "One remaining 80MW building is available."; no dates. Source: https://www.dcblox.com/data-centers/atlanta-data-centers/douglas-county-ga-hyperscale-data-center-campus/ (fetch tool quotes; verify wording).
- parcel (Douglas County REST, same query as Microsoft FTY01 above): ParcelNo 01730150012 (PARCEL 0012), "1701 N RIVER RD", 55.5 acres, Owner "ROOKER RIVERSIDE, LLC". Also ParcelNo 01730150014, "1800 N RIVER RD", 45.97 acres, Owner "ROOKER RIVERSIDE, LLC" (news links 1800 N River Road to a planned third building; not a primary link).
- location confidence: parcel (address from developer page matched to county parcel)
- why near-miss: the only construction-start record is the developer's own release (acceptable under the brief), but no primary record states a building is operating; the campus label "Operational & in Development" is ambiguous. Pre-construction land use not stated.

### Flexential Atlanta-Douglasville 1 (Douglas County): parcel and address, no primary construction date

- address: "1700 N. River Rd, Douglasville, GA 30122" (Flexential data sheet, undated; file path dated 2022-09); "204,700 SF building"; "22.5 MW of critical power". Source: https://www.flexential.com/system/files/file/2022-09/Atlanta-Douglasville%20Data%20Sheet.pdf (text extracted).
- EPD: https://epd.georgia.gov/document/document/pa0226-1/download ("Any comments should be received by March 6, 2026."). Exact text: "DOUGLAS COUNTY / Facility Name: Flexential Corporation / Application No: 29851 / Facility Address: 1700 North River Road, Douglasville, 30122 / EPD Notice Type: Proposed Permit / Description of Operation: Data Processing, Hosting, and Related Services / Reason for Application: Construction and operation of 33 diesel-fired emergency generators. / Comment period expires on: March 06, 2026".
- parcel (Douglas County REST): ParcelNo 01730150013 (PARCEL 0013), "1700 N RIVER RD", 24.28 acres, Owner "FLEXENTIAL CORP."
- why near-miss: no primary record gives a construction start or opening date (Baxtel says opened 2023 and Bisnow reports a groundbreaking, both leads only; the Flexential facility page https://www.flexential.com/node/4426 returned 403). Operating status not confirmed by a primary record.

### Leads dropped

- Google, Douglas County: https://datacenters.google/locations/douglas-county-georgia/ (Google's own page) gives milestones "2003", "2007", "2012" and "2015: Google announces expansion of data center with $300 million investment." No 2017-or-later record found; address and acreage not given. Not usable for this test.
- QTS Atlanta-Metro (Fulton County): 10-K URLs located (FY2017 to FY2020) but not opened; not pursued within budget.
- Meta Stanton Springs North / Baymare LLC (Walton and Morgan Counties): the 2021 Walton County contract names "Baymare, LLC" with Morgan County as assessing BOA and records the JDA's May 27, 2021 acquisition of about 665 acres for Stanton Springs North. No site record pursued; news suggests a bond issue similar to the 2018 Facebook issue. Not pursued.
- Amazon in Georgia: no search run.
- Coweta, Fayette, Bartow, Cherokee, Henry County approvals 2022 to 2025: no search run.
- Other Douglas County data-center addresses seen in EPD advisories (not pursued): 375 Riverside Parkway, Lithia Springs (application 29367, operator not named in snippet); Aligned Data Centers, 1551 North River Road, Douglasville (application 29094); 4905 North Point Parkway, Alpharetta (Fulton, application 29576, "4905 North Point LLC").

## Parcel geometry sources by county, with terms

No geometry was downloaded. Attribute-only queries (returnGeometry=false) were run against the Douglas County service.

- Douglas County: ArcGIS Server at https://maps.douglascountyga.gov/arcgis/rest/services/CountyLayers/Parcels/MapServer (layer 15 "Parcels"; spatialReference wkid 102667; maxRecordCount 2000; query formats JSON, geoJSON, PBF; supportsAdvancedQueries true). Fields include ParcelNo, PARCEL, Owner, PropertyAddress, totalacres, ZONING_GIS, FLU_GIS. serviceDescription, description and copyrightText are empty strings; no licence or terms stated on the service. Search snippets (paraphrased) describe a City of Douglasville parcel service with access information "Douglas County, Ga GIS Department" and a blank license field. Terms: none stated; treat as unlicensed public GIS service and ask the county GIS department before redistribution.
- Fulton County: https://gismaps.fultoncountyga.gov/arcgispub/rest/services/OpenData/Tax_Parcels/MapServer (item info: title "Tax Parcels"; snippet "The tax parcels represents the current year and is actively updated."; accessInformation and licenseInfo are empty). Terms: none stated on the item. A search snippet for a different Fulton layer said data are provided "as-is" for personal use; not verified for parcels.
- Rockdale County: county GIS page (http://www.rockdalecountyga.gov/gis) says the GIS Division is "responsible for updating and maintaining a variety of data layers including, but not limited to, parcels" and links a "GIS Data Hub" at https://gisdatahub-rockdalega.opendata.arcgis.com/ (ArcGIS Hub; page content is script-rendered and only the title "Rockdale County GIS Data Hub" was readable, so the parcel dataset and its licence were not confirmed). No qPublic link found on the GIS page. Terms: not found.
- Newton County: no county ArcGIS REST or open-data parcel service found in two searches. The 2021 Stanton Springs intergovernmental contract refers to each Board of Assessors' "QPublic website" (Schneider Geospatial qPublic) and directs assessors to remove Stanton Springs valuations from it. Schneider's terms of service (https://www.schneidergis.com/termsofservice, not opened; search snippet) govern the county relationship; public reuse terms were not found. Treat qPublic as viewer-only with restrictive terms until confirmed.
- Walton County and Morgan County: not researched (no usable site there).

## Proposed CSV rows

Header: site_id,name,developer,state,county,mw_stated,status,announced_date,rezoning_date,groundbreaking_date,operational_date,source_url,source_type,location_as_given,location_confidence,geometry_used,analyzable,notes

Usable sites (meet a, b, c):

switch_douglas_the_keep,The Keep Campus,Switch Inc.,GA,Douglas,110 (campus up to; first building up to 35),operating,2017-05-25,,2017-Q4,2020-Q1,https://www.sec.gov/Archives/edgar/data/1710583/000171058320000007/swch12311910-k.htm,SEC 10-K + GA EPD air advisory + Douglas County parcel REST,"1 SWITCH WAY / 1-4 Switch Way Lithia Springs 30122; ParcelNo 08631820001; 68.17 ac",parcel,none yet (Douglas County Parcels REST layer 15),yes,"Construction began Q4 2017 and campus development June 2017 per 10-K; predates dense Sentinel-2 L2A over US (Dec 2018); use L1C 2017. Owner of record Development Authority of Douglas County. Pre-construction land use not stated. Quarter precision for dates."

meta_newton_stanton_springs,Stanton Springs Data Center (Morning Hornet LLC),Meta Platforms,GA,Newton,,operating,2018-03-07,,2018,,https://datacenters.atmeta.com/asset/stanton-springs-data-center-info-sheet/,developer info sheet + GA EPD air advisories + Governor release + Walton County intergovernmental contract,"100 Move Fast Way, Social Circle 30025",address,none yet (Newton County qPublic viewer only; no REST found),yes,"Groundbreaking year-only (2018) from Meta page; Governor release 2018-03-07 expected full operation 2020; EPD generator permit applications Dec 2021 (36 gens) and Nov 2023 (18 more). Parcel ID not found; Stanton Springs valuations are non-disclosed on qPublic per 2021 contract. Pre-construction land use not stated."

Near-miss rows (not yet usable; included for tracking, analyzable set to no):

dcblox_rockdale_atlanta_east,Atlanta East (ATL3 Pippin),DC BLOX Inc. (DCB Atlanta East LLC),GA,Rockdale,154 (developer page),under construction (operating not confirmed),,2023-09-14,2024-09,,https://epd.georgia.gov/document/document/public-notice-sec-401-water-quality-certification-atl3-pippin-data-center/download,county PC agenda + GA EPD 401 WQC notice + developer page,"1726 and 1830 Farmer Road NW Conyers; Tax Parcels 0210010004 and 0210010004A; 71.5 ac; project site 52.84 ac at 33.687913 -84.051218",parcel,none yet (Rockdale GIS Data Hub unverified),no,"rezoning_date is the Planning Commission hearing; BOC zoning hearing scheduled 2023-09-28 per county calendar, decision not found. groundbreaking_date is developer page site-prep statement (paraphrased). 401 WQC notice issued 2025-11-18 still describes proposed construction. Prior zoning R-1; site had 5 wetlands 6 streams 1 pond."

microsoft_douglas_fty01,Microsoft FTY01,Microsoft Corporation,GA,Douglas,,under construction per developer Oct 2025,,,2022-09,,https://content.govdelivery.com/accounts/GADNR/bulletins/32bb8a1,GA EPD air advisory + Microsoft fact sheet + Douglas County parcel REST,"1601 North River Road Douglasville 30122; ParcelNo 01660150010; 92.83 ac",parcel,none yet (Douglas County Parcels REST layer 15),no,"groundbreaking_date is the EPD proposed-permit advisory month (app 28295), not a construction record. Owner of record Development Authority of the City of Douglasville. Later EPD apps 29231 (2024) and 29541 (2025) not opened."

microsoft_fulton_atl06_east_point,Microsoft ATL06,Microsoft Corporation,GA,Fulton,,under construction (restarted 2024-02-01),,,2022,,https://epd.georgia.gov/document/document/28513-narrative/download,GA EPD narrative + Microsoft project page,"4165 Ben Hill Road East Point 30349",address,none yet (Fulton OpenData Tax_Parcels),no,"EPD narrative 2022-09-19: constructing a new datacenter; application dated 2022-08-18. Microsoft page: site prep underway 2022, expected done Dec 2022; construction restart 2024-02-01. Not operating per Microsoft Oct 2025."

microsoft_fulton_cco06_palmetto,Microsoft CCO06,Microsoft Corporation,GA,Fulton,,under construction,,,2022-07,,https://epd.georgia.gov/document/document/28510-narrative/download,GA EPD narrative + GA EPD advisory,"0 Williams Road Palmetto 30268 (placeholder address)",town,none,no,"EPD narrative 2022-07-25: constructing a new datacenter; application dated 2022-07-12. Feb 2025 application 29582 for generators in Buildings 3 4 and 5. Narrative for 29582 blocked (403)."

dcblox_douglas_atlanta_west,Atlanta West,DC BLOX Inc.,GA,Douglas,200 (committed and planned; 180 at 2023 release),operating status not confirmed,2023-10-31,,2023-10,,https://www.dcblox.com/dc-blox-acquires-55-acres-construction-180mw-data-center-douglasville-ga,developer dated release + developer campus page + Douglas County parcel REST,"1701 North River Road Lithia Springs 30122; ParcelNo 01730150012; 55.5 ac",parcel,none yet (Douglas County Parcels REST layer 15),no,"Release says commencement of construction on 55 acres (Oct 31 2023) and move-in expected Q3 2025. Owner of record Rooker Riverside LLC. Campus label Operational & in Development is ambiguous."

flexential_douglas_douglasville_1,Atlanta-Douglasville 1,Flexential Corp.,GA,Douglas,22.5 critical,operating status not confirmed,,,,,https://epd.georgia.gov/document/document/pa0226-1/download,GA EPD advisory + developer data sheet + Douglas County parcel REST,"1700 N. River Rd Douglasville 30122; ParcelNo 01730150013; 24.28 ac",parcel,none yet (Douglas County Parcels REST layer 15),no,"No primary construction or opening date found; Flexential facility page returned 403. EPD Feb 2026 proposed permit for 33 emergency generators."

## Blocked URLs

- https://datacenters.atmeta.com/datacenter/newton/ : HTTP 404
- https://datacenters.atmeta.com/datacenter/stanton-springs/ : HTTP 404
- https://about.fb.com/news/2018/03/newton-data-center/ : HTTP 404
- https://rockdalecountyga.gov/document-category/boc-agenda/page/7 : 301 to http://www.rockdalecountyga.gov/... which returned HTTP 404
- http://www.rockdalecountyga.gov/document-category/boc-agenda/ : loaded, but only navigation (no documents listed)
- https://www.rockdalecountyga.gov/boc-minutes/ : loaded, but minutes are inside collapsed per-year folders ("Click on the folder icon to expand") that the fetch tool cannot open
- https://gisdatahub-rockdalega.opendata.arcgis.com/ : script-rendered; only the page title was readable
- https://epd.georgia.gov/document/document/sip-29582-nar/download : HTTP 403
- https://www.flexential.com/node/4426 : HTTP 403
- https://www.google.com/about/datacenters/locations/douglas-county/ : 302 redirect to https://datacenters.google/locations/douglas-county-georgia/ (then fetched successfully)
- https://rockdalecountyga.gov/gis : 301 redirect to http://www.rockdalecountyga.gov/gis (then fetched successfully)
- Several EPD and county PDFs were returned as binary by the fetch tool; they were converted locally with pdftotext and are not counted as blocked.

## Queries run (numbered) and queries not run

Searches run (exact text):

1. Meta Newton Data Center Stanton Springs datacenters.atmeta.com
2. Joint Development Authority Jasper Morgan Newton Walton minutes Facebook Stanton Springs bond parcel
3. local.microsoft.com Georgia datacenter Douglas County East Point community
4. Georgia EPD air permit data center Douglas County generators Switch Keep Lithia Springs application
5. Rockdale County Board of Commissioners DC BLOX Conyers data center rezoning agenda 2024
6. Rockdale County Board of Commissioners October 2023 minutes DC Blox REZ 2023-012 Farmer Road approved
7. epd.georgia.gov public advisory "Morning Hornet" OR "Meta Platforms" Social Circle Newton County data center emergency generators facility address
8. Facebook Newton Data Center announcement March 2018 about.fb.com Stanton Springs groundbreaking 416 acres
9. Switch Inc 10-K "The Keep" Atlanta campus Douglas County opened construction 2017 2018 Lithia Springs acres
10. Douglas County Georgia Board of Commissioners Microsoft data center rezoning Douglasville 2021 2022 parcel Riverside Parkway OR "Mason Creek" OR FTY01
11. Newton County Board of Commissioners Morning Hornet LLC Facebook Stanton Springs agenda minutes 2018 bond resolution parcel
12. datacenters.atmeta.com Stanton Springs data center Georgia Meta page
13. "DCB Atlanta East" Conyers Farmer Road EPD notice OR "notice of intent" OR permit OR "Development of Regional Impact" parcel
14. local.microsoft.com Douglasville Georgia datacenter project update Riverside Parkway construction
15. Newton County Georgia Board of Commissioners minutes January 2018 "Morning Hornet" development agreement co.newton.ga.us
16. DC BLOX Conyers "Atlanta East" data center operational OR energized OR "now open" OR "completed" 2025 2026 dcblox.com news
17. Douglas County Georgia GIS parcel data download ArcGIS REST open data tax parcels
18. Newton County Georgia GIS tax parcels open data ArcGIS OR qPublic Schneider terms
19. Rockdale County Georgia GIS parcel data open data ArcGIS REST OR qPublic
20. epd.georgia.gov public advisory "FTY01" Microsoft Douglasville data center facility address
21. "Morning Hornet" Newton County agenda OR minutes OR resolution site:co.newton.ga.us OR site:newtoncountyga.gov
22. Development Authority of Douglas County Switch "The Keep" bond OR PILOT 2017 2018 Lithia Springs parcel OR acres rezoning Board of Commissioners
23. Fulton County Georgia GIS open data portal tax parcels download terms of use gisdata.fultoncountyga.gov
24. QTS Realty Trust 10-K Atlanta-Metro "Jefferson Street" DC-2 construction 2018 2019 expansion sec.gov
25. qpublic.schneidercorp.com terms of use parcel data reuse redistribution Schneider Geospatial
26. DC BLOX Douglasville "Atlanta West" data center address OR "Riverside Parkway" OR "North River Road" city council rezoning OR permit parcel 55 acres
27. Rockdale County commissioners approve DC BLOX rezoning Farmer Road data center vote October 2023 OR November 2023
28. Rockdale County "DC BLOX" OR "DC Blox" rezoning approved Board of Commissioners vote Conyers Farmer Road 2023 data center 71 acres
29. Newton County Georgia GIS department parcel viewer ArcGIS REST services co.newton.ga.us
30. dcblox.com "Atlanta West" Douglas County hyperscale data center campus page operational "North River Road"
31. rockdalecountyga.gov wp-content uploads BOC minutes October 2023 zoning public hearing "DC Blox" OR "REZ 2023-012" OR "Farmer Road"
32. Flexential Douglasville data center "1700 North River Road" OR "1700 N River Rd" Lithia Springs opened OR groundbreaking OR EPD permit
33. epd.georgia.gov narrative Microsoft FTY01 application 29231 OR 29541 "Building 2" Douglasville data center operational
34. epd.georgia.gov public advisory Flexential "North River Road" Douglasville data center emergency generators application
35. flexential.com press release Atlanta Douglasville data center groundbreaking OR "breaks ground" OR opens 2021 2022 2023 North River Road

Pages opened (47 fetches, in order; outcome in brackets):

1. Walton County agenda attachment, Stanton Springs intergovernmental contract PDF [ok, text extracted]
2. Rockdale Planning Commission Agenda Sep 14, 2023 PDF [ok, text extracted]
3. Microsoft datacenters in Georgia PDF, Oct 2025 [ok, text extracted]
4. EPD advisory PA0225-1 PDF [ok, text extracted]
5. datacenters.atmeta.com/datacenter/newton/ [404]
6. local.microsoft.com East Point project update [ok]
7. DC BLOX Conyers Rockdale Community Overview PDF [ok, text extracted]
8. EPD advisory PA1221-4 PDF [ok, text extracted]
9. EPD advisory PA1123-2 PDF [ok, text extracted]
10. Governor Deal release 2018-03-07 (Facebook) [ok]
11. Governor Deal release 2017-05-25 (Switch) [ok]
12. Switch 10-K FY2018 [ok, first 100,000 chars]
13. Switch 10-K FY2019 [ok, first 100,000 chars]
14. rockdalecountyga.gov BOC agenda page 7 [redirect]
15. google.com Douglas County data center page [redirect]
16. datacenters.atmeta.com/datacenter/stanton-springs/ [404]
17. about.fb.com 2018/03 newton-data-center [404]
18. http://www.rockdalecountyga.gov BOC agenda page 7 [404]
19. EPD 401 WQC notice, ATL3 Pippin PDF [ok, text extracted]
20. datacenters.google Douglas County page [ok]
21. datacenters.atmeta.com root [ok]
22. Douglas County Parcels MapServer pjson [ok]
23. dcblox.com Rockdale campus page [ok, paraphrased]
24. dcblox.com Atlanta map page [ok, paraphrased]
25. dcblox.com 55-acres Douglasville release [ok, paraphrased]
26. govdelivery EPD advisory PA0922-1 bulletin [ok]
27. rockdalecountyga.gov/gis [redirect]
28. Douglas County Parcels layer 15 pjson [ok]
29. datacenters.atmeta.com/us-locations/ [ok, paraphrased]
30. http://www.rockdalecountyga.gov/gis [ok]
31. EPD sip-29582-nar (Microsoft Palmetto narrative) [403]
32. Fulton OpenData Tax_Parcels iteminfo pjson [ok]
33. EPD 28513-narrative (Microsoft ATL06) PDF [ok, text extracted]
34. Meta Stanton Springs info sheet PDF [ok, text extracted]
35. Douglas County parcel query by owner, first attempt [ok, empty result]
36. Rockdale GIS Data Hub [script-rendered, title only]
37. Douglas County parcel query, Switch Way and owners [ok, 1 feature]
38. dcblox.com Douglas County campus page [ok, paraphrased]
39. http://www.rockdalecountyga.gov BOC agenda category root [navigation only]
40. rockdalecountyga.gov/boc-minutes/ [collapsed folders]
41. Douglas County parcel query, N River Rd [ok, 10 features]
42. flexential.com/node/4426 [403]
43. EPD 28510-narrative (Microsoft Palmetto) PDF [ok, text extracted]
44. Rockdale Planning and Development PC calendar PDF [ok, text extracted]
45. EPD advisory PA0226-1 PDF [ok, text extracted]
46. Flexential Atlanta-Douglasville data sheet PDF [ok, text extracted]
47. (redirect follow-ups counted above as 14, 15, 27)

Stopped because of the budget limit. Queries and lookups not run:

- Amazon (AWS) Georgia data center primary records (county or EPD)
- Coweta, Fayette, Bartow, Cherokee and Henry County data-center approvals 2022 to 2025
- QTS 10-K Item 2 Properties for Atlanta-Metro (1033 Jefferson Street) expansion dates
- Google Douglas County expansion permits 2017 or later (EPD or Douglas County)
- Meta Stanton Springs North / Baymare LLC JDA bond and Walton County records
- Newton County qPublic lookup for 100 Move Fast Way (parcel ID)
- Fulton County OpenData Tax_Parcels attribute query for 4165 Ben Hill Road and Williams Road, Palmetto
- Rockdale County BOC minutes of September 28, 2023 (REZ 2023-012 decision) and the DC Blox Atlanta East LLC 2024 variance file
- Douglasville City Council records for Microsoft FTY01 and DCB Atlanta West LLC incentives
- Flexential groundbreaking date (Bisnow article undated in results; Flexential newsroom)
- EPD permitsearch.gaepd.org status for applications 28220, 28974, 29449, 28295, 29231, 29541, 29851, 28513, 28510, 29582
- Switch pre-construction land use and Douglas County zoning history for parcel 08631820001
- Walton County and Morgan County parcel geometry sources and terms
- Rockdale GIS Data Hub parcel dataset and licence (needs a browser; Hub pages are script-rendered)
