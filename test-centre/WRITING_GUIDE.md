# JEE / NEET Test Centre — writing and verifying papers

The Test Centre is the portal's flagship. A wrong answer key or a flawed question here damages the owner's
name with exactly the students he most wants to win. **Correctness beats speed and volume, always.** If a
question cannot be made certainly correct, it is not written.

Pipeline: `tc_papers.py` (read its docstring). A paper is written in parts by **writer** runs; every part is
then solved again, blind, by a separate **verifier** run. Only fully verified papers are assembled and released.

## 1. Before writing anything (writer)

1. Confirm the current pattern from the official source, once per run: search for the NTA information
   bulletin of the exam year (JEE Main 2027 / NEET UG 2027) on nta.ac.in / jeemain.nta.nic.in / neet.nta.nic.in.
   The pipeline assumes — JEE Main Paper 1: per subject 20 MCQ (Section A) + 5 numerical (Section B, all
   compulsory), +4 / −1 for both, 180 min, 300 marks. NEET UG: 180 MCQ (Physics 45, Chemistry 45, Biology 90),
   +4 / −1, 180 min, 720 marks. **If the official bulletin says otherwise, write nothing and report the difference.**
   If the bulletin for the exam year is not published yet, follow the most recent official bulletin and syllabus,
   and say so in your run summary (the owner re-checks the pattern when the new bulletin appears).
2. Use the official syllabus for that exam year (NTA JEE Main syllabus; NMC/NTA NEET UG syllabus). Nothing
   outside it. Deleted topics stay deleted.

## 2. What a part must contain

File: `test-centre/src/<paper>/<part>.json`

```json
{"paper": "jee-main-01", "part": "phy", "subject": "Physics", "status": "written", "written_on": "2026-12-10",
 "questions": [
  {"id": "jee-main-01-phy-01", "type": "mcq", "topic": "Rotational motion", "difficulty": "medium",
   "q": "…", "options": ["…", "…", "…", "…"], "answer": 2, "solution": "…"},
  {"id": "jee-main-01-phy-21", "type": "num", "topic": "Current electricity", "difficulty": "hard",
   "q": "… (in Ω) is ______.", "answer": 484, "solution": "…"}
 ]}
```

- `answer`: for `mcq` the index 0–3 of the correct option; for `num` an **integer**. If the exact value is not
  an integer, the question must say how to round ("rounded off to the nearest integer") or ask for a scaled
  integer ("x × 10⁻³; the value of x is"), as real papers do.
- MCQs first (numbered 01…), then numericals. Counts come from `tc_papers.py next write`.
- Maths and chemistry notation: Unicode (× ÷ √ π θ λ μ Ω ° → ⇌ ≤ ≥ ∫ Σ ½) with `<sub>` / `<sup>`. No LaTeX,
  no images, no tables. A question that needs a figure must be rewritten so the words describe it completely,
  or not used.

## 3. Standard of each question

- **Original.** Never copy or lightly reword a past paper, a coaching module, a textbook exercise or anything
  in this repo's question banks. Standard ideas are fine; the situation, numbers and wording must be yours.
- **Exam level.** Like a real recent paper of that exam: for a 25-question JEE part roughly 7 easy, 12 medium,
  6 hard; for a NEET part roughly 40% easy, 45% medium, 15% hard. NEET Biology stays close to NCERT lines
  (statements, match-the-column, assertion–reason styles are welcome), but wording is original.
- **Spread.** Cover the subject's units in proportion to recent papers' weightage; no chapter more than 3
  questions in a part; across the parts of one paper no topic is repeated.
- **One defensible answer.** Exactly one option correct; the three distractors come from real mistakes
  (sign error, wrong formula, unit slip, a common misconception), never from nonsense. No "all/none of the
  above". Correct options spread evenly over the four positions.
- **Fully specified.** All data given, units stated, standard constants supplied when needed (g, R, h, c,
  atomic masses…), no ambiguity about what is asked.
- **Solution.** 2–6 lines a student can follow: the method, the key steps with numbers, the final answer with
  unit, and the trap behind the most tempting wrong option.

## 4. Proving correctness (writer)

- Every number is computed in Python (no mental arithmetic), from the data in the question, and must equal
  the keyed answer exactly; for MCQs also compute each distractor's "mistake path" to be sure no distractor
  accidentally equals the right value or another option.
- Every factual statement (biology, inorganic, definitions) is checked against NCERT wording; if two NCERT
  editions or common books disagree, do not use the item.
- After writing, re-solve every question from the question text alone, as a student would.
- `python3 tc_papers.py check <paper>/<part>` must print OK.

## 5. Verifying (a different run from the writer)

1. `python3 tc_papers.py blind <paper>/<part>` — read ONLY this output first. Do **not** open the part file yet.
2. Solve every question independently (Python for all numbers; NCERT for facts). Save your answers as
   `{"<id>": <answer>, …}` and run `python3 tc_papers.py verify <paper>/<part> answers.json`.
3. For each disagreement, and for any question you found unclear, out of syllabus, ambiguous, having two
   correct options or no correct option — now open the part file and work it through a third time:
   - writer's key or solution is wrong but the question is sound → correct `answer` / `solution` in the file,
     add `"verify_note": "<what was wrong>"` to that question;
   - the question itself is flawed in any way → `python3 tc_papers.py hold <paper>/<part> <id> "<reason>"`.
     A writer run will replace it; the part is then verified again from the start.
   - you were wrong → nothing to change.
4. Also read every solution: it must be correct, complete and teach the method. Fix weak ones.
5. Run `verify` again. It marks the part verified only when every answer agrees, nothing is on hold and
   `check` passes. Then `python3 tc_papers.py assemble`.

When in doubt, hold. A held question costs one more run; a wrong key costs the owner's reputation.

## 6. Fixing holds (writer, `action: fix`)

Replace each held question with a new one on a different idea from the same unit (same `id`, same type),
remove its `hold` key, re-prove every question you touched, keep `"status": "written"`, run `check`.

## 7. Never

Never edit `test-centre/engine.html`, the hub, other parts, or anything outside `test-centre/src/` and
`test-centre/papers/` (papers only through `assemble`). Never mark your own part verified. Never touch
`resources/physics-xii-new.html`, `resources/ai-x.html`, `resources/cs-xii.html`. Never post to social media.
