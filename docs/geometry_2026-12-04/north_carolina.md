# Parcel geometry fetch, North Carolina sites, run 2026-12-04

Scope: every row in data/sites.csv with state NC and analyzable yes. The CSV holds 17 such rows (the brief said 18; the 54-row file has 28 NC rows, 17 analyzable and 11 not). Parcel polygons were fetched for 15 of the 17. Nothing was saved for tarboro_netzero and ironspur_forsyth; the reasons are in their sections below.

Source: NC OneMap statewide parcels, ArcGIS FeatureServer layer 1 "Parcels (polys)", https://services.nconemap.gov/secure/rest/services/NC1Map_Parcels/FeatureServer/1 (maxRecordCount 5000, supports pagination, statistics and returnIdsOnly). Terms: https://www.nconemap.gov/pages/terms (free and unrestricted use policy, read 2026-12-02). Every query used f=geojson, outSR=4326, User-Agent research-client/1.0 and outFields limited to parno, altparno, cntyname, cntyfips, gisacres, siteadd, parusedesc, legdecfull, revisedate (discovery queries also pulled objectid). No owner or mailing-address field was requested or stored. One frontage check used the NCDOT public service NCDOT_StateMaintainedRoadsER (services.arcgis.com, org NuWFvHYDMVmmxMeM), see tarboro_netzero.

Outputs: data/raw/parcels/nc/<site_id>.geojson (one FeatureCollection per site, EPSG:4326, one feature per parcel polygon, the nine requested fields plus site_id), data/raw/parcels/nc/fetch_log.json (per site: query URL, timestamp, HTTP status, bytes, parcel count, gisacres per parcel, match rule, acreage check, duplicates handled), and data/raw/parcels/nc/candidates/ (two parcels that were NOT accepted, saved for review with an explicit candidate_status field; see Compass and Tarboro). All of data/raw/ is ignored by the repo .gitignore (**/data/raw/).

Acreage check: gisacres is summed once per distinct parno (a parcel stored as several polygons repeats its total on each feature) and compared with the acreage in location_as_given. Geometry area in EPSG:2264 is logged as a cross-check. Differences over 10 percent are flagged. Two sites are flagged: ecotip_chatham (290.06 vs "over 400") and compass_statesville (9.96 vs 350).

Conventions: parno values are quoted exactly as the service returns them. Where a county parcel number had to be reformatted to hit parno, the transformation is stated. "Record" means the text in location_as_given. No parcel was taken from a geocoded point; every parcel below came back from an attribute query (or, for Richmond, an acreage window plus a shared-boundary test).

## How each county formats parno

Learned from four sample parcels per county (resultRecordCount=4) and the matches below.

| County | parno format | altparno | Example |
|---|---|---|---|
| Richmond | 12-digit PIN, no separators | empty | 738900312008 |
| Vance | county map-block form with a space | same as parno | 0414 01005 |
| Wake | 10-digit PIN | 7-digit REID | 0619473680 / 0282635 |
| Edgecombe | PIN with dashes NNNN-NN-NNNN | PIN without dashes | 4718-77-6868 / 4718776868 |
| Chatham | 7-digit parcel number, zero padded | 12-digit PIN | 0096338 / 968800724970 |
| Rockingham | 12-digit PIN | county parcel ID (5 or 6 digits, sometimes a letter suffix) | 790600970364 / 186266Z1 |
| Forsyth | PIN with dashes and ".00" suffix | PIN without dashes | 6808-68-7023.00 / 6808687023 |
| Stokes | 10-digit PIN, no dashes | 12-digit PIN | 6964918321 / 696400918321 |
| Catawba | 12-digit PIN | empty | 363707699340 |
| Cherokee | 15-digit PIN | empty | 553501197101000 |
| Mecklenburg | 8 digits, the county's NNN-NNN-NN tax parcel number without dashes | null | 05113202 |
| Iredell | 10-digit PIN with ".000" suffix | county account code or empty | 4713295198.000 / 1408M00000B041 |
| Rowan | "NNN NNN" with a space (county writes NNN-NNN or NNN NNN) | empty | 603 112 |

Richmond County is the exception for attributes: siteadd, legdecfull and altparno are empty for all 32,625 Richmond parcels (checked with returnCountOnly on siteadd <> '', legdecfull <> '' and altparno <> ''; all three counts are 0). Only parno, gisacres and geometry are usable there.

## Sites with geometry saved

### amazon_richmond (Richmond)

Parcels fetched: 3. 738900312008 (651.472 gisacres), 738900526178 (25.16), 738900618902 (25.12). File data/raw/parcels/nc/amazon_richmond.geojson.

Acreage check: record 646.866 + 25 + 25 = 696.866; fetched 701.752 (0.70 percent over); main parcel 651.472 vs 646.866 is 0.71 percent over. Not flagged.

Match evidence: the record-based searches returned nothing, because Richmond attributes are blank (legdecfull LIKE '%822%': 0 features; UPPER(siteadd) LIKE '%ENERGY WAY%': 0 features). The acreage window gisacres >= 600 AND gisacres <= 700 returned six parcels: 743500796491 (677.01), 744200910929 (679.321), 738900312008 (651.472), 743600716899 (677.87), 745600148361 (612.31), 842200175930 (603.573). Each candidate's envelope was then queried for parcels of 15 to 35 gisacres and a 2 m shared-boundary test was run with shapely. Only 738900312008 touches exactly two parcels of about 25 acres (25.16 and 25.12), which is the record's description (main parcel plus two adjacent parcels of approximately 25 acres each). The others touch one 20.33 ac parcel, one 24.98 ac parcel, none, two of 29.8 and 30.3 ac, and five of 26.6 to 32.6 ac respectively. 738900312008 is also the candidate closest in area to 646.866. Centroid about 34.8304 N, 79.7226 W.

Unresolved: this is an attribute-free match (acreage plus adjacency). It should be confirmed against the Plat Slide 822-N drawing or the county packet survey when one is read. No PIN for Energy Way Industrial Park is in the record.

### natelli_vance (Vance)

Parcels fetched: 1. 0414 01005 (40.568 gisacres), siteadd HWY 158 BUS, parusedesc CLASS: RURAL - VAC.

Acreage check: record 40.00; fetched 40.568 (1.42 percent over). Not flagged.

Match evidence: parno exact, where cntyname='Vance' AND parno='0414 01005'. altparno exact also returns it. The LIKE query parno LIKE '%0414%01005%' returns a second parcel, 0414A01005 (0.60 ac, 261 Weybossett Rd), which is a different parcel and was not taken.

### newhill_apex (Wake)

Parcels fetched: 4. 0619473680 (26.532, 4232 SHEARON HARRIS RD), 0619474182 (1.498, 4300 SHEARON HARRIS RD), 0619368876 (11.915, 4308 SHEARON HARRIS RD), 0619268591 (147.597, 0 SHEARON HARRIS RD, legdecfull BOLLING & LICK BRANCH LD).

Acreage check: record 189.92; fetched 187.542 (1.25 percent under). Not flagged.

Match evidence: UPPER(siteadd) LIKE '%SHEARON HARRIS%' in Wake returned 13 parcels. 4232, 4300 and 4308 each matched exactly one parcel (39.945 ac together). Seven parcels carry the address 0 SHEARON HARRIS RD (147.597, 250.168, 0.671, 6.907, 44.601, 0.137 and 65.092 ac). The record total of 189.92 leaves about 150 ac for the "0" address; only 0619268591 at 147.597 fits, and no combination of the smaller ones comes close (the five smaller sum to 117.4; the 250 ac parcel is the CP&L tract). A shared-boundary test on the four fetched polygons shows every one touches the other three.

### ecotip_chatham (Chatham), flagged

Parcels fetched: 9. 0091175 (74.566, Pea Ridge Rd, LOT 2), 0005814 (11.740, LOT 3), 0096331 (17.793, LOT 4), 0096338 (27.853, LOT 5), 0096332 (27.796, LOT 6), 0096333 (28.126, LOT 7), 0096334 (15.531, Old US 1, LOT 8), 0096335 (55.728, Old US 1, LOT 9), 0005321 (30.927, Pea Ridge Rd, TRACT #2 - Remainder).

Acreage check: record "over 400 acres"; fetched 290.058 (27.5 percent under 400). Flagged.

Match evidence: the record's nine parcel numbers, zero padded to 7 digits, hit 8 of 9 by parno exact (where parno IN ('0005814','0096331','0096338','0096332','0096333','0096334','0096335','0005321')). Unpadded numbers and altparno return nothing. The ninth number is printed two ways in the record (911755 in the notice, 911775 in the addendum); neither exists. parno LIKE '%91175%' returns exactly one Chatham parcel, 0091175 (LOT 2 of the same plat, altparno 968800605339, same 9688 PIN sheet), and the shared-boundary test shows it adjoins LOT 3, 4, 7 and 8. It was accepted on that basis: both printed forms are the 5-digit number 91175 with one digit doubled. This is a LIKE-on-digits match, not an exact one.

Unresolved: the nine parcels total 290 acres, not "over 400". Either the record's acreage includes land outside the nine listed numbers, or a parcel has since been recombined. Other large Pea Ridge Rd and Old US 1 parcels exist nearby (for example 0005215 TRACT 1 at 174.29 ac and 0088010 TRACT 1 at 125.63 ac) but none is named in the record and none was taken.

### enovum_nc1_madison (Rockingham)

Parcels fetched: 1. 790600970364 (94.53 gisacres), siteadd 805 ISLAND DR, parusedesc MANUFACTURING BLDG, legdecfull "I/O 96.35 AC ENOVUM DATAU CENTERS SURVEY 3-24-2025", altparno 186266Z1.

Acreage check: record 96.55; gisacres 94.53 (2.09 percent under). Not flagged. The polygon area in EPSG:2264 is 96.56 ac, which matches the record and the legal description's 96.35 ac more closely than the county's gisacres figure does.

Match evidence: the record's Parcel ID 169992 is not in parno or altparno (where parno='169992' and altparno='169992' each return 0). parno LIKE '%169992%' OR altparno LIKE '%169992%' returns one parcel, 891700169992, a 1.42 ac Stone Rd manufactured-home lot whose PIN happens to end in those digits; rejected. UPPER(siteadd) LIKE '%805 ISLAND%' returned 0 because Rockingham stores two spaces between number and street. UPPER(siteadd) LIKE '%ISLAND DR%' returned 75 parcels; exactly one is 805 ISLAND DR with a manufacturing use and the Enovum survey in its legal description. An adjoining 3.11 ac PUBLIC UTILITY parcel also carries the address 805 ISLAND DR (parno 790608896015, altparno 169993, "3.11 AC INT ISLAND/NC704"); it is not named in the record and was not saved. The consecutive altparno (169993) suggests the record's 169992 was the parent parcel before the 3-24-2025 survey; that is an inference, not a record.

### project_delta_stokes (Stokes)

Parcels fetched: 4. 6964918321 (1043.903, 0 US HWY 311 & TUTTLE RD), 6973490574 (3.508, 1203 TUTTLE RD), 6973767124 (252.060, 0 OFF US 311 HWY), 6973734188 (528.612, 1290 COON JOYCE RD).

Acreage check: record 1,848.74; fetched 1,828.083 (1.12 percent under). Not flagged.

Match evidence: parno exact after removing the dashes from the record's PINs (6964-91-8321 is stored as 6964918321). The dashed form and altparno return nothing. This file is the largest (417 KB) because of the two large irregular tracts.

### microsoft_boyd_farms (Catawba)

Parcels fetched: 3. 363707699340 (296.02, 1250 OLD MAIDEN RD), 363711762766 (0.85, 1360 ZEB HAYNES RD), 363711669790 (2.64, 1370 ZEB HAYNES RD).

Acreage check: geometry_used gives 296.02 + 0.85 + 2.64 = 299.51; fetched 299.51 (0.00 percent). Not flagged.

Match evidence: parno exact, as established in docs/site_search_2026-12-03/catawba_parcels.md.

### microsoft_lyle_creek (Catawba)

Parcels fetched: 1. 374207698666 (221.01, 1723 N NC 16 HWY).

Acreage check: record 221.01; fetched 221.01. Not flagged.

Match evidence: parno exact.

### core_scientific_marble (Cherokee)

Parcels fetched: 1 parcel stored as 2 polygons. 553501197101000 (gisacres 69.8 on both features), siteadd 155 PALMER LN, parusedesc Improved, legdecfull "FR AMERICAN PROPERTY ACQUISITIONS I LLC 1594/105". The two polygons do not overlap (3.70 and 66.07 ac in EPSG:2264, 69.77 together), so both were kept; gisacres is counted once.

Acreage check: record 70; fetched 69.8 (0.29 percent under). Not flagged.

Match evidence: UPPER(siteadd) LIKE '%PALMER%' in Cherokee returned 16 features (Palmer Ln and Palmer St); exactly one parno carries 155 PALMER LN.

### powerhouse_charlotte (Mecklenburg)

Parcels fetched: 3. 05113202 (68.570, 10800 UNIVERSITY CITY BV UNINC NC, OFFICE), 05142102 (41.021, 11220 UNIVERSITY CITY BV UNINC NC, OFFICE), 05142111 (13.077, no siteadd, OFFICE).

Acreage check: record 123.80; fetched 122.668 (0.91 percent under). Not flagged. Note the record counts only "a portion of 051-421-02"; the whole 41.02 ac parcel is saved.

Match evidence: parno exact after removing dashes (051-132-02 is stored as 05113202). The dashed form returns nothing. Two of the five record numbers, 051-132-01 and 051-132-04, do not exist in the service: parno LIKE '051132%' returns only 05113202, 05113206 (0.60 ac rail) and 05113207 (0.11 ac rail), and parno LIKE '051421%' returns 05142101 to 05142105, 05142107, 05142111 and 05142112 but no 01 or 04 in the 132 block. The service returned 05113202 three times with identical geometry (objectids 36029735, 36029736, 36029737); two were dropped as duplicates, and the kept feature was given the siteadd value that one of its identical twins carried.

Unresolved: whether 051-132-01 and 051-132-04 were recombined into 05113202 is not stated anywhere; the total acreage (122.67 vs 123.80) is consistent with that but does not prove it.

### compass_statesville (Iredell), flagged

Parcels fetched: 6. 4713295198.000 (4.775, 3008 HICKORY HWY), 4713390218.000 (0.858, HICKORY HWY), 4714348407.000 (0.041, PUREBRED DR), 4714445207.000 (2.348, STAMEY FARM RD), 4714445418.000 (1.120, STAMEY FARM RD), 4714532608.000 (0.818, 259 STAMEY FARM RD). All INDUSTRIAL, all with legdecfull "STAMEY LAND CO PB87-34 ... ANNEX PB87-118".

Acreage check: record 350; fetched 9.96 (97 percent under). Flagged.

Match evidence: parno exact after removing dashes and appending ".000" (4713-29-5198 is stored as 4713295198.000). Dashed and plain forms return nothing. Two of the eight record PINs do not exist in the service under parno or altparno in any form: 4714-23-3766 and 4714-31-8718 (the record says "a portion of" the latter). parno LIKE '471423%' returns 4714231865.000 (0.81 ac) and 4714233792.000 (5.84 ac, 189 PUREBRED DR, PARCEL3); parno LIKE '471431%' returns only 4714317977.000.

Unresolved: the acreage lives in the missing PINs. 4714317977.000 (313.165 gisacres, 255 STAMEY FARM RD, INDUSTRIAL, legdecfull "STAMEY LAND CO PB87-34 PARCEL4 ANNEX PB87-118", altparno 1408M00000B040) sits in the same PIN cell (4714-31) and the same plat as the record's "portion of 4714-31-8718", and 9.96 + 313.165 = 323.1 is close to the record's 350. It is not one of the eight listed PINs, so it was NOT accepted. It is saved for review at data/raw/parcels/nc/candidates/compass_statesville_candidate_4714317977.geojson with candidate_status NOT ACCEPTED. Iredell PINs are coordinate based, so a split or recombination moves the PIN; the county's rezoning map or the recorded plat is needed to confirm.

### tract_mooresville (Iredell)

Parcels fetched: 4. 4674965019.000 (164.78, PATTERSON FARM RD, EARNHARDT FARMS), 4674783311.000 (25.603, PATTERSON FARM RD), 4674663977.000 (154.11, 148 PATTERSON FARM RD), 4684250452.000 (53.84, 338 RUSTIC RD).

Acreage check: record 399.25 (staff table); fetched 398.333 (0.23 percent under). Not flagged.

Match evidence: parno exact after appending ".000". The plain 10-digit form returns nothing.

### digitalrealty_moores_chapel (Mecklenburg)

Parcels fetched: 1. 05316101 (154.923, MOORES CHAPEL RD UNINC NC, INDUSTRIAL).

Acreage check: record 156.231; fetched 154.923 (0.84 percent under). Not flagged.

Match evidence: parno exact after removing dashes (053-161-01 is stored as 05316101).

### edged_long_ferry_rowan (Rowan)

Parcels fetched: 7. 603 112 (81.91, 0 LONG FERRY, TR4 82.50AC), 603 113 (22.90, TR4A 23.40AC), 603 114 (53.25, 0 KERN CARLTON, 53.12AC PT TR 1), 603 116 (89.19, TR3 89.77AC), 603 118 (110.39, TR2 112.27AC), 603 045 (21.82, TR3A 22.51AC), 603 061 (0.80, 1985 LONG FERRY, .89AC).

Acreage check: the record gives no acreage, so no check against location_as_given. The deed acreages in legdecfull sum to 384.46; gisacres sum to 380.26 (1.1 percent under the deed total). Not flagged.

Match evidence: parno exact after replacing the record's dash with a space (603-112 is stored as "603 112"). The dashed form returns nothing.

### flexential_salisbury (Rowan)

Parcels fetched: 3. 407 115 (50.45, 1477 HENDERSON GROVE CHURCH, 50.96AC), 407 014 (20.77, 1475 HENDERSON GROVE CHURCH, 21.94AC), 407 015 (23.59, 0 PEACH ORCHARD, 24.50AC TOTAL).

Acreage check: record 95.57; fetched 94.81 (0.80 percent under). Not flagged.

Match evidence: parno exact; the record's "407 115" form is already OneMap's format.

## Sites with nothing saved

### tarboro_netzero (Edgecombe)

Record: south side of Anaconda Road, between McNair Road and Western Boulevard, approximately 52.185 acres within the HI district. Acceptance rule: within 5 percent of 52.185 ac (49.58 to 54.79) and fronting Anaconda Rd.

Queries: UPPER(siteadd) LIKE '%ANACONDA%' returned 46 parcels; none is within the acreage window (the nearest are 100, 40.42, 40, 29.45, 29.42, 28.5, 26.03 and 21.22 ac). UPPER(legdecfull) LIKE '%ANACONDA%' AND gisacres > 20 returned three (40, 28.5, 29.45 ac). gisacres >= 49.58 AND gisacres <= 54.79 county wide returned 136 parcels; of these, two are near the named roads: 4729-32-7804 (50.65 ac, WESTERN BLVD, municipal Indian Lake Park, exempt) and 4718-77-6868 (52.18 ac, OFF MCNAIR RD, SPAIN LD, Agricultural Land Use-Valued). UPPER(siteadd) LIKE '%MCNAIR%' or '%WESTERN BLVD%' or '%WESTERN BV%' returned 149 parcels; the only ones between 40 and 65 ac are the two above plus 42, 43.87 and 59.5 ac McNair Rd farms.

Frontage test on 4718-77-6868: all parcels in its buffered envelope were fetched (30 features) and the shared-boundary test shows it is fully enclosed by other parcels (0 percent of its boundary is unshared), touching 3005 ANACONDA RD (sheriff's department, 26.03 ac), 2901 ANACONDA RD (Masonite, 40 ac) and 2801 ANACONDA RD (Fairview Ld, 100 ac) on its north side and McNair Rd and Washburn Ln parcels on the south and west. The NCDOT State Maintained Roads layer (query within the candidate's envelope, 3 road features) puts the parcel 217 m from the Anaconda Rd centerline (SR-1212) and 177 m from McNair Rd (SR-1207), with no part of its boundary within 15 m of either road. So the acreage matches to 0.005 ac but the parcel has no Anaconda Rd frontage and the assessor calls it OFF MCNAIR RD. It fails the rule and was NOT accepted. It is saved for review at data/raw/parcels/nc/candidates/tarboro_netzero_candidate_4718-77-6868.geojson with candidate_status NOT ACCEPTED.

Unresolved: the 52.185 ac figure may describe a portion of a larger Anaconda Rd parcel (the 100 ac 2801 ANACONDA RD industrial tract or the 40 ac Masonite tract are both on the south side per the shared-boundary geometry, but that is not established here) or the landlocked SPAIN LD parcel described loosely. The Aug 18, 2025 packet site plan, not yet read, should settle it. No geometry saved.

### ironspur_forsyth (Forsyth)

Record: northwestern side of Bethania-Rural Hall Road, north of Tobaccoville Road, at the terminus of Glade Street; no PIN and no acreage in the record. Queries: UPPER(siteadd) LIKE '%BETHANIA%RURAL HALL%' returned 242 parcels and UPPER(siteadd) LIKE '%GLADE ST%' returned 45. Without an acreage or PIN there is no test that can single out parcels, so nothing was saved. The docket F-1669 map or staff report is needed first.

## Blocked

No URL returned HTTP 403 or an interstitial in this run. All 134 logged requests to services.nconemap.gov and the two to services.arcgis.com returned HTTP 200 with JSON. One transient failure: at about 12:25 local time one request failed with a DNS resolution error (nodename nor servname provided) before any response; a retry about a minute later succeeded, and the helper now retries connection errors three times. This was not a block.

## County feature counts and sampling support

returnCountOnly=true works with f=geojson (the count comes back as properties.count in an empty FeatureCollection) and f=json. returnIdsOnly=true works with f=json and returns the full objectIds array (the Wake and Mecklenburg lists, 435 thousand ids each, came back in one response of about 4.4 MB each). With f=geojson, returnIdsOnly=true does not return an objectIds array (it returns a FeatureCollection wrapper), so use f=json for id sampling. Chatham's cntyfips is stored as "37", not "037"; the other twelve are zero padded 3-digit codes, so filter by cntyname rather than cntyfips. Counts as of 2026-12-04:

| County | cntyname feature count | returnIdsOnly (f=json) | sourceagnt | cntyfips |
|---|---|---|---|---|
| Richmond | 32,625 | works, 32,625 ids | Richmond County GIS | 153 |
| Vance | 26,547 | works, 26,547 ids | Vance County Assessor | 181 |
| Wake | 435,379 | works, 435,379 ids | Wake County Assessor | 183 |
| Edgecombe | 31,591 | works, 31,591 ids | Edgecombe County Tax Assessor | 065 |
| Chatham | 49,616 | works, 49,616 ids | Chatham County Assessor | 37 |
| Rockingham | 56,446 | works, 56,446 ids | Rockingham County Assessor | 157 |
| Forsyth | 166,755 | works, 166,755 ids | Forsyth County Assessor | 067 |
| Stokes | 31,982 | works, 31,982 ids | Stokes County Assessor | 169 |
| Catawba | 93,505 | works, 93,505 ids | Catawba County Assessor | 035 |
| Cherokee | 35,669 | works, 35,669 ids | Cherokee County Assessor | 039 |
| Mecklenburg | 442,290 | works, 442,290 ids | Mecklenburg County Assessor | 119 |
| Iredell | 109,254 | works, 109,254 ids | Iredell County Assessor | 097 |
| Rowan | 83,292 | works, 83,292 ids | Rowan County Assessor | 159 |

Count query form: .../query?where=cntyname='Wake'&returnCountOnly=true&f=json. Ids query form: .../query?where=cntyname='Wake'&returnIdsOnly=true&f=json. For sampling, draw objectids from the ids list and fetch with where=objectid IN (...) in batches under the 5000 maxRecordCount. Note that some parcels appear as several features with the same parno (seen in Mecklenburg, Cherokee and Rockingham), so sample on distinct parno if parcels rather than polygons are the unit.

## Summary

Sites with geometry: 15 of 17 (amazon_richmond, natelli_vance, newhill_apex, ecotip_chatham, enovum_nc1_madison, project_delta_stokes, microsoft_boyd_farms, microsoft_lyle_creek, core_scientific_marble, powerhouse_charlotte, compass_statesville, tract_mooresville, digitalrealty_moores_chapel, edged_long_ferry_rowan, flexential_salisbury), 51 polygons for 50 distinct parcels.

Sites without geometry: tarboro_netzero (no parcel within 5 percent of 52.185 ac has Anaconda Rd frontage; the one acreage match is landlocked 217 m from the road) and ironspur_forsyth (record has no PIN and no acreage).

Acreage flags over 10 percent: ecotip_chatham (290.06 vs over 400) and compass_statesville (9.96 vs 350, the acreage sits in two PINs that no longer exist in the service). Missing record PINs with no match in any form: Mecklenburg 051-132-01 and 051-132-04; Iredell 4714-23-3766 and 4714-31-8718; Chatham 911755/911775 (resolved to 0091175 by LIKE); Rockingham parcel ID 169992 (resolved by address to 790600970364).

Bytes downloaded: 17,010,863 (17.0 MB) across 134 logged query requests plus two metadata fetches, of which 14.4 MB is the thirteen returnIdsOnly lists, 0.9 MB the Richmond candidate and neighbor geometry, and 0.56 MB the final per-site fetch (the fetch was run twice, both runs counted). Saved to the project: 15 site files (0.57 MB, the Stokes file is 417 KB), fetch_log.json, and two candidate files. Scripts and raw query logs are in the session scratchpad (scratchpad_nc: onemap.py, probe_counties.py, discover.py, discover2.py, discover3.py, tarboro_frontage.py, fetch_sites.py, save_candidates.py, site_config.json, url_log.jsonl).
