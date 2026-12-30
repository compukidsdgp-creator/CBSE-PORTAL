# FuturePath data: how the scheduled runs build and check it

The page `futurepath/` and the 36 guides in `futurepath/careers/` are built from `futurepath/data/*.json`.
Two scheduled runs keep the data growing and correct. Nobody needs to approve records by hand.

## Files

| File | What it holds | Who edits it |
| --- | --- | --- |
| `taxonomy.json` | interest themes, the 20 activities, subjects, values, work-style sliders, states by zone | rarely; only with a reason in the commit |
| `streams.json` | the 8 Class 11 streams and their subjects | rarely |
| `careers.json` | 36 career families: themes, subjects, courses, first steps, practice links | builder may add a career family if a clear gap exists |
| `courses.json` | 41 course families: usual subject rule, length, exams | builder may refine `eligibility_note` (general wording only) |
| `exams.json` | entrance exams with official site | checker sets `verified` and `checked` |
| `colleges.json` | institutions, programmes, NIRF, fees | builder adds, checker confirms |
| `engine.json` | scoring weights and bands | do not change without the owner |
| `meta.json` | counts, written by `fp_check.py` | never by hand |

## College record

```json
{
 "id": "iit-bombay", "name": "Indian Institute of Technology Bombay", "short": "IIT Bombay",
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
- `nirf` comes only from nirfindia.org pages opened during the run; use the latest published list; store only `category`, `rank` and `source`.
- `fees`: only from an official fee page or PDF opened during the run, as a whole number of rupees a year, with `what` saying what the number covers. The site shows a fee only when `confirmed` is true, and that needs a second, independent checker in `checked_by`.
- Never invent or estimate a number. If a fact can't be found on an official page, leave it out.
- No exam year in visible text fields (names, notes). Dates live only in `checked`.

## Builder run (adds colleges)

1. `git pull`. Read this file and `data/meta.json`.
2. Pick the two course families with the fewest live colleges, in this priority order:
   btech-cse, mbbs, btech-core, ballb, bcom, ba-eco, bba, ipm, barch, bdes, bpharm, bsc-nursing, bs-ms, bsc-sci, btech-ai, bds, bdes-fashion, bjmc, ba-psych, ba-hum, bsc-agri, bhm, bca, bsc-cs, bsc-stats, bvsc, ayush, allied-health, bsc-biotech, btech-biotech, animation, bfa, itep, bsw, bsc-env, marine, bped.
3. For each, add 8 to 12 institutions (or new programmes on existing ones): the top of the latest relevant NIRF list, plus well-regarded government and private options spread across zones (aim for every zone, including east and north-east). Open the official site and the programme page for each.
4. State coverage: also add 4 to 8 of the best colleges in the one state (or union territory) with the fewest live colleges, from `meta.json` `by_state`. Pick well-regarded government and private colleges there for courses students ask about most (engineering, medicine, commerce, science, arts, law), using the state's NIRF entries first. Each run covers a different state until every state has colleges, then keeps deepening the thinnest ones.
5. `python3 fp_check.py` must pass with 0 errors. Then `python3 fp_pages.py`.
6. Commit `futurepath/` with a message like `FuturePath: +11 colleges for B.Tech CSE and MBBS` and push.

## Checker run (independent second check)

1. `git pull`. Work through up to 25 items, oldest first:
   - exams with `verified` false: open `official_url`; if it's the right official site, set `verified: true` and `checked`; if it moved, fix the URL.
   - colleges whose `checked_by` lacks `checker`, or whose `checked` is older than 90 days: open the official and programme pages again. If they match, add `checker` to `checked_by` and update `checked`. If the programme is gone or the page is wrong, fix it or set `verified: false` with a `note`.
   - fees with `confirmed` false: find the fee on the official source yourself. If it matches, add `checker` and set `confirmed: true`. If it differs, correct it from the official source and leave `confirmed` false.
2. `python3 fp_check.py` (0 errors), `python3 fp_pages.py`, commit and push.

Never touch the frozen pages listed in the repo's CLAUDE notes. Never post to social media.
