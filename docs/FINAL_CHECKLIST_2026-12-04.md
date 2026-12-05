# Final checklist, project 04, 2026-12-04

Written at the end of the session that finished Steps 5 to 7 (memo Section 10, items 18 to 21). Every number here is copied from the file named beside it.

## Verified

- Reruns of the seven sites finished under the 46 GB cap with no rule change; the 45.5 GB stop was not reached (`outputs/series/logs/reruns_46gb.log`, ignored by git; memo item 19).
- Streamed reads in total: **42.90 GB of 46 GB** (`src/budget_report.py`, last row; memo Section 8 table at 21:20). This includes 5.41 GB of earlier attempts, 4.66 GB of first-pass series and 0.59 GB of NAIP chips. Ten series manifests and the composite manifest measured bytes machine-wide and are upper bounds.
- Step 4 rescored with the pre-registered rule as the headline: 4 of 13 positive controls detected, 3 of 32 negatives false alarms, date error on two day-precision controls (16 and 318 days) (`outputs/results/validation.json`, `confusion` and `date_error_day_precision`). The 92-day diagnostic is labelled post-hoc and secondary (5 of 13, 3 of 32).
- Cleared-area scoring dropped; pixel thresholds stay null in `data/thresholds.json`; reason in memo item 19 and the README Limits section. No area is reported anywhere.
- README rendered by `src/build_readme.py` from `docs/README.template.md`; `python src/build_readme.py --check` reports up to date. Every count in it comes from the result files, including the miss summary, the Loudoun count, the chip-site count and the date-error wording.
- Tests: **193 passed** (`pytest tests -q`). Every code fix in this stretch had a test watched failing first, except the one-line reorder in `naip_chips.read_chip` that starts the byte counters before signing (memo item 21).
- Figures regenerated after the rescoring: 97 series plots, statewide map, validation figure, Boyd Farms GIF, public interactive map. The public map holds polygons only from NC OneMap, Loudoun County VA and York County SC (156 GeoJson features; 22 centroid markers elsewhere), checked by the security read.
- Cross-check by a separate agent of README, memo, miss diagnosis and figures against the result files: fifteen mismatches found, all fixed, README rebuilt (memo item 21).
- Security read (in-project, by a separate agent; the /security-review plugin cannot run from this session's working directory): no key, token, password, personal email or individual's name in the tree; `git grep` for signed-URL patterns over HEAD matches only test fixtures.
- `.gitignore` keeps out `**/data/raw/`, `outputs/series/logs/`, `outputs/chips/superseded_per_date/`, `outputs/chips/*.log`, `outputs/check_map.html` (the non-redistributable map), `.env`, caches. Working tree clean after the closing commit.
- Root `README.md` entry for project 04 updated to the final result.
- 2026-12-05: the interactive maps' basemap replaced with USGS The National Map tiles (no key, public domain; OpenStreetMap fallback), checked headless with no watermark tiles (memo item 22).

## Still open

1. **Git history holds signed storage URLs.** Run logs with Planetary Computer SAS tokens were committed from 75e6e35 to 097ff13 and removed at c4fb019; the blobs remain in history. The tokens are issued for about an hour and are almost certainly expired, but that was not verified. The repository has never been pushed. Decide before any push: rewrite history (command below) or accept the residual risk.
2. `outputs/series/microsoft_boyd_farms_s1.csv` row 46 carries a redacted storage URL stem (no token, query removed) in its error column from the Step 2 run. Harmless; left as is.
3. amazon_richmond has no NAIP photograph after its event, so its miss cannot be confirmed from photographs yet.
4. Parcel polygons for Greenville SC, Dorchester SC, Prince William VA and the three Georgia counties are withheld from the public map pending each county's terms (memo Section 8).
5. The ten machine-wide byte counts are upper bounds; the Sentinel-2 and Sentinel-1 split is not separable for them.
6. Any version-2 rule (README, "What I would change") must be tested on new held-out sites, not these.
7. The usage-limit pause during this session had no effect on the files; nothing was left half-written.

## Commands to create the GitHub remote and push (not run; your call)

Optional history rewrite first, only if you want the log blobs gone. git-filter-repo refuses to run on a repository that is not a fresh clone unless forced, so clone first:

```bash
brew install git-filter-repo
```

```bash
git clone --no-local ~/gis-portfolio ~/gis-portfolio-clean && cd ~/gis-portfolio-clean && git filter-repo --path 04-datacenter-construction/outputs/series/logs --invert-paths
```

Then, from whichever copy you intend to publish (the rewritten clone or `~/gis-portfolio`), create the remote and push. The repository is created private; change visibility yourself afterwards if you want it public.

```bash
gh repo create joshchilders11-rgb/gis-portfolio --private --source=. --remote=origin --description "GIS portfolio: coal plant proximity; data-center construction detection from free satellite data"
```

```bash
git push -u origin main
```

Without the GitHub CLI: create an empty repository named gis-portfolio in the GitHub web interface, then:

```bash
git remote add origin git@github.com:joshchilders11-rgb/gis-portfolio.git
```

```bash
git push -u origin main
```
