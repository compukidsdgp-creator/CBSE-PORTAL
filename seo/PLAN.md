# SEO plan (owner asked on 13 Dec 2026: "do whatever is needed to optimise the SEO to its fullest potential")

Starting point (13 Dec): 363 pages in the sitemap, 143 indexed (39%). 125 "crawled – currently not indexed",
including 17 of 19 subject Mock Zone pages and 17 of 18 resource pages. Hygiene (titles, canonicals, schema,
sitemap, daily index checks, IndexNow) is already good; the gaps are internal links, too few specific pages,
and site authority (links from other sites).
The owner has allowed SEO-only, additive changes on the two frozen subjects (Class 10 AI, Class 12 CS) —
done at publish time, never by editing the frozen source files.

## Phase 1 — done 13 Dec
- [x] `seo_links.py`: chapter-by-chapter study map (notes · quiz · labs · formulas) injected into every subject
      Mock Zone page at publish time; grows by itself as notes go live.

## Phase 2 — after the weekly usage reset (17 Dec onwards), in this order
- [ ] Notes hub `notes/index.html` (all live chapter notes by class and subject) + link from the home page and Study Zone.
- [ ] "Related for this chapter" block on chapter quiz, notes and lab pages (quiz ↔ notes ↔ lab ↔ formulas).
- [ ] Per-chapter formula pages generated from the formula-board data (one indexable page per chapter).
- [ ] Per-paper landing pages for Mock Zone papers and Test Centre papers (pattern, syllabus covered, start button).
- [ ] Exam guides (page_guides) for Class 10 AI and Class 12 CS mock pages — owner approves in Admin as usual.
- [ ] Trim the 103 titles over 65 characters and 69 descriptions over 165; add share images where missing (153 pages).
- [ ] Save weekly Search Console queries to `seo/queries/` so content follows what students search.
- [ ] "Embed this lab" code with a credit link on every Level-2 lab.
- [ ] Admin → "Lab outreach" section (owner asked 13 Dec): a list of relevant subject teachers / science departments at
      schools and institutes (publicly listed official contact addresses only, tagged by subject), a professional
      embed-request email per subject with the embed code and a sample lab, Gmail buttons and sent ticks — same
      machinery as the Launch recipients list. Build straight after the embed code is live; a research run fills the list.
- [ ] Add "add CBSEMock to your students' resources page" to the school email templates; press note for the Test Centre.

## Measure
Re-run the index count every Monday (seo/index_status.json). Target: subject pages indexed, 60% of sitemap by end of January.
