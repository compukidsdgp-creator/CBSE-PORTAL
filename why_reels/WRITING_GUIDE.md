# WHY? reels — writing guide (daily backup production)

The WHY? series is the channel's best performer on Facebook ("Why is sin²θ + cos²θ = 1?" reached 1.27 lakh plays,
"Why is circle area πr²?" ~6 k, while other formats get 50–300). Every new reel must keep that formula.

**Plan:** `formula-posts/why/plan.json` — the owner's 132-topic pool in priority order. `python3 why_backup.py next`
gives the topic to make. Entries with `skip` are never made; entries with `guard` carry a rule you must follow.
Entries with `first` are the owner's fast lane (famous formulas every student has memorised but never seen explained —
the pattern of the viral reels): they are written before everything else and posted as soon as they are rendered.
Ranks 133+ come from the owner's most-searched list (13 Dec 2026); their `concept` is a visual idea, not a script —
check every fact against NCERT as usual.
**Output:** `why_reels/<short_name>.py` with `PLAN_RANK = <rank>`, rendered into
`formula-posts/why/backup/<rank:03d>_why_<short_name>.mp4` + `.txt` caption. Posting takes the backup automatically
once the main queue (`formula-posts/why/queue/`) is empty.

## Reference reels (read 2–3 before writing)
`why_reels/trig_identity.py` (the viral one), `trig_sec.py`, `sin30_half.py`, `elevation_depression.py`,
`stomata_close.py`, `blue_sky.py`. Engine: `why_kit.py`.

## Module format
```python
TITLE = "Why is the sky RED at sunset?"     # or r"...$math$..."; ≤ 6 words + subject keyword in CAPS
TAGS = "Class 10 Science"
PLAN_RANK = 1
BEATS = [ (key, narration, on-screen caption, min_seconds), ... ]   # hook first, "end" last
CAPTION = """emoji WHY? — question … 3–6 short lines … chapter + class … save/share … site + Telegram … hashtags"""
def draw(c): ...                               # the animated picture
```
Optional: `END_TEXT` (end-card pill), `END_Y`, `PART` (series badge).
Drawing helpers (see the reference reels): `c.area(cx, cy, width)` gives the drawing axes; `c.phase(beat, a, b)`
0→1 progress inside a beat; `c.at(beat)`; `c.text(x, y, s, size, color, alpha)`; `c.steps([...], ys=...)` for the
equation steps at the bottom; `ease`, `lerp`, `outline`; colours CYAN GOLD PINK GREEN PURPLE WHITE GREY.

## Standard (non-negotiable)
- **One picture explains it.** The hook asks the question in ≤ 3 s; the animation builds the answer step by step; the
  last beats state the result and the board-exam use. 30–45 s total (the viral reel is 43 s). 7–9 beats.
- **Accuracy first.** CBSE 2026–27 rationalised syllabus; never animate deleted topics. Check every fact against NCERT;
  compute every number in Python. If a plan title's premise is wrong, fix the framing (say so in the commit) or skip
  it by adding `"skip"` with the reason to that plan entry.
- **No duplicates.** Before writing, read the TITLE of every module in `why_reels/` (60+ already exist). If the topic is
  already covered, add `"skip": "already made: <module>"` to the plan entry and take the next one.
- Narration: plain spoken English, ≤ 18 words per beat, written as it should sound (Kokoro reads it literally:
  "sine thirty", "H two O"). Symbols only in on-screen text.
- Layout: nothing overlaps the title, the badge area, the step lines or the end pill; labels ≥ 18 pt; everything
  inside the frame.
- Caption: same shape as `formula-posts/why/queue/68_why_stomata_close.txt`; ends with
  `🌐 Free notes & mock papers → https://cbsemock.org.in` and `📲 Telegram: t.me/cbsemockportal`, then 6–8 hashtags
  starting `#WhySeries #CBSEMock`.

## Hindi version (every new reel gets one)
Add a `HINDI = {...}` block at the end of the module (copy the shape from `trig_identity.py`):
```python
HINDI = {"title": "… क्यों?",                 # Devanagari + the formula; ≤ 30 characters
         "part": "भाग 2 · … सीरीज़",          # only if the English has PART
         "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
         "beats": {"hook": ("spoken Hindi", "on-screen Hindi"), ...},   # EVERY key of BEATS, same order
         "caption": """… Hindi caption, same shape as English, + #HindiMedium …"""}
```
- Spoken text (`say`): natural everyday Hindi a CBSE Hindi-medium student hears in class — NCERT Hindi terms
  (त्रिज्या, कर्ण, समकोण त्रिभुज, प्रकाश संश्लेषण), English symbols written as spoken in Devanagari ("साइन थीटा",
  "पाई आर स्क्वेयर्ड", "एच टू ओ"). No digits/symbols in `say`; ≤ 18 words; Parler-TTS reads it literally.
- On-screen text (`cap`): Devanagari with the maths/chemistry symbols (sin θ, πr², H₂O). Keep it as short as English.
- No "tomorrow / Part 3 tomorrow" timing in Hindi — Hindi reels post on their own schedule (Sun/Wed/Fri 8 PM).
- Check: `python3 why_kit.py --reel <name> --lang hi --preview /tmp/h` (silent stills with the Hindi burned in).
  The Hindi voice and video are made by the "WHY? Hindi" workflow on push; you only commit the module.

## Check, render, commit
1. `python3 why_kit.py --reel <name> --preview /tmp/p` → LOOK at every still (2 per beat). Fix until clean.
2. `python3 why_backup.py render-missing` (renders into the backup, writes the caption .txt). Watch one or two frames
   of the final MP4 (`ffmpeg -ss <t> -i <mp4> -frames:v 1 /tmp/f.png`). Length 30–45 s.
3. Commit the module, `formula-posts/why/plan.json` (if you added skips) and the new backup .mp4 + .txt:
   first line `why: backup #<rank> <short title>`, blank line, `Co-Authored-By: Claude <noreply@anthropic.com>`.
   `git pull --no-rebase`, push (retry up to 4 times). A workflow sends the owner a private Telegram preview.

## JEE / NEET WHY? series (premium look) — `competitive.py`
Library: `competitive/library.json` (owner's sheet, cleaned). `python3 competitive.py next` gives the idea to make.
Only JEE and NEET; CA / MBA / B.Tech rows are `parked` (future second channel) — never make them here.
- File: `why_reels/jee_<short>.py` or `why_reels/neet_<short>.py` with `EXAM = "JEE"` / `"NEET"` and
  `COMP_ID = <library id>`. No `PLAN_RANK`, no `HINDI` (Hindi comes later, if the owner asks).
- `EXAM` switches on the premium 2.5D look (premium.py): gradient + light shafts + bokeh background, exam badge.
  Use its helpers: `P.sphere` (lit 3D ball), `P.shadow`, `P.glow`, `P.label` (outlined, glowing label),
  `P.axes3d` + `P.ball3d` for real 3D (molecules, fields, helices, orbits — rotate with `azim` over time),
  `P.ease_io`, `P.spring`. Reference reels: `jee_weightless.py`, `jee_water_angle.py`, `neet_dna_semicons.py`.
- Accuracy: JEE Main 2026 / NEET UG 2026 syllabus (NTA/NMC). Compute every number. If the library premise is wrong,
  fix the framing and note it in the library entry (`fix`), or set `status: "dropped"` with the reason.
- **0–3 s hook (mandatory):** the FIRST beat is `("challenge", <say>, <cap>, 2.6)` calling out the audience —
  Physics/Chemistry: "J E E and NEET aspirants, can you answer this?" · Maths: "J E E aspirants, can you answer this?" ·
  Biology: "NEET aspirants, can you answer this?" (caption e.g. "JEE + NEET aspirants — can you answer this?").
  Its HINDI beat comes first too: say "जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!" (or जे ई ई / नीट alone),
  cap "JEE + NEET की तैयारी? इसका जवाब दो!". Use `premium.HOOK_SAY` / `HOOK_SAY_HI` / `HOOK_CAP_HI` with
  `premium.audience(mod)`. why_kit draws the call-out (big glowing ?, "JEE + NEET ASPIRANTS", 3-2-1 ring) by itself;
  draw(c) must show nothing until the "hook" beat (scene alphas start from `c.phase("hook", …)`).
- Length 38–46 s after the challenge beat; 7–8 beats + challenge; narration ≤ 16 words per beat (Kokoro is slow); labels ≥ 20 pt; drawing big enough
  to read on a phone (check the stills!). `END_TEXT = "Follow for more JEE WHY? videos"` (or NEET).
- Caption: same shape as the reference reels, first line `🎯 JEE WHY? — …` / `🧬 NEET WHY? — …`, hashtags start
  `#JEEWhy` or `#NEETWhy`, then `#WhySeries #CBSEMock`.
- Check: `python3 why_kit.py --reel <name> --preview /tmp/p` and look at every still. Pushing the module makes the
  "JEE/NEET WHY? — render" workflow render it and send the owner a Telegram preview.
