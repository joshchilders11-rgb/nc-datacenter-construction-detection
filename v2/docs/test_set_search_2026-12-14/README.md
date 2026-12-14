# Test-set search log, 2026-12-14

How the held-out test set for version 2 was built. The rules are in `v2/MEMO.md`,
Sections 3 and 4, committed before any record here was looked up. No satellite or aerial
imagery was opened to choose a site. The only imagery read was the land-cover window used
to match each random parcel.

## Files

| File | What it is |
|---|---|
| `AGENT_RULES.md` | Rules given to the two research sessions (Prince William; Carolinas and Georgia) |
| `prince_william.md`, `carolinas_georgia.md` | Their logs: every source opened, every host that refused |
| `loudoun_plans.txt`, `loudoun_permits.txt` | Loudoun County permit portal lookups, one line per clearing-type or new-building record |
| `loudoun_decisions.csv` | Every parcel in the Loudoun data-center inventory, with the decision and the reason |
| `other_sites.csv` | Sites outside Loudoun: 3 included, 12 left out, each with the reason |
| `inventory_pins.json`, `other_inventory_pins.json` | Data-center parcel numbers the random draw skips |

## Loudoun County

Source of candidates: the county's `Existing_Data_Center_Parcel` GIS layer (137 parcel
numbers). Source of dates: the county permit portal (LandMARC), read through its public
search page, one parcel number at a time, Plans and Permits.

Portal log line format, fields separated by `|`:

`parcel | module | results the portal reported | results read | record number | kind | applied | approved or issued | status | main parcel`

Kinds: `GB` grading bond, `EG` plan whose description says early grading or early
clearing, `LD` land disturbance permit, `NB` new commercial building permit. A line with
no record number means the lookup was read in full and held no record of these kinds.
Other record types (site plans, electrical permits and so on) were read and counted but
are not kept. Descriptions and applicant names are not kept.

Each batch of lines was produced in the browser with a checksum and checked against the
same checksum after saving (`v2/src/portal_log.py`), to catch copying errors. For every
lookup the number of results read equals the number the portal reported.

What was and was not looked up:

- 11 parcels are development-set parcels. Not looked up.
- 5 parcel numbers are not in the county's current parcel layer. Not looked up.
- 49 parcels are within 600 m of a development parcel (a version 1 site or one of its
  random parcels). The first 47 lookups were made before the distance check was run, so
  some of these were read; none can enter the test set and their lines are not kept.
- 72 parcels passed the distance rule. Plans were read for all 72. Permits were read for
  the 56 whose plans did not already put the first clearing before 2014.

Result: 10 parcels included, forming 9 sites (two touching parcels share one land
disturbance permit). The reasons for the other 62 are in `loudoun_decisions.csv`:

| Reason | Parcels |
|---|---|
| No dated clearing record in the portal | 26 |
| Earliest clearing record is filed under another main parcel | 17 |
| First clearing record is before 2014 | 16 |
| New building permit before the first clearing record | 3 |

## Outside Loudoun

Prince William County: the county permit site could not be read (`www.pwcva.gov/robots.txt`
returned 403, so the host was dropped). Dates come from developer pages only. Two sites
included, four left out.

North Carolina, South Carolina, Georgia: one site included (Catawba County, NC). Eight
left out. The main source was the NC DEQ construction stormwater permit list, which starts
in 2019.

Rule slips by the research session, reported as they happened: it sent one request each to
`echodata.epa.gov` and `maps.douglascountyga.gov/arcgis/` in the same command that read
their robots.txt, and both disallow automated access. Nothing from either response is
used. Both hosts are on the stay-off list.

## Limits

- An AI session read the records. No one outside the project has checked them.
- "Main parcel" is what the portal's result row shows. Records in the portal's newer
  numbering (`GRADE-`, `BLDC-`) show the searched parcel as the main parcel, so the
  "filed under another main parcel" rule only catches older records.
- A parcel with no clearing record in the portal may still have been cleared under a
  record the portal does not list under that parcel number. Those parcels are left out,
  not treated as never cleared.
- For the three sites outside Loudoun no county permit history was read, so rule 4 of the
  memo (first clearing of the land) rests on the developer's own words.
