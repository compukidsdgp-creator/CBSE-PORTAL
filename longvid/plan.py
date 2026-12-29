#!/usr/bin/env python3
"""Long-video posting plan and its admin tracker.

    python3 longvid/plan.py init      → writes longvid/plan.json (every 2027 slot) if it does not exist
    python3 longvid/plan.py show      → prints the next 10 slots with their status

plan.json = {"slots": [{"n", "date", "time", "phase", "topic", "cls", "subject", "spec", "youtube_id", "note"}]}
Edit it by hand (or let the writer task fill it): set "topic" when a slot is decided, "spec" when its script exists,
"youtube_id" when it is uploaded. A spec that no slot names yet is a ready-pool video (built in a sprint).

Status of a slot is worked out, never typed:
  open       no topic chosen yet
  to script  topic chosen, no spec
  scripted   spec exists, voice not made yet
  voiced     narration clips exist (render + review next)
  approved   spec has "approved": true (you watched it) — ready to upload
  scheduled  uploaded (youtube_id set), publish date still ahead
  live       uploaded and the date has passed
  missed     the date has passed with no upload
"""
import json
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE / "plan.json"
IST = timezone(timedelta(hours=5, minutes=30))

# (phase, first day, last day, weekdays Mon=0 … Sun=6 with posting time)
PHASES = [
    ("Board sprint", "2026-12-29", "2027-02-14", {1: "17:00", 4: "17:00"}),
    ("Board sprint", "2027-01-17", "2027-02-14", {6: "11:00"}),
    ("Exam season", "2027-02-16", "2027-04-09", {1: "17:00", 4: "17:00"}),
    ("New session", "2027-04-13", "2027-06-30", {1: "17:00", 4: "17:00"}),
    ("Chapter series", "2027-07-01", "2027-12-31", {1: "17:00", 4: "17:00", 6: "11:00"}),
]
# Board-sprint topics decided so far (21 Dec 2026, from the topic finder); Class 12 rows fill in when measured.
SPRINT = {
    "2026-12-29": ("Coordination Compounds — Important Questions", "12", "Chemistry", "coord12"),
    "2027-01-01": ("Polynomials — Rapid Revision", "10", "Maths", None),
    "2027-01-05": ("Chemical Reactions and Equations — One Shot", "10", "Science", None),
    "2027-01-08": ("Carbon and its Compounds — One Shot", "10", "Science", None),
    "2027-01-12": ("Magnetic Effects of Electric Current — Rapid Revision", "10", "Science", None),
    "2027-01-15": (None, "12", "Physics", None),
    "2027-01-17": ("Triangles — Rapid Revision", "10", "Maths", None),
    "2027-01-19": (None, "12", "Maths", None),
    "2027-01-22": ("Arithmetic Progressions — Rapid Revision", "10", "Maths", None),
    "2027-01-24": (None, "12", "Chemistry", None),
    "2027-01-26": ("Real Numbers — One Shot", "10", "Maths", None),
    "2027-01-29": (None, "12", "Physics", None),
    "2027-01-31": ("Circles — Rapid Revision", "10", "Maths", None),
    "2027-02-02": (None, "12", "Biology", None),
    "2027-02-05": ("Resources and Development — One Shot", "10", "Social Science", None),
    "2027-02-07": (None, "12", "Maths", None),
    "2027-02-09": ("Probability — Rapid Revision", "10", "Maths", None),
    "2027-02-12": (None, "12", "Chemistry", None),
    "2027-02-14": (None, None, None, None),
}
NOTES = {"Exam season": "Revision for the next paper on the date sheet, 2 days ahead",
         "New session": "Class 11 CS / Class 12 CS / Class 10 AI, then 2027–28 first chapters",
         "Chapter series": "Next chapter in teaching order (quarterly re-ranking); pre-board revision from mid-Oct"}


def generate():
    slots = []
    for phase, a, b, days in PHASES:
        d, end = date.fromisoformat(a), date.fromisoformat(b)
        while d <= end:
            if d.weekday() in days:
                topic, cls, subj, spec = SPRINT.get(d.isoformat(), (None, None, None, None))
                slots.append({"date": d.isoformat(), "time": days[d.weekday()], "phase": phase, "topic": topic,
                              "cls": cls, "subject": subj, "spec": spec, "youtube_id": None, "note": NOTES.get(phase, "")})
            d += timedelta(days=1)
    slots.sort(key=lambda s: (s["date"], s["time"]))
    for i, s in enumerate(slots, 1):
        s["n"] = i
    return {"updated": date.today().isoformat(), "slots": slots}


def load():
    return json.loads(PLAN.read_text(encoding="utf-8"))


def _spec(sid):
    p = HERE / "specs" / f"{sid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def status(s, today, spec=None):
    if s.get("youtube_id"):
        return "live" if s["date"] <= today else "scheduled"
    if s["date"] < today:
        return "missed"
    if not s.get("topic"):
        return "open"
    if not s.get("spec") or spec is None:
        return "to script"
    if spec.get("approved"):
        return "approved"
    if (spec.get("changes") or {}).get("done") is False:
        return "changes"                               # owner asked for changes in the admin; the daily fix run does them
    if spec.get("built"):
        return "built"                                 # rendered + packaged, waiting for the owner's review
    import clips as C                                  # voiced = every narration line has its clip
    vd = HERE / "voice" / s["spec"]
    have = {f.stem for f in vd.glob("*.*")} if vd.is_dir() else set()
    keys = [k for *_, k in C.items(spec)]
    return "voiced" if keys and all(k in have for k in keys) else "scripted"


def admin_data():
    today = datetime.now(IST).date().isoformat()
    plan = load()
    rows, used = [], set()
    for s in plan["slots"]:
        spec = _spec(s["spec"]) if s.get("spec") else None
        used.add(s.get("spec"))
        title = (spec or {}).get("seo", {}).get("title") if spec else None
        row = {**s, "status": status(s, today, spec), "title": title}
        if spec and spec.get("seo") and not s.get("youtube_id"):
            try:
                import meta as M                       # SEO standard (GUIDE.md): problems shown beside Approve
                row["seo_problems"] = M.seo_rules(s["spec"], spec)
            except Exception:
                pass
            row["keyword"] = spec["seo"].get("keyword")
            row["changes_note"] = (spec.get("changes") or {}).get("note") if (spec.get("changes") or {}).get("done") is False else None
        rows.append(row)
    pool = []
    for p in sorted((HERE / "specs").glob("*.json")):
        if p.stem in used:
            continue
        sp = json.loads(p.read_text(encoding="utf-8"))
        kind = "tech channel" if sp.get("channel") == "tech" else "ready pool"
        pool.append({"spec": p.stem, "title": sp.get("seo", {}).get("title") or p.stem, "kind": kind,
                     "approved": bool(sp.get("approved")), "built": (sp.get("built") or {}).get("at"),
                     "changes": (sp.get("changes") or {}).get("done") is False,
                     "voiced": (HERE / "voice" / p.stem).is_dir()})
    return {"today": today, "rows": rows, "pool": pool,
            "phases": list(dict.fromkeys(p[0] for p in PHASES))}


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "init":
        if PLAN.exists():
            sys.exit("plan.json already exists — edit it instead")
        PLAN.write_text(json.dumps(generate(), ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"wrote {PLAN} · {len(load()['slots'])} slots")
    else:
        d = admin_data()
        for r in [r for r in d["rows"] if r["date"] >= d["today"]][:10]:
            print(f"#{r['n']:>3} {r['date']} {r['time']}  {r['status']:<10} {r['topic'] or '(' + r['phase'] + ')'}")
        print("pool:", ", ".join(p["spec"] for p in d["pool"]) or "—")
