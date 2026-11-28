#!/usr/bin/env python3
"""
yt_posts_kit.py — the weekly "YouTube Posts Kit": 7 ready-to-schedule posts for the CBSEMOCK channel's Posts tab.

YouTube has no public API for posts yet (pilot only, general availability planned for 2027), so the owner schedules
them in YouTube Studio once a week (Create → Create post → ▾ next to Post → Schedule post). This script prepares
everything to paste: a blend of 3 image posts, 2 quizzes and 2 polls, one a day at 4:30 PM IST.

    python3 yt_posts_kit.py build [--monday YYYY-MM-DD]   write youtube/posts/<monday>.json (next week by default)
    python3 yt_posts_kit.py send  [--monday YYYY-MM-DD]   send the kit to the owner's private Telegram chat
    python3 yt_posts_kit.py show  [--monday YYYY-MM-DD]

Sources (nothing new is invented): quiz = MCQs from the mock-paper bank that have already appeared in a published
paper; image = Formula Board cards and approved Mistake Bank reels; poll = topic choices from the WHY? plan and a
fixed set of study polls. Used items are remembered in youtube/posts_used.json so nothing repeats.
"""
import json
import os
import random
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
IST = timezone(timedelta(hours=5, minutes=30))
OUT_DIR = ROOT / "youtube" / "posts"
USED = ROOT / "youtube" / "posts_used.json"
SITE = "https://cbsemock.org.in"
TIME = "16:30"
WEEK = ["image", "quiz", "poll", "image", "quiz", "poll", "image"]      # Mon … Sun
IMAGE_KIND = ["formula", "mistake", "formula"]                            # 1st, 2nd, 3rd image post of the week
OPT_MAX, Q_MAX = 65, 300                                                  # keep within YouTube's post limits
SUBJ = {"class10_maths": ("Class 10", "Maths"), "class10_science": ("Class 10", "Science"),
        "class12_physics": ("Class 12", "Physics"), "class12_chemistry": ("Class 12", "Chemistry"),
        "class12_maths": ("Class 12", "Maths"), "class12_biology": ("Class 12", "Biology")}

STUDY_POLLS = [
    ("How many hours do you study on a school day?", ["Less than 2 hours", "2–4 hours", "4–6 hours", "More than 6 hours"]),
    ("Which subject needs the most revision right now?", ["Maths", "Science / Physics", "Chemistry", "Biology"]),
    ("How many full mock papers have you solved this month?", ["None yet", "1–2", "3–5", "More than 5"]),
    ("When do you study best?", ["Early morning", "Afternoon", "Evening", "Late night"]),
    ("What helps you remember a formula?", ["Understanding WHY it works", "Writing it again and again", "Solving questions", "Flash cards"]),
    ("Which part of the board paper worries you most?", ["Case-study questions", "Assertion–Reason", "Long answers (5 marks)", "Finishing on time"]),
    ("How do you revise a chapter?", ["Read notes, then questions", "Questions first", "Watch videos", "Make my own notes"]),
    ("Which kind of Short should we make more of?", ["WHY? explainers", "Formula revision", "Board-exam mistakes", "Exam strategy"]),
    ("How far is your syllabus revision?", ["Not started", "About a quarter", "About half", "Almost done"]),
    ("What do you do with a wrong answer in a mock test?", ["Note it in a mistake book", "Re-solve it later", "Check the solution once", "Move on"]),
]


def jload(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


def jsave(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def next_monday(today=None):
    t = today or datetime.now(IST).date()
    return t + timedelta(days=(7 - t.weekday()) % 7 or 7)


# ── Quiz: MCQs already published in a paper ──────────────────────────────────
def strip_opt(o):
    return re.sub(r"^\(?[A-D]\)\s*", "", o).strip()


def quiz_pool(used):
    usage = jload(ROOT / "question-bank" / "usage_log.json", {})
    today = datetime.now(IST).date().isoformat()
    published = {qid for qid, u in usage.items() if u.get("date", "9999") <= today}
    pool = []
    for key, (cls, subj) in SUBJ.items():
        d = jload(ROOT / "question-bank" / f"{key}.json", {})
        for q in d.get("questions", []):
            if q.get("type") != "MCQ" or q["id"] not in published or q["id"] in used:
                continue
            opts = [strip_opt(o) for o in q.get("options", [])]
            text = " ".join(q["text"].split())
            if len(opts) != 4 or len(text) > Q_MAX or any(len(o) > OPT_MAX or not o for o in opts):
                continue
            if re.search(r"figure|diagram|graph shown|given below|following table", text, re.I):
                continue
            correct = "ABCD".index(q["answer"].strip("() ")[0])
            pool.append({"id": q["id"], "cls": cls, "subject": subj, "chapter": q.get("chapter", ""),
                         "question": text, "options": opts, "correct": correct})
    return pool


# ── Images ───────────────────────────────────────────────────────────────────
def formula_pool(used):
    import formula_board_page as F
    out = []
    posted = {Path(p).stem for p in (ROOT / "formula-posts" / "posted").glob("*")}
    for slug, src in F.collect():
        img = ROOT / "formula-board" / "img" / f"{slug}.jpg"
        if slug in used or not img.exists():
            continue
        d = F.describe(src.stem)
        if d["subject"] == "other" or d["cls"] not in ("10", "12"):     # board classes only (some cards are Class 9/11)
            continue
        out.append({"slug": slug, "image": str(img.relative_to(ROOT)), "topic": d["topic"], "subject": d["subject"],
                    "cls": d["cls"], "posted": src.stem in posted})
    out.sort(key=lambda x: (not x["posted"], x["slug"]))       # cards already posted elsewhere first
    return out


def mistake_pool(used):
    try:
        import mistake_bank as MB
        items = MB.admin()["items"]
    except Exception:
        return []
    out = []
    for it in items:
        thumb = ROOT / "mistake_reels" / "thumb" / f"{it['id']}-en.jpg"
        if it["state"] != "approved" or "en" not in (it.get("posted") or []) or it["id"] in used or not thumb.exists():
            continue
        out.append({"id": it["id"], "number": it["number"], "title": it["title"], "badge": it.get("badge", ""),
                    "image": str(thumb.relative_to(ROOT))})
    return sorted(out, key=lambda x: x["number"])


# ── Polls ────────────────────────────────────────────────────────────────────
def topic_poll(used):
    """'Which WHY? should we explain next?' — 4 topics from the WHY? plan that are not yet posted."""
    plan = jload(ROOT / "formula-posts" / "why" / "plan.json", {}).get("reels", [])
    import why_backup as WB
    made = set(WB.modules())
    cands = [r for r in plan if not r.get("skip") and r["rank"] not in made]
    cands = [r for r in cands if len(r["title"]) <= OPT_MAX - 2]
    if len(cands) < 4:
        return None
    pick = cands[:4]
    key = "topics:" + ",".join(str(r["rank"]) for r in pick)
    if key in used:
        pick = cands[4:8] if len(cands) >= 8 else pick
        key = "topics:" + ",".join(str(r["rank"]) for r in pick)
    return {"id": key, "question": "Which one should we explain next in a WHY? Short? 👇",
            "options": [r["title"] for r in pick]}


def study_poll(used):
    for i, (q, opts) in enumerate(STUDY_POLLS):
        if f"study:{i}" not in used:
            return {"id": f"study:{i}", "question": q, "options": opts}
    return None


# ── Build ────────────────────────────────────────────────────────────────────
def days_to_boards(d):
    return (date(2027, 2, 15) - d).days


def build(monday=None):
    monday = monday or next_monday()
    used = jload(USED, {"quiz": [], "formula": [], "mistake": [], "poll": []})
    for k in ("quiz", "formula", "mistake", "poll"):
        used.setdefault(k, [])
    rnd = random.Random(monday.toordinal())
    quizzes = quiz_pool(set(used["quiz"]))
    rnd.shuffle(quizzes)
    formulas = formula_pool(set(used["formula"]))
    mistakes = mistake_pool(set(used["mistake"]))
    posts, img_n, quiz_subjects = [], 0, set()
    poll_turn = 0
    for i, kind in enumerate(WEEK):
        day = monday + timedelta(days=i)
        p = {"date": day.isoformat(), "day": day.strftime("%A"), "time": TIME, "type": kind}
        if kind == "quiz":
            q = next((q for q in quizzes if q["subject"] + q["cls"] not in quiz_subjects), quizzes[0] if quizzes else None)
            if not q:
                continue
            quizzes.remove(q); quiz_subjects.add(q["subject"] + q["cls"]); used["quiz"].append(q["id"])
            p.update({"title": f"Quiz · {q['cls']} {q['subject']} · {q['chapter']}", "question": q["question"],
                      "options": q["options"], "correct": q["correct"],
                      "explanation": f"From a CBSEMock {q['cls']} {q['subject']} mock paper ({q['chapter']}). Free papers: {SITE}/free-mock-papers/"})
        elif kind == "poll":
            pl = (topic_poll if poll_turn == 0 else study_poll)(set(used["poll"])) or study_poll(set(used["poll"]))
            poll_turn += 1
            if not pl:
                continue
            used["poll"].append(pl["id"])
            p.update({"title": "Poll", "question": pl["question"], "options": pl["options"]})
        else:
            want = IMAGE_KIND[img_n % len(IMAGE_KIND)]
            img_n += 1
            if want == "mistake" and mistakes:
                m = mistakes.pop(0); used["mistake"].append(m["id"])
                p.update({"title": f"Mistake Bank #{m['number']:02d}", "image": m["image"],
                          "text": (f"⚠️ Board-exam mistake #{m['number']:02d}: {m['title']}\n"
                                   f"{m['badge']}\n\nStudents lose marks here every year. Watch the fix in our Shorts, "
                                   f"and see all the common mistakes 👉 {SITE}/mistake-bank/\n\n#CBSE #BoardExam2027 #CBSEMock")})
            elif formulas:
                seen = {x.get("subj_key") for x in posts}
                f = next((x for x in formulas if x["subject"] + x["cls"] not in seen), formulas[0])
                formulas.remove(f); used["formula"].append(f["slug"]); p["subj_key"] = f["subject"] + f["cls"]
                subj = {"maths": "Maths", "cs": "Computer Science", "ai": "AI"}.get(f["subject"], f["subject"].title())
                cls = f"Class {f['cls']} " if f["cls"] else ""
                left = days_to_boards(day)
                p.update({"title": f"Formula card · {cls}{subj} · {f['topic']}", "image": f["image"],
                          "text": (f"🧮 {cls}{subj}: {f['topic']}\nSave this card for your revision 📌\n\n"
                                   f"⏳ {left} days to the CBSE boards. Every formula card in one place 👉 {SITE}/formula-board/\n\n"
                                   f"#CBSE #{(cls + subj).replace(' ', '')} #BoardExam2027")})
            else:
                continue
        posts.append(p)
    kit = {"monday": monday.isoformat(), "generated": datetime.now(IST).isoformat(timespec="minutes"),
           "how_to": "YouTube Studio (computer) → Create → Create post → choose Image / Poll / Quiz → paste → ▾ next to Post → Schedule post → set the date and 4:30 PM IST.",
           "posts": posts}
    jsave(OUT_DIR / f"{monday.isoformat()}.json", kit)
    jsave(USED, used)
    print(f"[kit] week of {monday}: " + ", ".join(f"{p['day'][:3]} {p['type']}" for p in posts))
    return kit


def send(monday=None):
    monday = monday or next_monday()
    kit = jload(OUT_DIR / f"{monday.isoformat()}.json", None)
    if not kit:
        sys.exit(f"no kit for {monday}")
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    import tg_photo
    def msg(text):
        if not (tok and chat):
            print(text); return
        import urllib.request
        urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage",
                               data=json.dumps({"chat_id": chat, "text": text[:4000], "disable_web_page_preview": True}).encode(),
                               headers={"Content-Type": "application/json"}), timeout=20)
    msg(f"📺 YouTube Posts Kit — week of {datetime.fromisoformat(kit['monday']):%d %b}\n"
        f"{len(kit['posts'])} posts, one a day at 4:30 PM. Schedule them in one go: {kit['how_to']}\n"
        f"Also in the admin panel → YouTube Posts (copy buttons).")
    for p in kit["posts"]:
        when = f"{datetime.fromisoformat(p['date']):%a %d %b} · 4:30 PM"
        if p["type"] == "image":
            cap = f"🖼️ IMAGE POST — {when}\n\n{p['text']}"
            if tok and chat:
                tg_photo.send_photo(ROOT / p["image"], cap[:1024], chat=chat)
            else:
                print(cap, "\n[image]", p["image"])
        elif p["type"] == "quiz":
            opts = "\n".join(f"{'✅' if i == p['correct'] else '◻️'} {o}" for i, o in enumerate(p["options"]))
            msg(f"🧠 QUIZ — {when}\n\nQuestion:\n{p['question']}\n\nAnswers (✅ = mark as correct):\n{opts}\n\nExplanation:\n{p['explanation']}")
        else:
            msg(f"📊 POLL — {when}\n\nQuestion:\n{p['question']}\n\nOptions:\n" + "\n".join(f"• {o}" for o in p["options"]))


def show(monday=None):
    kit = jload(OUT_DIR / f"{(monday or next_monday()).isoformat()}.json", None)
    print(json.dumps(kit, ensure_ascii=False, indent=1) if kit else "no kit")


if __name__ == "__main__":
    a = sys.argv[1:] or ["show"]
    mon = date.fromisoformat(a[a.index("--monday") + 1]) if "--monday" in a else None
    {"build": build, "send": send, "show": show}.get(a[0], show)(mon)
