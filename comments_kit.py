"""Comment outreach — two parts.

1) Doubt Finder (owner posts by hand, from the admin panel's Promote → 💬 Doubts chip)
   scan   — daily on GitHub: reads PUBLIC comments under popular CBSE/JEE/NEET YouTube videos (read-only),
            keeps real student doubts → promote/doubts/candidates/<date>.json
   next   — for the writer: which day to write + candidates + portal pages to link + replies already used
   check  — validate promote/doubts/<date>.json before committing
   A day's kit: promote/doubts/<date>.json
   {"date": "2026-12-09", "items": [{"id": "d1", "video": "<yt id>", "video_title": "...", "channel": "...",
      "comment_id": "...", "author": "...", "comment": "the student's doubt (verbatim)", "likes": 12,
      "subject": "Physics · Class 12", "link": "https://cbsemock.org.in/...", "reply": "plain text answer"}]}
   Posted ticks live in promote/status.json as "doubts/<date>/<id>" (same as the other Promote kits).

2) Own-channel replies (fully automatic)
   collect — reads new comments on OUR YouTube Shorts / Facebook posts / Instagram reels, keeps those we have not
             answered → promote/own_comments/queue.json
   reply   — posts the writer's approved replies from promote/own_comments/replies/*.json, records them in
             promote/own_comments/done.json (never twice), and the first-comment links under our new Shorts.
   check-replies <file> — validate a replies file
   to-verify — for the CHECKER (a second, independent run): replies that are drafted but not yet double-checked
   verify <file> <key> ok | fix "<corrected reply>" | skip "<reason>" — the checker's verdict on one reply
   Owner's rule (14 Dec 2026): replies stay fully automatic, but NOTHING is posted until the checker has verified it.

   probe   — prints which of the above our tokens allow (no secrets printed).

Rules (enforced by check): doubt replies carry NO link and no site name (31 Dec 2026), no two replies alike,
3–5 doubt replies a day, at most 1 per video, a reply must answer the doubt in itself. Own-channel YouTube replies: no links.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
SITE = "https://cbsemock.org.in/"
YT = "https://www.googleapis.com/youtube/v3/"
FB = "https://graph.facebook.com/v27.0/"
DOUBTS = ROOT / "promote" / "doubts"
CAND = DOUBTS / "candidates"
OWN = ROOT / "promote" / "own_comments"
STATUS = ROOT / "promote" / "status.json"


def today():
    return datetime.now(IST).date()


def jload(p, default):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return default


def jsave(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


# ── HTTP helpers ─────────────────────────────────────────────────────────────
def _get(url, params, headers=None):
    req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=headers or {})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def _post(url, data, headers=None, as_json=False, method="POST"):
    body = json.dumps(data).encode() if as_json else urllib.parse.urlencode(data).encode()
    h = dict(headers or {})
    if as_json:
        h["Content-Type"] = "application/json"
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h, method=method), timeout=40) as r:
        return json.load(r)


def _err(e):
    try:
        return f"{e.code} {e.read().decode()[:220]}"
    except Exception:
        return str(e)[:220]


_YT_TOKEN = {}


def yt_token():
    """Comment permission needs a refresh token with youtube.force-ssl → YT_COMMENTS_REFRESH_TOKEN if set,
    else the upload token (works if it already has the broader scope)."""
    if "t" in _YT_TOKEN:
        return _YT_TOKEN["t"]
    rt = (os.environ.get("YT_COMMENTS_REFRESH_TOKEN") or os.environ.get("YT_REFRESH_TOKEN") or "").strip()
    if not rt or not os.environ.get("YT_CLIENT_ID"):
        _YT_TOKEN["t"] = None
        return None
    d = _post("https://oauth2.googleapis.com/token", {"client_id": os.environ["YT_CLIENT_ID"].strip(),
              "client_secret": os.environ["YT_CLIENT_SECRET"].strip(), "refresh_token": rt, "grant_type": "refresh_token"})
    _YT_TOKEN["t"] = d["access_token"]
    return _YT_TOKEN["t"]


def yt(path, params, method="GET", body=None):
    key = os.environ.get("YT_API_KEY", "").strip()
    tok = yt_token()
    h = {"Authorization": f"Bearer {tok}"} if tok else {}
    if method == "GET":
        if key and not tok:
            params = dict(params, key=key)
        return _get(YT + path, params, h)
    return _post(YT + path + "?" + urllib.parse.urlencode(params), body, h, as_json=True, method=method)


def yt_read(path, params):
    """Public reads: try OAuth, fall back to an API key (comments.list may refuse an upload-scoped token)."""
    try:
        return yt(path, params)
    except urllib.error.HTTPError as e:
        key = os.environ.get("YT_API_KEY", "").strip()
        if e.code == 403 and key:
            return _get(YT + path, dict(params, key=key))
        raise



# ── shared ───────────────────────────────────────────────────────────────────
SKIP_CHANNELS = re.compile(r"teachcbse|mycbseguide|one ?roof|educart", re.I)   # owner: no competitor platforms
QUERIES = [
    "CBSE class 12 physics one shot 2026", "CBSE class 12 chemistry one shot", "CBSE class 12 maths important questions",
    "CBSE class 12 biology one shot", "class 10 maths CBSE board 2026 important questions", "class 10 science one shot CBSE",
    "JEE Main 2026 PYQ physics", "JEE Main 2026 maths PYQ", "JEE Main chemistry PYQ 2026", "NEET 2026 biology PYQ",
    "NEET physics PYQ", "CBSE sample paper 2026-27 class 12", "CBSE sample paper 2026-27 class 10",
    "class 12 physics derivations CBSE", "class 12 ray optics one shot", "class 12 electrostatics one shot",
    "class 10 trigonometry one shot", "class 10 chemical reactions and equations one shot",
    "how to score 95 in CBSE class 12 boards", "class 12 physics practical file", "class 12 board exam strategy 2026",
    "class 10 board exam preparation tips 2026", "JEE Main units and dimensions PYQ", "NEET genetics PYQ",
]
QUESTION = re.compile(r"\?|\b(how|why|what|which|where|when|can (you|anyone|someone)|anyone|explain|doubt|confus|notes?|pdf|"
                      r"sample paper|pyq|formula|derivation|samajh|kaise|kyu|kyon|kya|kaun|kab|kahan|plz|please (make|upload|share|explain))\b", re.I)
CREATOR_ASK = re.compile(r"\b(vote|karwa do|kar do|kar dijiye|karwa dijiye|laiye|lao|upload|series (continue|kab)|crash course|batch|"
                         r"one ?shot (series|laiye)|next video|your (course|batch|book|website)|aapki (website|book)|return|refund|order|₹|"
                         r"live class|session kab|kab aayegi|kab hoga|thank you sir|love you)\b", re.I)
ACADEMIC = re.compile(r"\b(formula|derivation|numerical|solve|solution|concept|chapter|syllabus|pyq|notes?|question bank|"
                      r"sample paper|marks|lens|microscope|current|charge|field|reaction|equation|integra|differentia|matrix|"
                      r"probability|vector|genetic|cell|dimension|notation|practice|revise|revision|hindi medium)\b", re.I)
JUNK = re.compile(r"https?://|www\.|t\.me|wa\.me|telegram|whatsapp|\b\d{10}\b|subscribe to my|check my channel|giveaway", re.I)


FROZEN_PAGES = {"cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html",
                "resources/ai-x.html", "resources/cs-xii.html", "resources/physics-xii-new.html"}


def live(url):
    """A public portal page: exists in the repo and is not a hidden draft."""
    if not url.startswith(SITE):
        return False
    p = url[len(SITE):].split("#")[0].split("?")[0]
    if p == "" or p.endswith("/"):
        p += "index.html"
    f = ROOT / p
    if not f.exists() or "/_drafts/" in "/" + p or p in FROZEN_PAGES:
        return False
    head = f.read_text(errors="ignore")[:6000]
    return not re.search(r'name="robots"\s+content="noindex', head)


def owner(msg):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if not (tok and chat):
        return
    try:
        _post(f"https://api.telegram.org/bot{tok}/sendMessage", {"chat_id": chat, "text": msg, "disable_web_page_preview": "true"})
    except Exception as e:
        print("[owner] telegram failed:", e)


def sim(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


# ── 1. Doubt Finder ──────────────────────────────────────────────────────────
def seen_ids():
    s = set()
    for f in CAND.glob("*.json"):
        s |= {c["comment_id"] for c in jload(f, {}).get("items", [])}
    for f in DOUBTS.glob("*.json"):
        s |= {c.get("comment_id") for c in jload(f, {}).get("items", [])}
    return s


def scan(n_queries=4, keep=40):
    t = today()
    out = CAND / f"{t.isoformat()}.json"
    if out.exists():
        print(f"[scan] {out.name} already there"); return
    k = t.toordinal() * n_queries
    qs = [QUERIES[(k + i) % len(QUERIES)] for i in range(n_queries)]
    after = (datetime.now(timezone.utc) - timedelta(days=540)).strftime("%Y-%m-%dT%H:%M:%SZ")
    vids = {}
    for q in qs:
        try:
            r = yt_read("search", {"part": "snippet", "q": q, "type": "video", "maxResults": 8, "order": "relevance",
                                   "regionCode": "IN", "publishedAfter": after})
        except urllib.error.HTTPError as e:
            print(f"[scan] search failed for {q!r}: {_err(e)}"); continue
        for it in r.get("items", []):
            sn = it["snippet"]
            if SKIP_CHANNELS.search(sn.get("channelTitle", "")):
                continue
            vids[it["id"]["videoId"]] = {"video_title": sn["title"], "channel": sn["channelTitle"], "query": q}
    if vids:
        st = yt_read("videos", {"part": "statistics,status,contentDetails", "id": ",".join(list(vids)[:50])})
        for v in st.get("items", []):
            vids[v["id"]]["views"] = int(v["statistics"].get("viewCount", 0))
            vids[v["id"]]["comments_on"] = "commentCount" in v["statistics"]
            m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", v.get("contentDetails", {}).get("duration", "")) or None
            secs = sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 9999
            vids[v["id"]]["short"] = secs <= 180
    top = sorted((v for v in vids.items() if v[1].get("comments_on") and v[1].get("views", 0) >= 20000),
                 key=lambda kv: -kv[1]["views"])[:14]
    seen, now, cands = seen_ids(), datetime.now(timezone.utc), []
    for vid, meta in top:
        try:
            r = yt_read("commentThreads", {"part": "snippet", "videoId": vid, "maxResults": 100, "order": "relevance", "textFormat": "plainText"})
        except urllib.error.HTTPError as e:
            print(f"[scan] comments failed for {vid}: {_err(e)}")
            if "insufficient" in str(_err(e)).lower() or "forbidden" in str(_err(e)).lower():
                break
            continue
        for th in r.get("items", []):
            c = th["snippet"]["topLevelComment"]["snippet"]
            cid, txt = th["snippet"]["topLevelComment"]["id"], c.get("textOriginal", c.get("textDisplay", "")).strip()
            age = (now - datetime.fromisoformat(c["publishedAt"].replace("Z", "+00:00"))).days
            if cid in seen or not 15 <= len(txt) <= 400 or age > 150 or JUNK.search(txt) or not QUESTION.search(txt):
                continue
            if CREATOR_ASK.search(txt) or not ACADEMIC.search(txt):
                continue
            replies = th["snippet"].get("totalReplyCount", 0)
            score = c.get("likeCount", 0) * 2 + (6 if replies == 0 else 2 if replies < 3 else -4) + max(0, 30 - age) / 5 \
                + min(meta["views"], 2_000_000) / 400_000
            cands.append({"video": vid, "short": meta.get("short", False), "video_title": meta["video_title"], "channel": meta["channel"], "views": meta["views"],
                          "comment_id": cid, "author": c.get("authorDisplayName", ""), "comment": txt,
                          "likes": c.get("likeCount", 0), "replies": replies, "age_days": age, "score": round(score, 1)})
    cands.sort(key=lambda c: -c["score"])
    per, kept = {}, []
    for c in cands:                                   # at most 5 per video so the day spreads across channels
        if per.get(c["video"], 0) < 5:
            per[c["video"]] = per.get(c["video"], 0) + 1
            kept.append(c)
    cands = kept
    jsave(out, {"date": t.isoformat(), "queries": qs, "items": cands[:keep]})
    print(f"[scan] {len(cands[:keep])} doubts from {len(top)} videos → {out.relative_to(ROOT)}")


def pages():
    groups = (("PYQ pages (one per posted PYQ)", "pyq/*/index.html"), ("PYQ hub", "pyq/index.html"),
              ("Chapter notes", "notes/class-*/*/*.html"), ("Virtual labs", "virtual-labs/*/*.html"),
              ("Mock Zone subject pages", "cbse-class-*-mock-papers.html"), ("Free mock papers", "free-mock-papers/index.html"),
              ("JEE/NEET why-explainers", "jee-neet-why/*/index.html"), ("Formula board", "formula-board/index.html"))
    for name, g in groups:
        rows = []
        for f in sorted(ROOT.glob(g)):
            rel = f.relative_to(ROOT).as_posix()
            url = SITE + (rel[:-10] if rel.endswith("index.html") else rel)
            if live(url):
                rows.append(url)
        print(f"### {name} ({len(rows)})")
        for u in rows:
            print("  " + u)


def next_cmd():
    t = today()
    target = t if not (DOUBTS / f"{t.isoformat()}.json").exists() else t + timedelta(days=1)
    tf = DOUBTS / f"{target.isoformat()}.json"
    print("write: " + (f"promote/doubts/{target.isoformat()}.json" if not tf.exists() else "none (already written)"))
    cf = sorted(CAND.glob("*.json"))
    if cf:
        used = {c.get("comment_id") for f in DOUBTS.glob("*.json") for c in jload(f, {}).get("items", [])}
        d = jload(cf[-1], {})
        print(f"\n## candidates ({cf[-1].name}) — pick 6–8 real doubts you can answer well; skip vague ones")
        for c in d.get("items", []):
            if c["comment_id"] not in used:
                print(f"- [{c['comment_id']}] video {c['video']} · {c['channel']} · {c['views']:,} views · 👍{c['likes']} · {c['replies']} replies\n"
                      f"    “{c['comment'][:300]}”\n    under: {c['video_title'][:100]}")
    else:
        print("\n(no candidates yet — the scan has not run)")
    print("\n## recent replies (do not repeat wording)")
    for f in sorted(DOUBTS.glob("*.json"))[-5:]:
        for c in jload(f, {}).get("items", []):
            print(f"- [{f.stem}] {c['reply'][:120]}")
    q = jload(OWN / "queue.json", {}).get("items", [])
    print(f"\n## own-channel comments waiting for a reply: {len(q)} → write promote/own_comments/replies/{t.isoformat()}.json")
    for c in q:
        print(f"- [{c['key']}] on “{c['post'][:70]}”: {c['author']}: “{c['comment'][:240]}”")
    print("\n## portal pages you can link (live only)")
    pages()


def _link_line_ok(reply, link):
    urls = re.findall(r"https?://\S+|cbsemock\.org\.in\S*", reply)
    return len(urls) == 1 and urls[0].rstrip(".,)") == link


def check(path):
    p = Path(path)
    d = jload(p, None)
    if d is None:
        print("not valid JSON"); return False
    errs = []
    if p.stem != d.get("date"):
        errs.append("file name must be <date>.json and match \"date\"")
    items = d.get("items", [])
    if not 3 <= len(items) <= 5:
        errs.append(f"{len(items)} items (3–5 a day)")
    cands = {c["comment_id"]: c for f in CAND.glob("*.json") for c in jload(f, {}).get("items", [])}
    earlier = [c["reply"] for f in DOUBTS.glob("*.json") if f.resolve() != p.resolve() for c in jload(f, {}).get("items", [])][-120:]
    ids, mine = set(), []
    from collections import Counter
    for v, n in Counter(a.get("video") for a in items).items():
        if n > 1:
            errs.append(f"{n} replies under one video ({v}) — at most 1 a day, so it never looks like spam")
    for a in items:
        tag = a.get("id", "?")
        for k in ("id", "video", "comment_id", "comment", "subject", "reply"):
            if not a.get(k):
                errs.append(f"{tag}: missing {k}")
        if tag in ids:
            errs.append(f"{tag}: duplicate id")
        ids.add(tag)
        if not a.get("reply"):
            continue
        c = cands.get(a.get("comment_id"))
        if not c:
            errs.append(f"{tag}: comment_id not found in the scanned candidates")
        elif c["comment"] != a["comment"] or c["video"] != a["video"]:
            errs.append(f"{tag}: comment/video must be copied exactly from the candidate")
        r = a["reply"]
        # Link-free rule (31 Dec 2026): replies under OTHER channels' videos carry no link and no site name —
        # YouTube's spam filter hides or strikes link replies, and the same Google account runs our channel.
        if re.search(r"https?://|www\.|cbsemock|\b[\w-]+\.(?:org|com|in|net)\b", r, re.I):
            errs.append(f"{tag}: no links or site names in replies under other channels' videos")
        if re.search(r"\b(subscribe|my channel|our channel|check (my|our)|link in)\b", r, re.I):
            errs.append(f"{tag}: no self-promotion (subscribe / channel / profile)")
        n = len(re.findall(r"[A-Za-z0-9ऀ-ॿ]+", r))
        if not 35 <= n <= 140:
            errs.append(f"{tag}: {n} words (35–140)")
        if re.search(r"\b(I am|I'm) a student\b|\btopper\b|\b100% (sure|guaranteed)\b|guarantee", r, re.I):
            errs.append(f"{tag}: no student persona, no guarantees")
        if re.search(r"\b\d{1,3}\s?% of (students|toppers|people)\b", r, re.I):
            errs.append(f"{tag}: no invented statistics")
        body = re.sub(r"\S*cbsemock\.org\.in\S*", "", r)
        for o in mine + earlier:
            if sim(body, re.sub(r"\S*cbsemock\.org\.in\S*", "", o)) > 0.6:
                errs.append(f"{tag}: too similar to another reply — every reply must be written for its own doubt"); break
        mine.append(r)
    print("\n".join(errs) if errs else f"OK — {len(items)} replies for {d.get('date')}")
    return not errs


# ── 2. Own-channel replies ───────────────────────────────────────────────────
def _my_yt_channel():
    try:
        return yt("channels", {"part": "id", "mine": "true"})["items"][0]["id"]
    except Exception:
        return None


def collect(days=21):
    done = jload(OWN / "done.json", {})
    q = {c["key"]: c for c in jload(OWN / "queue.json", {}).get("items", [])}
    since = datetime.now(timezone.utc) - timedelta(days=days)
    found = {}
    page, ptok = os.environ.get("FB_PAGE_ID", ""), os.environ.get("FB_PAGE_ACCESS_TOKEN", "")
    if page and ptok:
        cf = "comments.limit(50).filter(toplevel){id,message,from{id,name},created_time,comments.limit(20){from{id}}}"
        posts = []
        for edge, fields in (("published_posts", "id,message,permalink_url,created_time," + cf),       # image / link posts
                             ("video_reels", "id,description,permalink_url,created_time," + cf)):      # reels (most of our comments)
            try:
                for p_ in _get(FB + page + "/" + edge, {"fields": fields, "limit": 25, "access_token": ptok}).get("data", []):
                    p_.setdefault("message", p_.get("description") or "")
                    if not str(p_.get("permalink_url", "")).startswith("http"):
                        p_["permalink_url"] = "https://www.facebook.com" + str(p_.get("permalink_url") or ("/reel/" + p_["id"]))
                    posts.append(p_)
            except Exception as e:
                print(f"[collect] facebook {edge}:", _err(e) if isinstance(e, urllib.error.HTTPError) else e)
        print(f"[collect] facebook: {len(posts)} posts/reels read, {sum(len(p_.get('comments', {}).get('data', [])) for p_ in posts)} top-level comments visible")
        try:
            for post in posts:
                for c in post.get("comments", {}).get("data", []):
                    if (c.get("from") or {}).get("id") == page:
                        continue
                    if any((x.get("from") or {}).get("id") == page for x in c.get("comments", {}).get("data", [])):
                        continue
                    if datetime.fromisoformat(c["created_time"].replace("+0000", "+00:00")) < since or not c.get("message"):
                        continue
                    found["fb:" + c["id"]] = {"platform": "facebook", "id": c["id"], "post": (post.get("message") or "")[:160],
                                              "link": post.get("permalink_url", ""), "author": (c.get("from") or {}).get("name", "someone"),
                                              "comment": c["message"][:500], "at": c["created_time"][:10]}
        except Exception as e:
            print("[collect] facebook:", _err(e) if isinstance(e, urllib.error.HTTPError) else e)
    ig, itok = os.environ.get("INSTAGRAM_ACCOUNT_ID", ""), os.environ.get("INSTAGRAM_ACCESS_TOKEN", "")
    if ig and itok:
        try:
            me = _get(FB + ig, {"fields": "username", "access_token": itok}).get("username", "")
            r = _get(FB + ig + "/media", {"fields": "id,caption,permalink,timestamp,comments.limit(50){id,text,username,timestamp,replies{username}}",
                                          "limit": 25, "access_token": itok})
            for m in r.get("data", []):
                for c in m.get("comments", {}).get("data", []):
                    if c.get("username") == me or any(x.get("username") == me for x in c.get("replies", {}).get("data", [])):
                        continue
                    if datetime.fromisoformat(c["timestamp"].replace("+0000", "+00:00")) < since:
                        continue
                    found["ig:" + c["id"]] = {"platform": "instagram", "id": c["id"], "post": (m.get("caption") or "")[:160],
                                              "link": m.get("permalink", ""), "author": c.get("username", ""), "comment": c.get("text", "")[:500],
                                              "at": c["timestamp"][:10]}
        except Exception as e:
            print("[collect] instagram:", _err(e) if isinstance(e, urllib.error.HTTPError) else e)
    ch = _my_yt_channel()
    if ch:
        try:
            r = yt_read("commentThreads", {"part": "snippet,replies", "allThreadsRelatedToChannelId": ch, "maxResults": 100, "textFormat": "plainText"})
            for th in r.get("items", []):
                top = th["snippet"]["topLevelComment"]
                c = top["snippet"]
                if (c.get("authorChannelId") or {}).get("value") == ch:
                    continue
                if any((x["snippet"].get("authorChannelId") or {}).get("value") == ch for x in th.get("replies", {}).get("comments", [])):
                    continue
                if datetime.fromisoformat(c["publishedAt"].replace("Z", "+00:00")) < since:
                    continue
                vid = th["snippet"].get("videoId", "")
                found["yt:" + top["id"]] = {"platform": "youtube", "id": top["id"], "video": vid, "post": vid,
                                            "link": f"https://www.youtube.com/watch?v={vid}&lc={top['id']}", "author": c.get("authorDisplayName", ""),
                                            "comment": c.get("textOriginal", "")[:500], "at": c["publishedAt"][:10]}
        except Exception as e:
            print("[collect] youtube:", _err(e) if isinstance(e, urllib.error.HTTPError) else e)
    titles = {u["id"]: u.get("title", "") for u in jload(ROOT / "youtube" / "uploaded.json", {}).values() if isinstance(u, dict) and u.get("id")}
    for k, c in found.items():
        if c["platform"] == "youtube":
            c["post"] = titles.get(c["video"], c["video"])
    new = {k: dict(v, key=k) for k, v in found.items() if k not in done}
    q.update({k: v for k, v in new.items() if k not in q})
    q = {k: v for k, v in q.items() if k not in done}
    jsave(OWN / "queue.json", {"updated": datetime.now(IST).strftime("%Y-%m-%d %H:%M"), "items": sorted(q.values(), key=lambda c: c["at"])})
    print(f"[collect] {len(q)} own-channel comments waiting ({len(new)} seen this run)")


def check_replies(path):
    d = jload(path, None)
    if d is None:
        print("not valid JSON"); return False
    errs, q = [], {c["key"]: c for c in jload(OWN / "queue.json", {}).get("items", [])}
    done = jload(OWN / "done.json", {})
    for r in d.get("replies", []):
        k = r.get("key", "?")
        if k not in q and k not in done:
            errs.append(f"{k}: not in the queue")
        if r.get("skip"):
            continue
        t = r.get("reply", "")
        n = len(re.findall(r"[A-Za-z0-9ऀ-ॿ]+", t))
        if not 3 <= n <= 90:
            errs.append(f"{k}: {n} words (3–90)")
        urls = re.findall(r"https?://\S+|cbsemock\.org\.in\S*", t)
        if urls and (q.get(k) or {}).get("platform", "").lower().startswith("y"):
            errs.append(f"{k}: no links in YouTube comment replies (YouTube hides them as spam) — answer in words")
        if len(urls) > 1:
            errs.append(f"{k}: at most one link")
        for u in urls:
            u = u.rstrip(".,)")
            if not u.startswith("http"):
                u = "https://" + u
            if not live(u):
                errs.append(f"{k}: link is not a live public portal page: {u}")
        if re.search(r"guarantee|100% (sure|marks)", t, re.I):
            errs.append(f"{k}: no guarantees")
    print("\n".join(errs) if errs else f"OK — {len(d.get('replies', []))} replies")
    return not errs


def to_verify():
    """For the checker: every drafted reply that has not been double-checked, with the comment it answers."""
    done = jload(OWN / "done.json", {})
    q = {c["key"]: c for c in jload(OWN / "queue.json", {}).get("items", [])}
    out = []
    for f in sorted((OWN / "replies").glob("*.json")):
        for r in jload(f, {}).get("replies", []):
            k = r.get("key")
            if r.get("skip") or r.get("checked") or k in done or k not in q:
                continue
            c = q[k]
            out.append({"file": str(f.relative_to(ROOT)), "key": k, "platform": c.get("platform"), "post": c.get("post_title") or c.get("video_title") or c.get("post"),
                        "author": c.get("author"), "comment": c.get("text") or c.get("comment"), "drafted_reply": r.get("reply")})
    print(json.dumps({"to_verify": out}, ensure_ascii=False, indent=1))
    return out


def verify(path, key, verdict, text=""):
    p = Path(path) if Path(path).is_absolute() else ROOT / path
    d = jload(p, None)
    for r in (d or {}).get("replies", []):
        if r.get("key") == key:
            if verdict == "ok":
                r["checked"] = {"ok": True, "at": today().isoformat()}
            elif verdict == "fix" and text.strip():
                r["drafted"] = r.get("reply"); r["reply"] = text.strip()
                r["checked"] = {"ok": True, "fixed": True, "at": today().isoformat()}
            elif verdict == "skip":
                r["skip"] = True; r["checked"] = {"ok": False, "why": text.strip()[:200], "at": today().isoformat()}
            else:
                print('verdict must be: ok | fix "<corrected reply>" | skip "<reason>"'); return False
            jsave(p, d)
            ok = check_replies(p)
            print(f"[verify] {key}: {verdict}" + ("" if ok else "  — but the file now FAILS check-replies; correct it"))
            return ok
    print(f"[verify] {key} not found in {path}"); return False


def _send(item, text):
    pf = item["platform"]
    if pf == "facebook":
        return _post(FB + item["id"] + "/comments", {"message": text, "access_token": os.environ.get("FB_PAGE_ACCESS_TOKEN", "")}).get("id")
    if pf == "instagram":
        return _post(FB + item["id"] + "/replies", {"message": text, "access_token": os.environ.get("INSTAGRAM_ACCESS_TOKEN", "")}).get("id")
    return yt("comments", {"part": "snippet"}, "POST", {"snippet": {"parentId": item["id"], "textOriginal": text}}).get("id")


def reply(limit=15):
    done = jload(OWN / "done.json", {})
    q = {c["key"]: c for c in jload(OWN / "queue.json", {}).get("items", [])}
    manual = {m["key"]: m for m in jload(OWN / "manual.json", {}).get("items", [])}
    st = jload(STATUS, {})
    for k in list(manual):                                     # owner ticked it in admin
        if st.get("own/" + k, {}).get("s") in ("done", "gone"):
            done[k] = {"at": today().isoformat(), "by": "owner"}
            manual.pop(k)
    sent = waiting = 0
    for f in sorted((OWN / "replies").glob("*.json")):
        if not check_replies(f):
            print(f"[reply] {f.name} fails the check — skipped"); continue
        for r in jload(f, {}).get("replies", []):
            k = r["key"]
            if k in done or k in manual:
                continue
            item = q.get(k)
            if not item:
                continue
            if r.get("skip"):
                done[k] = {"at": today().isoformat(), "skipped": True}; continue
            if not (r.get("checked") or {}).get("ok"):
                waiting += 1                                   # not double-checked yet → never posted
                continue
            if sent >= limit:
                break
            try:
                cid = _send(item, r["reply"])
                done[k] = {"at": today().isoformat(), "id": cid}
                sent += 1
                print(f"[reply] {k} ✓")
            except urllib.error.HTTPError as e:
                body = _err(e)
                if e.code in (400, 403) and re.search(r"permission|insufficient|scope|OAuthException|forbidden", body, re.I):
                    manual[k] = dict(item, reply=r["reply"])
                    print(f"[reply] {k}: no permission to reply automatically → admin (by hand)")
                else:
                    print(f"[reply] {k}: failed {body}")
    jsave(OWN / "done.json", done)
    jsave(OWN / "manual.json", {"items": list(manual.values())})
    q = {k: v for k, v in q.items() if k not in done and k not in manual}
    jsave(OWN / "queue.json", {"updated": jload(OWN / "queue.json", {}).get("updated", ""), "items": list(q.values())})
    print(f"[reply] {sent} posted · {waiting} waiting for the double-check · {len(manual)} waiting in admin for a hand reply")


# ── probe ────────────────────────────────────────────────────────────────────
def probe():
    out = []
    try:
        tok = yt_token()
        if tok:
            info = _get("https://oauth2.googleapis.com/tokeninfo", {"access_token": tok})
            out.append("YT scopes: " + " ".join(s.rsplit("/", 1)[-1] for s in info.get("scope", "").split()))
        out.append("YT API key: " + ("set" if os.environ.get("YT_API_KEY") else "not set"))
        s = yt("search", {"part": "snippet", "q": "CBSE class 12 physics one shot", "type": "video", "maxResults": 1, "order": "viewCount"})
        vid = s["items"][0]["id"]["videoId"]
        out.append(f"YT search: ok ({vid})")
        try:
            c = yt_read("commentThreads", {"part": "snippet", "videoId": vid, "maxResults": 5, "order": "relevance"})
            out.append(f"YT read public comments: ok ({len(c.get('items', []))})")
        except urllib.error.HTTPError as e:
            out.append("YT read public comments: FAILED " + _err(e))
    except Exception as e:
        out.append("YT: FAILED " + (_err(e) if isinstance(e, urllib.error.HTTPError) else str(e)[:200]))
    for env, label in (("FB_PAGE_ACCESS_TOKEN", "FB"), ("INSTAGRAM_ACCESS_TOKEN", "IG")):
        t = os.environ.get(env, "")
        if not t:
            out.append(f"{label}: no token"); continue
        try:
            d = _get(FB + "debug_token", {"input_token": t, "access_token": t}).get("data", {})
            out.append(f"{label} scopes: " + " ".join(sorted(d.get("scopes", []))))
            exp, dexp = d.get("expires_at", 0), d.get("data_access_expires_at", 0)
            import datetime as _d
            fmt = lambda t: "never" if not t else _d.datetime.fromtimestamp(t, _d.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            out.append(f"{label} token type: {d.get('type')} · expires: {fmt(exp)} · data access until: {fmt(dexp)} · valid: {d.get('is_valid')}")
        except Exception as e:
            out.append(f"{label} debug_token: {_err(e) if isinstance(e, urllib.error.HTTPError) else e}")
    try:
        d = _get(FB + os.environ.get("FB_PAGE_ID", "") + "/published_posts",
                 {"fields": "id,comments.limit(3).summary(true){id,message,from,created_time}", "limit": 5,
                  "access_token": os.environ.get("FB_PAGE_ACCESS_TOKEN", "")})
        n = sum(p.get("comments", {}).get("summary", {}).get("total_count", 0) for p in d.get("data", []))
        out.append(f"FB read own comments: ok ({n} on last 5 posts)")
    except Exception as e:
        out.append("FB read own comments: FAILED " + (_err(e) if isinstance(e, urllib.error.HTTPError) else str(e)[:200]))
    try:
        d = _get(FB + os.environ.get("INSTAGRAM_ACCOUNT_ID", "") + "/media",
                 {"fields": "id,comments_count,comments.limit(3){id,text,username,timestamp}", "limit": 5,
                  "access_token": os.environ.get("INSTAGRAM_ACCESS_TOKEN", "")})
        n = sum(m.get("comments_count", 0) for m in d.get("data", []))
        out.append(f"IG read own comments: ok ({n} on last 5 posts)")
    except Exception as e:
        out.append("IG read own comments: FAILED " + (_err(e) if isinstance(e, urllib.error.HTTPError) else str(e)[:200]))
    try:
        ch = yt("channels", {"part": "id,statistics", "mine": "true"})["items"][0]
        c = yt_read("commentThreads", {"part": "snippet", "allThreadsRelatedToChannelId": ch["id"], "maxResults": 20})
        out.append(f"YT read own-channel comments: ok ({len(c.get('items', []))} latest threads)")
    except Exception as e:
        out.append("YT read own-channel comments: FAILED " + (_err(e) if isinstance(e, urllib.error.HTTPError) else str(e)[:200]))
    print("\n".join(out))




# ── 3. One-off: take the links out of doubt replies already posted (owner approved, 31 Dec 2026) ──────────────
def delink(dry=False):
    """For every posted doubt reply (promote/status.json "doubts/<date>/<id>" done), find OUR reply under that comment
    and, if it still has a link, replace its text with the link-free reply from the kit. Log: promote/doubts/delinked.json.
    Only text is changed; nothing is deleted. Never touches a reply that has no link."""
    status = jload(ROOT / "promote/status.json", {})
    log_f = DOUBTS / "delinked.json"
    log = jload(log_f, {})
    ch = _my_yt_channel()
    if not ch:
        print("[delink] cannot read our channel id"); return
    stats = {"edited": 0, "no_link": 0, "not_found": 0, "failed": 0, "done_before": 0}
    for f in sorted(DOUBTS.glob("2*.json")):
        for it in jload(f, {}).get("items", []):
            k = f"doubts/{f.stem}/{it['id']}"
            st = status.get(k)
            if not (st == "done" or (isinstance(st, dict) and st.get("s") == "done")):
                continue
            if k in log and log[k].get("result") in ("edited", "no_link"):
                stats["done_before"] += 1; continue
            try:
                r = yt_read("comments", {"part": "snippet", "parentId": it["comment_id"], "maxResults": 100, "textFormat": "plainText"})
            except urllib.error.HTTPError as e:
                log[k] = {"result": "not_found", "why": _err(e)}; stats["not_found"] += 1; continue
            mine = [c for c in r.get("items", []) if (c["snippet"].get("authorChannelId") or {}).get("value") == ch]
            if not mine and r.get("items"):
                log[k] = {"result": "not_found", "why": "replies exist but none from our channel; authors: " + ", ".join(sorted({c["snippet"].get("authorDisplayName", "?") for c in r["items"]}))[:200]}
                stats["not_found"] += 1; continue
            if not mine:
                log[k] = {"result": "not_found", "why": "no reply from our channel (deleted, held or hidden)"}; stats["not_found"] += 1; continue
            for c in mine:
                txt = c["snippet"].get("textOriginal") or c["snippet"].get("textDisplay", "")
                if not re.search(r"https?://|cbsemock", txt, re.I):
                    log[k] = {"result": "no_link", "id": c["id"]}; stats["no_link"] += 1; continue
                if dry:
                    print(f"[delink] would edit {k} ({c['id']})"); continue
                try:
                    yt("comments", {"part": "snippet"}, "PUT", {"id": c["id"], "snippet": {"textOriginal": it["reply"]}})
                    log[k] = {"result": "edited", "id": c["id"], "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}; stats["edited"] += 1
                except urllib.error.HTTPError as e:
                    log[k] = {"result": "failed", "id": c["id"], "why": _err(e)}; stats["failed"] += 1
                    if e.code in (401, 403):
                        print("[delink] YouTube refused the edit:", _err(e)); log_f.write_text(json.dumps(log, indent=1) + "\n"); print(stats); return
    if not dry:
        log_f.write_text(json.dumps(log, indent=1) + "\n", encoding="utf-8")
    from collections import Counter
    print("[delink] our channel:", ch)
    print("[delink] reasons:", dict(Counter(v.get("why", v["result"])[:90] for v in log.values())))
    for k, v in list(log.items())[:3]:
        print("[delink] sample", k, v)
    print("[delink]", stats)

if __name__ == "__main__":
    a = sys.argv[1:]
    cmd = a[0] if a else ""
    if cmd == "probe":
        probe()
    elif cmd == "scan":
        scan()
    elif cmd == "next":
        next_cmd()
    elif cmd == "check" and len(a) == 2:
        sys.exit(0 if check(a[1]) else 1)
    elif cmd == "collect":
        collect()
    elif cmd == "delink":
        delink("--dry-run" in a)
    elif cmd == "reply":
        reply()
    elif cmd == "check-replies" and len(a) == 2:
        sys.exit(0 if check_replies(a[1]) else 1)
    elif cmd == "to-verify":
        to_verify()
    elif cmd == "verify" and len(a) >= 4:
        sys.exit(0 if verify(a[1], a[2], a[3], a[4] if len(a) > 4 else "") else 1)
    else:
        print(__doc__)
