# Long-video format (CBSEMock)

Every long video follows this shape. `meta.py` checks the script against it, and the renderer warns when the screen
stays still too long. It comes from the owner's review of the first video (22 Dec 2026).

## Order of scenes

1. **hook** (before the branded intro, 12–15 s). Open with the stake and a visual straight away: marks the chapter
   carries (official CBSE weightage only) and a wrong-vs-right example. Promise what the video delivers and say the
   viewer will score themselves out of N. Never invent statistics ("70% of students…"); `meta.py` flags percentages.
2. *(sting is inserted here by `render.py --sting`)*
3. **intro**: the greeting in the owner's own voice (`{"me": "…"}`), then one line on how to use the video
   (pause, try, then watch the method).
4. **questions**: one scene each. Add 2–3 pause or think cues across the video ("वीडियो रोकिए…", "सोचिए…",
   "रुकिए…"), shown with the countdown ring (`data-fx="count"`) and a prompt bar. For numericals, give the final
   answer first, then the working. Unit warnings are a short call-out, not a long line.
5. **mid-video call to action**: around the middle, one line pointing to cbsemock.org.in (link in description).
   Only promise what exists today: notes pages are mentioned only once they are published.
6. **mistakes**: the 3 common mistakes (teased in the hook).
7. **outro**: ask for the score in the comments ("0 to N"), ask for a like, mention the WhatsApp channel, and end
   with the owner's tip in his own voice.
8. **endcard**: silent, `"hold": 16`, two dashed slots for YouTube's end-screen elements (next video and
   subscribe). End screens are added in YouTube Studio, not by upload: use "Import from video" after the first one.

## Format v2 (owner, 2 Jan 2027 — from the YouTube comparison in seo/youtube/compare/real10)

Small channels that break through on "important questions" searches run 10–35 minutes; ours ran 7. From now on a
long video is **15–20 minutes**:

1. **hook** (12–15 s) as before.
2. **recap** — a 3–4 minute concept recap right after the intro: the definitions, formulas and results the questions
   use, one idea per screen, each lit as it is spoken. Label it "Quick recap".
3. **8–10 board questions** (2-, 3- and 5-mark mix, in rising difficulty). Call them PYQs (title, thumbnail, speech)
   only when every one of them is a real past CBSE board question with its year checked; otherwise "board-style".
4. mid-video pointer, **3 mistakes**, outro with "score out of N" (N = the number of questions), end card — as before.

Packaging v2: thumbnail style "face" (the owner's photo, `longvid/assets/owner_cutout.png`, rendered automatically
for every bold/face spec), `num` = the number of questions, Hindi punch line `punch` (default "ज़रूरी सवाल", must stay
true); title `<keyword> 🔥 Most Expected + 3 Mistakes | CBSE Board` (meta.py checks it). Topic demand is measured on
important-questions / PYQ searches only (longvid_topics.py WE_MAKE).

**Extending a finished 5-question video** (a change request whose note starts with "FORMAT V2"): keep every existing
scene and clip, add the recap scene after the intro and 3–5 new questions after the existing ones, renumber the spoken
question numbers and the score line ("दस में से…"), set `thumb.num` and the description, then the normal fix steps.

## On screen

- Nothing stays still for more than about 5 seconds while narration runs (`render.py` warns above 6 s).
- Light up the key number or word as it is spoken. Use `data-w="<words from the line>"` with `data-fx="mark"`
  (highlighter), `pop`, `glow` (the right answer turns green) or `pulse`.
- Build orbital boxes and table rows one at a time (`data-w` or `data-d` steps).
- Use `data-fx="zoom"` (about 1.05) to bring the question card forward while it is read, and `data-until` to let go.
- Strong/weak field and similar contrasts use the large `.flab` labels.

## Packaging

- Title: the searched keyword first, then the hook ("+ 3 Mistakes"), then "CBSE Board". No exam year anywhere
  visible (title, thumbnail, first description line, hashtags). Hidden tags may carry the year.
- Thumbnail: the "bold" style (`"style": "bold"` in the spec's thumb block, owner's pick 22 Dec 2026): 3D two-line
  subject title, a giant number on a red brush stroke ("5 HIGH-YIELD QUESTIONS"), a "⚠ 3 Common Mistakes" badge, a
  glossy visual, a red "CBSE BOARD" stamp and one `hook` bubble with a real question from the video
  ("μ = 0 or 4.90?"). No feature checklists or slogans: they can't be read at phone size. No ® on the logo.
  Upload two versions to YouTube Studio's Test & Compare and keep the winner.
- Chapters come from scene labels. Leave the intro and end card unlabelled.

## YouTube algorithm and SEO standard (owner, 29 Dec 2026)

What YouTube itself says it ranks on (YouTube Help, "Search and discovery"): **relevance** — how well the title, tags,
description and video content match the search; **satisfaction** — average view duration, average % viewed, likes and
post-watch surveys; **recommendations** — watch history and which videos the same viewers watch together. Every
rule below serves one of these. `meta.py` checks the ones a script can check (it must print OK before upload).

1. **Posting order = search demand.** `longvid/order.py apply` runs every day after the topic finder: every open slot
   gets the approved video with the highest demand (median views a day of the top recent YouTube results for that
   chapter, India — YouTube publishes no search volumes, so this is the measure), then the unreviewed ones in the same
   order. Uploaded slots and approved videos due in the next 2 days never move. The admin review list follows it.
2. **Keyword = a measured student search, word for word** (`seo/youtube/topics.json` suggestions for the chapter):
   "arithmetic progression class 10 important questions", not "progressions". Never a phrase the video does not
   deliver: no "one shot", "full chapter" or "marathon" for a 5-question video — viewers who expect more leave early,
   and early exits lower ranking. (checked)
3. **Title**: keyword first (≤ 75 characters, so it shows on a phone), then "+ 3 Mistakes", then "CBSE Board". No year. (checked)
4. **Description**: keyword in the first line; a 2–3 sentence opening (≥ 45 words) that also uses its variants;
   chapters from the real timeline (0:00 first, ≥ 3); links; "Also useful if you searched for" with real searches;
   3 hashtags. (checked)
5. **Tags**: 8–15 real searches including the keyword, ≤ 480 characters in total. (checked)
6. **The first 30 seconds decide the video**: the hook (12–15 s) shows the payoff question at once, the sting is short,
   no greeting before the hook. Pause cues and the mid-video pointer keep viewers watching; nothing is padded.
7. **Keep every promise**: the thumbnail question appears in the video, answers are NCERT-correct, the comment prompt
   ("your score out of 5") invites real replies.
8. **Watched together**: every video goes into its "Class N Subject" playlist (automatic); each Short links to its
   long video; descriptions link the portal page for the same chapter.
9. **Same days, same time**: Tue + Fri 5 PM, Sun 11 AM IST during the board sprint. Do not move slots by hand.
10. **Hindi audience**: Hindi audio language and Hindi captions on every upload (automatic); English keyword in the
    title because that is how students type it.
11. Studio-only extras the API cannot do (end screens, pinned comment, Test & Compare thumbnails) are optional for the
    owner, never required.

## Voices

Clips are named by voice + text (`clips.py`), so editing a line only re-voices that line:
run "Long video samples — Hindi voice (Rohit)" then "save voice clips" for Rohit's lines, and
"Long video — own-voice lines (IndicF5)" for the `me` lines.

## Upload thumbnail (owner, 23 Dec 2026)

The YouTube thumbnail is the default bold thumbnail — the one shown in the admin build feed
(`longvid/thumbs/<id>.jpg` is its 480 px preview). The upload automation regenerates it full size with
`python3 longvid/thumb.py <id>` (1280 × 720 JPEG, under YouTube's 2 MB limit) and sets it with thumbnails.set.
No other design is uploaded unless the owner asks for a specific video.

## Shorts cut from each video (owner, 24 Dec 2026)

Every video carries a `"shorts"` block with exactly two entries, written with the script and checked by the same
independent checker. `shorts.py` cuts them after upload; they join the Shorts pool (lane "Long Video Shorts", 3 PM
IST, never before the day after the long video airs) and link back to the full video.

    "shorts": [
      {"kind": "mistakes", "scene": "mistakes", "from": 1, "screen": "<on-screen hook>", "say": ["<spoken hook>"],
       "title": "<Shorts title> #shorts"},
      {"kind": "question", "scene": "q<n>", "from": 0, "screen": "...", "say": ["..."], "title": "... #shorts"}]

- **The hook is the first thing a student sees and hears, so it must make them stay.** One spoken Hindi line in the
  video's narrator voice, about 5 seconds (≤ 14 words), built from THIS clip's own content: the surprising fact,
  the trap, or the question itself ("दोनों में चार लिगैंड — फिर एक पैरामैग्नेटिक और दूसरा डायामैग्नेटिक क्यों?").
  Never generic ("आज का वीडियो बहुत ज़रूरी है"), never a promise the clip does not keep, never a statistic, never
  "this will come in the exam", never an exam year. Do not give the answer away in a question hook.
- `screen`: 3–7 English words, the hook in the words students type, shown big on the opening card and above the
  clip ("Same 4 ligands. Opposite magnetism?", "3 α–β slips that cost marks").
- `scene`: the mistakes scene, from line 1 (skips "अब तीन आम गलतियाँ…" — the hook replaces it); and one question
  scene, from line 0, whose hook + clip stays under about 75 seconds — pick the question with the most visible
  "aha" (a colour change, a surprising result, a classic trap).
- **Never a repeat (owner, 24 Dec).** A Short must not teach what one of our reels already teaches or is planned to
  (Mistake Bank, WHY, JEE-NEET WHY, Formula, campaign, PYQ reels and the PYQ master bank, the YouTube Shorts plan).
  `python3 longvid/dedupe.py <id>` must say no REPEAT; read any "close" match and judge it. If the question Short
  repeats, pick another question scene; if the mistakes Short repeats, use a second question Short instead
  (`"kind": "question2"`). The upload run refuses a repeat.
- `title`: keyword-first, what the clip actually shows, ≤ 100 characters, ends with `#shorts`, no year.
