# PYQ reels — writing guide (owner-approved format, 8 Dec 2026)

Two formats, each in English AND Hindi, rendered in real 3D by `pyq_reel.py` (engine in `pyq_src/engine/`).
The approved references are `pyq_src/specs/PYQ-001.json` (explainer) and `pyq_src/specs/FLASH-001.json` (flash). Match their shape, tone, length and caption style exactly.

## Explainer (one bank PYQ per reel, ~40–50 s) — `pyq_src/specs/PYQ-<nnn>.json` (id = the bank id)
- Fields: `id`, `src` (= bank id), `kind: "explainer"`, `exam` ("JEE" or "NEET"), `subject`, `chapter` (NCERT chapter name), `hero`, `accent`, `badge` ("JEE MAIN 2026 · 21 JAN · SHIFT 1" style, caps), `answer` (0–3), `trap` (0–3, the most tempting wrong option, ≠ answer), and `lang.en` / `lang.hi` each with: `tag`, `hook`, `question`, `options` (4), `steps` (1–3), `trap_note`, `end`, `caption`, `yt_title`, `beats` (+ Hindi: `steps_title`, `ok_label`, `trap_label`, `brand`).
- Beats, in this exact order: `hook, question, options, reveal, step1…stepN, trap, cta`. `say` is the narration, `cap` the short on-screen caption (≤ 50 characters).
- Hook says "Real <exam> <year> P Y Q" (English) / "… का असली पी वाई क्यू" (Hindi) and a 10-second challenge. Never invent statistics ("90% got it wrong" is not allowed).
- `question`: faithful to the bank text (same data, same meaning), shortened only if it stays exact. Maths in `$…$` (KaTeX). `options` exactly the bank's four, in order.
- `steps`: the bank's "30-Sec Shortcut & Trap" turned into 1–3 crisp steps that a student can redo in 10 seconds; every number recomputed in Python. `trap_note`: why the trap option is wrong, one line.
- Narration 60–130 words English (Hindi up to 150): ~40–50 s. Re-solve the question independently; if your answer differs from the bank's, do not write the reel — report it.
- Hindi: natural spoken Hindi with NCERT Hindi terms (not word-for-word). In `say` NO digits and NO Latin letters — write them as spoken in Devanagari (जे ई ई, पी वाई क्यू, दो हज़ार छब्बीस, एम सी स्क्वेयर). Symbols/maths allowed in `cap`, `question`, `options`, `steps`.
- `hero` (3D object above the card): `triangle` (relations/vectors/dimensions), `planet` (gravitation, orbits), `wave` (waves, SHM, optics, sound, EM waves, YDSE), `atom` (atomic structure, nuclei, periodic table, bonding, d/f-block, electrochemistry), `dna` (genetics, molecular biology, biotech, cells), `surface` (calculus, functions, 3D/coordinate geometry, probability), `crystal` (anything else). `accent` "#3fb6ff" (Physics), "#3ddc97" (Chemistry), "#a98bff" (Maths), "#ff6b8f" (Biology).
- `caption` (FB/IG/YouTube): first line "Real <exam> <year> PYQ (<date>, <shift>) — can you solve it in 10 seconds? ⏱️", the question in one line, "✅ Answer + the 10-second trick in the reel. ❌ Don't fall for option <X>!", "📘 Full solution & a new PYQ every day: https://cbsemock.org.in/pyq/", then 7–9 hashtags including #PYQ #JEEPYQ or #NEETPYQ, the exam/year tag, subject, chapter, #CBSEMock (Hindi adds #HindiMedium). `yt_title` ≤ 95 characters: "<Exam> <year> PYQ | <Chapter> | 10-second trick #Shorts".

## Flash recap (5 PYQs, ~50 s) — `pyq_src/specs/FLASH-<nnn>.json`, two a week (Wed + Sun)
- Recaps 5 explainer PYQs that are ALREADY POSTED and not yet in a flash reel, all of one exam (`pyq_series.py next` lists them). Group by subject when possible.
- `items`: `[{src, badge, answer}]`; per language `items: [{tag, q, options, key}]` (`q` condensed to ≤ 25 words with all data, `key` the one-line idea), `hook`, `end`, `key_label`, `caption`, `yt_title`, `beats`: `hook, q1, a1, …, q5, a5, cta`. Narration short: q-beat ≤ 7 words ("Two. Diameter halved. New g?"), a-beat ≤ 8 words ("D. Four g."). `hero` per the subject; `subject`, `title_en` (e.g. "Gravitation & Mechanics recap").

## Before committing (all must pass)
1. `python3 pyq_series.py check pyq_src/specs/<id>.json` → OK.
2. Engine set-up once: `(cd pyq_src/engine && npm i --no-save three@0.170.0 katex@0.16.11)`, `pip install kokoro-onnx soundfile playwright --break-system-packages` (Chromium is pre-installed).
3. `python3 pyq_reel.py <id> --lang en --preview <times>` with one time inside every beat (the JSON it prints gives the timeline) — LOOK at every still: nothing overlapping, maths renders, the card is readable, the 3D object does not cover text. English total 38–52 s (flash 45–58 s). Hindi voice is made on GitHub, so check Hindi text by rendering `--lang en` stills is not possible — instead re-read every Hindi field once more.
4. Re-solve the PYQ once more as a strict teacher.
