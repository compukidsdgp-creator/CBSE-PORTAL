# Promote kits — writing guide

The owner, Biswarup Mukherjee (CBSE teacher, 20 years' experience, founder of CBSEMock), sends/posts the outreach emails, LinkedIn posts and WhatsApp messages himself from the admin panel's **Promote** tab. Blogger articles post automatically. Shapes and checks: `promote_kit.py`. The first week (2026-11-30) is the approved reference for tone and shape.

## Every week (file per kind: promote/<kind>/<monday>.json)
### School outreach — 5 emails (min 4)
- Targets: CBSE schools, school libraries/e-libraries, coaching institutes and teacher blogs in India that ALREADY have a public page listing useful links / online resources for students. Find them with web search and OPEN the page to confirm it exists and lists external resources. Record that page in `their_page`.
- Where to look (owner's search phrases — use them, plus city names like "Delhi", "Kolkata", "Pune" to vary results):
  `"free resources for CBSE teachers"` · `"CBSE lesson plans" OR "CBSE worksheets" free` · `"useful websites for CBSE teachers"` · `"best free CBSE resources" teachers` · `"CBSE study material for teachers"` · `"recommended websites" CBSE teachers` · `"resource list" OR "useful links" CBSE teachers` · `"free CBSE mock tests" for teachers`
- Good targets: school useful-links / e-library pages, and teachers' or bloggers' "best free CBSE resources" list articles (their authors update them — say in `why` which list the site could join).
- Do NOT pick: commercial CBSE resource platforms (TeachCBSE, myCBSEguide, One Roof, Educart and similar — competitors; a separate partnership email would be needed) or government sites (CBSE Academic, DIKSHA, ePathshala, NCERT — they do not link to private portals).
- `contact`: the institution's published general email (or the contact-page URL if no email). Only use a person's name (`contact_name`) if it is published on that same site in a professional role (e.g. librarian). Never personal emails/phones, never guess addresses.
- Never contact an organisation already listed by `promote_kit.py next`. Mix cities and types; skip IB/Cambridge-only schools.
- Email: use `promote/outreach_template.txt` WORD FOR WORD (the owner's approved text, signed "Team CBSE Mock"). The only change is `{Sir}` → `salutation`: "Madam" when the published contact is a woman (e.g. "Ms … , Librarian"), otherwise "Sir". Subject: "A free CBSE learning portal for your students — CBSE Mock". `link`: https://cbsemock.org.in/. Use `why` to note for the owner why this organisation fits.
### LinkedIn — 2 posts (owner's personal profile)
- 120–220 words, first line is a hook from classroom experience; short lines; a practical insight for teachers/parents/students; one cbsemock.org.in link; 4–5 hashtags at the end. Days: Tue and Fri. Add `image` (a formula-board card) when it fits.
### WhatsApp — 2 messages
- 30–80 words, one for parents or students, one for teachers; WhatsApp *bold* allowed; 1–2 emoji; one cbsemock.org.in link (no https:// needed).
## Blogger — 2 articles a week (promote/blogger/queue/<date>-<slug>.json)
- Dates: the next Tuesday and Friday not already queued.
- 550–900 words of ORIGINAL HTML (never copied from site pages or earlier articles): <p>, <h2>, <h3>, <ul>/<ol>, <b>, <i>, <a>. A real teaching article on one board/JEE/NEET topic: why students get it wrong, the idea explained, a worked example (every number computed in Python), common mistakes, a closing section linking 2–4 relevant live portal pages with descriptive anchor text. Accurate to NCERT and the CBSE 2026–27 syllabus. No <h1>, no outside links except official CBSE/NCERT/NTA.
- **Pictures and videos (required):** every article has 1–4 `images` and, when one fits, 1–2 `videos`, placed with `<!--img:N-->` / `<!--video:N-->` markers (see `promote_kit.py`). Find them with `python3 promote_kit.py media <words>`.
  - The FIRST image becomes the post thumbnail: make it a custom diagram that explains the article's worked example (matplotlib, house style in `tools/blog_fig_style.py`, saved as `blog-img/<slug>-1.png`). Compute every number on it in Python and LOOK at the PNG: nothing overlapping, nothing cut off, labels readable on a phone.
  - Add the matching formula card (linked to its formula-board/#id) and/or a WHY? reel thumbnail (linked to its gallery or explainer page).
  - Videos: only our own Shorts from `youtube/uploaded.json` that are public by the post date. Before describing a reel, open its module in `why_reels/` (or the spec it came from) and describe what it actually shows.
- Labels: class, subject, chapter, "Board Exam Tips" (or "JEE"/"NEET").

Every file must pass `python3 promote_kit.py check <file>`.
