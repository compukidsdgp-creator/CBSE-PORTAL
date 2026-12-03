# Weekly Quora answers — writing guide

The owner (a CBSE teacher with 20 years' experience, founder of CBSEMock) posts these by hand on Quora from the admin panel's **Quora** tab. Goal: answers that rank at the top of busy Quora questions for years and send students to cbsemock.org.in.

## Each week
- File `quora/answers/<monday>.json` (shape in `quora_kit.py`), **4 answers**.
- Mix: 2 CBSE board (Class 10 or 12, any subject we cover), 1 JEE/NEET concept, 1 study-strategy or resources question. Rotate subjects week to week.
- Pick questions students really ask on Quora, with many followers (common phrasings: "How to score 95 in…", "Why is…", "What is the best way to…", "Is NCERT enough for…"). Put 1–3 phrasings in `questions` and a short `search` string.
- Link the **one** portal page that best continues the answer (`python3 quora_kit.py next` lists them). Prefer a JEE/NEET explainer for a concept it covers, a chapter notes page or Mock Zone subject page for a board question, the formula board (with `image` = the matching card) for formula questions.

## The answer
- 220–420 words. Opens with a one-line **bold** direct answer. Then the real explanation — the reader must get full value without clicking.
- Written in the owner's voice: first person, a teacher who has seen thousands of students ("Every year I see…"). Warm, direct, Indian-English classroom tone. No hype, no "game-changer", no emojis beyond none.
- Markdown-lite only: paragraphs, `**bold**`, `*italic*`, `- ` bullets, `1. ` steps. No headings, no HTML, no tables.
- Concrete: a worked example with numbers (computed in Python), a common mistake and how to avoid it, an exam tip. Accurate to NCERT and the CBSE 2026–27 / NTA 2026 syllabus; verify exam rules on official sources.
- No marks guarantees, no invented statistics or percentages, no claims about other sites.
- End exactly with: `*(Disclosure: I run CBSEMock.)* <one sentence about what the page offers>: **cbsemock.org.in/<path>**` — the only cbsemock link. Official cbseacademic.nic.in / ncert.nic.in may be named; no other links.
- Never reuse a question or a paragraph from an earlier week.

`python3 quora_kit.py check <file>` must print OK before committing.
