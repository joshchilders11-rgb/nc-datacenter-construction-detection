# Parcel geometry fetch, Virginia and Georgia, run 2026-12-04

## Summary

- Sites in data/sites.csv with state VA or GA and analyzable = yes: 19 (12 Virginia, 7 Georgia).
- Sites with parcel geometry saved: 18. Parcels saved: 22 polygons (VA 13, GA 9).
- Sites with nothing saved: 1, meta_newton_stanton_springs (no public county or Stanton Springs parcel REST layer exists; see Blocked and the site entry).
- Acreage flags over 10 percent: 2 (project_nova_sdc_ashburn, where the record figure is a rezoning area; iron_mountain_manassas_va2, where the record figure is a developer campus figure). One internal flag inside county data: Rockdale parcel 0210010004 has Acreage 69.44 but Calc_Ac 62.36.
- Services used: Loudoun County LandRecords MapServer layer 5; Prince William County GTS/Cadastral MapServer layers 2, 0 and 5; Douglas County CountyLayers/Parcels MapServer layer 15; Rockdale County "Rockdale County Parcels" FeatureServer layer 38 (ArcGIS Online, county org); Fulton County OpenData/Tax_Parcels MapServer layer 0.
- Fields requested: identifier, address, acreage, zoning or land use, and date fields only. No owner name, mailing address, value or sale fields were requested or stored. Where a layer carries owner fields (Douglas, Fulton, Rockdale, Prince William CAMA layer) they were excluded from outFields.
- All polygons were requested as GeoJSON in EPSG:4326 (f=geojson, outSR=4326) and re-read with geopandas; every polygon is valid and the CRS reads as EPSG:4326.
- Total downloaded: 6,932,600 bytes (about 6.9 MB) in 114 HTTP requests, User-Agent research-client/1.0. The two largest items were the returnIdsOnly lists for Fulton (2.5 MB) and Prince William (1.0 MB).
- Nothing was geocoded or buffered. No 403, login or CAPTCHA was worked around.

## Outputs

- data/raw/parcels/va/<site_id>.geojson (12 files) and data/raw/parcels/ga/<site_id>.geojson (6 files): FeatureCollections, one feature per parcel, properties are the requested county fields plus site_id.
- data/raw/parcels/va/fetch_log.json and data/raw/parcels/ga/fetch_log.json: per site, every query URL, fetch timestamp, parcel count, county acreage and a geodesic polygon acreage per parcel, record acreage, percent difference, flag, match rule and notes.
- Scripts and raw responses: /private/tmp/claude-501/parcel_fetch_2026-12-04/ (scripts/ holds fetchlib.py, probe_services.py, discover.py, discover2.py, fetch_parcels.py, fetch_pwc_ironmtn.py, round3.py to round6.py, assemble.py; downloads/ holds every raw response; requests.jsonl is the request log). This folder is temporary.

## Services and terms, as read on 2026-12-04

Quotes below are copied from the service JSON or page text as returned to the fetch script.

### Loudoun County, Virginia: Parcel Boundaries

- Layer: https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5, name "Parcel Boundaries", polygon, native wkid 2924, maxRecordCount 3000, capabilities "Map,Query,Data", supportedQueryFormats "JSON, geoJSON, PBF", supportsPagination true.
- Root service: serviceDescription "Loudoun County, Virginia Land Records Data"; copyrightText "Loudoun County, Virginia". Layer copyrightText and description are empty.
- Fields used: PA_MCPI (alias "PIN NUMBER"), PA_TYPE, PA_UNITS, PA_PLAT_NUM, PA_PLAT_LOT, PA_LEGAL_ACRE (alias "LEGAL ACREAGE"), PA_LEGAL_SQFT, PA_SUBD_NAME, PA_UPD_DATE. The layer has no owner, address or zoning fields.
- Terms (metadata page https://logis.loudoun.gov/metadata/Parcels.html, fetched, 34,916 bytes): "Access_Constraints:" is blank. "Use_Constraints: These data were generated for use by Loudoun County and are available to the public. These data are intended for use at 1:2400 scale or smaller. Acknowledgement of Loudoun County would be appreciated in products derived from this data." Also: "This data layer contains all parcel boundaries for Loudoun County, VA. A parcel is a tract or plot of land surveyed and defined by legal ownership." and "A MCPI number is used to identify each parcel, which is a 9 digit unique parcel ID that is a combination of: MAP, CELL, and PARCEL." Point of contact: Loudoun County OMAGI, Parcel Coordinator, mapping@loudoun.gov.
- Reading: public, no redistribution bar, acknowledgement requested. Saved under data/raw and usable with attribution to Loudoun County.

### Prince William County, Virginia: Parcel, Premise Address, Parcel CAMA Public

- Layers: https://gisweb.pwcva.gov/arcgis/rest/services/GTS/Cadastral/MapServer/2 "Parcel" (polygon, native wkid 102746 / 2283, maxRecordCount 2000, formats "JSON, geoJSON, PBF"); MapServer/0 "Premise Address" (points; used only to tie 11660 Hayden Road to a parcel); MapServer/5 "Parcel CAMA Public" (used once, attributes only, non-owner fields, for use code and deed acreage at the Iron Mountain point).
- Root serviceDescription, description and copyrightText are empty; layer copyrightText empty.
- Fields used from layer 2: GPIN, TaxMapNumber, LotNumber, ParcelType, ParcelRecordationStatus, Acreage, StreetNumber, StreetName, StreetType, UnitNumber, City, ZipCode, SubdivisionName, DeedInstrument, DeedBook, DeedPage, RecordedDate, CreateDate, LastEditDate. Layer 2 has no owner field. CreateUser and LastEditUser (staff names) were not requested. Layer 5 carries CAMA_OWNER_CUR and mailing fields; these were never requested.
- Terms (https://www.pwcva.gov/disclaimer, "GTS Disclaimer", fetched): "The information contained on this map or mapping application is not to be construed or used as a "legal description". Information is believed to be accurate, but accuracy is not guaranteed. Any errors or omissions should be reported to the Geospatial Technology Services Program of the Department of Information Technology. In no event will Prince William County be liable for any damages, including loss of data, lost profits, business interruption, loss of business information, or other pecuniary loss that might arise from the use of this map or the information it contains. Any determination of topography or contours or any depiction of physical improvements, property lines, or boundaries is for general information only and shall not be used for the design modification or construction of improvements to real property or for flood plain determination."
- Reading: disclaimer only; redistribution is not addressed. Saved under data/raw.

### Douglas County, Georgia: Parcels

- Layer: https://maps.douglascountyga.gov/arcgis/rest/services/CountyLayers/Parcels/MapServer/15, name "Parcels", polygon, native wkid 102667 / 2240, maxRecordCount 2000, formats "JSON, geoJSON, PBF".
- Item info (MapServer/info/iteminfo): snippet and summary "This layer displays land records for Douglas County Ga. Along with the outline of each property in the county, this layer also contains varies attribute data collected by the Appraisal Department of Douglas County."; tags "Douglas County Ga", "Land Records", "Polygon", "Appraisal Data"; accessInformation "" (empty); licenseInfo "" (empty). Root serviceDescription, description and copyrightText are empty strings.
- Fields used: ParcelNo, PARCEL, LL_DIST_SEC, PropertyAddress, totalacres (alias "Acres"), ZONING_GIS, SZ_GIS, FLU_GIS, SFLU_GIS, yr_built, digclass, taxdistrict. Not requested: Owner, address1 to address3 and mailing fields, mavcurr and mavprev (values), dwelling fields.
- Terms: none published on the service or its item. The county GIS pages at celebratedouglascounty.com (/150/GIS and /296/Geographic-Information-Systems-GIS) loaded but delivered only a cookie banner ("Do Not Sell or Share My Personal Information") to the fetcher, and a page fetch tool confirmed no disclaimer, terms or licence text and no link to one; https://www.celebratedouglascounty.com/Site/Disclaimer returned "Error. Page cannot be displayed."; https://maps.douglascountyga.gov/ is a bare "IIS Windows Server" page.
- Reading: unlicensed public GIS service, no terms text found. Saved under data/raw. Ask the Douglas County GIS Department before publishing the polygons.

### Rockdale County, Georgia: Rockdale County Parcels (GIS Data Hub)

- The Data Hub (https://gisdatahub-rockdalega.opendata.arcgis.com/) is script-rendered; its search API (api/search/v1) returned the hub site item (owner gary.morris_RockdaleGA, org Tbke9ca9DhtF4VIx, "Rockdale County GIS Data Hub", licenseInfo "null"). An ArcGIS Online search scoped to that org id (274 items) found four parcel items, all public with licenseInfo "" and accessInformation "": "Rockdale County Parcels" (item 099f743ef05e4d66bfdbd160f9073d6b, created 2023-04-06, modified 2023-07-13, snippet "Rockdale County Parcels updated on July 13, 2023."), "Rockdale Parcels" (item 72725795c0c74cd5bd48eff4bf236eef, snippet "This is a copy of Rockdale County's parcel data. It was updated on July 13, 2023 and is scheduled to be updated throughout the year."), "Tax_Maps_WFL1" (item 98a322cc7ac24ef0b8e22e7f28c1e3fc, snippet "Rockdale County Tax Maps and Parcel Viewer") and "Parcel_Polygons_working" (2020 to 2022).
- Layer used: https://services.arcgis.com/Tbke9ca9DhtF4VIx/arcgis/rest/services/Rockdale_County_Parcels/FeatureServer/38, name "Parcels_1", serviceDescription "Rockdale County Parcels", copyrightText "", maxRecordCount 2000, capabilities "Query,Sync,ChangeTracking", native wkid 102100. The same two parcels were also checked in Tax_Maps_WFL1/FeatureServer/28 and Rockdale_Parcels/FeatureServer/39 (field ADDRESS "1726 FARMER RD NW" and "1830 FARMER RD NW"); PARCEL_NO and Acreage agree across all three.
- Fields used: PARCEL_NO, Ma3, Ad1, Se2, Pa4, tax_Dist, County_Zon, City_Zonin, County_Lan, City_Land_, Acreage, Calc_Ac, Address, Road_name, St_Type, BOA_Addres, ZiipCode, Parcel_Cit, Yr_Built, Tax_Year, Edit_Date, Edit_Dat_2, Municipal, Annexation. Not requested: Fair_Marke, Valuation, Sales_2014, Foreclosur and related, RC_Owned, water account fields, and the staff-named fields.
- Terms: none on the parcel items or services (licenseInfo and accessInformation empty, copyrightText empty). For comparison, a different item in the same org ("Overlays") carries licenseInfo "For Rockdale County Use", so the county does set licence text when it wants to; the parcel items have none.
- Reading: public, no terms stated. Saved under data/raw; confirm with Rockdale County GIS before publishing. The layer is dated 2023-07-13 and predates the September 2023 rezoning, so County_Zon R1 is the pre-rezoning zoning.

### Fulton County, Georgia: Tax Parcels

- Layer: https://gismaps.fultoncountyga.gov/arcgispub/rest/services/OpenData/Tax_Parcels/MapServer/0, name "Tax Parcels", polygon, native wkid 102667 / 2240, maxRecordCount 2000, formats "JSON, geoJSON, PBF".
- Item info: title "Tax Parcels"; snippet "The tax parcels represents the current year and is actively updated."; accessInformation "" (empty); licenseInfo "" (empty). Root serviceDescription (quoted in part): "The tax parcel dataset is used primarily in support of the Fulton County Board of Assessor's mission of appraising properties and building the annual tax digest. This dataset represents the boundary of each parcel of land in Fulton County recorded for the pupose of aiding in the appraisal of real property and the determination of property tax. A parcel dataset is created each year in association with that year's tax digest. The parcel dataset for any given year is not considered final until the completion of the digest, which generally occurs around mid-year. Until the completion of the digest, the parcel dataset is considered to be a work in progress."
- Fields used: ParcelID, TaxYear, Address, AddrNumber, AddrPreDir, AddrStreet, AddrSuffix, AddrPosDir, TaxDist, LUCode, ClassCode, ExCode, LivUnits, LandAcres, NbrHood, FeatureID. Not requested: Owner, OwnerAddr1, OwnerAddr2.
- Terms: none on the service or item. The Fulton open data hub home (gisdata.fultoncountyga.gov) is script-rendered; its datasets API returned City of Atlanta and city datasets, not the county Tax Parcels item. An ArcGIS Online copy by the City of East Point ("FULTON_COUNTY_TAX_PARCELS", accessInformation "Compiled by the Fulton County Department of Information Technology, GIS Division using data from the Fulton County Board of Assessors, GIS Division", licenseInfo "") was seen but not used.
- Reading: public, no terms stated. Saved under data/raw; confirm with Fulton County GIS before publishing.

### Newton County, Georgia: no parcel service found

- gis.co.newton.ga.us resolves but serves a certificate for *.ncboc.com (Newton County Board of Commissioners). https://gis.ncboc.com/arcgis/rest/services is a public ArcGIS Server 10.91 with 21 folders and no root services. Folder contents: County (BOC_Districts_Comparison_2022, BOC_Districts_Comparison_Roads, City_Limits, Newton_County_Boundary); County_Public_Works (LMIG, SPLOST_Projects_Points); County_Stormwater (NewtonUrbanArea); FEMA (FEMA_Flood); Public, Economic_Development, Zoning, FLUM, Hosted, Overlays, Elevation, Fire, Hydrology, Locators, NC_Sheriff, NCWSA, Schools, Test, Utilities, Voting, Water_Treatment are empty. No parcel layer.
- ArcGIS Online searches for Newton County Georgia parcels returned only "UGA Parcels" (University of Georgia owned property) and unrelated regional layers; searches for Stanton Springs returned nothing relevant.
- Web search results pointed only to qPublic (Schneider Geospatial viewer) and commercial resellers (Regrid, landrecords.us, Equator, Acres), none of which is a county REST service. Nothing saved for this site.

## Sites, Virginia

Acreage check: county acreage field against the acreage in location_as_given; flag if the difference exceeds 10 percent. "Polygon acres" is the geodesic area of the saved polygon in EPSG:6933, a cross-check only.

### Loudoun County (layer 5, match rule PA_MCPI equality, one query for all ten PINs)

Query: https://logis.loudoun.gov/gis/rest/services/COL/LandRecords/MapServer/5/query?where=PA_MCPI IN (ten PINs)&outFields=PA_MCPI,PA_TYPE,PA_UNITS,PA_PLAT_NUM,PA_PLAT_LOT,PA_LEGAL_ACRE,PA_LEGAL_SQFT,PA_SUBD_NAME,PA_UPD_DATE&returnGeometry=true&f=geojson&outSR=4326 (10 features returned, 45,438 bytes).

| site_id | PIN | PA_LEGAL_ACRE | record acreage | diff | flag | polygon acres | evidence |
|---|---|---|---|---|---|---|---|
| microsoft_compass_creek_leesburg | 235297431000 | 311.384 | 311.384 | 0.0 pct | no | 311.4 | plat 2023-0120 lot A1, LEESBURG COMMERCIAL, MultiPolygon (3 parts), PA_UPD_DATE 2025-06-23 |
| microsoft_arcola_business_park | 203354208000 | 64.758 | 64.758 | 0.0 pct | no | 64.76 | plat 2023-0073 lot 1, ARCOLA BUSINESS PARK, PA_UPD_DATE 2025-12-03 |
| amazon_icsp_arcola | 162392026000 | 63.539 | 63.539 | 0.0 pct | no | 63.60 | plat 2020-0267 lot 3A, EVERGREEN COMMERCE CENTER, PA_UPD_DATE 2020-10-19 |
| waterside_north_sterling | 034385918000 | 73.903 | none in record | n/a | no | 73.91 | plat 2020-0076 lot A1, CHANTILLY CRUSHED STONE, MultiPolygon (2 parts), PA_UPD_DATE 2024-10-21 |
| project_nova_sdc_ashburn | 062159785000 | 50.0 | approx. 23.15 (ZMAP-2019-0002 area) | +116 pct | yes | 49.93 | plat 2020-0018 lot 4, SDC ASHBURN, MultiPolygon (2 parts), PA_UPD_DATE 2020-07-06. The record figure is a rezoning area, not a parcel acreage; the parcel is the right PIN. |
| loudoun_gateway_amazon_iad214 | 045195615000 | 17.09 | none in record | n/a | no | 17.09 | plat 2022-0097 lot A2A, LOUDOUN GATEWAY CENTER A2, PA_UPD_DATE 2023-06-02 |
| vantage_va2_sterling | 032155119000 | 18.44 | none in record | n/a | no | 18.48 | plat 2023-0135, STERLING BUSINESS PARK, PA_UPD_DATE 2022-06-08 |
| aligned_iad03_sterling | 045279612000 | 9.197 | 10 (developer "10-acre campus") | -8.0 pct | no | 9.20 | plat 2026-0070, PA_UPD_DATE 2026-06-01 |
| true_north_compass_leesburg | 194103673000 | 97.116 | about 105 (ZMAP-2017-0003 area) | -7.5 pct | no | 97.18 | PA_TYPE C (condominium), PA_UNITS 2, plat 2023-0199 lot A, TRUE NORTH LAND CONDO, PA_UPD_DATE 2023-08-08 |
| quarry_commerce_center_chantilly | 097398776000 | 43.405 | about 43 (ZMAP-2017-0004 area) | +0.9 pct | no | 43.41 | plat 2018-0141, PA_UPD_DATE 2023-01-13 |

### Prince William County

ntt_gainesville_i66_rt29: 2 parcels. Query: layer 2, where GPIN IN ('7397-65-0884','7397-65-5355'), geojson, 4326 (2 features, 4,520 bytes). Match rule: GPIN equality.
- GPIN 7397-65-0884, 7251 GROVE HILL BLVD, Gainesville 20155, TaxMapNumber 40A1B, Acreage 20.5379 vs record 20.54 (0.0 pct, no flag), polygon 20.54 acres, MultiPolygon (2 parts), DeedInstrument 202606160036502, RecordedDate 2026-06-16.
- GPIN 7397-65-5355, 7253 GROVE HILL BLVD, TaxMapNumber 40A1A, Acreage 22.2642 vs record 22.26 (0.0 pct, no flag), polygon 22.27 acres, same deed and recorded date.
- Note: the county FAQ campus figure of 102.38 acres covers more land than these two parcels.

iron_mountain_manassas_va2: 1 parcel saved, with caveats. Steps, in order:
1. Layer 2, where StreetNumber = 11660 AND StreetName = 'HAYDEN': 0 features (same as the earlier search).
2. Layer 2, where StreetName = 'HAYDEN': 4 parcels, all MANASSAS 20109: GPIN 7596-47-5780 (11680, 12.0 ac), 7596-66-0725 (11560, 16.72164 ac), 7596-47-9737 (11650, 35.8622 ac, recorded 2025-12-18), 7596-56-1578 (11630, 11.8235 ac).
3. Premise Address layer 0, where StreetNumber = 11660 AND StreetName = 'HAYDEN': 2 county address points, both PremiseAddressType "Commercial Industrial", PremiseAddressStatus "Permanent", Jurisdiction "Prince William County": Address "11660 HAYDEN RD" (PID P889929368) and "11660 HAYDEN RD 280" (PID P240800026, unit 280). Both carry GPIN attribute "7596-57-4735".
4. Layer 2 and layer 5, where GPIN = '7596-57-4735' and GPIN LIKE '7596-57-4735%': 0 features. That GPIN does not exist in the current parcel layer.
5. Layer 2 spatial query, esriSpatialRelIntersects with the 11660 HAYDEN RD address point (-77.546263, 38.776994, EPSG:4326, the county's own point, not a geocode): 1 parcel, GPIN 7596-47-9737, TaxMapNumber A1A3, situs 11650 HAYDEN RD, Acreage 35.8622, DeedInstrument 202512180072492, RecordedDate 2025-12-18, CreateDate 2025-09-18.
6. Parcel CAMA Public layer 5, same point, non-owner fields only: GPIN 7596-47-9737, CAMA_GPIN 7596-47-9737, CAMA_DeedAcre 35.8622, CAMA_TaxAcreage1 35.8622, CAMA_USECODE 191, UseDescription "Technology Services".
- Match rule applied: a county record (the Premise Address point for 11660 HAYDEN RD) falls inside parcel 7596-47-9737, and the county CAMA use description for that parcel is "Technology Services". The address point's GPIN attribute (7596-57-4735) does not match the parcel's GPIN; the likely explanation is that the address point still carries a GPIN retired when parcel A1A3 was recorded on 2025-12-18, but that is an inference, not a county statement. No county field names Iron Mountain (the parcel layer has no owner field, and owner fields were not requested).
- Acreage: county 35.8622 vs record "142-acre secure campus": -74.7 pct, flagged. The record figure is a developer campus figure spanning several parcels (the four Hayden Rd parcels sum to 76.4 acres, so the 142 figure is not reproduced by the Hayden Rd situs parcels either).
- Saved as data/raw/parcels/va/iron_mountain_manassas_va2.geojson. If the project wants a stricter rule (address field on the parcel itself), drop this file; the parcel's own situs is 11650, not 11660.

## Sites, Georgia

### Douglas County (layer 15, match rule ParcelNo equality, one query for four parcels)

Query: layer 15, where ParcelNo IN ('08631820001','01660150010','01730150012','01730150013'), outFields ParcelNo,PARCEL,LL_DIST_SEC,PropertyAddress,totalacres,ZONING_GIS,SZ_GIS,FLU_GIS,SFLU_GIS,yr_built,digclass,taxdistrict, geojson, 4326 (4 features, 10,134 bytes).

| site_id | ParcelNo | PropertyAddress | totalacres | record | diff | flag | polygon acres | zoning / FLU |
|---|---|---|---|---|---|---|---|---|
| switch_douglas_the_keep | 08631820001 | 1 SWITCH WAY | 68.17 | 68.17 | 0.0 pct | no | 67.89 | LI-R / Commerce Center, digclass I, tax district 01 |
| microsoft_douglas_fty01 | 01660150010 | 1601 N RIVER RD | 92.83 | 92.83 | 0.0 pct | no | 92.85 | "city" / "city" (Douglasville; county layer carries no city zoning), Polygon with 1 hole |
| dcblox_douglas_atlanta_west | 01730150012 | 1701 N RIVER RD | 55.5 | 55.5 | 0.0 pct | no | 55.51 | "city" / "city" |
| flexential_douglas_douglasville_1 | 01730150013 | 1700 N RIVER RD | 24.28 | 24.28 | 0.0 pct | no | 24.29 | "city" / "city" |

### Rockdale County

dcblox_rockdale_atlanta_east: 2 parcels. Query: Rockdale_County_Parcels/FeatureServer/38, where PARCEL_NO IN ('0210010004','021001004A'), geojson, 4326 (2 features). Discovery queries: Tax_Maps_WFL1/28 with PARCEL_NO LIKE patterns and Road_name LIKE 'FARMER%' (91 Farmer Rd parcels listed; only 1726 and 1830 FARMER RD match the record). Match rule: PARCEL_NO equality plus Address and Road_name equality (1726 FARMER RD, 1830 FARMER RD). The county writes the suffixed parcel as 021001004A (Pa4 = 004A), which is the record's 0210010004A.
- PARCEL_NO 0210010004, 1726 FARMER RD (BOA_Addres "1726 FARMER RD NW"), Acreage 69.44, Calc_Ac 62.36, polygon 62.37 acres, County_Zon R1, County_Lan MDR, Yr_Built 1945, tax district 01, Parcel_Cit Conyers (ZIP 30012).
- PARCEL_NO 021001004A, 1830 FARMER RD, Acreage 2.51, Calc_Ac 2.53, polygon 2.53 acres, County_Zon R1, County_Lan MDR, Yr_Built 1978.
- Acreage check: record 71.5 acres for both parcels combined; county Acreage sum 71.95 (+0.6 pct, no flag). Internal county discrepancy: for 0210010004 the Acreage field (69.44) exceeds the GIS-computed Calc_Ac (62.36) and the geodesic polygon area (62.37) by about 10 percent; the polygon is the smaller figure. The EPD 52.84-acre project site is a construction footprint and was not compared.
- Zoning shown (R1) is pre-rezoning; the layer is dated 2023-07-13.

### Fulton County

microsoft_fulton_atl06_east_point: 2 parcels. Query: Tax_Parcels/MapServer/0, where AddrNumber = '4165' AND UPPER(AddrStreet) LIKE 'BEN HILL%', geojson, 4326 (2 features, 7,539 bytes). Check query: AddrStreet LIKE 'BEN HILL%' AND Address LIKE '41%' returned 4165 (two parcels), 4170 (R4, 2.2 ac) and 4155 (E1, 1.0 ac). Match rule: county Address field equals "4165 BEN HILL RD".
- ParcelID 09F370001795717, 4165 BEN HILL RD, TaxDist 20H, LUCode 888, ClassCode I5, LandAcres 124.9153, polygon 125.36 acres, TaxYear 2027.
- ParcelID 09F370001801184, 4165 BEN HILL RD, TaxDist 20, LUCode 888, ClassCode I4, LandAcres 6.76, polygon 5.48 acres (county field and polygon differ by 19 percent on this small parcel), TaxYear 2027.
- Acreage check: the record gives no acreage, so no flag. Both parcels saved because both carry the record's address; the larger (124.9 ac) is the likely campus parcel.

### Newton County

meta_newton_stanton_springs: nothing saved. No public county or Stanton Springs ArcGIS REST parcels layer was found (details under Services and under Blocked). The qPublic viewer was not queried.

## Blocked

- https://www.co.newton.ga.us/185/GIS-Mapping and https://www.co.newton.ga.us/gis: HTTP 403.
- https://www.ncboc.com/: HTTP 403 with a JavaScript challenge page ("Just a moment... Enable JavaScript and cookies to continue"). Not worked around.
- https://ncboc.com/: TLS handshake failure (tlsv1 alert internal error).
- https://socialcirclega.gov/departments/community-development-department/gis: HTTP 403 "Access Denied" (Akamai).
- https://gis.co.newton.ga.us/: certificate is for *.ncboc.com, so the hostname fails verification; http on port 80 timed out. The same server was reached at its certificate's own name, https://gis.ncboc.com/, which is public and has no parcel service. maps.co.newton.ga.us, gis.newtoncountyga.gov, maps.newtoncountyga.gov and maps.ncboc.com do not resolve.
- https://www.celebratedouglascounty.com/150/GIS and /296/...: loaded (HTTP 200) but only a cookie banner reached the fetcher; no terms text. /Site/Disclaimer: "Error. Page cannot be displayed."
- https://gisdatahub-rockdalega.opendata.arcgis.com/ and https://gisdata.fultoncountyga.gov/: script-rendered pages; the JSON APIs (hub search API, ArcGIS Online sharing API) were used instead.
- Hub datasets API with fields[datasets]=accessInformation: HTTP 400 (invalid field); retried without it.

## Layer totals and returnIdsOnly, for later random-parcel sampling

| Layer | returnCountOnly (where 1=1) | returnIdsOnly | ID field and range | bytes of ID list |
|---|---|---|---|---|
| Loudoun LandRecords/MapServer/5 Parcel Boundaries | 132,925 | works, 132,925 ids | OBJECTID 1 to 132,925 (contiguous) | 819,416 |
| Prince William GTS/Cadastral/MapServer/2 Parcel | 160,161 | works, 160,161 ids | OBJECTID, non-sequential order (first 90710, 89524; last 31637, 7713) | 1,012,393 |
| Douglas CountyLayers/Parcels/MapServer/15 Parcels | 55,100 | works, 55,100 ids | OBJECTID 1,905,929 to 1,980,220 | 440,846 |
| Rockdale Rockdale_County_Parcels/FeatureServer/38 Parcels_1 | 36,856 | works, 36,856 ids | OBJECTID_1 | 210,146 |
| Rockdale Tax_Maps_WFL1/FeatureServer/28 Parcels_1 (alternate) | 36,514 | works, 36,514 ids | OBJECTID_1 (first 36387, 27091, 21906) | not recorded separately |
| Fulton OpenData/Tax_Parcels/MapServer/0 Tax Parcels | 373,878 | works, 373,878 ids | OBJECTID 1 to 873,458 (gaps) | 2,506,631 |

All six layers support pagination (supportsPagination true) and maxRecordCount 2000 (Loudoun 3000), so sampling by objectIds=... in batches of up to 2000 is possible without downloading whole layers.

## Not done, and why

- Newton County parcel: no public REST source; the record's own caveat (valuations withheld from qPublic under the 2021 JDA contract) stands. Options for later: ask Newton County GIS (gis.ncboc.com operator) whether a parcel service exists, or ask the Joint Development Authority for the Stanton Springs plat.
- Owner confirmation for Iron Mountain: not possible without owner fields, which were excluded by rule. A county record naming Iron Mountain for 7596-47-9737 (for example a site plan or building permit on LandMARC's Prince William equivalent, ePortal) would settle it.
- graphify-out/graph.json does not exist in this project; this task was a scoped data fetch and the map was not built here.
