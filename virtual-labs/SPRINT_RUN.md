# Lab sprint — instructions for one run

(The scheduled lab-sprint tasks point here. Owner's sprint of 16 Dec 2026: as many labs as possible rebuilt to the
latest approved format — the locked standard INCLUDING Level 2 — with the standard kept high.)

You are rebuilding ONE virtual lab in this run for the CBSEMock portal (https://cbsemock.org.in). The owner does not
review these labs himself. After you commit, a second, independent CHECKER run repeats the whole experiment and
verifies the science (`virtual-labs/SPRINT_VERIFY.md`); only then does the lab go live. A lab the checker fails comes
back as an `action: revise` job with its list of problems. Build so that it passes first time. Speed never justifies a weaker lab: if anything is not right, commit nothing.

## Setup
1. You are already in a clone of the repo with push access. Work on `main`; `git pull` first.
2. NEVER modify `resources/physics-xii-new.html`, `resources/ai-x.html` or `resources/cs-xii.html`, and never edit a
   live lab page directly. Touch only `virtual-labs/<subject>/_drafts/` and `labs_content/claims.json`
   (approvals.json only to remove an entry after a revision).
3. Read in full: `virtual-labs/LAB_STANDARD.md` (every rule is mandatory — especially §3a mobile-first and §5a
   Level 2), the reference lab `virtual-labs/physics/convex-lens-focal-length.html` (copy its shell, header design B,
   sections, styles, table / check / graph / result / viva / print-record patterns AND its Level 2 parts: the
   "Before you start" card with safety ticks and predictions, the ± result box, the Investigate switch and the
   "Explain with your own data" card), `lab_registry.py`, `lab_check.py`, `tools/lab_mobile_audit.js`.
   If a Level 2 lab of the SAME subject is already live, open one and match its feel.

## Pick and claim the lab (before any building)
1. `python3 lab_registry.py next`. `action: none` → reply with one line and stop.
2. Claim at once: `python3 lab_registry.py claim <id>`, then
   `git add labs_content/claims.json && git commit -m "lab: claim <id> [skip ci]"`, `git pull --no-rebase`, push
   (retry up to 4 times). If after pulling `python3 lab_registry.py next` no longer returns your lab (another run took
   it), pick again and claim the new one. Many runs are working at the same time today — never build a lab you have
   not claimed.
3. Then:
   - `action: revise` → open the draft named in `draft`, apply EVERY point of the owner's `note`, keep it a draft, then
     delete that lab's entry from `labs_content/approvals.json`. Commit first line: `lab: revise <Subject> — <title>`.
   - `action: build` → read the old lab at `file` to learn the topic and anything good worth keeping (for CS
     lab-07/25/33 the reference features listed in the standard MUST be kept), then build the new lab from scratch at
     `draft_path`. Same topic, same purpose, CBSE 2026–27 syllabus. Commit first line: `lab: draft <Subject> — <title>`.
   - `action: new` → a brand-new lab the owner asked for (`labs_content/new_labs.json`): there is no old page. Build it
     from scratch at `draft_path` from its `brief` (class and topic given there), to exactly the same standard and
     checks as a rebuild. Commit first line: `lab: draft <Subject> — <title> (new)`. The double-check and publishing
     work as for any other draft; publishing creates the live page.

## The lab must
- Use header design B with an inline SVG scene of THIS experiment's real apparatus (animated subtly), the gold/white
  H1, chips, CTA to #lab, and the 4-step strip naming this lab's real stages.
- Have a realistic concept-native environment as in the standard's subject table (bench / glassware / microscope /
  geometry box / real code execution with pinned Pyodide or sql.js / real in-browser model training), driven by the
  real law / reaction / algorithm with realistic imperfections; the student measures / reads and types readings;
  hidden unknown per session where sensible; helper switch off by default; progress in try/catch localStorage.
- Be fully mobile-optimised (§3a): works at 360 and 390 px, no page-level sideways scroll (wide apparatus in its own
  scroller with a swipe hint), all controls and SVG hotspots ≥ 40 px touch area, no text under 12 px, 16 px inputs,
  panels stack, readable zoom views, no hover-only interactions.
- Have the observation table, "Check my …" validation with reasons, graphs where the practical has them, Result with
  reveal + % error, Aim / Apparatus / Theory / Procedure / Precautions / Sources of error, ≥ 8 viva questions,
  Keep-going links to files that exist, and the printable practical record.
- Be Level 2 (§5a), all six parts, written for THIS experiment: safety and set-up check + "In the real lab" note;
  two predictions made before the first reading (which is blocked until they are done); result as value ± uncertainty
  with the least count stated (for CS / AI: repeated runs and a range); one genuine Investigate what-if driven by the
  same model; "Explain with your own data" with the predictions beside the student's numbers and four checked
  questions; access for every student (✓ / ✗ as well as colour, aria-live feedback, keyboard, :focus-visible).
- Be a draft: `<meta name="robots" content="noindex, nofollow">`, `<meta name="cbse-lab-standard" content="2026-11">`,
  `<meta name="cbse-lab-level" content="2">`, and the `div.lab-draft` bar as the first element in body (exact markup
  in the standard). Paths inside `_drafts/` are one level deeper: use `../../../` to reach the site root.
  (The publish step removes the draft bar and fixes the paths when it goes live.)

## Check before committing (all must pass — the lab goes live straight after)
1. `python3 lab_check.py <draft>` must print 0 problems.
2. Start `python3 -m http.server 8765` in the repo. `node tools/lab_mobile_audit.js http://127.0.0.1:8765 /tmp/audit.json <draft>`
   — both widths must show doc 0, no overflowing elements, no small text, and no small tap targets except
   non-interactive labels / checkboxes inside clickable labels. Fix and re-run until clean.
3. Playwright (pre-installed, `require('playwright')`): open the draft at 1280 px and devices['Pixel 5']; no console
   errors; complete the whole experiment once programmatically — ticks and predictions → set up → readings → check →
   graph → result → Investigate → the four Explain questions (one wrong on purpose, to see the reason appear) — and
   confirm the result and the ± range are correct; screenshot the header, the environment, the graphs and the Explain
   card at both sizes and LOOK at them; fix until clean.
4. Examiner's pass: re-verify every number, equation, reaction, label, unit and code output as a strict CBSE teacher
   who did not build it would; check the experiment is in the 2026–27 practical syllabus. Anything you are not sure
   is correct: fix it, remove it, or do not commit.

## Commit and push
Stage only the draft file (and approvals.json for a revision). Commit message: first line as above, blank line,
`Preview: https://cbsemock.org.in/<draft path>`, blank line, `Co-Authored-By: Claude <noreply@anthropic.com>`.
`git pull --no-rebase` then push; retry up to 4 times. The lab is published at the old lab's address once the double-check has passed it.

## If something goes wrong
If you cannot finish to this standard in this run (e.g. usage limit), commit nothing more — the claim expires after
8 hours and a later run picks the lab up again. Never post to social media.

Finish with a 2–3 line summary: which lab, what the environment does, what the Investigate what-if is, and anything
you were unsure about.
