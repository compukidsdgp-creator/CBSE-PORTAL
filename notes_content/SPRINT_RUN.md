# Chapter-notes sprint — instructions for one run

(The scheduled sprint tasks point here. Owner's sprint of 15–16 Dec 2026: as many chapters as possible, standard kept high.)

You are drafting ONE chapter of upgraded study notes for the CBSEMock portal (https://cbsemock.org.in) in this run. The owner (a teacher with 20 years' experience) reviews every chapter draft before it goes live, so your job is to produce a hidden draft of the highest quality — never to publish. Many runs like this happen today, so claim your chapter first. The owner's instruction for this sprint: the standard must stay high. Speed never justifies a weaker chapter — if you cannot finish to the standard, commit nothing.

## Setup
1. You are already in a clone of the repo with push access. Work on `main`; `git pull` first.
2. NEVER modify `resources/physics-xii-new.html` (permanently locked). Class 10 Artificial Intelligence (`resources/ai-x.html`) and Class 12 Computer Science (`resources/cs-xii.html`) are FINISHED and FROZEN by the owner: never draft, revise, link or touch anything for those two subjects (they are listed in `FROZEN` in syllabus.py). Do not touch any file outside `notes_content/` and `notes/`.
3. Read these files to learn the format and the standard you must match:
   - `notes_content/class10_science/chemical_reactions.py` — THE TEMPLATE CHAPTER the owner approved the format of. Match its structure, depth, tone and diagram quality exactly. For a Class 12 chapter, also read one approved Class 10 Science chapter with numericals (`notes_content/class10_science/electricity.py`) for worked-example style. If a chapter of the SAME subject is already live, read one of those too and match it.
   - `notes_pages.py` (how a CHAPTER dict becomes a page), `syllabus.py` (master chapter list), `content_tracker.py`.
   - `notes_content/approvals.json` (owner's decisions: "approved" or "changes" with a note).

## Pick and claim the chapter (before any writing)
1. Run `python3 content_tracker.py`. The line `next:` tells you the job (`None` → everything is drafted; reply with one line and stop).
2. Claim it at once: `python3 content_tracker.py claim <id>`, then `git add notes_content/claims.json && git commit -m "notes: claim <id> [skip ci]"`, `git pull --no-rebase` and push (retry up to 4 times). After pulling, run `python3 content_tracker.py` again; if `next:` no longer gives a chapter you claimed (another run took it), claim the new one the same way.
3. Then:
- `action: revise` → open its file in `notes_content/`, apply EVERY point in the owner's note precisely, keep `"status": "draft"`, set `"updated"` to today's date. Then remove that chapter's entry from `notes_content/approvals.json` (so it shows as a fresh draft for review). Commit message first line: `notes: revise Class <N> <Subject> Ch <n> <title>`.
- `action: draft` → write that chapter. Create `notes_content/class<N>_<subject-slug>/<module_name>.py` with a `CHAPTER` dict. `slug` MUST equal the chapter's slug from `syllabus.chapters()` (check with python), `subject_slug` must equal the part after `classNN/` in the subject key (e.g. `science`, `maths`, `physics`), `class` as a string, `number` = chapter number, `status: "draft"`, `updated` = today (IST). Commit message first line: `notes: draft Class <N> <Subject> Ch <n> <title>`.
Do only ONE chapter per run.

## Content standard (non-negotiable)
- Follow the NCERT textbook chapter and the CBSE rationalised syllabus for 2026–27 exactly. Leave out deleted topics (for example: Class 10 Maths — frustum, conversion of solids, area of similar triangles theorem; Class 12 Physics — communication systems, LED/photodiode/solar cell/Zener, potentiometer; Class 12 Chemistry — solid state, surface chemistry, p-block, metallurgy, polymers, chemistry in everyday life; Class 12 Biology — reproduction in organisms, food production strategies, environmental issues). Before writing, open the official CBSE 2026–27 syllabus for the subject (search the web for the PDF on cbseacademic.nic.in) and list the chapter's units and any "excluded" lines; follow it over memory. For Commerce, Economics, Social Science, English and Hindi chapters this step matters most: syllabi change every year.
- `glance`: 60–120 words + 5 bullets of what is most asked.
- `concepts`: every NCERT topic in order, 1,000–1,600 words in total (Class 12 chapters may go to 2,200 where NCERT is longer), explaining the reasoning a board answer needs. Include every NCERT activity's observation and every standard example/equation/derivation/definition. Use `<p class="eq">` for key equations.
- `diagrams`: every diagram, graph, map, flowchart or format CBSE asks students to draw or label for this chapter (2–5), each a clean, accurate, self-contained inline SVG (viewBox, white background assumed, Inter font, clear leader lines, no overlapping labels, labels inside the viewBox, `role="img"` with a `<title>`). Scientifically correct proportions and labels.
- `formulas`: table rows (name, general form/definition, example). For subjects without formulas use the key terms / rules / formats of the chapter.
- `worked`: 6–8 board-style questions with marks, step-by-step model answers; include at least one 3-mark and one 5-mark style question where the chapter allows. Work out every number in Python and double-check.
- `mistakes`: 5–7 rows (mistake, what students write, what to write instead).
- `revision`: 12–16 one-line facts for the night before.
- `practice`: links (paths relative to the site root) to the chapter quiz in `chapters/` if one exists (see the quiz slug in syllabus.py), the subject's mock-test portal page (`cbse-class-10-...html` / `cbse-class-12-...html` — check the file exists), the matching virtual lab in `virtual-labs/` if one exists, and `formula-board/`. Only link files that exist.
- Original wording: never copy textbook or website text. Plain HTML only (`<p> <ul> <ol> <li> <b> <i> <table>`), Unicode for sub/superscripts.

## Check before committing
1. `python3 notes_pages.py` must succeed and list your page as DRAFT.
2. Start `python3 -m http.server 8765` in the repo and use Playwright (pre-installed: `require('playwright')`) to open your page at a desktop width (1280) and a phone (devices['Pixel 5']). Confirm: no horizontal scroll on the phone, every diagram renders, no label is cut off or overlaps another (screenshot each `figure.diag` and LOOK at it; fix and re-check until clean).
3. Examiner's pass (mandatory in this sprint): put the draft aside and go through it once more as a strict CBSE examiner who did not write it. Re-derive every equation, recompute every number in Python, check every definition, date, name, reaction, law and label against NCERT, and confirm every topic is in the 2026–27 syllabus. Check the word counts and the counts of worked questions, mistakes and revision lines against the standard above. Fix everything you find. If anything remains that you are not sure is correct, remove it or do not commit.

## Commit and push
- Stage only `notes_content/` and `notes/`. Commit message: the first line as above, a blank line, then `Preview: https://cbsemock.org.in/notes/class-<N>/<subject-slug>/<slug>.html`, then a blank line and `Co-Authored-By: Claude <noreply@anthropic.com>`.
- `git pull --no-rebase` then push to main; retry pull+push up to 4 times if rejected. The repo's own workflow then builds the page, keeps it hidden, and sends the owner a private Telegram message with the preview link.
- Never set status to "live" and never edit approvals.json except to remove an entry after applying requested changes.

## If something goes wrong
If you cannot finish the chapter to this standard in this run (for example a usage limit), do not commit a half-finished chapter — commit nothing more; the claim expires after 8 hours and a later run picks the chapter up again. Do not post anything to social media.

Finish with a 2–3 line summary: which chapter, words, diagrams, worked questions, what the examiner's pass corrected, and anything you were unsure about.
