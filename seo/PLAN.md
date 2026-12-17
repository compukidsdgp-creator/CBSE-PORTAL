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
- [x] Notes hub `notes/index.html` (all live chapter notes by class and subject) + link from the home page and Study Zone — live 17 Dec.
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

## Phase 3 — Pinterest and Blogger growth (owner approved 13 Dec; after Phase 2 items 1–4)
Pinterest (pinterest_feeds.py; 182 pins in 4 feeds on 13 Dec):
- [ ] Keyword-led pin titles and descriptions ("Class 10 Maths formulas — trigonometry …") in every feed.
- [ ] Split into ~12 narrower boards/feeds by class and subject (owner must create the boards and connect each feed
      in Pinterest → Settings → Bulk create Pins → Auto-publish; give him the exact list and feed URLs).
- [ ] New pin types from existing content: chapter-notes diagrams, Mistake Bank cards, lab apparatus pictures,
      one-page revision sheets.
- [ ] Steady daily trickle: cap new items per feed per day instead of bursts.
- [x] Website already claimed in Pinterest (owner confirmed 13 Dec).
- [ ] Owner: keyword profile description; a few saves a week.
Blogger (promote_kit.py; Tue & Fri, 3 posts out on 13 Dec; blog cbsemockpaperportal.blogspot.com):
- [ ] One search question per post, in the title as a student types it (add this rule to the article writer's brief).
- [ ] Interlink posts + a "more on this chapter" block (portal notes, quiz, lab) in every article; re-send old posts.
- [ ] Reuse each article: a pin (new blog feed), a LinkedIn version and a Quora answer in the Promote kits.
- [x] Blog added to Search Console with sitemap (3 pages discovered) — owner did this 13 Dec.
- [ ] Later: three posts a week once more chapter notes are live.

## Measure
Re-run the index count every Monday (seo/index_status.json). Target: subject pages indexed, 60% of sitemap by end of January.

## Phase 4 — Strategy builder: a closed search loop (owner asked 17 Dec: "innovative, automated")
- [x] `strategy_builder.py` + `strategy.yml` (Mondays 06:07 IST): Search Console query × page data + Google search
      suggestions for every live chapter and lab → ranked plan in `seo/strategy/latest.json` (near-top, seen-not-clicked,
      competing pages, unanswered searches, rising searches, exam-season calendar). Admin → Promote → 📈 SEO strategy.
- [x] `seo_apply.py` at publish time: titles/descriptions, "Quick answers" (FAQ) blocks and "Students also look for"
      links from `seo/overrides.json` — source files never edited, every change reversible.
- [x] Learning: each title/description change is measured 3 weeks later against the 3 weeks before (position-adjusted
      CTR) and kept or rolled back automatically.
- [x] First finding acted on (18 Dec): students search "<chapter> class N notes / important questions / pdf" → notes
      titles, "Important questions with answers" section and a Save-as-PDF button (site address on every PDF).
- [x] First Quick answers: Class 10 Science chapters 1–3.
- [x] Weekly strategist run (writes the overrides from each Monday's plan) — scheduled task, Mondays 10:23 IST (owner approved 17 Dec).
