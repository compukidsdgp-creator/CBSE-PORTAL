# YouTube keyword titles — rules for the writer and the checker

The owner (a teacher with 20 years' experience) asked on 18 Dec 2026 for a fully automatic engine that makes CBSEMock's
YouTube Shorts easier to find, following the "keyword first" strategy: find what students actually type, then make
the title match it word for word. Every title is public under the portal's name. Accuracy beats cleverness.

## How a change flows
`yt_seo.py next` (writer's list) → the writer appends entries to `seo/youtube/changes.json` with `"status": "proposed"`
→ `yt_seo.py to-verify` (checker) → `verify <key> ok | fix | reject` → GitHub applies verified changes: on live reels
through the YouTube API, on reels not uploaded yet at upload time. Three weeks later `evaluate` keeps the change or
puts the old title back by itself.

## Choosing the keyword (writer)
1. Use only phrases from the reel's `suggestions` (YouTube's own search suggestions) or `channel_search_terms`
   (searches that really brought viewers). Never invent a keyword.
2. The reel must fully deliver what the keyword promises. A 40-second Short on one formula cannot take
   "alternating current one shot" or "full chapter". Skip "pdf", "notes", "one shot", "full chapter", "lecture",
   other brands, and searches about a different class, exam or language.
3. Prefer, in order: a phrase where `exact` is 0 or 1 (nobody's title uses it) and `vpd_median` shows people watch
   such videos; then the most specific phrase (more words = less competition); then the more common one.
4. Never repeat a keyword in `already_tried` for that reel.

## The change entry
```json
{"key": "<drive_path from next>", "keyword": "alternating current formulas class 12",
 "title": "Alternating Current Formulas Class 12 – Quick Revision (Part 1) #Shorts",
 "description_head": "Alternating current formulas class 12 in 40 seconds: RMS value, reactance, impedance and resonance for CBSE boards 2027.",
 "tags": ["alternating current formulas class 12", "alternating current class 12", "ac formulas", "class 12 physics formulas"],
 "why": "suggested 3rd for 'alternating current class 12'; 0 of top 10 titles use it; ~40 views/day", "proposed": "YYYY-MM-DD", "status": "proposed"}
```
- **title**: the keyword word for word near the start (capitalise it normally), then 2–6 words of honest
  context (Class, part number, "Quick Revision", "in Hindi"), ending with ` #Shorts`. 20–100 characters.
  Keep `Class N` exactly as before. A Hindi reel keeps Hindi in the title (Devanagari words or "in Hindi" / "हिंदी").
  Keep "Part N" when the series has several parts. No clickbait ("guaranteed", "100%", "secret", "viral", "leaked"),
  no other brands, no < or >.
- **description_head**: 1–2 plain sentences (60–320 characters) that start with the keyword and work in 1–2 related
  suggestions naturally. No link (the existing description already has the website link). It is placed above the
  existing description; nothing else in the description changes.
- **tags**: 3–10 relevant phrases from the suggestions, each up to 30 characters.
- **why**: one line for the owner with the evidence.
- At most 15 entries per run; at least 5 of them for reels that are not uploaded yet (they need no extra permission).

## Checking (checker, on Fable)
For each proposal compare it with the reel's current title, series and group:
- the keyword is a real student search from the list, and the reel delivers it fully;
- the title is true to the reel: same topic, class, subject, exam and language; nothing promised that the reel lacks;
- the description sentences are factually correct (NCERT / CBSE 2026–27 syllabus; JEE Main / NEET pattern for those);
- reads naturally to a 15–17-year-old; no keyword stuffing; Hindi spelled correctly.
Use `fix` for anything you can make right; `reject` when the keyword itself is wrong for the reel. When in doubt, fix
or reject — never pass a title you are not sure of. `python3 yt_seo.py check` must print OK before committing.
