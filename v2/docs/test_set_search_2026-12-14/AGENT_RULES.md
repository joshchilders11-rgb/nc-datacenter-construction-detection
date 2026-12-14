# Rules for the test-set record searches of 2026-12-14

These rules were given to each research agent. They come from the project owner's ground rules.

Goal: find data-center sites that are NOT already in this project's version 1 site table and
that have a primary record dating the start of land disturbance or construction, on 2014-01-01
or later, with a parcel number or street address from a primary record.

## Hard rules

1. Never invent a source, URL, date, number or name. If you did not read it, say so. Leave a
   blank where the source is silent. Do not estimate dates.
2. Primary records only count: county, city, state, federal, court or SEC records, permit
   portals, meeting minutes and agenda packets, recorded plats, and the developer's or
   operator's own pages and press releases. News stories, trade directories and advocacy
   pages are leads only and never a source for a value.
3. Label every value with how you know it: `read-directly` (you read the page or file
   itself), `abstract-only` (a listing or landing page only), `search-summary` (a search
   engine or a summarising fetch told you). Only `read-directly` values can be used. Quote
   the exact words that carry each date, with the URL.
4. Before reading a host, fetch its robots.txt with
   `curl -sS -m 25 -A "research-client/1.0" https://HOST/robots.txt`
   If it disallows everything for all agents, disallows named AI crawlers (ClaudeBot,
   Claude-Web, anthropic-ai, GPTBot, CCBot, Google-Extended and the like), or disallows the
   path you need, do not read that host or path. Record it as "stay off" with the lines.
5. Any 403, 429, CAPTCHA, login wall, "access denied" page, interstitial or certificate
   error: stop using that host at once. Record the URL and what came back. Do not retry with
   another tool, another user agent, a cache, an archive copy or a mirror.
6. Be light: at most 25 requests to any one host, a few seconds apart. No crawling and no
   bulk downloads. Use only the user agent `research-client/1.0` with curl. Never send any
   person's name, email address or other personal detail to any site. Do not create
   accounts, accept terms, or submit forms other than a plain public search box.
7. Hosts already off limits from version 1. Do not contact them at all:
   henrico.gov, henrico.us, gis.henrico.us, portal.henrico.us, vedp.org, deq.virginia.gov,
   eservice.pwcgov.org, pwcgov.org, permits.performance.gov, web.culpepercounty.gov,
   dorchestercountysc.gov, agendas.berkeleycountysc.gov, yorkcountysc.gov,
   codelibrary.amlegal.com, epd.georgia.gov, flexential.com, businesswire.com,
   meckgis.mecklenburgcountync.gov, sec.gov (it returns 403 from this network),
   vancecounty.org, edocs.deq.nc.gov, starw1.ncuc.gov, statesvillenc.net,
   rockinghamcountync.gov, chathamcountync.portal.opengov.com, airquality.mecknc.gov.
8. Do not write the name of any individual person (staff, landowners, applicants,
   officials). Companies, LLCs and public bodies are fine. Do not guess which company is
   behind an LLC unless a record links them.
9. Plain language, no em dashes. Dates as YYYY-MM-DD, with only the precision the record
   gives (YYYY or YYYY-MM where that is all it says).
10. Do not read any satellite or aerial imagery, and do not open map imagery of the sites.
    This search fixes a test set before any image is looked at.
11. Write only your own log file named in your task. Do not edit any other file. Do not run
    git commands.

## Sites already in version 1 (do not return these; they are the development set)

Amazon Richmond County NC; Microsoft Boyd Farms and Lyle Creek (Catawba NC); DC BLOX
Greenville SC; DC BLOX North Augusta SC; Iron Mountain VA-2 Manassas; Switch The Keep
(Douglas GA); Meta Stanton Springs (Newton GA); in Loudoun County VA: Microsoft Compass
Creek, Microsoft Arcola Business Park, Amazon ICSP Arcola, Waterside North, Project Nova
(SDC Ashburn), Loudoun Gateway Center (Amazon IAD214), Vantage VA2 Sterling, Aligned IAD-03,
True North (Compass Datacenters, Leesburg), Quarry Commerce Center (ML-AI, Chantilly).
Also in version 1 as watch, announced or unusable rows: NTT Gainesville (I-66 and Route 29
Technology Park, Prince William VA), Meta Henrico VA, Google Dorchester SC (two sites),
QTS York SC, Microsoft Douglas GA sites, Flexential Douglasville GA, a Fulton GA site, a
Rockdale GA site, and every announced North Carolina site (Compass Statesville, Tract
Mooresville, New Hill Apex, Tarboro, Iron Spur Forsyth, Natelli Vance, Core Scientific
Marble, Project Delta Stokes, Ecotip Chatham, Powerhouse Charlotte, Rowan County sites,
Apple Maiden, Google Lenoir, Meta Forest City, and others). If you are unsure whether a
site is already in version 1, return it and say so.

## What to return for each site, in your log file

name; developer or operator as the record gives it; state; county; the dated record for the
start of land disturbance or construction (date, date type: groundbreaking / construction
under way by / land-disturbance or grading permit issued / grading bond applied / stormwater
coverage issued), the exact quoted words and the URL; any earlier grading or building record
on the same land that you saw; operational or certificate-of-occupancy date if a record
gives one; parcel number(s) or street address with the record that gives it; what the land
was before, only if a record says; and what you could not find.

Also keep: a request log (time, host, URL, tool, outcome), a "not reached" list and a
"stay off" list with the evidence.
