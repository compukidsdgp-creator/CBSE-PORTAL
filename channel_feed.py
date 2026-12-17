#!/usr/bin/env python3
"""WhatsApp Channel — ready-made posts for everything new on the site (semi-automatic: WhatsApp has no API for
posting to a Channel, so the owner pastes each post; everything else is automatic).

    python3 channel_feed.py build [--notify]   find new live labs, released Test Centre papers and newly published
                                               chapter notes → promote/whatsapp/channel_feed.json; --notify sends the
                                               owner a private Telegram message with the ready post (copy → paste)
    python3 channel_feed.py status

Runs from channel-feed.yml (after each site change and every evening). Admin → Promote → 💬 WhatsApp & DMs →
📢 Channel shows the same posts with Copy, a "combine into one post" option and ✓ Posted.
Everything live on 18 Dec 2026 counts as already announced (no flood of old items).
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FEED = ROOT / "promote" / "whatsapp" / "channel_feed.json"
SITE = "https://cbsemock.org.in"
CHANNEL = "https://whatsapp.com/channel/0029Vb9ZtCe11ulGrCTN9t3i"
IST = timezone(timedelta(hours=5, minutes=30))
NOW = datetime.now(IST)
SUBJ = {"physics": "Physics", "chemistry": "Chemistry", "biology": "Biology", "mathematics": "Maths",
        "computer-science": "Computer Science", "ai-ml": "AI"}


def current():
    items = []
    import lab_registry as LR
    for lab in LR.labs():
        if lab["state"] == "live":
            sk = lab["subject_key"]
            items.append({"id": "lab:" + lab["file"], "kind": "lab", "title": lab["title"],
                          "url": f"{SITE}/{lab['file']}?ref=wach",
                          "text": f"🔬 New free virtual lab — *{lab['title']}* ({SUBJ.get(sk, sk)})\nSet up the apparatus, take your own readings, draw the graph and practise the viva — ready for the practical exam.\n👉 {SITE}/{lab['file']}?ref=wach"})
    try:
        idx = json.loads((ROOT / "test-centre/papers/index.json").read_text(encoding="utf-8"))
        today = NOW.date().isoformat()
        for p in idx.get("papers", []):
            if p.get("demo") or str(p.get("release", "9999")) > today:
                continue
            items.append({"id": "paper:" + p["id"], "kind": "paper", "title": p["title"],
                          "url": f"{SITE}/test-centre/?ref=wach",
                          "text": f"📝 New free {p.get('exam', 'JEE Main')} mock test — *{p['title']}*\n{p.get('questions', '')} questions · {p.get('duration_min', 180)} minutes, on a screen that works like the real exam, with an instant score and a solution for every question.\n👉 {SITE}/test-centre/?ref=wach"})
    except Exception as e:
        print("[channel] papers skipped:", e)
    try:
        import notes_pages as N
        for c in N.load_chapters():
            if c.get("status") == "live":
                u = f"{SITE}/notes/class-{c['class']}/{c['subject_slug']}/{c['slug']}.html"
                items.append({"id": f"notes:{c['class']}/{c['subject_slug']}/{c['slug']}", "kind": "notes", "title": c["title"],
                              "url": u + "?ref=wach",
                              "text": f"📒 New chapter notes — *{c['title']}* (Class {c['class']} {c['subject']})\nConcepts, labelled diagrams, important questions with answers and quick revision — free, with Save as PDF.\n👉 {u}?ref=wach"})
    except Exception as e:
        print("[channel] notes skipped:", e)
    return items


def load():
    try:
        return json.loads(FEED.read_text(encoding="utf-8"))
    except Exception:
        return {"baseline": None, "known": [], "items": []}


def owner(msg):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if not (tok and chat):
        print(msg)
        return
    data = urllib.parse.urlencode({"chat_id": chat, "text": msg[:4000], "disable_web_page_preview": "true"}).encode()
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/sendMessage", data=data, timeout=30)
    except Exception as e:
        print("[telegram]", e)


def build(notify=False):
    f = load()
    cur = current()
    known = set(f["known"])
    if f["baseline"] is None:                      # first run: everything already live counts as announced
        f["baseline"] = NOW.isoformat(timespec="minutes")
        f["known"] = sorted(i["id"] for i in cur)
        FEED.parent.mkdir(parents=True, exist_ok=True)
        FEED.write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"[channel] baseline: {len(cur)} live items marked as already announced")
        return
    new = [dict(i, at=NOW.isoformat(timespec="minutes")) for i in cur if i["id"] not in known]
    if not new:
        print("[channel] nothing new")
        return
    f["items"] = (f["items"] + new)[-200:]
    f["known"] = sorted(known | {i["id"] for i in new})
    FEED.write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[channel] {len(new)} new: " + ", ".join(i["title"] for i in new))
    if notify:
        if len(new) == 1:
            post = new[0]["text"]
        else:
            post = "🆕 New on CBSEMock — free for every student:\n" + "\n".join(
                f"• {i['text'].splitlines()[0].split(' — ', 1)[-1]}" for i in new[:8]) + f"\n👉 {SITE}/?ref=wach"
        owner("📢 Post this on the CBSEMock WhatsApp Channel (long-press → Copy, then paste in the channel):\n\n"
              f"{post}\n\nChannel: {CHANNEL}\nThen tick ✓ Posted in Admin → Promote → 💬 WhatsApp & DMs → 📢 Channel.")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "build":
        build("--notify" in sys.argv)
    else:
        f = load()
        print(f"baseline {f['baseline']}, {len(f['known'])} known, {len(f['items'])} posts in the feed")
