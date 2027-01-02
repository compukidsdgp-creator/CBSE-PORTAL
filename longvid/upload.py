#!/usr/bin/env python3
"""Long videos → YouTube, scheduled (owner's request, 22–23 Dec 2026). Runs on GitHub Actions (the MP4 is not in the repo).

    python3 longvid/upload.py due                       list approved videos that are waiting to be uploaded
    python3 longvid/upload.py run [--spec id] [--max 3] [--dry-run]
    python3 longvid/upload.py channel                   is the channel verified (custom thumbnails allowed)?

Only a spec with "approved": true that a slot in longvid/plan.json names, whose slot time is still ahead, and that has
no youtube_id yet. For each one:
  1. render it here (render.py --sting), make the default bold thumbnail (thumb.py) and the YouTube text (meta.py —
     must print OK), and Hindi captions from the narration timeline;
  2. upload it PRIVATE with publishAt = the slot (YouTube makes it public then by itself), default audio language Hindi,
     "altered or synthetic content" ticked (AI + cloned narration — owner's decision, 23 Dec; no effect on monetisation);
  3. set the thumbnail (needs a verified channel — otherwise YouTube's frame stays and the owner is told);
  4. add the Hindi captions (captions.insert) and put it in its "Class N Subject" playlist (created if missing);
  5. write youtube_id back into plan.json (the admin Long videos tab then shows "scheduled", later "live");
  6. cut its two hooked vertical Shorts (shorts.py, from the spec's "shorts" block) and add them to the Shorts pool:
     masters to Drive + longvid/shorts_ledger.json; youtube_upload.py extend schedules them in the "Long Video
     Shorts" lane, never before the day after the long video airs, each linking to the full video.
Long videos already on YouTube whose Shorts are missing get them in the next run (if their hooks are voiced).
A run spends at most --budget (6,500) YouTube quota units, leaving room for the daily reels.
--dry-run does steps 1 and the checks only and touches nothing on YouTube.
YouTube's daily quota (10,000 units) allows about 4 uploads a day (upload 1,600 + captions 400 + thumbnail 50 +
playlist 50), so a run does at most --max (3).

Logins (GitHub secrets): YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN (upload) and YT_MANAGE_REFRESH_TOKEN
(youtube.force-ssl: captions, playlists, channel check).
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PLAN, LISTS = HERE / "plan.json", HERE / "playlists.json"
IST = timezone(timedelta(hours=5, minutes=30))
API = "https://www.googleapis.com"


# ---------- small helpers ----------
def jload(p, d):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return d


def jsave(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def owner(text):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if tok and chat:
        try:
            urllib.request.urlopen(urllib.request.Request(
                f"https://api.telegram.org/bot{tok}/sendMessage",
                data=json.dumps({"chat_id": chat, "text": text, "disable_web_page_preview": True}).encode(),
                headers={"Content-Type": "application/json"}), timeout=20)
        except Exception as e:
            print("[owner] telegram failed:", e)
    print(text)


def token(refresh, cid=None, secret=None):
    data = urllib.parse.urlencode({"client_id": (cid or os.environ["YT_CLIENT_ID"]).strip(),
                                   "client_secret": (secret or os.environ["YT_CLIENT_SECRET"]).strip(),
                                   "refresh_token": refresh.strip(), "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", data=data, timeout=30) as r:
        return json.load(r)["access_token"]


def tokens():
    up = token(os.environ["YT_REFRESH_TOKEN"])
    rt = (os.environ.get("YT_MANAGE_REFRESH_TOKEN") or "").strip()
    man = None
    if rt:
        try:
            man = token(rt, os.environ.get("YT_MANAGE_CLIENT_ID"), os.environ.get("YT_MANAGE_CLIENT_SECRET"))
        except urllib.error.HTTPError as e:
            print("[upload] manage token refused:", e.code, e.read().decode()[:200])
    return up, man


def yt(tok, method, path, body=None, params=None, tries=4):
    import time
    url = f"{API}/youtube/v3/{path}?{urllib.parse.urlencode(params or {})}"
    for i in range(tries):
        req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            if e.code in (409, 500, 503) and i < tries - 1:
                time.sleep(4 * (i + 1))
                continue
            raise RuntimeError(f"{method} {path}: {e.code} {e.read().decode()[:300]}")


# ---------- what is due ----------
def slot_utc(s):
    return datetime.fromisoformat(f"{s['date']}T{s['time']}:00").replace(tzinfo=IST).astimezone(timezone.utc)


def due(only=None):
    plan, now = jload(PLAN, {}), datetime.now(timezone.utc)
    out, skipped = [], []
    for s in plan.get("slots", []):
        sid = s.get("spec")
        if not sid or s.get("youtube_id") or (only and sid != only):
            continue
        spec = jload(HERE / "specs" / f"{sid}.json", {})
        if not spec.get("approved"):
            continue
        if (spec.get("changes") or {}).get("done") is False:      # never upload a video while a change is still open
            skipped.append(f"{sid}: a change request is still open")
            continue
        if not (HERE / "voice" / sid / "ending-v2.txt").exists():
            skipped.append(f"{sid}: waiting for the new own-voice ending (owner, 29 Dec 2026)")
            continue
        if slot_utc(s) < now + timedelta(minutes=30):
            skipped.append(f"{sid}: slot {s['date']} {s['time']} has passed — give it a new slot")
            continue
        out.append(s)
    # a slot within 3 days whose video is not (re-)approved: tell the owner once a day, so nothing goes missing silently
    soon = []
    for sl in plan.get("slots", []):
        sid = sl.get("spec")
        if sid and not sl.get("youtube_id") and now < slot_utc(sl) < now + timedelta(days=3):
            sp = jload(HERE / "specs" / f"{sid}.json", {})
            if not sp.get("approved") or (sp.get("changes") or {}).get("done") is False:
                soon.append(f"{sl['date']} {sid}")
    if soon and os.environ.get("TELEGRAM_BOT_TOKEN") and not only:
        try:
            import youtube_upload as Y
            Y.owner("⏰ Long video slot(s) in the next 3 days still need your approval in Admin → Long videos: " + ", ".join(soon))
        except Exception as e:
            print("[upload] owner alert failed:", e)
    return out, skipped


# ---------- build on the runner ----------
def sh(*a):
    print("$", " ".join(map(str, a)), flush=True)
    subprocess.run(list(map(str, a)), check=True, cwd=ROOT)


def build(sid):
    b = HERE / "build" / sid
    sh(sys.executable, HERE / "render.py", sid, "--sting")
    sh(sys.executable, HERE / "thumb.py", sid)
    r = subprocess.run([sys.executable, str(HERE / "meta.py"), sid], cwd=ROOT, capture_output=True, text=True)
    print(r.stdout[-600:], r.stderr[-600:])
    if r.returncode or "OK" not in r.stdout:
        raise RuntimeError(f"meta.py did not print OK for {sid}")
    meta = jload(b / "youtube.json", {})
    for k in ("tags", "chapters"):
        if isinstance(meta.get(k), str):
            import ast
            meta[k] = ast.literal_eval(meta[k])
    srt = captions(sid)
    mp4, th = b / f"{sid}.mp4", b / "thumb.jpg"
    for f in (mp4, th, srt):
        if not f.exists() or not f.stat().st_size:
            raise RuntimeError(f"missing {f}")
    if th.stat().st_size > 2_000_000:
        sh("ffmpeg", "-v", "error", "-y", "-i", th, "-q:v", "4", th.with_suffix(".small.jpg"))
        th = th.with_suffix(".small.jpg")
    return mp4, th, srt, meta


def captions(sid):
    """Hindi SRT from the narration timeline: one cue per sentence piece (≤ 90 characters), timed by its share of
    the clip; times after the sting move by the sting's length."""
    b = HERE / "build" / sid
    t = jload(b / "timeline.json", {})
    st = t.get("sting") or {}
    shift = lambda x: x + st["dur"] if st and x >= st["at"] else x
    cues = []
    for sc in t.get("scenes", []):
        for start, ln, text in zip(sc.get("steps", []), sc.get("lens", []), sc.get("texts", [])):
            if not text.strip() or ln <= 0:
                continue
            parts, cur = [], ""
            for w in re.split(r"(?<=[।?!,—])\s+|\s+(?=—)", text.strip()):
                if cur and len(cur) + len(w) + 1 > 90:
                    parts.append(cur)
                    cur = w
                else:
                    cur = f"{cur} {w}".strip()
            parts.append(cur)
            total = sum(len(p) for p in parts) or 1
            t0 = start
            for p in parts:
                d = ln * len(p) / total
                cues.append((shift(t0), shift(t0 + d), p))
                t0 += d
    fmt = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(round(x % 1 * 1000)) % 1000:03d}"
    srt = b / f"{sid}.hi.srt"
    srt.write_text("\n".join(f"{i}\n{fmt(a)} --> {fmt(z)}\n{p}\n" for i, (a, z, p) in enumerate(cues, 1)), encoding="utf-8")
    print(f"[captions] {sid}: {len(cues)} cues")
    return srt


# ---------- YouTube ----------
def safe(s):
    return s.replace("<", "‹").replace(">", "›")


def short_meta(sh, long_id):
    desc = (f"{sh['lead']}\n\nFull video: https://youtu.be/{long_id}\nFree CBSE mock tests and notes: https://cbsemock.org.in\n\n"
            + " ".join(sh["hashtags"]))
    return {"title": sh["title"], "description": desc, "tags": sh["tags"]}


LEDGER = HERE / "shorts_ledger.json"


def do_shorts(up, s, plan):
    """Cut the two hooked Shorts (shorts.py) and put them in the Shorts pool: the masters go to Google Drive
    ("CBSEMock Reels/12 Long Video Shorts/<Class N Subject>/"), and longvid/shorts_ledger.json lists them, so
    youtube_upload.py extend schedules them in their own lane — never before the day after the long video airs."""
    sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT))
    import shorts as SH
    import media_backup as MB
    import dedupe as DD
    rep = DD.check([s["spec"]])                   # never repeat a reel we already made or planned (owner, 24 Dec)
    if rep:
        raise RuntimeError(f"Short repeats an existing reel ({', '.join(rep)}) — the daily hooks run picks another question")
    made = SH.make(s["spec"])
    grp = f"Class {s['cls']} {s['subject']}"
    conf, led = MB.rclone_conf(), jload(LEDGER, {})
    for sh in made:
        drive = f"12 Long Video Shorts/{grp}/{s['spec']}_{sh['kind']}.mp4"
        r = subprocess.run(["rclone", "--config", str(conf), "copyto", str(HERE / "build" / s["spec"] / sh["file"]),
                            f"{MB.REMOTE}/{drive}", "--retries", "5"], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError("Drive upload failed: " + r.stderr[-300:])
        led[drive] = {"spec": s["spec"], "kind": sh["kind"], "group": grp, "title": sh["title"], "seconds": sh["seconds"],
                      "after": s["date"], "long_id": s["youtube_id"],
                      "caption": short_meta(sh, s["youtube_id"])["description"], "added": datetime.now(IST).strftime("%Y-%m-%d")}
    jsave(LEDGER, led)
    for x in plan["slots"]:
        if x.get("spec") == s["spec"] and x["date"] == s["date"]:
            x["shorts"] = [f"{s['spec']}_{sh['kind']}" for sh in made]
    jsave(PLAN, plan)
    return "added to the Shorts pool — " + ", ".join(f"{sh['kind']} {sh['seconds']} s" for sh in made)


def ledger_entries():
    """Plan rows for youtube_upload.extend(): every long-video Short in the ledger, with the earliest day it may air."""
    return [{"series": "Long Video Shorts", "group": v["group"], "title": v["title"], "drive_path": d,
             "not_before": (datetime.fromisoformat(v["after"]) + timedelta(days=1)).date().isoformat()}
            for d, v in sorted(jload(LEDGER, {}).items(), key=lambda kv: (kv[1]["after"], kv[1]["kind"] != "mistakes"))]


def upload_video(tok, mp4, meta, when):
    body = {"snippet": {"title": safe(meta["title"])[:100], "description": safe(meta["description"])[:4900],
                        "tags": meta.get("tags", [])[:30], "categoryId": "27",
                        "defaultLanguage": "en", "defaultAudioLanguage": "hi"},
            "status": {"privacyStatus": "private", "publishAt": when.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                       "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True, "publicStatsViewable": True, "license": "youtube"}}
    while sum(len(t) + 3 for t in body["snippet"]["tags"]) > 480:      # YouTube's 500-character tag limit
        body["snippet"]["tags"].pop()
    size = mp4.stat().st_size
    req = urllib.request.Request(f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                          "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    with urllib.request.urlopen(req, timeout=60) as r:
        loc = r.headers["Location"]
    with open(mp4, "rb") as f:
        put = urllib.request.Request(loc, data=f.read(), method="PUT", headers={"Content-Type": "video/mp4", "Content-Length": str(size)})
    with urllib.request.urlopen(put, timeout=1200) as r:
        return json.load(r)["id"]


def multipart(tok, url, meta, data, ctype):
    bnd = uuid.uuid4().hex
    body = (f"--{bnd}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n"
            f"--{bnd}\r\nContent-Type: {ctype}\r\n\r\n").encode() + data + f"\r\n--{bnd}--".encode()
    req = urllib.request.Request(url, data=body, method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/related; boundary={bnd}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def set_thumbnail(tok, vid, jpg):
    req = urllib.request.Request(f"{API}/upload/youtube/v3/thumbnails/set?videoId={vid}", data=jpg.read_bytes(), method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"})
    try:
        with urllib.request.urlopen(req, timeout=60):
            return "set"
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:300]
        return "NOT set — channel not verified for custom thumbnails" if e.code == 403 else f"NOT set — {e.code} {msg}"


def playlist(tok, slot):
    cache = jload(LISTS, {})
    key = f"class{slot['cls']}-{re.sub(r'[^a-z]+', '-', slot['subject'].lower()).strip('-')}"
    if key not in cache:
        title = f"Class {slot['cls']} {slot['subject']} Important Questions | CBSE Board"
        desc = (f"Chapter-wise important questions for CBSE Class {slot['cls']} {slot['subject']}, solved step by step with "
                "Hindi explanation, plus the 3 mistakes that cost the most marks. Free practice: https://cbsemock.org.in")
        res = yt(tok, "POST", "playlists", {"snippet": {"title": title, "description": desc, "defaultLanguage": "en"},
                                            "status": {"privacyStatus": "public"}}, {"part": "snippet,status"})
        cache[key] = res["id"]
        jsave(LISTS, cache)
        print(f"[playlist] created '{title}' → {res['id']}")
    return cache[key]


def channel(tok):
    me = yt(tok, "GET", "channels", params={"part": "status,snippet", "mine": "true"})
    st = (me.get("items") or [{}])[0].get("status", {})
    print(json.dumps({"channel": (me.get("items") or [{}])[0].get("snippet", {}).get("title"),
                      "longUploadsStatus": st.get("longUploadsStatus"), "isLinked": st.get("isLinked")}))
    return st.get("longUploadsStatus") == "allowed"     # 'allowed' = phone-verified (custom thumbnails, > 15 min)


# ---------- run ----------
LONG_UNITS, SHORT_UNITS = 2100, 1650           # YouTube quota per long video (upload, captions, thumbnail, playlist) / per Short


def short_backlog(only=None):
    plan, now = jload(PLAN, {}), datetime.now(timezone.utc)
    def ready(s):                                 # hooks written and voiced
        sp = jload(HERE / "specs" / f"{s['spec']}.json", {})
        if not sp.get("shorts"):
            return False
        sys.path.insert(0, str(HERE))
        import clips as C
        have = {f.stem for f in (HERE / "voice" / s["spec"]).glob("*.*")}
        return all(k in have for sc, *_, k in C.items(sp) if sc.startswith("short-"))
    return [s for s in plan.get("slots", []) if s.get("youtube_id") and not s.get("shorts") and (not only or s["spec"] == only)
            and slot_utc(s) + timedelta(days=1) > now and ready(s)]


def run(only=None, most=3, dry=False, budget=6500):
    items, skipped = due(only)
    for s in skipped:
        owner("⚠️ Long video " + s)
    backlog = short_backlog(only)
    if not items and not backlog:
        print("[upload] nothing approved is waiting")
        return
    up = man = None
    if not dry:
        up, man = tokens()
    plan = jload(PLAN, {})
    report = []
    for s in items[:most]:
        if budget < LONG_UNITS + 2 * SHORT_UNITS:
            report.append(f"⏳ {s['spec']}: left for tomorrow (YouTube daily quota)")
            continue
        sid, when = s["spec"], slot_utc(s)
        try:
            mp4, th, srt, meta = build(sid)
            line = f"{s['date']} {s['time']} IST · {meta['title']}"
            if dry:
                report.append(f"🧪 dry run OK — {line} · {mp4.stat().st_size // 1_000_000} MB · thumb {th.stat().st_size // 1000} KB · captions {srt.read_text().count('-->')} cues")
                continue
            vid = upload_video(up, mp4, meta, when)
            thumb = set_thumbnail(up, vid, th)
            cap = pl = "skipped (no manage token)"
            if man:
                try:
                    multipart(man, f"{API}/upload/youtube/v3/captions?uploadType=multipart&part=snippet",
                              {"snippet": {"videoId": vid, "language": "hi", "name": "हिन्दी", "isDraft": False}},
                              srt.read_bytes(), "application/octet-stream")
                    cap = "added"
                except Exception as e:
                    cap = f"failed: {str(e)[:120]}"
                try:
                    pid = playlist(man, s)
                    yt(man, "POST", "playlistItems", {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}},
                       {"part": "snippet"})
                    pl = "added"
                except Exception as e:
                    pl = f"failed: {str(e)[:120]}"
            for x in plan["slots"]:
                if x.get("spec") == sid and x["date"] == s["date"]:
                    x["youtube_id"], x["uploaded_at"] = vid, datetime.now(IST).strftime("%Y-%m-%dT%H:%M")
            jsave(PLAN, plan)
            budget -= LONG_UNITS
            s["youtube_id"] = vid
            try:
                sh = do_shorts(up, s, plan)
            except Exception as e:
                sh = f"failed: {str(e)[:150]} (retried in the next run)"
            report.append(f"✅ {line}\nhttps://youtu.be/{vid} (private until then) · thumbnail {thumb} · captions {cap} · playlist {pl}\nShorts: {sh}")
        except Exception as e:
            report.append(f"❌ {sid}: {str(e)[:300]}")
    for s in backlog:                                # long videos already on YouTube whose Shorts are not made yet
        try:
            if dry:
                build(s["spec"])
                sys.path.insert(0, str(HERE))
                import shorts as SH
                made = SH.make(s["spec"])
                report.append(f"🧪 Shorts dry run OK — {s['spec']}: " + ", ".join(f"{m['kind']} {m['seconds']} s" for m in made))
                continue
            build(s["spec"])
            report.append(f"🎞️ Shorts for {s['spec']} — " + do_shorts(up, s, plan))
        except Exception as e:
            report.append(f"❌ Shorts {s['spec']}: {str(e)[:300]}")
    owner("🎬 Long videos — YouTube upload" + (" (dry run, nothing uploaded)" if dry else "") + "\n\n" + "\n\n".join(report)
          + ("\n\nIn Studio: add the end screen and, if you like, Test & Compare for the thumbnail." if not dry and any(r.startswith("✅") for r in report) else ""))
    if any(r.startswith("❌") for r in report):
        sys.exit(1)


def withdraw(specs):
    """Owner's decision (29 Dec 2026, new own-voice ending): delete these PRIVATE scheduled uploads so they can be
    re-uploaded with the fixed audio. Only a video that is not public yet is touched. The slot is freed (order.py gives
    the video its new slot), and its Shorts, not uploaded yet, are cut again from the new upload."""
    up, man = tokens()
    plan, led = jload(PLAN, {}), jload(LEDGER, {})
    for sid in specs:
        for s in plan["slots"]:
            if s.get("spec") != sid or not s.get("youtube_id"):
                continue
            vid = s["youtube_id"]
            info = yt(man or up, "GET", "videos", params={"part": "status", "id": vid}).get("items", [])
            st = info[0]["status"] if info else None
            if st and st.get("privacyStatus") != "private":
                print(f"[withdraw] {sid}: {vid} is {st.get('privacyStatus')} — not touched"); continue
            if st:
                yt(man or up, "DELETE", "videos", params={"id": vid})
            print(f"[withdraw] {sid}: deleted private upload {vid} (slot {s['date']} {s['time']} freed)")
            s["youtube_id"] = None
            s.pop("shorts", None)
        for k in [k for k, v in led.items() if v.get("spec") == sid]:
            led.pop(k)
    jsave(PLAN, plan)
    jsave(LEDGER, led)


if __name__ == "__main__":
    a = sys.argv[1:] or ["due"]
    arg = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if a[0] == "due":
        items, skipped = due(arg("--spec"))
        for s in items:
            print(f"{s['date']} {s['time']}  {s['spec']}  {s['topic']}")
        for s in skipped:
            print("skip:", s)
        sb = short_backlog(arg("--spec"))
        for s in sb:
            print(f"shorts: {s['spec']} (long video {s['youtube_id']})")
        print(f"{len(items)} approved video(s) waiting · {len(sb)} long video(s) waiting for Shorts")
        if not items and not sb:
            print("nothing to do")
    elif a[0] == "run":
        run(arg("--spec"), int(arg("--max", 3)), "--dry-run" in a, int(arg("--budget", 6500)))
    elif a[0] == "channel":
        channel(tokens()[1] or tokens()[0])
    elif a[0] == "withdraw":
        withdraw(a[1:])
