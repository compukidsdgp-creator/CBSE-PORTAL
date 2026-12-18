# Engagement plan (owner asked 14 Dec 2026)

Baseline 13 Dec: YouTube 97 Shorts · 3,235 views · 31 likes · 0 comments. Instagram 45 reels · 97 likes · 4 comments.
Facebook: no numbers readable (token lacks insights permissions). Diagnosis: every post is a finished answer with a
passive "Save · Share" ask; threads are empty; most viewers are non-followers.
Owner's rule: replies fully automatic, but double-checked by Fable before posting — DONE 14 Dec
(`comments_kit.py to-verify / verify`, scheduled task "CBSEMock comment replies CHECKER (Fable)" 08:37 IST).

## Phase 0 — access (owner, ~20 min; give him the exact steps)
- [x] (16 Dec — Instagram views/reach/saves/shares now readable; Facebook gives views/likes/comments, not reel insights) Meta app token: add `instagram_manage_insights`, `read_insights`, `pages_read_engagement`
      (and confirm `pages_manage_engagement`, `instagram_manage_comments` via `comments_kit.py probe`).

## Phase 1 — tracking (17–19 Dec)
- [x] (18 Dec) `reel_stats.py` daily at 07:47 IST with a dated history in stats/history/ (120 days) — (reels + image posts), all three platforms; keep a dated history.
- [x] (18 Dec) Admin → Promote → 📊 Engagement tab: engagement rate, comments per 1,000 views, by platform / format / hour,
      top and bottom posts, comments waiting / answered, median reply time.

## Phase 2 — content changes (20–24 Dec)
- [ ] Captions: one specific question replaces "Save it · Share" (writer guides for WHY, PYQ, formula, mistake bank).
- [ ] PYQ: one of the two daily reels ends before the solution ("Comment A/B/C/D — solution in comments at 8 PM");
      post the solution as our comment.
- [ ] Our own first comment on every post carries the question / a small challenge.
- [ ] Replies end with a follow-up question; collect + reply three times a day (checker runs to match).

## Phase 3 — growth loops (January)
- [ ] Sunday challenge (pin the first correct answer).
- [ ] Test Centre "share my score" card.
- [ ] Two-week comparison of formats; keep the winners.
- [ ] Optional (owner, by hand): Stories polls / quiz stickers.

Target (aim, not promise): 3 comments per 1,000 views by end of January.
