# Parcel geometry fetch, South Carolina sites, run 2026-12-04

Scope: the five South Carolina rows in data/sites.csv with analyzable=yes. All requests sent with User-Agent "research-client/1.0". Geometry requested as GeoJSON in EPSG:4326. Only identifier, address, acreage, land use or zoning, and date fields were requested; no owner-name or mailing fields were requested or stored (one Greenville query returned the layer's STREET/CITY/ZIP5 fields before I learned they are mailing-address fields; those values were discarded and are not in any saved file). Outputs: data/raw/parcels/sc/<site_id>.geojson and data/raw/parcels/sc/fetch_log.json (data/raw is ignored by git). Scripts and raw responses live under /private/tmp/claude-501/parcels_sc_scripts and /private/tmp/claude-501/parcels_sc_dl. No parcel was invented; every saved polygon is a feature returned by a public service, and the match rule is stated per site.

Summary

- Sites with geometry saved: 3 (dcblox_greenville, 1 parcel; google_dorchester_ridgeville, 2 parcels; qts_york_rock_hill, 1 parcel with an acreage caveat).
- Sites with nothing saved: 2 (dcblox_north_augusta, no parcel satisfies the address or acreage rule; google_dorchester_st_george, address not present in any county layer).
- Total downloaded: 8,127,904 bytes (about 8.1 MB), across 150 HTTP requests, well under the 100 MB cap. The two largest items were ids-only lists used to test returnIdsOnly (Greenville layer 10, 2.2 MB; York SC, 0.8 MB) and a hub search (1.1 MB).
- Correction to the round-1 log: the "York County public ArcGIS REST parcels layer" at maps.yorkcounty.gov is York County, Virginia, not South Carolina. Its layer 7 is in EPSG:2284 (NAD83 Virginia State Plane South, US feet), has fields such as RPA, RMA and magesterialDistrict, and holds 28,585 parcels. Queries for Guardian Road and Hands Mill Highway on it return nothing. York County, South Carolina publishes its parcels on ArcGIS Online (owner yorkcountysc_gisonline), used below.
- The SC DNR hosted service SC_County_Parcel_Viewers is a table of 45 county viewer links (fields county_name, parcel_viewer_link, login_required), not parcel geometry. It gave the Dorchester viewer host (gisservices.dorchestercounty.net, connection refused) and the Aiken viewer (Beacon by Schneider, 403 to this client).

## Services used, with terms text read

### York County, South Carolina: Parcels (ArcGIS Online)

- Item: https://www.arcgis.com/sharing/rest/content/items/c27c00901daa4f0484c47a3719a8f03b (title "Parcels", owner yorkcountysc_gisonline, access public). Layer: https://services1.arcgis.com/2AGLxyiJoNiVHKwq/arcgis/rest/services/Parcels/FeatureServer/0 (capabilities Query, Extract; maxRecordCount 2000; formats JSON, geoJSON, PBF; data last edited 2026-12-04 per editingInfo).
- licenseInfo, quoted in full: "YORK COUNTY GOVERNMENT SOUTH CAROLINA, AND ITS MAPPING CONTRACTORS DO NOT WARRANT THE ACCURACY OF THE DISPLAYED INFORMATION AND SPECIFICALLY DISCLAIM ANY WARRANTY FOR MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. THIS MAP IS NOT A LEGAL SURVEY."
- accessInformation and copyrightText: blank. Item snippet: "This parcels layer represents boundaries of legal units of land division as inventoried by the York County, South Carolina Tax Assessor Department, the authoritative source for land parcel information. The purpose of the tax parcel layer is to record property ownership and associated tax-related information." No redistribution restriction found.
- Companion layer used for the address tie: Addresses (York County, SC), https://services1.arcgis.com/2AGLxyiJoNiVHKwq/arcgis/rest/services/Addresses/FeatureServer/0 (same owner).
- Counts for later sampling: returnCountOnly=true gives 134,541 parcels; returnIdsOnly=true works and returns all 134,541 object ids in one response (830,728 bytes).

### Greenville County: GCGIA_FeatureAccess (county ArcGIS Server)

- Service: https://www.gcgis.org/arcgis3/rest/services/GCGIA/GCGIA_FeatureAccess/FeatureServer. Service copyrightText: "Greenville County GIS Division, Greenville, South Carolina". Item info snippet: "Map for GCGIA member use. Created: 11-17-2016. Published to zs-gisags3 on 08-19-2025. Republished on zs-gisags3 on 8-28-2025 due to Editor Tracking schema change." Description: "Map service to support GCGIA member mapping needs." The service answers queries without a token, but its stated audience is GCGIA members; note this when citing.
- Layers used: 10 "Tax Parcel" (PIN, STRNUM, LOCATE, TACRES, LANDUSE, DESCR, JURIS, SUBDIV, VERDATE, DEEDDATE; the STREET, CITY, STATE, ZIP5 fields in this layer are mailing-address fields and were not stored), 43 "Parcel Polygons" (PIN, GIS_ACRES, ZONING, created_date, last_edited_date), 0 "Site Address" (ADDRESS, HOUSENUM, NAME, TYPE, ZIPCODE, COMM). Spatial reference EPSG:6570; maxRecordCount 2000; capabilities Query, Extract.
- Terms read:
  - Release and Indemnity Agreement, https://www.gcgis.org/website/Docs/CountyCity%20Data%20Release.pdf (read with pdftotext). Section 1 "Product Ownership": "All information, digital data, studies, reports, patents, copyrights and plans obtained by and prepared for and by Greenville County's Division of Geographic Information Systems for the purpose of performing this work shall remain the property of County of Greenville". Section 2 "Use Limitation": "The data contained in the Greenville County GIS Landbase and/or City of Greenville database does not constitute a land survey and is provided only for reference use purposes. Any other use is not authorized by either the County or the City, or by this release agreement. Neither the Greenville County Division of Geographic Information Systems digital data nor the City of Greenville GIS Division data shall be copied, reproduced or used in any form by any party other than Requestor/User or an agent of Requestor/User and shall not be sold or distributed by any party." Section 5 "Data Source Acknowledgement": "Requestor/User agrees to properly acknowledge and cite the source of these data in any map, report, publication or other product for which all or portions of these data are used." This agreement governs purchased data orders; it was not signed for this fetch, but its no-distribution clause is the clearest statement of the county's position, so treat the Greenville polygon as not for redistribution as well.
  - Data Access and Distribution page, https://www.gcgis.org/AccessDistribution.html: "The GIS Division provides public access and distribution of Greenville County base data." Export Layers: "Maximum 5000 features per layer." "Countywide Vector Data ... $500". "ALL SALES ARE FINAL."
  - County legal notice, https://www.greenvillecounty.org/LegalNotice.aspx: "This publication is provided 'as is' without warranty of any kind, either expressed or implied"; "nothing contained within this web site is an official record of the County".
- Counts for later sampling: layer 10 returnCountOnly=true gives 244,931; returnIdsOnly=true works and returns all 244,931 ids (2,204,425 bytes). Layer 43 returnCountOnly=true gives 249,446 (returnIdsOnly not tested on layer 43).

### Dorchester County: Parcel_PUBLIC (ArcGIS Online, owner Dorchester_GIS)

- Item: https://www.arcgis.com/sharing/rest/content/items/53bfd9b1c6014be6902020c62fb95e3d (access public, modified 2026-11-26). Layer: https://services.arcgis.com/ehmkfEMN55hUsomR/arcgis/rest/services/Parcel_PUBLIC/FeatureServer/0 (capabilities Query; maxRecordCount 2000; formats JSON, geoJSON, PBF). Item description: "This data contains the following information for Dorchester County, SC: Tax Map Parcels. It includes the Tax Assesor's estimate of the boundary lines of County parcels. It is a notional boundary of the Assessor Cadastrial Database. This data has been filed chacked and is updated quarterly." (spelling as published)
- licenseInfo, accessInformation and copyrightText: all blank on the item, the service and the layer. Organization portal (dcscgis.maps.arcgis.com) description: "Dorchester County SC GIS Dept." No terms text is published with the service.
- The county's data policy document and GIS pages on dorchestercountysc.gov returned HTTP 403 (see Blocked). The round-1 log recorded, from a search snippet, that end users shall not resell or redistribute data derived from Dorchester County data in digital form. On that basis the two Dorchester polygons are saved under data/raw only and are not for redistribution.
- Fields used: TMS, FULL_TMS, TMS13, PARCELNO, PROPERTY_L (situs address), GIS_ACREAG, TAXED_ACRE, ZONINGCODE, JURISDICTI, SUBDIVISIO, PLAT_DATE, created_da, last_edite. Fields OWNER, CARE_OF, MAILING_AD, CITY_STATE, GRANTOR, GRANTEE were never requested.
- Companion layers used for the address tie: SITUS, https://services.arcgis.com/ehmkfEMN55hUsomR/arcgis/rest/services/SITUS/FeatureServer/0 (COMPLETE_A, PARCELID, PLACE_TYPE), and Address Points Public, .../Address_Points_Public/FeatureServer/0.
- Counts for later sampling: returnCountOnly=true gives 80,335; returnIdsOnly=true works and returns all 80,335 ids (470,945 bytes).

### Aiken County parcels via the City of North Augusta Parcel_Service

- No Aiken County ArcGIS REST endpoint was found. The county pages https://www.aikencountysc.gov/330/Maps-County and /334/GIS-Parcel-Conversion-Tool describe the GeoServices Division ("This division provides comprehensive spatial data, analyses, maps to Aiken County citizens, businesses and government offices. Some maps are available online; others are available for purchase (PDF) at the Aiken County Government Center.") and carry no data terms. The county Copyright Notices page (/copyright) rendered no text to this client. The county parcel viewer is Beacon (beacon.schneidercorp.com, per the SC DNR table) and the Real Property link redirects to qpublic.schneidercorp.com, which returned HTTP 403 (see Blocked).
- The City of North Augusta publishes https://maps.northaugustasc.gov/arcgisserver/rest/services/Parcel_Service/FeatureServer/0 ("Parcels", 39,005 features, EPSG:2273, extent roughly lon -82.047 to -81.807, lat 33.425 to 33.662, so the North Augusta planning area and not the whole county). Layer metadata idCredit: "Aiken County GeoServices for parcels; Aiken County Assessor's Office for CAMA data". The parcel layer metadata carries no use constraint; the city's Subdivisions layer metadata on the same server says "User must adhere to signed Aiken County, South Carolina Product Licensing Agreement." Treat any Aiken-derived polygon as licence-restricted. None was saved.
- Counts: returnCountOnly=true gives 39,005; returnIdsOnly=true works and returns all 39,005 ids (222,978 bytes).

### Not usable

- maps.yorkcounty.gov Landrecords_Service layer 7: York County, Virginia (see Summary). returnCountOnly=true gives 28,585; returnIdsOnly works.
- SCDOT statewide SC_Parcels MapServer (smpesri.scdot.org, layers for Aiken, Greenville and Dorchester listed on ArcGIS Online): returns error 499 "Token Required". Not pursued.
- City of Greenville citygis.greenvillesc.gov AddressSearchAllLayers layer 14 "Parcels with Ownership" exists (copyright "City of Greenville, SC; Greenville County (SC) GIS") but was not needed once the county layer answered.
- City of Rock Hill DynamicService layer 12 "Parcels_YearBuilt" (copyright "York County GIS / City of Rock Hill GIS") holds only parcels with a YearBuilt value; not needed.

## Sites

### dcblox_greenville (33 Global Drive, Greenville 29607)

- Parcel fetched: PIN M011010100337, Greenville County layer 10 Tax Parcel. Situs fields STRNUM "33", LOCATE "GLOBAL". TACRES 8.39; layer 43 GIS_ACRES 8.38; computed area in EPSG:6570 8.38 acres. LANDUSE code "960"; zoning (layer 43) "IG". DEEDDATE 2021-03-22 (two weeks before the developer's 2021-04-01 construction release). Legal DESCR "A C & PT D"; SHEET M01101, BLOCK 01, LOT 00337. Layer 43 polygon created 2019-07-17, last edited 2026-06-05.
- Acreage check: record says six acres (2020 release) or 8.5 acres (2021 release); the parcel is 8.38 to 8.39 acres, matching the 2021 figure.
- Evidence: (1) attribute query on layer 10 for LOCATE or STREET containing GLOBAL returned 28 rows; the only row with STRNUM 33 and LOCATE GLOBAL is this PIN; (2) the county Site Address point "33 GLOBAL DR" (layer 0, HOUSENUM 33, NAME GLOBAL, COMM GREENVILLE, ZIP 29607, created 2020-12-22) lies inside the polygon (shapely contains = True); (3) the layer 43 polygon for the same PIN is geometrically identical. Match rule: situs address fields. Saved to data/raw/parcels/sc/dcblox_greenville.geojson (1 feature).
- Note: a news source gave "28 Global Drive"; the layer shows 28 GLOBAL DR STE 100 only as a mailing address shared by many parcels (a park owner or manager), so 33 is the right situs. Not stored.

### google_dorchester_ridgeville (1020 and 1055 Research Center Dr, Ridgeville 29472; ECHO point 32.962676, -80.305935)

- Parcels fetched: two, Dorchester Parcel_PUBLIC.
  - TMS 150-00-00-204 (FULL_TMS 150-00-00-204.000), PROPERTY_L "1020 RESEARCH CENTER DR", GIS_ACREAG 0.22, TAXED_ACRE 0.22, zoning I_DC, jurisdiction code 6, PLAT_DATE 2011-11-29, last edited 2024-03-18. The county SITUS point for 1020 carries PARCELID 150-00-00-204.000 and PLACE_TYPE "UTILITY"; it and the ECHO coverage point both fall inside the polygon. Match rule: parcel's own address field equals the record address. This is a 0.22-acre utility lot, so it marks the coverage address, not the construction footprint.
  - TMS 150-00-00-199 (FULL_TMS 150-00-00-199.000), PROPERTY_L "1035 RESEARCH CENTER DR", GIS_ACREAG 308.07, TAXED_ACRE 308.23, zoning I_DC, jurisdiction code 3, PLAT_DATE 2024-02-14, created 2024-03-18, last edited 2026-08-26; computed area 308.07 acres. The county SITUS point "1055 RESEARCH CENTER DR" (PLACE_TYPE "INDUSTRIAL", edit date 2024-03-27) carries PARCELID 150-00-00-199.000 and falls inside this polygon. Match rule: county situs address point in parcel; the parcel layer labels the same parcel 1035, so the address differs by number within the county's own data. No parcel in the layer has PROPERTY_L 1055 RESEARCH CENTER DR (11 Research Center Dr parcels checked).
- Acreage check: no acreage in a primary record for this site; 231 acres is news only. The 308-acre parcel was platted 2024-02-14 and created in the layer 2024-03-18, within a week of the SCDES air permit application (2024-03-22) and seven weeks after the PROJECT DAWSON stormwater coverage (2024-01-24); that timing is noted, not used as evidence.
- Saved to data/raw/parcels/sc/google_dorchester_ridgeville.geojson (2 features). Not for redistribution (Dorchester policy, see above).

### qts_york_rock_hill (2286 Guardian Road, Rock Hill 29732; 2143 Hands Mill Highway; ECHO point 35.035371, -81.103412)

- Parcel fetched: TAXMAPID 4900000053 (ParcelID 4900000053, AprAccNum 257328), York County SC Parcels. PropertyAddress null; LandUse "CV" "Commercial Vacant"; deededacres 391.293; GISSizeAC 391.49; computed area 391.49 acres; LegalDescription "PARCEL# 1 (391.293AC) CAMPBELL RD & HANDSMILL HWY"; PlatBook 173, PlatPage 121-125; DateSold 2024-03-13; DATE_MODIFIED 2025-02-20.
- Evidence: neither 2286 Guardian nor 2143 Hands Mill appears in any parcel's PropertyAddress (156 Hands Mill Hwy parcels and all parcels whose address or legal description contains GUARDIAN were checked; zero Guardian hits). The county Addresses layer has 17 Guardian Road points, created 2025-08 to 2026-11, including "2286 GUARDIAN RD" (AddressType CO, created 2025-08-12) and "2143 HANDS MILL HWY" (AddressType B, created 2024-06-10). Both points fall inside parcel 4900000053 (shapely contains = True for both). The ECHO PH01 point itself falls in a gap between parcels (the highway right of way), and its 40 m envelope touches 4900000053 and 5500000291 (342 Supernova Dr, 52.66 acres, Commercial Improved, not tied by any record).
- Acreage check: the developer page says approximately 109 acres for phase 1; the parcel is 391 acres. These do not agree. The parcel is saved because the tie is through two county address points for the two primary addresses, not through a geocoded coordinate, and the legal description names the two roads in the governor's release ("near Hands Mill Highway and Campbell Road"). Phase 1 is a part of this parcel; the polygon over-covers the phase 1 footprint. A second parcel from the same plat, 4900000054 "PARCEL# 2 (7.755AC) HANDSMILL HWY", 7.79 acres, sits across the highway (the ECHO campus point 35.034778, -81.104783 falls in it) and is not tied by any address; not saved.
- Saved to data/raw/parcels/sc/qts_york_rock_hill.geojson (1 feature) with the caveat written into match_rule.

### dcblox_north_augusta (11144 Atomic Rd, Beech Island 29842; ECHO "0 ATOMIC ROAD, NORTH AUGUSTA" 33.49526, -81.94567)

- Nothing saved.
- The only parcel layer reachable with Aiken County parcels is the City of North Augusta Parcel_Service (see above). It holds 191 parcels whose LocationAddress contains ATOMIC; none is 11144 ATOMIC RD. Beech Island numbers present run 11628 to 14028 and North Augusta numbers 10298 to 10588, so 11144 would sit between them; parcels with a blank number ("ATOMIC RD") exist but cannot be tied by address.
- Point-in-polygon on the ECHO point returned no parcel; a 1,000 m by 600 m envelope around it returned 134 parcels and a 100 m envelope returned two (617 Hutchinson Dr, 6.46 acres, and 160 Breckenridge Dr, 9.52 acres, both North Augusta, land use RSF or RMF), so the point lies in a gap between residential parcels. No returned parcel's address or acreage agrees with the record (no acreage is given in any record; the building is 37,000 sq ft). Per the rule, nothing is saved.
- Next step for this site: Aiken County GeoServices (gis@aikencountysc.gov per the North Augusta metadata credit) would have to supply the parcel for 11144 Atomic Rd under its Product Licensing Agreement, or the Beacon viewer would have to be read by a person.

### google_dorchester_st_george (550 Sugar Hill Road, St. George)

- Nothing saved.
- Parcel_PUBLIC has 95 parcels whose PROPERTY_L contains SUGAR HILL; none is numbered 550. The SITUS and Address Points Public layers have no 550 SUGAR HILL feature. No coordinates exist in any primary record for this site, so no point-in-polygon was possible.
- Candidate noted, not saved: TMS 059-00-00-009, PROPERTY_L " SUGAR HILL RD" (no number), GIS_ACREAG 478.6, zoning I_DC (the only industrial-zoned Sugar Hill Road parcel), jurisdiction 3, plat date 2026-10-16, created 2016-03-18, last edited 2026-11-03. Nearby large parcels: 059-00-00-008 (189.5 acres, AR_DC), 059-00-00-041 (209.6 acres, R-1_DC), 058-00-00-027 (172.1 acres, AR_DC). Without an address or TMS in a primary record, none can be tied to the SCDES permit.

## Blocked (recorded, no workaround attempted)

- https://www.dorchestercountysc.gov/government/planning-development/maps-gis : HTTP 403
- https://www.dorchestercountysc.gov/business/gis-property-search : HTTP 403
- https://www.dorchestercountysc.gov/home/showpublisheddocument/6283/636349561689870000 (data policy document per search result) : HTTP 403
- https://gisservices.dorchestercounty.net/ (county parcel viewer host from the SC DNR table; DNS resolves to 206.74.47.169) : connection refused on ports 443 and 80
- https://www.yorkcountygov.com/ (redirects to www.yorkcountysc.gov) : HTTP 403
- https://maps.yorkcountygov.com/ : HTTP 403 (the /gvh5/ viewer path returns the county's error page)
- https://qpublic.schneidercorp.com/Application.aspx?App=AikenCountySC&PageType=Search (redirect target of the Aiken Real Property Information and Maps page) : HTTP 403
- https://smpesri.scdot.org/arcgis/rest/services/GISMapping/SC_Parcels/MapServer : error 499 Token Required
- Not reachable (no response): gis.greenvillecounty.org, gis.aikencountysc.gov, gis.dorchestercountysc.gov, gis.yorkcountygov.com (guessed hosts, listed so they are not retried)

## Query log

Per-site query URLs, timestamps, parcel counts, acreage figures and match rules are in data/raw/parcels/sc/fetch_log.json. The raw responses and the request list with byte counts are in /private/tmp/claude-501/parcels_sc_dl/fetch_sizes.log (150 requests, 8,127,904 bytes).
