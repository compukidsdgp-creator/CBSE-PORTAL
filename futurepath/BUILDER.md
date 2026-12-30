# FuturePath data warehouse: how it is filled and checked

The page `futurepath/` and the 36 guides in `futurepath/careers/` are built from the warehouse. Nobody approves records by hand.

## Three layers

1. **Finder (GitHub workflow `futurepath-finder.yml`, free, weekly):** `fp_nirf.py` reads every official NIRF ranking table, refreshes the NIRF ranks of institutions already in the warehouse, and adds every other ranked institution to `warehouse/queue.json` with a priority. `fp_health.py` opens every official and programme link twice a week and lists broken ones in `warehouse/health.json`.
2. **Enrichment (scheduled Claude runs):** the builder turns queue entries into full institution records; the checker independently re-verifies them. Both follow this file.
3. **Serving files (built, never edited):** `python3 fp_wh.py build` (also run by `fp_check.py` and on every deploy) compiles live records into `data/serve/index.json` (one compact row per college, for the map and filters) and `data/serve/course/<course>.json` (full rows per course family, fetched only when needed). `data/meta.json` has counts by course and state, and the queue size.

## Files

| Path | What it holds | Who edits it |
| --- | --- | --- |
| `warehouse/institutions/<id>.json` | one institution: programmes, NIRF, fees, coordinates | builder adds, checker confirms, finder refreshes NIRF |
| `warehouse/queue.json` | institutions found by the finder: `status` queued, done or skipped | finder adds; builder sets done (with `inst`) or skipped (with `reason`) |
| `warehouse/health.json` | broken links per institution | finder only |
| `warehouse/nirf/<edition>/*.json` | raw NIRF tables | finder only |
| `data/taxonomy.json` | interest themes, activities, subjects, values, work style, states by zone | rarely; only with a reason in the commit |
| `data/streams.json` | the 8 Class 11 streams and their subjects | rarely |
| `data/careers.json` | 36 career families | builder may add a career family if a clear gap exists |
| `data/courses.json` | 41 course families: usual subject rule, length, exams | builder may refine `eligibility_note` (general wording only) |
| `data/exams.json` | entrance exams with official site | checker sets `verified` and `checked` |
| `data/cities.json` | about 2,900 Indian towns with coordinates (GeoNames) | never |
| `data/engine.json` | scoring weights and bands | do not change without the owner |
| `data/serve/*`, `data/meta.json` | built files | never by hand |

## College record

One file per institution: `futurepath/warehouse/institutions/<id>.json` (file name = `id`).

```json
{
 "id": "iit-bombay", "nirf_key": "IR-U-0306", "name": "Indian Institute of Technology Bombay", "short": "IIT Bombay",
 "city": "Mumbai", "state": "Maharashtra", "zone": "west", "type": "government",
 "official_url": "https://www.iitb.ac.in/",
 "programmes": [{"course": "btech-cse", "name": "B.Tech Computer Science and Engineering", "url": "https://www.iitb.ac.in/...", "exams": ["jee-adv"]}],
 "nirf": [{"category": "Engineering", "rank": 3, "source": "https://www.nirfindia.org/..."}],
 "fees": [{"course": "btech-cse", "annual_inr": 230000, "what": "tuition and other institute fees, first year", "source": "https://www.iitb.ac.in/...pdf", "checked_by": ["builder"], "confirmed": false}],
 "geo": {"lat": 19.133, "lon": 72.913, "precision": "campus"},
 "checked": "2026-12-30", "checked_by": ["builder"], "verified": true
}
```

- `zone` must match the state's zone in `taxonomy.json`; `type` is government, private or deemed.
- `state` uses the exact names in `taxonomy.json` zones.
- `geo` is required: the campus latitude and longitude (from the institute's contact page, its Wikipedia article or OpenStreetMap), rounded to 3 decimals, with `precision: "campus"`. If only the city is known, use the city's coordinates from `data/cities.json` and `precision: "city"`. It powers the "Near you" distances.
- `official_url` is the institute's own https home page, opened with WebFetch during the run.
- A programme's `url` must be on the official site (same domain) and must have been opened during the run. It must show that the programme exists.
- `nirf_key` is the queue key the institution came from (for example `IR-U-0306`), or "" if it was not in the queue. The finder uses it to keep NIRF ranks current, so copy it exactly.
- `nirf` is refreshed automatically by the finder for records with a `nirf_key`. For other records, take it only from nirfindia.org pages opened during the run; store only `category`, `rank` and `source`.
- `fees`: only from an official fee page or PDF opened during the run, as a whole number of rupees a year, with `what` saying what the number covers. The site shows a fee only when `confirmed` is true, and that needs a second, independent checker in `checked_by`.
- Never invent or estimate a number. If a fact can't be found on an official page, leave it out.
- No exam year in visible text fields (names, notes). Dates live only in `checked`.


### Full profile fields (added by the depth run)

```json
"programmes": [{"course": "btech-cse", "name": "B.Tech Computer Science and Engineering", "url": "...", "exams": ["jee-adv"],
                "years": 4, "eligibility": "Class 12 with Physics, Chemistry and Mathematics; JEE Advanced rank; at least 75% in Class 12 or top 20 percentile of the board (general category)",
                "routes": ["josaa"], "apply_url": "https://josaa.nic.in/"}],
"hostel": {"available": true, "note": "for all first-year students", "source": "https://.../hostel"},
"accreditation": [{"body": "NAAC", "grade": "A++", "source": "https://..."}, {"body": "NBA", "note": "B.Tech CSE", "source": "https://..."}, {"body": "AICTE", "note": "approved", "source": "https://..."}],
"scholarships": [{"name": "Merit-cum-means scholarship", "note": "family income limit applies", "source": "https://..."}],
"admission_own": {"status": "open", "opens": "2027-01-10", "deadline": "2027-03-31", "apply_url": "https://...", "source": "https://...", "checked": "2027-01-12"},
"placement": [{"programme": "UG 4-year", "year": "2023-24", "graduates": 714, "placed": 549, "median_inr": 1750000, "higher_studies": 153, "source": "https://..."}]
```

- `eligibility` is the institute's own rule in plain words, at most 500 characters, without exam years.
- `routes` are ids from `data/routes.json` (JoSAA, CSAB, MCC, state counselling, CUET university admissions). Use `own` plus `admission_own` for colleges with their own application form.
- `apply_url` is the official application page (the route's site or the college's own admissions page).
- `accreditation[].body` is one of NAAC, NBA, AICTE, UGC, NMC, DCI, BCI, COA, PCI, INC, ICAR, NCTE, VCI, NCISM, NCH, AIU. Take it from the institute's site or the accrediting body's site.
- `placement` comes automatically from NIRF data files for institutions with a `nirf_key`. For others, use the institute's own placement report only if it states the year and the numbers; otherwise leave it out.
- When the official site does not publish a field, record that it was checked, so the page shows "Not published yet" and the run does not repeat the work: `"hostel": {"available": null, "note": "not stated on the official site", "source": "<official_url>"}`, `"accreditation": []`, `"scholarships": []`, `"fees_note": "not published"`, `"placement_note": "not published"`.

## Builder run (adds colleges)

1. `git pull`. Read this file, `data/meta.json` and `warehouse/queue.json`.
2. **From the queue (most of the run):** first make sure the institute is not already in `warehouse/institutions/` under another spelling (search by the main words of its name and its city). If it is, set that record's `nirf_key` to the queue key, mark the entry `done` with `inst`, and move on. Otherwise take queued entries in file order (it is sorted by priority: best NIRF rank in course categories, thinnest states first). For each, enrich it into `warehouse/institutions/<id>.json` (use `suggested_id` unless that id exists), set `nirf_key` to the queue key, map its programmes to course families (use `courses_hint` as a starting point, and add every course family the institute really offers), open the official site and programme pages, and add `geo`. Then set the queue entry `status: "done"` and `inst: "<id>"`. If it cannot be verified (no official site, closed) or it offers no undergraduate programme in our course families (for example an IIM with only MBA, or a postgraduate-only medical institute), set `status: "skipped"` with a short `reason`.
3. **Beyond NIRF (the rest of the run):** NIRF misses many good state and private colleges. Add 4 to 8 of the best colleges in the state with the fewest live colleges (`meta.json` `by_state`) that are not in the queue, with `nirf_key: ""`. Prefer colleges students in that state would really consider for engineering, medicine, commerce, science, arts and law.
4. Aim for 20 to 30 institutions per run in total. Quality first: every record must pass the rules above.
5. `python3 fp_check.py` must pass with 0 errors (it also rebuilds the serving files). Then `python3 fp_pages.py`.
6. Commit `futurepath/` with a message like `FuturePath: +24 colleges (18 from queue, 6 in Bihar)` and push.


## Depth run (full profiles)

1. `git pull`. Read this file and `data/meta.json`. `depth_next` lists live colleges still missing profile fields, most important first, with the fields each is missing.
2. Take the first 10 to 12. For each, open the official admission, programme, fee, hostel, accreditation and scholarship pages and fill every missing field by the rules above. Record "checked, not published" where a field is not on the official site.
3. `python3 fp_check.py` (0 errors), `python3 fp_pages.py`, commit `futurepath/` with a message like `FuturePath: 11 full profiles (IIT Madras, ...)` and push.

## Checker run (independent second check)

1. `git pull`. Work through up to 25 items, in this order:
   - institutions listed in `warehouse/health.json` with broken links: open the official site; fix moved links from the official site, or set `verified: false` with a `note` if the institute or programme is gone.
   - exams and routes whose official site changed (`warehouse/notices.json`, `changed` is recent, `new` lists the new notice titles): read the new notices on the official site and update `status` and `dates` in `data/exams.json` or `data/routes.json` (each date: `what` in plain words without the exam year, `date` YYYY-MM-DD, `source` the notice URL), set `verified: true` and `checked`.
   - exams with `verified` false: open `official_url`; if it is the right official site, set `verified: true` and `checked`; if it moved, fix the URL.
   - institutions whose `checked_by` lacks `checker`, or whose `checked` is older than 90 days: open the official and programme pages again. If they match, add `checker` to `checked_by` and update `checked`. If not, fix or set `verified: false` with a `note`.
   - full-profile fields added by the depth run (eligibility, hostel, accreditation, scholarships, admission_own): open each source and confirm, or fix from the official site.
   - fees with `confirmed` false: find the fee on the official source yourself. If it matches, add `checker` and set `confirmed: true`. If it differs, correct it from the official source and leave `confirmed` false.
2. `python3 fp_check.py` (0 errors), `python3 fp_pages.py`, commit and push.

Never touch the frozen pages listed in the repo's CLAUDE notes. Never post to social media.
