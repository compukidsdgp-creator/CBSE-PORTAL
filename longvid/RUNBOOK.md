# Building one CBSEMock long video (runbook for a scheduled build)

One run builds **one** finished video, ready for the owner's review. **Never upload or publish anything**, never
post anywhere, and never touch the frozen files (`resources/physics-xii-new.html`, `resources/ai-x.html`,
`resources/cs-xii.html`, `cbse-class-10-ai-mock-papers.html`, `cbse-class-12-computer-science-mock-papers.html`).
Read `longvid/GUIDE.md` first (the format), then follow these steps. The reference build is `coord12`
(`longvid/specs/coord12.json`, `longvid/templates/coord12.html`): copy its patterns, its tone and its quality.

## 0. Repo and what to build

- Repo: `compukidsdgp-creator/CBSE-PORTAL`, worked in at `/home/claude/cbse-portal` (clone it with `gh repo clone`
  if it is missing). `git pull --rebase` first.
- **Shorts hooks for approved videos:** a spec with `"approved": true` and no `"shorts"` block (videos built before
  24 Dec) gets one now — GUIDE.md "Shorts cut from each video" — checked by the checker subagent and by
  `python3 longvid/dedupe.py <id>` (no REPEAT of an existing or planned reel), then voiced with
  `tools/longvid_make_voice.py <id>` (only the hook lines are new). The upload run cuts the Shorts once voiced.
- **Owner's change requests come first:** `python3 longvid/new.py fixes` lists videos he sent back with
  "Needs changes" in the admin (spec id + his note). Fix exactly what the note asks (script, template, thumbnail or
  SEO), keep everything else, run the checker subagent on the changed parts, re-voice only changed lines
  (`tools/longvid_make_voice.py` voices just the missing clips), re-render, `meta.py` OK, then `finish.py` — it marks
  the request done and the video returns to "built" for his review. Never set "approved" yourself.
- **Resume before starting new:** `python3 longvid/plan.py show`. If a board-sprint slot has a `spec` whose status is
  `to script` or `scripted` and that spec's last commit (`git log -1 --format=%cr -- longvid/specs/<id>.json`) is more
  than 2½ hours old, an earlier run stopped part-way: finish that one instead.
  Also look at `pool` in `longvid/plan.json`: a pool entry with a `spec` whose spec has no rendered voice yet and
  whose last commit is over 2½ hours old is an unfinished pool video — finish it the same way.
- Otherwise `python3 longvid/new.py next` gives the next slot (number, air date, topic, class, subject). When every
  board-sprint slot is taken it gives a ready-pool topic instead (`p<k>`, e.g. Class 12 CS / Class 10 AI board
  topics): claim it with `python3 longvid/new.py <id> p<k>`; it is built now and given a posting slot later. CS videos
  use code on screen (monospace blocks with output), AI videos the CBSE AI curriculum terms; the frozen pages
  `resources/ai-x.html` and `resources/cs-xii.html` may be READ for material but never edited. Pick a short
  spec id (`poly10`, `chemreact10`, `semicon12` …) and claim it: `python3 longvid/new.py <id> <slot n>`. That pushes
  at once and scaffolds `specs/<id>.json` and `templates/<id>.html`.

## 1. Content (the part that decides quality)

- Format: **5 board-style questions + 3 common mistakes**, about 6–9 minutes, Hindi narration (Rohit), English on
  screen. This is the agreed format whatever word the topic finder ranked ("one shot", "rapid revision"); never
  call the video "one shot" or "full chapter".
- Use the chapter's notes page on the site if it exists (`notes/class-XX/<subject>/…html`), NCERT, and the
  **CBSE 2026–27 syllabus** (skip deleted topics). Pick the 5 most-asked question types, mixing marks (2/3/5).
  Work every solution yourself and check every number twice.
- Hook: 2 lines, ≤ 15 s. Only quote marks if CBSE publishes that weightage (unit weightage — say "unit" if the
  chapter shares one); otherwise lead with the most common mistake. No percentages or invented statistics.
- Narration lines: natural spoken Hindi in Devanagari, as in coord12. Technical terms written the way Rohit should
  say them (वी-बी-टी, डी-टू-एस-पी-थ्री), numbers in words, one idea per line, ≤ ~25 words per line.
- Scenes: `hook`, `intro` (scaffolded, keep as is), `q1`…`q5`, `mistakes` (4 lines: intro + 3), `outro`
  (scaffolded; replace only the tip: one real exam tip for this chapter, ≤ 30 words, still in `{"me": …}`), `endcard`.
- 2–3 pause/think lines across the questions (रोकिए / रुकिए / सोचिए) with the countdown and prompt bar on screen.
- Mid-video CTA line in q2 or q3 (copy coord12's line, change the subject: "<विषय> के पूरे मॉक पेपर…"). Point only to
  pages that exist: `ls *mock-papers*.html` and use the matching subject page in `seo.links`.
- Labels (`label`) on hook, q1–q5, mistakes and outro become YouTube chapters: short English, ≥ 10 s each.
- `seo`: same keys as coord12. Title = `<Chapter> Class <N> Important Questions + 3 Mistakes | CBSE Board`
  (≤ 100 chars, no year). Lead lines, related searches, links, tags, hashtags as in coord12.
  Start from the research pack: a pool entry's `research` in `longvid/plan.json` (for a sprint slot, the chapter's
  entry in `seo/youtube/topics.json`). Its `searches` are what students really type on YouTube: put the best
  "important questions" search in `seo.keyword` and the first lead line, use 2–3 others in `related`, and take
  `tags` / `hashtags` from it — but only searches this video truly delivers (never "one shot", JEE / NEET, or a
  sub-topic the 5 questions don't cover), and never a year.
- `thumb` (style "bold", scaffolded): `title` = the chapter split into 2 lines; `num_label` keeps HIGH-YIELD
  QUESTIONS; `hook` = a real question or number from the video (≤ 16 characters); a relevant `visual` SVG (graph,
  figure, circuit, structure; use `"molecule": {"center","ligand"}` only for an octahedral complex). Theme = the
  subject key in `thumb.py` THEMES.

- Write the `"shorts"` block too (GUIDE.md "Shorts cut from each video"): two hooks — the 3-mistakes scene and one
  question — each with its own spoken line, on-screen words and title. The checker reviews them with the script, and
  `python3 longvid/dedupe.py <id>` must find no REPEAT of an existing or planned reel.

## 2. Template

Fill `templates/<id>.html` scene by scene in coord12's markup (`.bar`, `.q` with `data-fx="zoom" data-z="1.05"`,
`.sol`, `table` rows built one at a time, `.cols`/`.col`, `.chip`, `.flab`, `.res`, `.math`, `.callout`, `.ans`,
`.prompt`, `.count`, `.cta`, `.mist`). Tie reveals to narration: `data-s` = line index, `data-w` = exact words from
that line (Devanagari substring) so the key number lights up when spoken; `data-fx="mark"` highlights, `glow` the
right answer, `pop` for new items. Fix the end card's playlist text to this subject.

## 3. Check before voicing (independent checker)

Run a checker subagent on the model named in the first line of `CHECKER_MODEL` at the repo root (Agent tool `model`; **fable** until 5 Jan 2027, then **opus**) with the spec and template: it must verify
every question, solution, number, unit and claim against NCERT/CBSE, that narration and screen agree, that nothing
is from a deleted topic, and that the Hindi reads naturally. Fix everything it finds. Then:

- `python3 longvid/render.py <id> --fill --preview 2,20,60,120,200,300` → look at the frames (layout, overflow,
  readability). The renderer must print no `WARN` lines; still-screen gaps should be under ~6 s (add `data-w` reveals).
- `python3 longvid/meta.py <id>` must print `OK` (it checks title, chapters and the format rules).
- Commit spec + template and push (attribution lines below).

## 4. Voice, render, package

- `python3 tools/longvid_make_voice.py <id>` (≈ 15–25 min: GitHub voices Rohit's lines and the owner's tip, then
  saves the clips; exits non-zero if any clip is missing — rerun it once if so).
- `python3 longvid/render.py <id> --sting` (≈ 7–10 min) → `longvid/build/<id>/<id>.mp4`. Pull 6 frames with ffmpeg
  across the video and look at them. Re-render only if something is wrong.
- `python3 longvid/thumb.py <id>` and look at `build/<id>/thumb.jpg`; `python3 longvid/meta.py <id>`.
- Commit and push everything except `build/` (it is ignored).
- Last: `python3 longvid/finish.py <id>` — stamps the spec as built, saves the small thumbnail preview and pushes
  the commit "longvid: <id> built — ready for review", which puts the video in the admin build feed.

## 5. Hand over

Send the owner, with SendUserFile: the MP4 (named `<Chapter> v1.mp4`), the thumbnail and `youtube.txt`, plus a
3-line note: slot and air date, the 5 questions in one line, anything you were unsure of. The video stays
"built" in the admin Long videos tab until he approves it. Do not mark it approved yourself.

Commit attribution (every commit):
```
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: <this session's link>
```
