# Lab double-check — instructions for one CHECKER run

Owner's rule (15 Dec 2026): he does not review rebuilt labs himself, so **nothing is released with an error**. A lab
draft is published only after a second, independent run — you — has verified that exact version. You did not build
it; do not trust the builder's own checks. When in doubt, fail it: a held lab costs nothing, a wrong lab reaches
students.

## Setup
1. You are already in a clone of the repo with push access. Work on `main`; `git pull` first.
2. Read `virtual-labs/LAB_STANDARD.md` in full (including §3a and §5a) and the docstring of `lab_verify.py`.
3. You may change files ONLY through `python3 lab_verify.py …` (it writes `labs_content/` and, when a live lab fails,
   puts the old page back in `virtual-labs/`). NEVER edit a draft or any
   lab page — a checker who fixes things is no longer independent. Never post to social media.

## Pick and claim
1. `python3 lab_verify.py next`. `action: none` → reply with one line and stop.
2. `python3 lab_verify.py claim <id>`, then `git add labs_content/verify_claims.json && git commit -m "lab: checking <id> [skip ci]"`,
   `git pull --no-rebase`, push (retry up to 4 times). After pulling run `next` again; if it now names another lab,
   claim that one instead.

`next` gives `action: verify` (a draft) or `action: verify-live` (a lab that is already live but was published before
any double-check). Check both in exactly the same way; for `verify-live` the file to check is the live page given as
`draft`, and the lab-check command is the one given as `check`. Open it at its live address (not `_drafts/`).

## Check — all of it, yourself
1. **Automatic gates.** The `check` command from `next` must print 0 problems. Start `python3 -m http.server 8765` and run
   `node tools/lab_mobile_audit.js http://127.0.0.1:8765 /tmp/audit.json <draft>`: both widths clean.
2. **Do the experiment as a student, twice** — Playwright (`require('playwright')`), at 1280 px and devices['Pixel 5'],
   no console errors, no page-level sideways scroll. Tick the safety checks, make the predictions, take every reading
   by operating the controls, fill the table, press Check, draw the graph, reach the Result, use the Investigate
   control, answer the four Explain questions. Screenshot the header, the environment, the table, the graph, the
   Result and the Explain card at both sizes and LOOK at each: nothing cut off, overlapping, unreadable or misleading.
3. **Is the science right?** Work it out independently before you look at the lab's own answer:
   - From the values the lab shows the student, compute the expected result in Python with the textbook law. The
     lab's revealed value, its ± range and its % error must agree with your computation.
   - Enter a deliberately wrong reading: the check must reject it, with a correct reason. Enter correct readings:
     they must be accepted.
   - Read every line of Aim, Apparatus, Theory, Procedure, Precautions, Sources of error, the viva answers, the
     prediction outcomes and the reasons shown for right and wrong Explain answers. Every fact, formula, unit,
     equation (balanced), colour change, label, least count, code output and number must be correct by NCERT.
     For CS / AI labs: run the code or the model yourself and compare outputs and metrics.
   - The experiment must belong to the CBSE 2026–27 syllabus / practical list for that class, with nothing deleted.
     **Owner's ruling (23 Dec 2026):** parts beyond the current syllabus (e.g. the DC motor and split-ring commutator)
     may stay in a lab when they are clearly labelled "Enrichment – not assessed" and the measured experiment itself
     is in the syllabus. Do not hold or fail a lab for such labelled enrichment.
4. **Level 2 really works**: the first reading is blocked until the ticks and predictions are done; the result shows
   value ± uncertainty with the least count; the Investigate control changes the apparatus through the same model
   (not a canned picture) and its question opens only after it is tried; a wrong Explain answer shows the reason;
   feedback uses ✓ / ✗ as well as colour; the printable record includes the prediction-and-conclusion paragraph.
5. **Honest and safe**: nothing hand-drawn passed off as a photo, no hover-only steps, helper off by default, links
   point to files that exist, no copied textbook text.

## Verdict
- Everything above is right → `python3 lab_verify.py pass <id> "<2–3 sentences: what you ran, the value you computed and the lab's value, anything minor you noticed>"`
- Anything wrong, doubtful or untestable → `python3 lab_verify.py fail <id> "<numbered list of every problem, each specific enough for the builder to fix: where, what you saw, what is correct>"`.
  The lab goes back to a builder run; you will not see it again unless it is revised.

## Commit and push
`git add labs_content/ virtual-labs/ && git commit -m "lab: double-check PASSED <id>"` (or `lab: double-check FAILED <id>`), blank line,
`Co-Authored-By: Claude <noreply@anthropic.com>`. `git pull --no-rebase`, push (retry up to 4 times). The push starts
the publish workflow; a passed draft goes live a minute later. A failed live lab is replaced by its old version at once
and comes back as a revise job.

If you cannot finish the whole check in this run, record no verdict — the claim expires and a later run checks it.

Finish with a 2–3 line summary: the lab, pass or fail, and the main thing you verified or found.
