#!/usr/bin/env python3
"""Launch-day posting of the Test Centre ad on CBSEMock's own channels (Facebook Reel, Instagram Reel,
YouTube Short, Telegram channel). Runs on GitHub Actions (launch-post.yml).

  python3 launch_post.py due <en|hi> [--force]     exit 0 when the slot should post now
  python3 launch_post.py post <en|hi> <video.mp4> [--dry-run]

The plan and every caption live in promote/launch/test-centre.json (the same texts the admin Launch tab shows).
A slot posts at most once per platform: promote/launch/posted.json remembers what went out, so a retry only
does the platforms that failed. Finished steps are ticked in promote/launch/status.json for the admin.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAN = ROOT / "promote" / "launch" / "test-centre.json"
POSTED = ROOT / "promote" / "launch" / "posted.json"
STATUS = ROOT / "promote" / "launch" / "status.json"
IST = timezone(timedelta(hours=5, minutes=30))
LINK = "https://cbsemock.org.in/test-centre/?ref="
# platform → (caption task id, admin task ticked when it is out)
SLOTS = {"en": {"fb": ("l-fb-en", "l-fb-en"), "ig": ("l-ig-en", "l-ig-en"), "yt": ("l-yt-en", "l-yt-en"), "tg": ("l-tg", "l-tg")},
         "hi": {"fb": ("l-hi-all", None), "ig": ("l-hi-all", None), "yt": ("l-hi-all", "l-hi-all"), "tg": ("l-hi-all", None)}}


def jload(p, d):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return d


def jsave(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def plan():
    P = jload(PLAN, None)
    return P, {t["id"]: t for ph in P["phases"] for t in ph["tasks"]}


def owner(text):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if tok and chat:
        try:
            urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage",
                                   data=json.dumps({"chat_id": chat, "text": text, "disable_web_page_preview": True}).encode(),
                                   headers={"Content-Type": "application/json"}), timeout=20)
        except Exception as e:
            print("[owner] telegram failed:", e)
    print(text)


def due(lang, force=False):
    P, _ = plan()
    done = jload(POSTED, {}).get(lang, {})
    if all(done.get(k) for k in SLOTS[lang]):
        print(f"[launch] {lang}: everything already posted"); return False
    today = datetime.now(IST).strftime("%Y-%m-%d")
    if not force and today != P["launch"]:
        print(f"[launch] {lang}: today is {today}, launch is {P['launch']} — nothing to do"); return False
    if not force:           # never advertise an empty Test Centre: at least one full paper must be released
        live = [x for x in jload(ROOT / "test-centre" / "papers" / "index.json", {}).get("papers", []) if x.get("release", "9") <= today]
        if not live:
            owner("⚠️ Test Centre launch ad NOT posted: no full-length paper is released yet. "
                  "Once a paper is live, run the “Test Centre launch — post the ad” workflow by hand (slot en / hi, dry run false).")
            return False
    return True


def tg_video(video, caption, dry):
    if dry:
        print("[tg] dry run"); return "dry"
    import requests
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (tok and chat):
        print("[tg] secrets missing"); return None
    cap = caption if len(caption) <= 1000 else caption[:990] + "…"          # Telegram caption limit is 1024
    with open(video, "rb") as f:
        r = requests.post(f"https://api.telegram.org/bot{tok}/sendVideo", data={"chat_id": chat, "caption": cap, "supports_streaming": "true"},
                          files={"video": (Path(video).name, f, "video/mp4")}, timeout=300)
    j = r.json()
    if not j.get("ok"):
        print("[tg] failed:", str(j)[:300]); return None
    return str(j["result"]["message_id"])


def yt_short(video, text, dry):
    import youtube_upload as Y
    token = Y.access_token()                    # also proves the login works in a dry run
    lines = text.strip().splitlines()
    title, desc = lines[0].strip(), "\n".join(lines[1:]).strip()
    if dry:
        print("[yt] dry run:", title); return "dry"
    res = Y.upload(token, Path(video), title, desc, None)
    upd = urllib.request.Request("https://www.googleapis.com/youtube/v3/videos?part=status", method="PUT",
                                 data=json.dumps({"id": res["id"], "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                                                  "embeddable": True, "publicStatsViewable": True, "license": "youtube"}}).encode(),
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    urllib.request.urlopen(upd, timeout=30)
    return res["id"]


def post(lang, video, dry=False):
    import post_formula_reel as PF
    import social_links as SL
    P, T = plan()
    posted = jload(POSTED, {}); done = posted.setdefault(lang, {})
    out = {}
    for plat, (cap_id, _) in SLOTS[lang].items():
        if done.get(plat):
            out[plat] = done[plat]; continue
        text = T[cap_id]["text"].replace("?ref=yt", f"?ref={plat}")
        try:
            if plat == "fb":
                rid = PF._upload_video_fb(Path(video), text, dry_run=dry)
                if rid and not dry:
                    SL.post_fb_comment(rid, ("🎯 Take a free test → " if lang == "en" else "🎯 फ़्री टेस्ट दीजिए → ") + LINK + "fb", PF.FB_TOKEN, dry_run=dry)
            elif plat == "ig":
                cap = text if lang == "en" else re.sub(r"https?://\S+", "link in bio (cbsemock.org.in)", text)
                rid = PF._upload_reel_instagram(Path(video), cap, dry_run=dry)
            elif plat == "yt":
                rid = yt_short(video, text, dry)
            else:
                rid = tg_video(video, "\n".join(text.strip().splitlines()[2:]) if cap_id == "l-hi-all" else text, dry)
        except SystemExit as e:
            rid = None; print(f"[{plat}] stopped: {e}")
        except Exception as e:
            rid = None; print(f"[{plat}] failed: {e}")
        out[plat] = rid
        if rid and not dry:
            done[plat] = rid
    if not dry:
        jsave(POSTED, posted)
        st, today = jload(STATUS, {}), datetime.now(IST).strftime("%m-%d")
        for plat, (_, tick) in SLOTS[lang].items():
            if tick and done.get(plat) and all(done.get(k) for k in (SLOTS[lang] if tick == "l-hi-all" else [plat])):
                st[tick] = today
        jsave(STATUS, st)
    name = {"fb": "Facebook", "ig": "Instagram", "yt": "YouTube", "tg": "Telegram"}
    line = " · ".join(f"{name[k]} {'✅' if v else '❌'}" for k, v in out.items())
    owner(f"🚀 Test Centre launch ad ({'English' if lang == 'en' else 'Hindi'}){' — DRY RUN' if dry else ''}\n{line}"
          + ("" if all(out.values()) else "\nA failed platform is retried at the next attempt; if it stays ❌, post that one by hand from Admin → Launch."))
    return all(out.values())


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["due"]:
        sys.exit(0 if due(a[1], "--force" in a) else 1)
    if a[:1] == ["post"]:
        sys.exit(0 if post(a[1], a[2], "--dry-run" in a) else 1)
    print(__doc__); sys.exit(2)
