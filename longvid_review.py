#!/usr/bin/env python3
"""Review each long video 7 and 28 days after it goes public (owner, 2 Jan 2027), and send the owner a short Telegram note.

    python3 longvid_review.py [--force <spec>]      (GitHub, daily: YT_API_KEY + YT_MANAGE_REFRESH_TOKEN; Telegram owner chat)

For every published slot in longvid/plan.json that is exactly 7 or 28 days old (IST), it re-runs tools/yt_compare.py
(top YouTube videos for the same searches + our Analytics) and reports: views, average % viewed, average view time,
where the views came from, our rank in the searches, and one line on what to change. Notes are kept in
seo/youtube/compare/<spec>/review-<day>.json. Read-only on YouTube."""
import json, subprocess, sys, statistics as st
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import youtube_upload as Y

IST = timezone(timedelta(hours=5, minutes=30))
DAYS = (7, 28)


def slots():
    out = []
    def walk(o):
        if isinstance(o, dict):
            if o.get("youtube_id") and o.get("spec") and str(o.get("date", "")).startswith("20"): out.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(json.loads((ROOT / "longvid/plan.json").read_text(encoding="utf-8")))
    return out


def table(a, name):
    t = (a or {}).get(name) or {}
    return [dict(zip(t.get("cols", []), r)) for r in t.get("rows", [])]


def review(s, day):
    sid = s["spec"]
    subprocess.run([sys.executable, str(ROOT / "tools/yt_compare.py"), sid], check=True)
    D = json.loads((ROOT / f"seo/youtube/compare/{sid}/data.json").read_text(encoding="utf-8"))
    V, me = D["videos"], D["videos"].get(D["ours"], {})
    tot = (table(D["analytics"], "totals") or [{}])[0]
    src = sorted(table(D["analytics"], "traffic"), key=lambda r: -r.get("views", 0))[:3]
    ranks = {q: (S["all"].index(D["ours"]) + 1 if D["ours"] in S["all"] else None) for q, S in D["queries"].items()}
    q0 = next(iter(D["queries"]))
    comp = [V[i] for i in D["queries"][q0]["recent"] if i in V and V[i]["min"] >= 4]
    med = st.median([v["vpd"] for v in comp]) if comp else 0
    avp = tot.get("averageViewPercentage")
    tips = []
    if avp is not None and avp < 30: tips.append("viewers leave early: tighten the hook and the first question")
    if me.get("views", 0) and tot.get("views") and src and src[0].get("insightTrafficSourceType") not in ("YT_SEARCH", "RELATED_VIDEO"):
        tips.append("little search or suggested traffic yet: packaging (title/thumbnail) is the lever")
    if not any(ranks.values()): tips.append("not in the top 25 for its searches yet")
    note = {"spec": sid, "day": day, "views": me.get("views"), "likes": me.get("likes"), "comments": me.get("comments"),
            "avg_view_pct": avp, "avg_view_sec": tot.get("averageViewDuration"), "subs_gained": tot.get("subscribersGained"),
            "sources": src, "ranks": ranks, "competitor_median_vpd": med, "tips": tips}
    (ROOT / f"seo/youtube/compare/{sid}/review-{day}.json").write_text(json.dumps(note, ensure_ascii=False, indent=1), encoding="utf-8")
    nice = {"YT_SEARCH": "search", "RELATED_VIDEO": "suggested", "BROWSE": "home/browse", "EXT_URL": "outside links",
            "SHORTS": "Shorts", "NO_LINK_OTHER": "direct", "PLAYLIST": "playlists", "NOTIFICATION": "notifications"}
    lines = [f"📊 Long video, day {day}: {s.get('topic', sid)} (Class {s.get('cls')} {s.get('subject')})",
             f"Views {me.get('views', 0):,} · likes {me.get('likes', 0)} · comments {me.get('comments', 0)}"]
    if avp is not None:
        lines.append(f"Watched on average {avp:.0f}% ({int(tot.get('averageViewDuration') or 0) // 60}:{int(tot.get('averageViewDuration') or 0) % 60:02d}) · new subscribers {tot.get('subscribersGained', 0)}")
    if src:
        lines.append("From: " + ", ".join(f"{nice.get(r['insightTrafficSourceType'], r['insightTrafficSourceType'].lower())} {r['views']}" for r in src))
    lines.append("Search rank: " + ", ".join(f"'{q}' {('#' + str(r)) if r else '—'}" for q, r in ranks.items()))
    lines.append(f"Recent long videos on the same search: median {med:,.0f} views/day")
    if tips: lines.append("Next: " + "; ".join(tips))
    lines.append(f"https://youtu.be/{D['ours']}")
    Y.owner("\n".join(lines))


def main():
    force = sys.argv[sys.argv.index("--force") + 1] if "--force" in sys.argv else None
    today = datetime.now(IST).date()
    for s in slots():
        age = (today - datetime.fromisoformat(s["date"]).date()).days
        if (force and s["spec"] == force) or (not force and age in DAYS):
            try:
                review(s, age)
            except Exception as e:
                print("[review]", s["spec"], "failed:", e)


if __name__ == "__main__":
    main()
