# Weekly Quora answers — writing guide

The owner (a CBSE teacher with 20 years' experience, founder of CBSEMock) posts these by hand on Quora from the admin panel's **Quora** tab. Goal: genuinely useful answers that rank at the top of busy Quora questions and build the owner's name as a teacher people trust.

**31 Dec 2026 — the CBSE-MOCK account was banned** for "posting the same content… to drive traffic to an external site". From now on: **no links, no site name, no disclosure footer, no sign-off template.** The answer itself is the whole value. People who want more find the owner through his Quora profile.

## Each week
- File `quora/answers/<monday>.json` (shape in `quora_kit.py`), **2–3 answers** (a few careful answers a week, never a burst).
- Mix: 2 CBSE board (Class 10 or 12, any subject we cover), 1 JEE/NEET concept, 1 study-strategy or resources question. Rotate subjects week to week.
- Pick questions students really ask on Quora, with many followers (common phrasings: "How to score 95 in…", "Why is…", "What is the best way to…", "Is NCERT enough for…"). Put 1–3 phrasings in `questions` and a short `search` string.
- Optionally note in `topic_page` which portal page the content draws on (writer's reference only — it never appears in the answer). No images (our cards carry the site name).

## The answer
- 220–420 words. Opens with a one-line **bold** direct answer. Then the real explanation — the reader must get full value without clicking.
- Written in the owner's voice: first person, a teacher who has seen thousands of students ("Every year I see…"). Warm, direct, Indian-English classroom tone. No hype, no "game-changer", no emojis.
- Markdown-lite only: paragraphs, `**bold**`, `*italic*`, `- ` bullets, `1. ` steps. No headings, no HTML, no tables.
- Concrete: a worked example with numbers (computed in Python), a common mistake and how to avoid it, an exam tip. Accurate to NCERT and the CBSE 2026–27 / NTA 2026 syllabus; verify exam rules on official sources.
- No marks guarantees, no invented statistics or percentages, no claims about other sites.
- **No links of any kind, no web addresses, no "CBSEMock", no "visit my profile/site/channel".** Official sources may be named in words only ("the CBSE sample paper on the CBSE academic website").
- End with a real last point for *this* question (a tip, a warning, a next step) — never a stock sign-off; the check rejects a closing line that resembles an earlier one.
- Vary the shape: some answers lead with an example, some with a mistake, some with steps. No fixed template.
- Never reuse a question or a paragraph from an earlier week.

`python3 quora_kit.py check <file>` must print OK before committing.
