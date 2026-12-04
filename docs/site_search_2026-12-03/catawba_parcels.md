# Primary-source search, Catawba County Microsoft parcels, run 2026-12-03

Parcels were found for both sites. Boyd Farms (Maiden) resolves to Catawba County PIN 363707699340 (296.02 GIS acres, site address 1250 OLD MAIDEN RD, owner MICROSOFT CORPORATION) plus two small adjoining Zeb Haynes Rd parcels, from the NC OneMap statewide parcel service and the Catawba County parcel service, with the Maiden Nov 14 2023 minutes tying the Microsoft entrance to Old Maiden Road; Lyle Creek (Conover) resolves to PIN 374207698666 (221.01 GIS acres, site address 1723 N NC 16 HWY, owner MICROSOFT CORPORATION), from the same two parcel services, and that PIN is named verbatim in Conover Council Action Report Oct 3 2022, Ordinance 35-22 (rezoning to M-1-CD). No DEQ, NCUC or county Nov 2022 minutes could be opened; details in sections 4 and 5.

Conventions in this file: every quoted string is verbatim from the record unless marked "paraphrased; verify wording". Values not present in a record are left blank and said to be blank. Only "Microsoft Corporation" is recorded as an owner; other owners are written as "(other owner, not recorded)". No person's name is recorded. Dates in parcel records are converted from epoch milliseconds and marked as such.

Primary records opened this run (short names used below):

- OneMap = NC OneMap statewide parcels, ArcGIS REST, layer "Parcels (polys)" at https://services.nconemap.gov/secure/rest/services/NC1Map_Parcels/FeatureServer/1 (spatial reference wkid 102719 / 2264; maxRecordCount 5000; "sourceagnt" field reads "Catawba County Assessor"; "transfdate" 1779771600000 = 2026-05-26).
- CountyGIS = Catawba County ArcGIS REST, https://arcgis2.catawbacountync.gov/arcgis/rest/services/catawba/Basemap/FeatureServer, layer 2 "Parcels" (fields PIN, ACCOUNT, ACCODE, CALCAC, ASSEDAC, DEEDAC, SURVEYAC), layer 5 "Cities" (CITY_NAME, CITY_POLY, Inc_Muni), layer 6 "City ETJs".
- MaidenMin-2023-10-10 = https://maidennc.com/October%2010th,%202023%20Council%20Meeting%20Minutes%20.pdf
- MaidenAgenda-2023-11-14 = https://maidennc.com/11-14-2023%20Agenda.pdf
- MaidenMin-2023-11-14 = https://maidennc.com/November%2014th,%202023%20Council%20Meeting%20Minutes%20.pdf
- ConoverCAR-2022-10-03 = City of Conover Council Action Report, October 3, 2022, https://conovernc.gov/Archive.aspx?ADID=173 (PDF)
- ConoverCAR-2022-11-07 = https://conovernc.gov/Archive.aspx?ADID=174 (PDF)
- ConoverDev = https://conovernc.gov/192/Developments
- CountyPacket-2024-12-16 = Catawba County Board of Commissioners combined agenda packet, Dec 16 2024, 32.6 MB PDF, retrieved from the Wayback Machine at http://web.archive.org/web/20250122080828id_/https://www.catawbacountync.gov/site/assets/files/2297/combined_12_16_24_agenda_-_compressed.pdf (live URL returns 404)
- CountyRecap-2024-12-16 = https://catawbacountync.gov/news/boc-meeting-recap-12-16-24/
- CountyNews-2022-11-09 = https://catawbacountync.gov/news/microsoft-to-invest-1b-in-technology-facilities-in-catawba-county/ (teaser only; full text links out to the EDC site)
- CountyJoint-2026-06-23 = https://www.catawbacountync.gov/news/joint-statement-on-microsoft-data-center-development-in-catawba-county/
- MS-Boyd = https://local.microsoft.com/blog/boyd-farms-datacenter-construction-update/
- MS-Lyle = https://local.microsoft.com/blog/lyle-creek-datacenter-construction-update/

OneMap request actually sent (A):

https://services.nconemap.gov/secure/rest/services/NC1Map_Parcels/FeatureServer/1/query?where=UPPER(cntyname)='CATAWBA' AND UPPER(ownname) LIKE 'MICROSOFT%'&outFields=*&returnGeometry=true&outSR=4326&f=json

HTTP 200, 8 features. Fields returned (non-null in these records): objectid, parno, ownname, improvval, landval, parval, mailadd, mcity, mstate, mzip, siteadd, gisacres, struct, multistruc, legdecfull, parusecode, parvaltype, recareano, sourceref, nparno, cntyname, cntyfips, stfips, stcntyfips, gnisid, sourceagnt, transfdate, sstate, stname, structno, structyear, mapref, Shape__Area, Shape__Length. Fields null in all 8: altparno, saledate, saledatetx, revisedate, parusedesc, subdivisio, ownname2, presentval, scity, szip and the split address fields. All 8 have ownname "MICROSOFT CORPORATION", mailadd "1 MICROSOFT WAY", mcity "REDMOND", mstate "WA", mzip "98052-8300", parvaltype "Assessed", sourceagnt "Catawba County Assessor".

All 8 Microsoft Corporation parcels in Catawba County (OneMap, outSR 4326 extents as lon/lat min x, min y, max x, max y):

| parno | gisacres | siteadd | legdecfull | sourceref | mapref | extent |
|---|---|---|---|---|---|---|
| 363707699340 | 296.02 | 1250 OLD MAIDEN RD | PLAT 86-21 | Deed Book/Page 3829/1469 | Plat Book/Page 86/21 | -81.23754, 35.58629, -81.22039, 35.60130 |
| 363711762766 | 0.85 | 1360 ZEB HAYNES RD | PLAT 19-122 | Deed Book/Page 3980/0870 | Plat Book/Page 19/122 | -81.23004, 35.58877, -81.22889, 35.58936 |
| 363711669790 | 2.64 | 1370 ZEB HAYNES RD | PLAT 19-122 | Deed Book/Page 3980/0865 | Plat Book/Page 19/122 | -81.23153, 35.58829, -81.22936, 35.58926 |
| 374207698666 | 221.01 | 1723 N NC 16 HWY | PLAT 86-24 | Deed Book/Page 3829/1464 | Plat Book/Page 86/24 | -81.21223, 35.72905, -81.19473, 35.73894 |
| 361801187760 | 157.92 | 1881 STOVER CT | PLAT 86-67 | Deed Book/Page 3829/1474 | Plat Book/Page 86/67 | -81.32060, 35.61447, -81.30843, 35.62390 |
| 372214445073 | 8.98 | 3020 TATE BLVD SE | LOT 3 PLAT 14-99 | Deed Book/Page 3781/0463 | Plat Book/Page 14/99 | -81.27695, 35.71726, -81.27403, 35.71941 |
| 372214349561 | 6.52 | (blank number) TATE BLVD SE | LOT 4 PLAT 14-99 | Deed Book/Page 3781/0463 | Plat Book/Page 14/99 | -81.27896, 35.71849, -81.27666, 35.72055 |
| 372214437724 | 0.11 | (blank) | (blank) | Deed Book/Page 3791/1923 | Plat Book/Page / | -81.27528, 35.71725, -81.27504, 35.71751 |

The last four (Stover Ct and Tate Blvd SE) intersect the HICKORY city-limit polygon in CountyGIS layer 5 and are outside the scope of this log (Hickory sites). They are listed so the full owner query result is on record.

CountyGIS request actually sent (B):

https://arcgis2.catawbacountync.gov/arcgis/rest/services/catawba/Basemap/FeatureServer/2/query?where=PIN IN ('363707699340','374207698666','363711762766','363711669790','361801187760','372214445073','372214349561','372214437724')&outFields=PIN,ACCOUNT,ACCODE,CALCAC,ASSEDAC,DEEDAC,SURVEYAC,last_edited_date&returnGeometry=true&outSR=4326&f=json

HTTP 200, 8 features. Layer 2 has no owner, address or legal-description fields, so it confirms PIN, acreage and geometry only. A first attempt that referenced OWNER1 / OWNNAME returned HTTP 200 with error code 400 "Unable to perform query operation." (those fields do not exist in this layer). The county's iasWorld folder, which likely holds the assessment attributes, returned error 499 "Token Required" and was not pursued.

## 1. Boyd Farms (Maiden)

Status: construction in progress. MS-Boyd (page header "Construction update May 2026") states "Datacenter construction began April 1, 2024." and "The datacenter construction site is located off Zeb Haynes Road in Maiden, North Carolina." MaidenMin-2023-11-14 records a staff update: "Todd says Microsoft is due to brake ground spring 2024. All permits are coming through and they are on schedule." (spelling as in the record).

Dates:

- 2023-10-10: Maiden Town Council adopted "Resolution #06-2024 Resolution Of Intent To Close And Abandon An Unused Street And Right Of Way In The Town Of Maiden (Motion)" (MaidenMin-2023-10-10; the minutes do not name the street in this item).
- 2023-11-14: public hearing "a. Consideration of Closure of Old Maiden Road" and adoption of "Resolution #08- 2024 A Resolution and order To Close a Street and Right of Way in the Town of Maiden, NC" (MaidenMin-2023-11-14; the agenda lists it as "Resolution # 8-2024 A Resolution and Order To Close a Street and Right of Way in the Town of Maiden, NC (Motion)").
- 2024-04-01: "Datacenter construction began April 1, 2024." (MS-Boyd).

Parcel IDs with acreage (OneMap; CountyGIS confirms PIN and acreage):

| PIN / parno | OneMap gisacres | CountyGIS CALCAC | CountyGIS ASSEDAC | OneMap siteadd | OneMap legdecfull | OneMap sourceref |
|---|---|---|---|---|---|---|
| 363707699340 | 296.02 | 296.02 | 296.41 | 1250 OLD MAIDEN RD | PLAT 86-21 | Deed Book/Page 3829/1469 |
| 363711762766 | 0.85 | 0.85 | 1.0 | 1360 ZEB HAYNES RD | PLAT 19-122 | Deed Book/Page 3980/0870 |
| 363711669790 | 2.64 | 2.64 | 2.85 | 1370 ZEB HAYNES RD | PLAT 19-122 | Deed Book/Page 3980/0865 |

CountyGIS ACCOUNT values: 36532, 36540, 36542. CountyGIS last_edited_date for all three: 1737414790000 (= 2025-01-20 UTC). CountyGIS DEEDAC and SURVEYAC are 0.0 for all three (blank in effect). OneMap structyear: 0, 1998, 1950 respectively; OneMap parusecode: NA, 03, 06.

Combined extent of the three parcels (lon/lat, OneMap outSR 4326): -81.23754, 35.58629 to -81.22039, 35.60130.

Site address: 1250 OLD MAIDEN RD is the assessor site address on the 296-acre parcel (OneMap siteadd). This is the only sourced address. "1260 Old Maiden Rd" (commercial listing) does not appear in any record opened; it is not sourced.

Location confidence: parcel. Supporting chain:

- OneMap and CountyGIS give the parcel polygon for 363707699340.
- CountyGIS layer 5 "Cities" envelope query on that parcel's extent returned CITY_NAME "MAIDEN", CITY_POLY "CITYLIMIT", Inc_Muni "MAIDEN" (and layer 6 returned Maiden ETJ polygons also intersecting the envelope). A point test at the parcel's approximate center (-81.2290, 35.5938) returned no city polygon, so the parcel is not wholly inside the city limit; the envelope intersect shows at least part is. Recorded as: intersects Maiden city limits and Maiden ETJ.
- MaidenMin-2023-11-14, item 8a: "Director of Planning and Zoning [name omitted] says Microsoft have submitted to have the road closed. This will be the primary entrance for the Microsoft project. They own all the surrounding property, and it has been submitted to DOT. We have not received any negative comments on the closure." and "Todd says we will turn it over to Microsoft and it will be like a driveway to them. That way it will not cost the taxpayer anything." The road named in the hearing title is "Old Maiden Road"; the 296-acre parcel's assessor address is on OLD MAIDEN RD.
- MS-Boyd: "off Zeb Haynes Road in Maiden"; the two small parcels have ZEB HAYNES RD addresses and sit on the east edge of the large parcel's extent.
- Caller-supplied prior record (not re-opened this run): county joint release Nov 9 2022 describing about 292 acres north of W. Maiden Rd and west of Zeb Haynes Rd. This run confirmed the county news item exists (CountyNews-2022-11-09, "Published: November 09, 2022", teaser "The datacenters will be located in Conover, Hickory and Maiden and will create at least 50 new jobs.") but the full text is hosted on the EDC site, which is script-rendered and did not yield the acreage sentence to a plain fetch. A search-engine snippet of the now-404 Hickory posting (hickorync.gov/node/942) read "The Maiden site is about 292 acres north of W. Maiden Rd. and west of Zeb Haynes Rd." (paraphrased; verify wording; page not opened).

Leads not usable as sources: cleanview.co "Microsoft Boyd Farm (CLT10)"; datacenterdynamics; WFAE; news code names ("Project Yoga"). The 1260 Old Maiden Rd listing address.

Not found: the text of Resolution #06-2024 and #08-2024 (legal description of the closed right of way). MaidenAgenda-2023-11-14 is an agenda sheet only; the Dec 19 2023 and Jan 11 2024 agenda packets and minutes contain no reference to Old Maiden Road, Microsoft or parcels; the Oct 10 2023 agenda PDF is image-only (pdftotext returned 1 byte) and was not OCRed. No Maiden annexation or utility agreement naming parcels was found in the Oct 2023 to Feb 2024 minutes opened. No DEQ air, erosion or 401 record for this site was found (see section 4 and 5). Which of the two Microsoft sites "Project Star" refers to is not stated in any record opened.

## 2. Lyle Creek (Conover)

Status: construction in progress. MS-Lyle (updates dated "September 2026", "May 2026", "February 2026", "May 2024") states "Datacenter construction began in March 2024." and "Microsoft is building a datacenter in the greater Conover, North Carolina area near Highway 16 in Catawba County." September 2026 update: "Work continues to move forward on the first building at the Lyle Creek datacenter site," and "The building exterior is in its final stages of completion."

Dates:

- 2022-10-03: Conover City Council "Held public hearing to consider the rezoning for the tracts located along N NC Hwy 16" and "Adopted Ordinance 35-22" (ConoverCAR-2022-10-03, Items 6 and 7; full quotes below).
- 2022-11-21: Catawba County sub-recipient agreement with the City of Hickory for the Project Star sewer line (CountyPacket-2024-12-16: "These funds were subsequently made available to the City of Hickory, through a sub-recipient agreement adopted by the Board of Commissioners on November 21, 2022."). Note: the record does not say which Microsoft site Project Star is.
- 2024-03: "Datacenter construction began in March 2024." (MS-Lyle).
- 2024-12-16: county resolution accepting $8,800,000 ARPA funds for "Microsoft (Project Star) Sewer Line Extension" (CountyRecap-2024-12-16 and CountyPacket-2024-12-16).

Parcel IDs with acreage:

| PIN / parno | OneMap gisacres | CountyGIS CALCAC | CountyGIS ASSEDAC | OneMap siteadd | OneMap legdecfull | OneMap sourceref | OneMap mapref |
|---|---|---|---|---|---|---|---|
| 374207698666 | 221.01 | 221.01 | 221.95 | 1723 N NC 16 HWY | PLAT 86-24 | Deed Book/Page 3829/1464 | Plat Book/Page 86/24 |

CountyGIS ACCOUNT 67454; last_edited_date 1737414790000 (= 2025-01-20 UTC). Extent (lon/lat, OneMap outSR 4326): -81.21223, 35.72905 to -81.19473, 35.73894. OneMap structyear 0, parusecode NA, improvval 634800.0, landval 3063800.0.

Rezoning record naming this PIN, ConoverCAR-2022-10-03 (header "COUNCIL ACTION REPORT", "OCTOBER 3, 2022", "REGULAR MEETING"):

- Item 6: "Held public hearing to consider the rezoning for the tracts located along N NC Hwy 16 identified as Catawba County PINs 374208890323, 374208798002, 374207698666, 374207680515, 374206495558, & a portion of PINs 3734206479539 and 374206389322 from current zoning OS (Open Space), COI (Campus/Office/Institutional), M-1 (General Manufacturing), EM-1 (Exclusive Manufacturing) and M-1-CD (Conditional District) to M-1-CD."
- Item 7: "Adopted Ordinance 35-22: Zoning Ordinance Amendment for the rezoning for the tracts located along N NC Hwy 16 identified as Catawba County PINs 374208890323, 374208798002, 374207698666, 374207680515, 374206495558, & a portion of PINs 3734206479539 and 374206389322 from current zoning OS (Open Space), COI (Campus/Office/Institutional), M-1 (General Manufacturing), EM-1 (Exclusive Manufacturing) and M-1-CD (Conditional District) to M-1-CD."
- The action report does not name the applicant, give acreage, or mention Microsoft.

OneMap check of the Ordinance 35-22 PINs (request: same query endpoint, where=cntyname='Catawba' AND parno IN ('374208890323','374208798002','374207698666','374207680515','374206495558','3734206479539','374206389322','374215539807'), outFields=parno,ownname,gisacres,siteadd,legdecfull,sourceref,mapref, f=json): 3 of 8 found. 374207698666 (Microsoft Corporation, 221.01 ac, above); 374206389322 (other owner, not recorded; 11.44 ac; "172 NORTHERN DR NW"; "PT LOT A PLAT 75-24"); 374215539807 (other owner, not recorded; 40.35 ac; THORNBURG DR NE; this is the Nov 7 2022 residential rezoning, see below, not Microsoft). PINs 374208890323, 374208798002, 374207680515, 374206495558 and 3734206479539 do not exist in the current OneMap layer. Inference, not stated in any record: the missing PINs were recombined into 374207698666 under Plat 86-24, consistent with ConoverDev: "The project started as a rezoning to make sure the properties were all zoned the same zoning to further combine them later."

ConoverCAR-2022-11-07, Items 5 and 6, concern "Property located along Thornburg Drive NE (NC Hwy 16). PIN# 374215539807 containing approximately 40.3 +/- acres." rezoned "from City of Conover R-20 (Residential and R-9 (Residential) to City of Conover R-9A-CD (Residential - Conditional District)" (Ordinance 43-22, continued to Dec 5 2022; the dash inside this quote is a hyphen here, a longer dash in the record). Residential; not the Microsoft site. Recorded to rule it out.

ConoverDev, Microsoft Data Center entry (undated page): "The project started as a rezoning to make sure the properties were all zoned the same zoning to further combine them later." "The site encompasses 220 +/- acres and is partially within the flood plain." "This site is located along NC HWY 16 and is located behind the Smithfield development." The page has no parcel number and does not use the name Lyle Creek.

Site address: 1723 N NC 16 HWY is the assessor site address (OneMap siteadd). "1521 N NC 16 Hwy" (listing) does not appear in any record opened; not sourced.

Location confidence: parcel. CountyGIS layer 5 envelope query on the parcel extent returned CITY_NAME "CONOVER", CITY_POLY "CITYLIMIT", Inc_Muni "CONOVER"; a point test at (-81.2035, 35.7340) also returned the CONOVER city-limit polygon. Layer 6 returned a Conover ETJ polygon intersecting the envelope as well.

County sewer record, CountyPacket-2024-12-16 (item "Subject: NCDEQ $8.8M ARPA Grant Acceptance Resolution", "Date: December 16, 2024"): "Staff requests the Board of Commissioners adopt a resolution accepting American Rescue Plan Act Funds from NC Department of Environmental Quality for Microsoft (Project Star) Sewer Line Extension, and authorize the County Manager to execute the Funding Offer and Acceptance for the $8,800,000 grant." Background: "In November 2022, Catawba County was awarded $8,800,000 in American Rescue Plan Act (ARPA) funds, through NC Dept. of Environmental Quality (NCDEQ). Catawba County chose to allocate those funds towards extension of sanitary sewer service to the Microsoft Project Star site." and "The sanitary sewer line is currently under construction by the City of Hickory." Resolution title: "RESOLUTION TO ACCEPT STATE AWARDED AMERICAN RESCUE FUNDS FROM NC DEPARTMENT OF ENIVRONMENTAL QUALITY FOR MICROSOFT PROJECT SEWER LINE EXTENSION" (spelling as in record). The packet's CIP table lists "Project Star Sewer Line 8,800,000". No parcel, road, address or municipality is given for the sewer line in the packet, and the packet's only survey drawing belongs to an unrelated rezoning at 6218 and 6238 S. NC 16 Business Highway (not Microsoft). CountyRecap-2024-12-16 confirms the item under "Consent Agenda" with the same request wording. Project Star is therefore not attributed to either site in this log.

Leads not usable as sources: baxtel.com ("Project Agate", "1521 N NC 16 Hwy"); cleanview.co "Microsoft Lyle Creek (CLT04)"; datacentermap; WFAE and WSOC reports; Microsoft's Economic Impact FY26Q4 PDF (not opened).

Not found: Conover 2023 Council Action Reports (the Archive Center lists reports for 2022 only; no category for council minutes or planning board minutes was exposed); the Ordinance 35-22 text or staff report (applicant name, acreage); Conover Planning Board 2022 minutes; any annexation ordinance; any DEQ record.

## 3. Proposed CSV fields for each site

Row 1

- site_id: microsoft_boyd_farms
- location_as_given: "off Zeb Haynes Road in Maiden, North Carolina" (MS-Boyd); assessor site address 1250 OLD MAIDEN RD (OneMap siteadd, PIN 363707699340)
- location_confidence: parcel
- geometry_used: NC OneMap parcels PARNO 363707699340 (296.02 gisacres), plus adjoining PARNO 363711762766 (0.85) and 363711669790 (2.64), all ownname MICROSOFT CORPORATION, Catawba; outSR 4326; cross-checked to Catawba County Basemap FeatureServer layer 2 PIN (CALCAC 296.02, 0.85, 2.64)
- notes: Maiden Town Council Res. #06-2024 (2023-10-10, intent) and Res. #08-2024 (2023-11-14, order) closed Old Maiden Road as the "primary entrance for the Microsoft project" (MaidenMin-2023-11-14). Construction began 2024-04-01 (MS-Boyd). Parcel intersects Maiden city limit and ETJ polygons (CountyGIS layer 5 and 6). Deed Book/Page 3829/1469, Plat 86-21 (OneMap sourceref, mapref). 1260 Old Maiden Rd is a listing address, not sourced.

Row 2

- site_id: microsoft_lyle_creek
- location_as_given: "along NC HWY 16 ... behind the Smithfield development", "220 +/- acres" (ConoverDev); "near Highway 16 in Catawba County" (MS-Lyle); assessor site address 1723 N NC 16 HWY (OneMap siteadd, PIN 374207698666)
- location_confidence: parcel
- geometry_used: NC OneMap parcels PARNO 374207698666 (221.01 gisacres), ownname MICROSOFT CORPORATION, Catawba; outSR 4326; cross-checked to Catawba County Basemap FeatureServer layer 2 PIN (CALCAC 221.01)
- notes: PIN 374207698666 named in Conover Council Action Report 2022-10-03, Ordinance 35-22, rezoning to M-1-CD with PINs 374208890323, 374208798002, 374207680515, 374206495558 and portions of 3734206479539 and 374206389322 (the first four and 3734206479539 no longer exist in OneMap; recombination is inferred, not recorded). Construction began March 2024 (MS-Lyle). Parcel inside Conover city limit polygon (CountyGIS layer 5). Deed Book/Page 3829/1464, Plat 86-24. 1521 N NC 16 Hwy is a listing address, not sourced. "Project Star" sewer (county, $8.8M ARPA) is not attributed to a site in any record opened.

## 4. Blocked URLs

- https://gis.catawbacountync.gov/arcgis/rest/services?f=pjson : HTTP 404 Not Found (REST directory lives on arcgis2.catawbacountync.gov instead)
- https://gis.catawbacountync.gov/server/rest/services?f=pjson : HTTP 404
- https://arcgis2.catawbacountync.gov/arcgis/rest/services/Temp/NewDepartmentalSites/FeatureServer/3?f=pjson : HTTP 200 with JSON error 404 "Service not found" (stale search-engine URL)
- https://arcgis2.catawbacountync.gov/arcgis/rest/services/iasWorld?f=pjson : JSON error 499 "Token Required" (assessment attributes not public via REST)
- https://www.catawbacountync.gov/site/assets/files/2297/combined_12_16_24_agenda.pdf : HTTP 404 (guessed filename)
- https://www.catawbacountync.gov/site/assets/files/2297/combined_12_16_24_agenda_-_compressed.pdf : HTTP 404 on live site (retrieved instead from Wayback 20250122080828, see above)
- https://www.catawbacountync.gov/site/assets/files/2298/11_09_22_special_meeting_minutes.pdf : HTTP 404 live; Wayback id_ fetch at 20221208123622 also 404 (not captured)
- https://www.catawbacountync.gov/site/assets/files/2297/11_09_22-notice_of_special_meeting.pdf : HTTP 404 live; Wayback 404
- https://www.catawbacountync.gov/site/assets/files/2298/11_21_22_minutes.pdf : HTTP 404 live; Wayback 404
- https://www.catawbacountync.gov/site/assets/files/2297/combined_11_21_22_agenda.pdf : Wayback 404 (live not tried)
- https://www.catawbacountync.gov/site/assets/files/2297/combined_11_07_22_agenda.pdf : Wayback 404 (live not tried)
- https://www.catawbacountync.gov/site/assets/files/2298/11_07_22_minutes.pdf : Wayback 404 (live not tried)
- https://catawbacountync.gov/site/assets/files/2298/2024_12_16_minutes.pdf and 7 other guessed county filenames : HTTP 404
- https://hickorync.gov/node/942 and https://www.hickorync.gov/node/942 : HTTP 404 (City of Hickory posting of the Nov 2022 joint release)
- https://www.catawbaedc.org/news/microsoft-announcement : HTTP 200 but script-rendered (Wix); plain fetch did not expose the release text; EDC is a lead host in any case
- https://www.maidennc.gov/ : DNS ENOTFOUND (town site is maidennc.com)
- https://cms3.revize.com/revize/maidennc/Document%20Center/Agendas%20and%20Minutes/2023/Minutes/ : HTTP 403 (directory listing)
- https://maidennc.com/10-10-23%20Agenda.pdf : HTTP 200 but image-only PDF, no extractable text (not OCRed)
- https://conovernc.gov/AgendaCenter and https://conovernc.gov/AgendaCenter/Search/?term=Microsoft&CIDs=all : HTTP 200, script-driven, "No results found for Microsoft"; no board categories exposed to a plain fetch
- https://conovernc.gov/Archive.aspx?ADID=116 : HTTP 200 but is the Feb 2022 "Conover Neighbor" newsletter PDF, not minutes
- https://services.nconemap.gov/secure/rest/services/NC1Map_Boundaries (FeatureServer and MapServer) : HTTP 200 but only layer is "Voting Precincts"; no municipal boundary layer (used CountyGIS Cities layer instead)
- https://starw1.ncuc.gov/NCUC/page/Dockets/portal.aspx : HTTP 403 (NCUC, recorded and skipped per instructions)
- https://www.catawbacountync.gov/news/microsoft-to-invest-1-billion-in-technology-facilities-in-catawba-county/ : HTTP 200 but resolves to the news index, not the article (correct slug is .../microsoft-to-invest-1b-...)
- https://catawbacountync.gov/county-government/board-of-commissioners/agendas-minutes/ : HTTP 200 but lists only the last 12 months (late 2025 to Nov 2026); older packets reachable only via Wayback snapshots

## 5. Queries run and queries not run

Web searches run (19 of about 35 budgeted), exact text:

1. nconemap.gov NC Parcels feature service REST FeatureServer parno ownname
2. Catawba County NC GIS arcgis rest services parcels
3. Catawba County Board of Commissioners December 16 2024 agenda "Microsoft" "Project Star" sewer line extension
4. Town of Maiden council minutes November 14 2023 Microsoft road closed primary entrance
5. City of Conover council minutes rezoning Microsoft NC 16 Smithfield 220 acres data center
6. site:cms3.revize.com maidennc minutes 2023 Microsoft
7. site:catawbacountync.gov agenda Microsoft "Boyd Farms" OR "Lyle Creek" OR "Project Star"
8. Catawba County commissioners November 2022 joint public hearing Microsoft economic development incentive 687 acres agenda packet Maiden Conover Hickory
9. site:catawbacountync.gov "12_16_24" agenda
10. Maiden NC town council minutes 2023 2024 agendas revize maidennc
11. conovernc.gov city council minutes 2022 rezoning "NC Hwy 16" acres public hearing planning board
12. NC DEQ Division of Air Quality permit Microsoft Corporation Catawba County Maiden OR Conover data center generators facility
13. NC DEQ erosion sedimentation control OR 401 certification "Boyd Farms" OR "Lyle Creek" Microsoft Catawba County
14. site:deq.nc.gov Microsoft Catawba County Maiden OR Conover permit
15. Maiden NC "Zeb Haynes" road closure 2023 Microsoft resolution town council petition
16. "Microsoft" Catawba County "Zeb Haynes" OR "NC 16" OR "Old Maiden" erosion control plan OR stormwater permit OR air permit site:ncdenr.org OR site:deq.nc.gov OR site:edocs.deq.nc.gov
17. "Town of Maiden" North Carolina official website town council agendas minutes
18. "Microsoft" Conover OR Maiden Catawba County 401 water quality certification OR "nationwide permit" OR "Army Corps" data center Lyle Creek 2023 2024 edocs.deq.nc.gov
19. site:catawbacountync.gov "11_09_22" OR "11_21_22" OR "november 9, 2022" minutes commissioners Microsoft special meeting

DEQ search outcome (F): searches 12, 13, 14, 16 and 18 returned no DAQ permit, erosion control approval or 401 certification naming Microsoft in Catawba County. Search 16 surfaced the county's own statement that Catawba County administers a local erosion and sedimentation control program (lead: the county ePermits portal, not opened). The "Lyle Creek" hits on deq.nc.gov are stream mitigation project files unrelated to Microsoft.

Pages opened (WebFetch, 19) and REST or file requests (curl, about 70, each listed by host above or in sections 1 and 2): NC OneMap services root, NC1Map_Parcels layer 1 schema and 3 queries, NC1Map_Boundaries; arcgis2.catawbacountync.gov root, 4 folders, 3 service layer lists, parcels schema, 2 parcel queries, 7 Cities/ETJ queries; county recap, agendas-minutes index, joint statement, icymi page, 2 news URLs, Dec 16 2024 packet via Wayback, 3 Wayback snapshot pages, Wayback availability API (4 calls), 14 guessed or archived county PDF filenames; maidennc.com home and agenda_and_minutes index, 9 Maiden agenda or minutes PDFs; conovernc.gov Developments, Agenda Center (2), Archive.aspx index, Planning Board page, Agendas-Action-Reports page, 15 Council Action Report PDFs (ADID 172 to 186), Archive ADID 116; MS-Boyd, MS-Lyle; hickorync.gov node 942 (2), catawbaedc.org release; starw1.ncuc.gov HEAD.

Stopped for budget: no. All approaches A to G were attempted; D and E reached the minutes and action reports; C reached the Dec 2024 packet but not the Nov 2022 records (not available live or in Wayback); F and G yielded nothing openable.

Queries not run (left for a later pass):

- NC DAQ facility and permit database (IBEAM / xapps.ncdenr.org) direct search for "Microsoft" in Catawba County.
- NC DEQ Laserfiche (edocs.deq.nc.gov) DWR 401 search for "Microsoft" or "Lyle Creek" in Catawba County.
- Army Corps of Engineers Wilmington District permit search (Nationwide or Individual permits, Catawba County, 2023 to 2025).
- Catawba County ePermits public portal search for Erosion Control Large Site Permits on PINs 363707699340 and 374207698666.
- Catawba County Register of Deeds: Plat Book 86 pages 21 and 24, Deed Book 3829 pages 1464 to 1474, Deed Book 3980 pages 865 to 870 (would give recording dates and the recombination history).
- City of Hickory council minutes Nov 2022 (joint public hearing on Microsoft incentives; Hickory's own posting is 404).
- Conover Planning Board minutes Sept 2022 (recommendation on the NC Hwy 16 rezoning) and the Ordinance 35-22 staff report or application (applicant, acreage).
- OCR of the Maiden Oct 10 2023 agenda PDF for the Resolution #06-2024 text (street name and legal description).
- Maiden Town Council minutes March to September 2024 for any utility, annexation or encroachment agreement naming parcels.
- NCUC docket full-text search (host returns 403 to automated fetch; would need a manual browser session).
- Duke Energy Carolinas filings naming the Maiden or Conover Microsoft loads.
- Catawba County Property Development Corporation minutes (news lead: approval of the NCDataCampus sale at the Nov 2022 meeting; not a Microsoft parcel question but adjacent to the Conover site).
