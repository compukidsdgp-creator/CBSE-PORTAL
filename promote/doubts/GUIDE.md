# Doubt Finder + own-channel replies — writer's guide (owner-approved approach, 8 Dec 2026)

The owner posts the **doubt replies** by hand from his own YouTube account (Admin → Promote → 🙋 Doubts).
**Own-channel replies** (comments on OUR Facebook/Instagram/YouTube posts) are posted automatically once you commit them
(Facebook today; YouTube/Instagram fall back to the admin panel until those permissions exist).

## Daily
1. `python3 comments_kit.py next` — shows the file to write, today's scanned candidates, recent replies, the own-channel queue,
   and every live portal page you may link.
2. Write `promote/doubts/<date>.json` (3–5 items) and, if the queue is not empty, `promote/own_comments/replies/<date>.json`.
3. `python3 comments_kit.py check promote/doubts/<date>.json` and `python3 comments_kit.py check-replies promote/own_comments/replies/<date>.json` → OK.

## Picking doubts
- Real academic doubts you can answer correctly in a few lines: a concept, a numerical, "how to solve…", "notes/PYQ for chapter X",
  "is X in the 2026–27 syllabus". Skip praise, requests to the creator ("sir make a video on…"), rants, anything personal, and
  anything you cannot answer fully in a comment.
- Spread across videos and subjects — at most 1 from the same video a day.
- Copy `video`, `short`, `video_title`, `channel`, `views`, `comment_id`, `author`, `comment`, `likes` exactly from the candidate.

## Writing a doubt reply (`reply`, plain text, 35–140 words)
- Answer the doubt **in the comment itself** — the student must be helped even if they never click. Exact physics/chemistry/maths,
  re-solved in Python where there are numbers; NCERT terms; CBSE 2026–27 syllabus.
- Warm, teacher's voice (the owner has 20 years of teaching). Same language as the student (Hindi/Hinglish if they wrote so).
  Never pose as a student or a topper; no guarantees; no statistics.
- **No link and no site name (rule since 31 Dec 2026).** Links in replies under other channels' videos are what YouTube's spam
  filter hides and strikes, and the same Google account runs our channel. The reply is pure help; people who want more tap the
  owner's channel name. No "subscribe", "check my channel" or similar either.
- Never mention or criticise the video's creator or other platforms. Every reply is written fresh (the check rejects look-alikes).
- `subject`: short label, e.g. "Physics · Class 12" or "JEE Maths".

## Own-channel replies (`promote/own_comments/replies/<date>.json`)
`{"replies": [{"key": "<key from the queue>", "reply": "…"}, {"key": "…", "skip": true}]}`
- Reply to every genuine comment: answer doubts properly (3–90 words), thank praise briefly and point to one useful page if natural.
- `skip: true` for spam, abuse, self-promotion, or comments that need no reply. Never argue.
- YouTube replies: no links (answer in words). Facebook replies: at most one link, only a live portal page, and only when it truly helps.
