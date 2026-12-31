#!/usr/bin/env python3
"""Scheduled Facebook + Instagram posts for the FuturePath career guide (owner approved this stream on 31 Dec).

    python3 fp_social.py post [--dry-run] [--force ID]   post every item due today (once each)
    python3 fp_social.py status                          what is scheduled / posted

Schedule: promote/careers/social_schedule.json (date, kind image|video|story, media file, captions).
Posted log: promote/careers/social_posted.json. One daily run at 17:47 IST; a run more than 3 h late is skipped
(unless --force). Images go by public raw-GitHub URL; the video is uploaded as a Reel. Nothing goes to Telegram,
YouTube or anywhere else. If an item fails on both platforms, the owner gets a private Telegram alert.
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
SCHED = ROOT / "promote/careers/social_schedule.json"
POSTED = ROOT / "promote/careers/social_posted.json"
SLOT = (17, 47)
RAW = f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', 'compukidsdgp-creator/CBSE-PORTAL')}/main"
SITE = "https://cbsemock.org.in/futurepath/"


def jload(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


def link(item, src):
    return f"{SITE}?ref={src}-cg-{item['id']}"


def caption(item, src):
    s = jload(SCHED, {})
    tags = " ".join(item.get("hashtags") or s.get("hashtags", []))
    text = item["caption"]
    if src == "ig":
        text = text.replace("{link}", "Link in bio, or type cbsemock.org.in/futurepath")
    else:
        text = text.replace("{link}", link(item, src))
    return text + ("\n\n" + tags if tags else "")


def owner_msg(text):
    import urllib.request
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if not (tok and chat):
        print("[owner]", text); return
    try:
        req = urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage",
                                     data=json.dumps({"chat_id": chat, "text": text, "parse_mode": "HTML",
                                                      "disable_web_page_preview": True}).encode(),
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=20)
    except Exception as e:
        print("[owner] alert failed:", e)


def ig_story(url, dry):
    import post_formula_image as I
    c = I._ig_api(f"{I.IG_ACCT_ID}/media", {"image_url": url, "media_type": "STORIES", "access_token": I.IG_TOKEN}, dry_run=dry)
    if "id" not in c:
        print("[IG] story container failed:", c); return None
    if not dry:
        time.sleep(8)
    p = I._ig_api(f"{I.IG_ACCT_ID}/media_publish", {"creation_id": c["id"], "access_token": I.IG_TOKEN}, dry_run=dry)
    return p.get("id")


def post_item(it, dry):
    media = it["media"]
    fb = ig = None
    if it["kind"] == "video":
        import post_formula_reel as P
        vid = ROOT / media
        if "fb" in it.get("to", ["fb", "ig"]):
            fb = P._upload_video_fb(vid, caption(it, "fb"), dry_run=dry)
        if "ig" in it.get("to", ["fb", "ig"]):
            ig = P._upload_reel_instagram(vid, caption(it, "ig"), dry_run=dry)
    else:
        import post_formula_image as I
        url = f"{RAW}/{quote(media)}"
        fb_media = it.get("fb_media")
        if "fb" in it.get("to", ["fb", "ig"]):
            fb = I.post_to_facebook(f"{RAW}/{quote(fb_media)}" if fb_media else url, caption(it, "fb"), dry_run=dry)
        if "ig" in it.get("to", ["fb", "ig"]):
            ig = ig_story(url, dry) if it["kind"] == "story" else I.post_to_instagram(url, caption(it, "ig"), dry_run=dry)
    return fb, ig


def post(dry=False, force=None):
    now = datetime.now(IST)
    today = now.date().isoformat()
    items = jload(SCHED, {}).get("posts", [])
    posted = jload(POSTED, {})
    if force:
        due = [i for i in items if i["id"] == force]
    else:
        if os.environ.get("SCHEDULED") == "1":
            slot = now.replace(hour=SLOT[0], minute=SLOT[1], second=0, microsecond=0)
            if not slot - timedelta(minutes=15) <= now <= slot + timedelta(hours=3):
                print(f"[fp-social] run at {now:%H:%M} IST is outside the slot — skipped"); return
        due = [i for i in items if i["date"] == today and i["id"] not in posted]
    if not due:
        print("[fp-social] nothing due today"); return
    for it in due:
        if not (ROOT / it["media"]).exists():
            owner_msg(f"⚠️ FuturePath post <b>{it['id']}</b> skipped — {it['media']} is missing."); continue
        print(f"[fp-social] posting {it['id']} ({it['kind']})")
        fb, ig = post_item(it, dry)
        if dry:
            continue
        if fb or ig:
            posted[it["id"]] = {"at": now.isoformat(timespec="seconds"), "fb": fb, "ig": ig}
            POSTED.write_text(json.dumps(posted, indent=1) + "\n", encoding="utf-8")
            print(f"FB: {fb or 'FAILED'} | IG: {ig or 'FAILED'}")
            if not (fb and ig):
                owner_msg(f"⚠️ FuturePath post <b>{it['id']}</b> went out on only one platform (FB: {bool(fb)}, IG: {bool(ig)}).")
        else:
            owner_msg(f"⚠️ FuturePath post <b>{it['id']}</b> failed on Facebook and Instagram — see the 'FuturePath social posts' run.")


def status():
    items = jload(SCHED, {}).get("posts", [])
    posted = jload(POSTED, {})
    for i in items:
        print(f"{i['date']}  {i['id']:<22} {i['kind']:<6} {'posted ' + posted[i['id']]['at'][:10] if i['id'] in posted else 'waiting'}")


def check():
    """Validate the schedule: media exist, captions carry {link}, no exam year, IG feed images have a usable ratio."""
    import re
    from PIL import Image
    bad = []
    seen = set()
    for i in jload(SCHED, {}).get("posts", []):
        if i["id"] in seen: bad.append(f"duplicate id {i['id']}")
        seen.add(i["id"])
        if not (ROOT / i["media"]).exists(): bad.append(f"{i['id']}: missing {i['media']}")
        if "{link}" not in i["caption"]: bad.append(f"{i['id']}: caption has no {{link}}")
        if re.search(r"\b20[2-3]\d\b", i["caption"]): bad.append(f"{i['id']}: caption shows a year")
        if i["kind"] == "image" and "ig" in i.get("to", ["fb", "ig"]) and (ROOT / i["media"]).exists():
            w, h = Image.open(ROOT / i["media"]).size
            if not 0.8 <= w / h <= 1.91: bad.append(f"{i['id']}: {w}x{h} is outside Instagram's feed ratio")
    print("\n".join(bad) or "OK")
    return not bad


if __name__ == "__main__":
    a = sys.argv[1:]
    cmd = a[0] if a else "status"
    if cmd == "post":
        post("--dry-run" in a, a[a.index("--force") + 1] if "--force" in a else None)
    elif cmd == "check":
        sys.exit(0 if check() else 1)
    else:
        status()
