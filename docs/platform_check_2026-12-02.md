# Platform and imagery fact check, 2026-12-02

Pages were opened by an automated web check run for this project on 2026-12-02. Each fact carries the URL and a short quote from the page. "Partly" means the page supports only part of the statement; "not verified" means no page that opened states it.

## 1. Google Earth Engine, noncommercial use: verified

- https://earthengine.google.com/noncommercial/ : "Earth Engine remains free of charge for certain use cases, as defined below." Eligible categories include "Academic or educational institutions (research or teaching)".
- https://developers.google.com/earth-engine/guides/access : requires "access to a Cloud project that" has the API enabled and is "registered for commercial or noncommercial use"; "All Earth Engine calls" are "routed through a Cloud project"; "If you register a noncommercial project, no billing configuration is required."

## 2. Microsoft Planetary Computer: API and collections verified; signing docs partly

- https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-2-l2a : id "sentinel-2-l2a", title "Sentinel-2 Level-2A", extent from 2015-06-27, open-ended.
- https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-grd : "Sentinel 1 Level-1 Ground Range Detected (GRD)", from 2014-10-10.
- https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc : "Sentinel 1 Radiometrically Terrain Corrected (RTC)", from 2014-10-10.
- https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip : "NAIP: National Agriculture Imagery Program", extent 2010-01-01 to 2025-12-31; "gsd": [0.3, 0.6, 1].
- https://planetarycomputer.microsoft.com/api/stac/v1/collections/landsat-c2-l2 : "Landsat Collection 2 Level-2", from 1982-08-22.
- https://github.com/microsoft/PlanetaryComputer/discussions/347 (May 21, 2024): "The Planetary Computer Hub will be retired on the 6th of June 2024." and "the Planetary Computer Data and APIs will remain available and unchanged."
- https://github.com/microsoft/planetary-computer-sdk-for-python : "This library assists with signing Azure Blob Storage URLs."; "A subcription key is not required for interacting with the service" (sic).
- https://planetarycomputer.microsoft.com/api/sas/v1/token/naip returned a token with "msft:expiry": "2026-12-03T03:22:41Z".
- Not verified: an explicit statement that unsigned asset reads fail (the SAS concepts page rendered no text).

## 3. NAIP years for North Carolina: years verified; 2024 not verified

- https://www.lib.ncsu.edu/gis/naip : 2004 "incomplete statewide, 2 meter resolution"; 2005, 2006, 2008 at 1 m; 2009, 2010, 2012, 2014, 2016 statewide 1 m 4-band; 2018 statewide at 2 feet; "we have not obtained the 2020 NAIP GeoTIFFs for NC".
- https://www.fisheries.noaa.gov/inport/item/70313 : "2022 North Carolina NAIP 4-Band 8 Bit Imagery", "2022-05-28 - 2022-10-15", "60 centimeter GSD product".
- https://www.fisheries.noaa.gov/inport/item/58387 : "2018 North Carolina NAIP Digital Ortho Photo Imagery", "2018-08-26 - 2018-12-22".
- STAC searches (Wake County box and state filter): Earth Search 2020, 40 items (e.g. nc_m_3507924_ne_17_060_20200922, gsd 0.6); 2022, 40 items (gsd 0.6); 2024 and 2025, 0 items. Planetary Computer: 2012, 2014, 2016 items at gsd 1.0; 2018 item nc_m_3607558_nw_18_060_20181222_20190211 at gsd 0.6; 2023 and 2024 with naip:state nc, 0 items; 5 items dated 2025-07-25 at gsd 0.3 (e.g. nc_m_3507924_ne_17_030_20250725).
- Summary: 2004 (partial, 2 m), 2005, 2006, 2008, 2009, 2010, 2012, 2014, 2016 (1 m), 2018, 2020, 2022 (60 cm), 2025 (30 cm). 2024: not verified.

## 4. Sentinel-2 Processing Baseline 04.00: date verified; offset value partly

- https://sentiwiki.copernicus.eu/web/s2-products : "starting with the Processing Baseline (PB) 04.00 (25th January 2022)" L2A values are "shifted by a band-dependent constant: BOA_ADD_OFFSET"; offsets are in product metadata; no numeric value on the page.
- https://sentiwiki.copernicus.eu/web/s2-processing : PB 04.00 "introduced on 25th of January 2022"; "the offset is a negative value."
- https://forum.step.esa.int/t/info-introduction-of-additional-radiometric-offset-in-pb04-00-products/35431 (ESA STEP forum, OPT-MPC S2 Technical Manager, March 25, 2022): "At L2A, RADIO_ADD_OFFSET = -1000". A forum post, not formal documentation, so the value is read from metadata in code rather than hardcoded.

## 5. Sentinel-2 L2A availability: verified

- https://sentinels.copernicus.eu/-/dissemination-of-copernicus-sentinel-2-level-2a-products-worldwide (Dec 17, 2018): L2A available worldwide "as of 13 December" 2018.
- https://sentinels.copernicus.eu/-/sentinel-2-level-2a-product-evolution-on-26-march-2018 : "the operational Level-2A product distribution will start on 26 March 2018" for "the coverage of the Euro-Mediterranean region."
- https://sentinels.copernicus.eu/-/pilot-production-of-sentinel-2-l2a-products-over-europe (Apr 25, 2017): pre-operational L2A over Europe (EEA-39) "from 28 March 2017 onwards".
- https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html : "Sentinel-2 Level 1C products are available globally from 2015 onwards."

## 6. Element 84 Earth Search: verified

- https://earth-search.aws.element84.com/v1 : "Earth Search by Element 84", "A STAC API of public datasets on AWS"; collections include sentinel-2-l2a, sentinel-2-c1-l2a, sentinel-1-grd, naip, landsat-c2-l2, cop-dem-glo-30.
- https://element84.com/earth-search/ : "free-to-use STAC API". Unauthenticated searches succeeded.

## 7. Sentinel-1 revisit: constellation-level verified; eastern US figure not verified

- https://www.esa.int/Our_Activities/Observing_the_Earth/Copernicus/Sentinel-1/Facts_and_figures : "Revisit time: Six days (at the equator) from two-satellite constellation"; "Sentinel-1B on 25 April 2016 (ended in August 2022)"; "Sentinel-1C on 5 December 2024"; "Sentinel-1D on 4 November 2025"; "Sentinel-1A on 3 April 2014 (ended in June 2026)".
- https://sentinels.copernicus.eu/-/sentinel-1c/1d-final-orbital-configuration-achieved (June 24, 2026): "the Sentinel-1 constellation has re-established its nominal six-day interferometric repeat cycle"; "on 29 June, Sentinel-1A operations will be terminated."

## Blocked or unreadable

- https://planetarycomputer.microsoft.com/docs/concepts/sas/ and /dataset/naip : client-side rendered, no text.
- https://www.nconemap.gov/pages/imagery : no text.
- https://sentinel.esa.int/web/sentinel/user-guides/sentinel-2-msi/product-types/level-2a : DNS failure.
- https://inthub.copernicus.eu/news/News00539 : expired certificate, not bypassed.
- https://scihub.copernicus.eu/twiki/do/view/SciHubNews/News00267 : connection refused.
- Four sentinels.copernicus.eu technical-guide URLs: 404.
- https://it.nc.gov/smac-ortho-program-update-oct-7-2025/open : PDF, no readable text.

## Searches run

1. Microsoft Planetary Computer Hub retired 2025 announcement
2. NAIP North Carolina imagery years 2024 2022 2020 2018 60 cm USDA FSA
3. Sentinel-1C launch December 2024 revisit Sentinel-1 constellation ESA six-day
4. Sentinel-2 Level-2A global coverage December 2018 Copernicus
5. "BOA_ADD_OFFSET" "-1000" Sentinel-2 processing baseline 04.00 copernicus
6. "2024" NAIP "North Carolina" imagery acquisition status
7. sentinels.copernicus.eu Sentinel-2 Level-2A products Europe operational 2017 "Level-2A" Europe only

## Licence pages read directly in the browser (same day)

- https://www.nconemap.gov/pages/terms : "free and unrestricted use policy"; "Written release agreements to authorize use of the geospatial data ... are not required and will not be issued." Statewide parcels: https://dit-cgia-gis-data.s3.amazonaws.com/NCOM-data/parcels/nc-parcels-fgdb-most-recent.zip and the NC1Map_Parcels REST service; schema: "Core Parcel Data Element Definitions (Master Schema)".
- https://www.datacentermap.com/terms/ : 404. https://www.datacentermap.com/research/data/ : describes exports ("We offer exports of our data in many different formats") but states no redistribution terms.
- https://data.msdlive.org/doi/10.57931/3020487 : "This data is made available under a CCBY4.0 License".
- https://www.mrlc.gov/data/project/annual-nlcd : "It now covers the period between 1985 and 2025"; no licence line on the page.
