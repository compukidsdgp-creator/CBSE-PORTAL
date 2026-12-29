#!/usr/bin/env python3
"""Posting order of long videos by search demand (owner, 29 Dec 2026: "keep the order of posting in terms of search volume").

    python3 longvid/order.py show      ranked list, nothing changed
    python3 longvid/order.py apply     re-assign every open future slot in longvid/plan.json

YouTube and Google publish no search volumes, so "search volume" is measured the way YouTube shows it
(longvid_topics.py, refreshed daily): the median views per day of the top 10 YouTube results published in the last
6 months (India) for the chapter's main search. A chapter whose recent top videos earn 6,000 views a day is searched
far more than one whose top videos earn 300.

Rules
  • Locked (never moved): slots already uploaded (youtube_id), and approved videos whose slot is in the next 2 days
    (the upload run may be working on them). A near slot holding an unreviewed video can still go to an approved one.
  • Every other future slot is filled in date order: first the APPROVED videos, highest demand first, then the
    videos still waiting for the owner's review, highest demand first. Approved first, so a slot is never missed
    while an approved video waits; within each group strictly by search demand.
  • Videos not measured yet go after the measured ones (demand 0). Tech-channel specs are never placed here.
  • A video that no longer fits in the slots goes back to the ready pool; nothing is ever deleted.
  • The admin "Review next" order is the same ranking, so the owner reviews the most-searched videos first.
"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PLAN = HERE / "plan.json"
TOPICS = ROOT / "seo" / "youtube" / "topics.json"
IST = timezone(timedelta(hours=5, minutes=30))
LOCK_DAYS = 2


def jload(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


def key(cls, name):
    name = re.sub(r"\(.*?\)|^[A-Za-z]+: ", "", str(name or "").split("—")[0])
    return str(cls or ""), re.sub(r"[^a-z0-9]", "", name.lower())


def demand_index():
    out = {}
    for t in jload(TOPICS, {"topics": {}})["topics"].values():
        if t.get("kind") != "chapter" or not (t.get("competition") or {}).get("results"):
            continue
        v = {"vpd": t["competition"]["vpd_median"], "keyword": t.get("keyword"), "checked": t.get("checked")}
        out[key(t["class"], t["title"])] = v
        out.setdefault(key(t["class"], re.split(r"[:(]", t["title"])[0]), v)
    return out


def candidates(P):
    """Every CBSEMock long-video spec not uploaded yet, with its topic, class and subject."""
    info = {}
    for x in P.get("pool", []):
        if x.get("spec"):
            info[x["spec"]] = {"topic": x.get("topic"), "cls": x.get("cls"), "subject": x.get("subject")}
    for s in P["slots"]:
        if s.get("spec"):
            info[s["spec"]] = {"topic": s.get("topic"), "cls": s.get("cls"), "subject": s.get("subject")}
    uploaded = {s["spec"] for s in P["slots"] if s.get("spec") and s.get("youtube_id")}
    D = demand_index()
    rows = []
    for p in sorted((HERE / "specs").glob("*.json")):
        sp = json.loads(p.read_text(encoding="utf-8"))
        if sp.get("channel") == "tech" or p.stem in uploaded:
            continue
        i = info.get(p.stem)
        if not i or not i.get("topic"):
            continue
        d = D.get(key(i["cls"], i["topic"])) or {}
        rows.append({"spec": p.stem, **i, "approved": bool(sp.get("approved")), "vpd": d.get("vpd", 0),
                     "keyword": d.get("keyword"), "measured": bool(d)})
    rows.sort(key=lambda r: (not r["approved"], -r["vpd"], r["spec"]))
    return rows


def apply(dry=False):
    P = jload(PLAN, None)
    now = datetime.now(IST)
    lock_until = (now + timedelta(days=LOCK_DAYS)).date().isoformat()
    today = now.date().isoformat()
    ok = {r["spec"] for r in candidates(P) if r["approved"]}
    near = lambda s: today < s["date"] <= lock_until and s.get("spec") in ok    # approved and about to upload: keep
    locked = {s["spec"] for s in P["slots"] if s.get("spec") and (s.get("youtube_id") or near(s))}
    free = [s for s in P["slots"] if not s.get("youtube_id") and s["date"] > today and not near(s)]
    queue = [r for r in candidates(P) if r["spec"] not in locked]
    before = {s["n"]: s.get("spec") for s in free}
    for s in free:
        r = queue.pop(0) if queue else None
        s.update({"topic": r["topic"] if r else None, "cls": r["cls"] if r else None,
                  "subject": r["subject"] if r else None, "spec": r["spec"] if r else None})
        s.pop("demand", None)
        if r:
            s["demand"] = {"vpd": r["vpd"], "keyword": r["keyword"]} if r["measured"] else None
            s["order"] = (f"{'approved' if r['approved'] else 'waiting for review'} · search demand "
                          f"{r['vpd']:,.0f} views/day" + (f" ('{r['keyword']}')" if r["keyword"] else " (not measured yet)"))
        else:
            s.pop("order", None)
    future = {s["spec"] for s in free if s.get("spec")}
    for s in P["slots"]:                                  # a freed past / today slot no longer claims a video placed ahead
        if s["date"] <= today and not s.get("youtube_id") and s.get("spec") in future:
            s.update({"spec": None, "order": None, "demand": None})
    placed = {s["spec"]: s["date"] for s in P["slots"] if s.get("spec")}
    pool = P.setdefault("pool", [])
    have = {x.get("spec") for x in pool}
    k = max([x.get("k", 0) for x in pool] or [0])
    for r in candidates(P) + queue:                       # anything left over waits in the ready pool
        if r["spec"] not in placed and r["spec"] not in have:
            k += 1
            pool.append({"k": k, "topic": r["topic"], "cls": r["cls"], "subject": r["subject"], "spec": r["spec"],
                         "date": "pool", "why": "moved back to the pool by the search-demand order"})
            have.add(r["spec"])
    for x in pool:
        if x.get("spec"):
            x["date"] = placed.get(x["spec"], "pool")
    moved = sum(1 for s in free if before[s["n"]] != s.get("spec"))
    if not dry:
        PLAN.write_text(json.dumps(P, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[order] {len(free)} open slots · {moved} changed · {len(queue)} waiting in the pool")
    for s in free[:12]:
        print(f"  {s['date']} {s['time']}  {s.get('spec') or '—':<12} {s.get('order', '')}")


def show():
    for i, r in enumerate(candidates(jload(PLAN, None)), 1):
        print(f"{i:>3}. {'✓' if r['approved'] else ' '} {r['vpd']:>8,.0f}/day  {r['spec']:<12} Class {r['cls']} {r['topic']}")


if __name__ == "__main__":
    a = sys.argv[1:] or ["show"]
    if a[0] == "apply":
        apply("--dry-run" in a)
    else:
        show()
