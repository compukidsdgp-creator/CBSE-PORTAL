#!/usr/bin/env python3
"""
post_why_reel.py — posts the next "WHY?" reel (Sunday + Wednesday 6:30 PM IST) to Facebook + Instagram.

Queue : formula-posts/why/queue/NN_why_<slug>.mp4   (+ optional NN_why_<slug>.txt = caption)
Posted: formula-posts/why/posted/
Reels are posted in file-name order and never recycled: when the queue is empty the run
stops with a warning so new WHY? reels can be added.

    python3 post_why_reel.py            # post the next one
    python3 post_why_reel.py --dry-run
    python3 post_why_reel.py --status
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

import post_formula_reel as P

ROOT = Path(__file__).parent
QUEUE = ROOT / "formula-posts" / "why" / "queue"
POSTED = ROOT / "formula-posts" / "why" / "posted"
QUEUE.mkdir(parents=True, exist_ok=True)
POSTED.mkdir(parents=True, exist_ok=True)
P.LOG_CSV = ROOT / "formula-posts" / "why" / "why_log.csv"


def default_caption(stem):
    title = stem.split("_why_", 1)[-1].replace("_", " ").strip().capitalize()
    return (f"🤔 WHY? — {title}\n\n"
            "Don't just memorise it — see why it works! 👀\n\n"
            "💾 Save this for revision · 📤 Share with your batchmates\n\n"
            "🌐 Free notes & mock papers → https://cbsemock.org.in\n"
            "📲 Telegram: t.me/cbsemockportal\n\n"
            "#WhySeries #CBSEMock #VisualMaths #ConceptClear #BoardExam2027 #CBSE")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    queued = sorted(QUEUE.glob("*.mp4"))
    if not queued:   # main queue finished → continue straight from the backup queue (made daily from the plan, in rank order)
        queued = sorted((QUEUE.parent / "backup").glob("*.mp4"))
        if queued:
            print(f"[WHY] main queue empty — posting from the backup queue ({len(queued)} ready)")
    # Owner's fast lane (13 Dec 2026): a finished backup reel whose plan entry has "first": true jumps the whole queue
    try:
        import json as _json
        fast = {r["rank"] for r in _json.loads((QUEUE.parent / "plan.json").read_text(encoding="utf-8"))["reels"] if r.get("first")}
        jump = [f for f in sorted((QUEUE.parent / "backup").glob("*.mp4")) if f.name[:3].isdigit() and int(f.name[:3]) in fast]
        if jump:
            print(f"[WHY] fast-lane reel ready: {jump[0].name}")
            queued = jump + [q for q in queued if q not in jump]
    except Exception as e:
        print(f"[WHY] fast lane skipped: {e}")
    if a.status:
        print("Queue:", [q.name for q in queued]); print("Posted:", sorted(p.name for p in POSTED.glob("*.mp4")))
        return
    if not queued:
        print("::warning::The WHY? queue and the backup queue are both empty")
        return
    if not a.dry_run and not os.environ.get("WHY_FORCE"):       # never two WHY? reels within 12 hours (late fallback runs)
        try:
            import csv as _csv
            from datetime import datetime as _dt, timedelta as _td, timezone as _tz
            last = [r for r in _csv.DictReader(open(ROOT / "formula-posts/why/why_log.csv", encoding="utf-8")) if str(r.get("dry_run")).lower() != "true"][-1]
            t = _dt.strptime(last["date_ist"] + " " + last["time_ist"], "%Y-%m-%d %H:%M").replace(tzinfo=_tz(_td(hours=5, minutes=30)))
            if _dt.now(_tz.utc) - t < _td(hours=12):
                print(f"[WHY] a reel already went out at {last['date_ist']} {last['time_ist']} IST — nothing to post now")
                return
        except Exception as e:
            print(f"[WHY] 12-hour check skipped: {e}")
    reel = queued[0]
    txt = reel.with_suffix(".txt")
    caption = txt.read_text(encoding="utf-8").strip() if txt.exists() else default_caption(reel.stem)
    print(f"[WHY] {reel.name} ({len(queued)} in queue)\n{caption[:200]}\n")
    import social_links as SL
    links = SL.links_for_why(reel.name)
    fb = P._upload_video_fb(reel, caption, dry_run=a.dry_run)
    if fb:
        title = caption.splitlines()[0].split("WHY? —", 1)[-1].strip()
        SL.post_fb_comment(fb, SL.comment_text(links, title), P.FB_TOKEN, dry_run=a.dry_run)
    ig = P._upload_reel_instagram(reel, SL.ig_caption(caption), dry_run=a.dry_run)
    if not a.dry_run and (fb or ig):
        shutil.move(str(reel), str(POSTED / reel.name))
        if txt.exists():
            shutil.move(str(txt), str(POSTED / txt.name))
    P.log_reel(reel.name, fb, ig, a.dry_run)
    print(f"FB: {fb or 'FAILED'} | IG: {ig or 'FAILED'}")
    sys.exit(0 if (fb and ig) else 1)


if __name__ == "__main__":
    main()
