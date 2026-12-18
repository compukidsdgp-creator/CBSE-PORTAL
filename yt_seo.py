#!/usr/bin/env python3
"""YouTube keyword engine for CBSEMock Shorts — sense → decide → check → act → learn (owner's request, 18 Dec 2026).

The "KVS" idea (keyword first, exact-match title, keyword at the top of the description), run as a closed loop:

  1. research   (GitHub, Sunday)  what students type into YouTube about each reel's topic (YouTube's own search
                suggestions, English + Hindi), how many of the top 10 results already use those exact words, and how
                many views those results get a day. With the wider YouTube permission it also reads the search terms
                that really brought viewers to the channel (YouTube Analytics).
  2. writer     (scheduled Claude run, Monday) picks one keyword per reel and writes a keyword-first title, a 1–2
                sentence description opening and tags into seo/youtube/changes.json  → status "proposed"
  3. checker    (scheduled Claude run on Fable, Monday) re-reads every proposal against the reel and the syllabus
                → "verified", corrected, or "rejected". Nothing goes on YouTube unchecked.
  4. apply      (GitHub, on push + daily) puts verified titles on live reels (needs YT_MANAGE_REFRESH_TOKEN with the
                youtube.force-ssl scope), and gives reels that are not uploaded yet their new title at upload time
                (youtube_upload.py — works with the normal upload permission).
  5. evaluate   (GitHub, Sunday) three weeks after a change: views/day after vs before, compared with unchanged reels
                of the same series over the same days (Shorts lose views with age, so the comparison is relative), plus
                views from YouTube search when Analytics is allowed. Worse → the old title and description go back.

  python3 yt_seo.py research [--limit 12]     needs YT_API_KEY (search) — GitHub only
  python3 yt_seo.py evaluate                  needs stats/history snapshots (reel-stats.yml, daily)
  python3 yt_seo.py apply                     needs YT_MANAGE_REFRESH_TOKEN for live reels
  python3 yt_seo.py next                      the writer's work list (reels to retitle, with their research)
  python3 yt_seo.py to-verify                 the checker's list
  python3 yt_seo.py verify <key> ok | fix '<json of fields>' | reject '<reason>'
  python3 yt_seo.py check                     rules for changes.json (writer and checker must get OK)
  python3 yt_seo.py status

Files: seo/youtube/research.json, seo/youtube/changes.json, seo/youtube/GUIDE.md (rules for the writer and checker).
Guard rails: at most 15 live reels changed a week, each reel at most once every 28 days, the old title and description
are kept for every change, and a change that loses is undone by itself.
"""
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "seo" / "youtube"
RES = OUT / "research.json"
CHG = OUT / "changes.json"
UPLOADED = ROOT / "youtube" / "uploaded.json"
PLAN = ROOT / "youtube" / "plan.json"
HIST = ROOT / "stats" / "history"
IST = timezone(timedelta(hours=5, minutes=30))
TODAY = datetime.now(IST).date()
YT = "https://www.googleapis.com/youtube/v3/"
YTA = "https://youtubeanalytics.googleapis.com/v2/reports"

WEEK_CAP, COOLDOWN, EVAL_DAYS = 15, 28, 21
STATUSES = ("proposed", "verified", "rejected", "queued", "live", "uploaded", "kept", "rollback", "rolled-back", "failed")
BANNED = re.compile(r"guarantee|100\s*%|leak|viral|shocking|secret|must watch|full marks|topper'?s? secret", re.I)
UNFIT = re.compile(r"one ?shot|pdf|notes|lecture|full chapter|marathon|engineering|\bisc\b|\bicse\b|\bssc\b|cgl|police|"
                   r"\bbsc\b|\bmsc\b|class (6|7|8|9)\b|[^\x00-\x7Fऀ-ॿ²³θ°½–—’]", re.I)   # a Short can't deliver these
BRANDS = re.compile(r"\b(pw|physics ?wallah|vedantu|unacademy|byju|allen|aakash|magnet ?brains|neet ?adda|motion|"
                    r"study ?iq|toppr|doubtnut|khan ?academy|dear ?sir|vidyakul|educart|one ?roof|teachoo|learn ?cbse)\b", re.I)


# ── io ───────────────────────────────────────────────────────────────────────
def jload(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


def jsave(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def changes():
    return jload(CHG, {"changes": []})


def d(s):
    return date.fromisoformat(str(s)[:10])


def hindi(s):
    return bool(re.search(r"[ऀ-ॿ]", s or ""))


def norm(s):
    s = re.sub(r"#\w+", " ", (s or "").lower())
    s = s.replace("²", "2").replace("³", "3").replace("θ", "theta")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\sऀ-ॿ]", " ", s)).strip()


def http(url, params=None, body=None, token=None, method=None):
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    h = {"User-Agent": "Mozilla/5.0"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data, h["Content-Type"] = json.dumps(body).encode(), "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "ignore") or "{}")


def manage_token():
    """Refresh token with youtube.force-ssl (+ yt-analytics.readonly). None until the owner has allowed it."""
    rt = (os.environ.get("YT_MANAGE_REFRESH_TOKEN") or os.environ.get("YT_COMMENTS_REFRESH_TOKEN") or "").strip()
    if not rt or not os.environ.get("YT_CLIENT_ID"):
        return None
    try:
        return _token(rt)
    except urllib.error.HTTPError as e:
        print("[yt-seo] manage token refused:", e.code, e.read().decode()[:200],
              "| separate client set:", bool(os.environ.get("YT_MANAGE_CLIENT_ID")), bool(os.environ.get("YT_MANAGE_CLIENT_SECRET")),
              "| token looks like 1//:", rt.startswith("1//"), "length", len(rt))
        return None
    except Exception as e:
        print("[yt-seo] manage token refused:", str(e)[:160])
        return None


def _token(rt):
    cid = (os.environ.get("YT_MANAGE_CLIENT_ID") or os.environ["YT_CLIENT_ID"]).strip()          # a separate Web client is allowed
    sec = (os.environ.get("YT_MANAGE_CLIENT_SECRET") or os.environ["YT_CLIENT_SECRET"]).strip()
    data = urllib.parse.urlencode({"client_id": cid, "client_secret": sec,
                                   "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", data=data, timeout=30) as r:
        return json.load(r)["access_token"]


def owner(msg):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    print(msg)
    if tok and chat:
        try:
            urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage",
                                   data=urllib.parse.urlencode({"chat_id": chat, "text": msg[:4000], "disable_web_page_preview": "true"}).encode()), timeout=20)
        except Exception as e:
            print("[owner] telegram failed:", e)


# ── the reels ────────────────────────────────────────────────────────────────
def reels():
    return reels_raw()


def reels_raw():
    """Every reel: uploaded ones (with YouTube id) and planned ones not uploaded yet. key = drive_path."""
    up, plan = jload(UPLOADED, {}), jload(PLAN, {}).get("plan", [])
    meta = {e["drive_path"]: e for e in plan}
    out = {}
    for dp, v in up.items():
        e = meta.get(dp, {})
        out[dp] = dict(key=dp, id=v.get("id"), title=v.get("title") or e.get("title", ""), series=e.get("series") or dp.split("/")[0],
                       group=e.get("group") or (dp.split("/")[1] if "/" in dp else ""), published=str(v.get("publish_at", ""))[:10], live=True)
    for e in plan:
        if e["drive_path"] in out or e.get("status") in ("skip", "hold"):
            continue
        out[e["drive_path"]] = dict(key=e["drive_path"], id=None, title=e.get("title", ""), series=e.get("series", ""),
                                    group=e.get("group", ""), published=e.get("date", ""), live=False)
    for r in out.values():
        r["hindi"] = hindi(r["title"]) or "Hindi" in r["series"]
    return out


STOP = set("how does do is are the a an why what across under into for of to and in on with".split())
STRIP = [r"#shorts", r"\(हिंदी\)", r"\bpart \d+\b", r"formula revision", r"board exam mistake:?", r"\bpyq\b", r"\bflash\b",
         r"\bjee main\b|\bneet\b|\bjee\b", r"\bclass \d+\b", r"\bcbse\b", r"\bwhy is\b|\bwhy does\b|\bwhy do\b|\bwhy\b|क्यों",
         r"swapped|confused|mixed up", r"·|–|—|\?|!|:"]


def stem(key):
    s = Path(key).stem.lower()
    s = re.sub(r"[_-](hi|en|hindi)$", "", s)
    return re.sub(r"^\d+[_-]", "", s)


_EN = {}


def english_twin(r):
    """The English reel with the same file stem (WHY / PYQ / JEE NEET Hindi reels mirror an English one)."""
    if not _EN:
        for x in reels_raw().values():
            if not hindi(x["title"]):
                _EN.setdefault((x["group"], stem(x["key"])), x)
                _EN.setdefault(("", stem(x["key"])), x)
    return _EN.get((r["group"], stem(r["key"]))) or _EN.get(("", stem(r["key"])))


def topic(r):
    if hindi(r["title"]):
        tw = english_twin(r)
        if tw:
            return topic(tw)
    segs = [x.strip() for x in r["title"].replace("#Shorts", "").split("|")]
    segs = [x for x in segs if x and not re.search(r"\bPYQ\b|trick|ट्रिक|^class \d+|^(jee|neet)\b.*(physics|chemistry|maths|biology)$", x, re.I)] or segs
    t = segs[0]
    t = re.sub(r"[ऀ-ॿ]+", " ", t)                    # Hindi words: research uses the English/Hinglish topic
    for p in STRIP:
        t = re.sub(p, " ", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip(" -,.")
    if len(t) < 4:                                    # Hindi title with only maths/symbols left → use the file name
        t = re.sub(r"^\d+[_-]|_hi$|-hi$|-en$|\.mp4$", "", Path(r["key"]).stem.lower())
        t = re.sub(r"^\d+-class\d+-\w+-|^why_|^\d+_why_", "", t).replace("_", " ").replace("-", " ")
    return t


def klass(r):
    m = re.search(r"class (\d+)", (r["group"] + " " + r["title"]).lower())
    return m.group(1) if m else ""


def spoken(t):
    t = t.replace("²", " square").replace("³", " cube").replace("θ", " theta").replace("½", "1/2").replace("°", "")
    return re.sub(r"\s+", " ", t).strip()


def seeds(r):
    t, c = spoken(topic(r)), klass(r)
    exam = "neet" if "NEET" in r["title"] and "JEE" not in r["title"] else ("jee" if "JEE" in r["title"] or "JEE" in r["series"] else "")
    s = [t]
    if c:
        s += [f"{t} class {c}"]
    if exam:
        s += [f"{t} {exam}"]
    if "Formula" in r["series"]:
        s += [f"{t} formulas"]
    if r["hindi"]:
        s += [f"{t} in hindi"]
    return list(dict.fromkeys(x.strip() for x in s if len(x.strip()) > 3))


# ── research (GitHub) ────────────────────────────────────────────────────────
def suggest(q, hl="en"):
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "ds": "yt", "hl": hl, "gl": "in", "q": q})
    for _ in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
                data = json.loads(r.read().decode("utf-8", "ignore"))
            time.sleep(0.5)
            return [x for x in data[1] if isinstance(x, str)]
        except Exception:
            time.sleep(2)
    return []


def compete(q, key, lang):
    """Top 10 YouTube results for q (India): exact-match count, big channels, median views a day."""
    s = http(YT + "search", {"part": "snippet", "q": q, "type": "video", "maxResults": 10, "regionCode": "IN",
                             "relevanceLanguage": "hi" if lang == "hi" else "en", "key": key})
    items = s.get("items", [])
    ids = [i["id"]["videoId"] for i in items if i.get("id", {}).get("videoId")]
    stats = {}
    if ids:
        v = http(YT + "videos", {"part": "statistics,snippet,contentDetails", "id": ",".join(ids), "key": key})
        for x in v.get("items", []):
            age = max(1, (TODAY - d(x["snippet"]["publishedAt"])).days)
            stats[x["id"]] = dict(vpd=round(int(x["statistics"].get("viewCount", 0)) / age, 1),
                                  short=bool(re.match(r"PT(\d+S|1M|[0-5]\d?S)$", x["contentDetails"].get("duration", ""))))
    nq = norm(q)
    top = [dict(title=i["snippet"]["title"][:90], channel=i["snippet"]["channelTitle"][:40],
                exact=nq in norm(i["snippet"]["title"]), **stats.get(i["id"].get("videoId"), {})) for i in items]
    vpd = [t.get("vpd", 0) for t in top]
    return dict(exact=sum(t["exact"] for t in top), shorts=sum(1 for t in top if t.get("short")),
                vpd_median=round(statistics.median(vpd), 1) if vpd else 0, top=top[:5], checked=str(TODAY))


_CH = {}


def channel_ids(token):
    """Brand channels can fail with channel==MINE in Analytics (HTTP 500): name the channel explicitly."""
    if "id" not in _CH:
        try:
            it = http(YT + "channels", {"part": "id", "mine": "true"}, token=token).get("items", [])
            _CH["id"] = f"channel=={it[0]['id']}" if it else "channel==MINE"
        except Exception:
            _CH["id"] = "channel==MINE"
    return _CH["id"]


def search_terms(token):
    """Real YouTube search terms that brought viewers to the channel in the last 28 days (Analytics)."""
    try:
        r = http(YTA, {"ids": channel_ids(token), "startDate": str(TODAY - timedelta(days=28)), "endDate": str(TODAY - timedelta(days=1)),
                       "metrics": "views", "dimensions": "insightTrafficSourceDetail", "filters": "insightTrafficSourceType==YT_SEARCH",
                       "maxResults": 25, "sort": "-views"}, token=token)
        return [[row[0], row[1]] for row in r.get("rows", [])]
    except Exception as e:
        body = e.read().decode()[:200] if isinstance(e, urllib.error.HTTPError) else ""
        print("[yt-seo] analytics not allowed yet:", str(e)[:120], body)
        return None


def research(limit=12):
    key = os.environ.get("YT_API_KEY", "").strip()
    R = jload(RES, {"reels": {}})
    C = changes()["changes"]
    busy = {c["key"] for c in C if c["status"] in ("proposed", "verified", "queued")}
    recent = {c["key"] for c in C if c.get("applied") and (TODAY - d(c["applied"])).days < COOLDOWN}
    allr = reels()
    soon = [r for r in allr.values() if not r["live"] and r["published"] and d(r["published"]) <= TODAY + timedelta(days=21)]
    live = [r for r in allr.values() if r["live"]]
    cand = [r for r in soon + live if r["key"] not in busy and r["key"] not in recent]
    cand.sort(key=lambda r: (R["reels"].get(r["key"], {}).get("researched", "0000"), r["live"], r["published"]))
    done = 0
    for r in cand[:limit]:
        sd = seeds(r)
        sug = []
        for q in sd:
            sug += suggest(q, "hi" if r["hindi"] else "en")
        sug = [s for s in dict.fromkeys(sug) if not BRANDS.search(s)]
        words = [w for w in norm(topic(r)).split() if len(w) > 2]
        if len([x for x in sug if any(w in norm(x) for w in words)]) < 3:      # a long question topic: try its core words
            core = " ".join(w for w in norm(spoken(topic(r))).split() if w not in STOP)[:40].strip()
            for q in [core, " ".join(core.split()[:3])]:
                if len(q) > 3:
                    sug += suggest(q, "hi" if r["hindi"] else "en")
            sug = [x for x in dict.fromkeys(sug) if not BRANDS.search(x)]
        rel = [x for x in sug if any(w in norm(x) for w in words)][:25]
        fit = [x for x in rel if not UNFIT.search(x)]
        comp = {}
        if key:
            for q in (fit[:3] or sd[:2]):
                try:
                    comp[q] = compete(q, key, "hi" if r["hindi"] else "en")
                except urllib.error.HTTPError as e:
                    print("[yt-seo] search refused:", e.code, e.read().decode()[:160])
                    key = ""
                    break
        R["reels"][r["key"]] = dict(id=r["id"], title=r["title"], topic=topic(r), seeds=sd, suggestions=rel,
                                    competition=comp, researched=str(TODAY))
        done += 1
    tok = manage_token()
    if tok:
        st = search_terms(tok)
        if st is not None:
            R["search_terms"] = {"range": f"last 28 days to {TODAY - timedelta(days=1)}", "rows": st}
    R["updated"] = str(TODAY)
    jsave(RES, R)
    print(f"[yt-seo] researched {done} reels · search {'on' if key else 'off (no YT_API_KEY / quota)'} · analytics {'on' if tok else 'off'}")


def longform():
    """Demand for long-video topics: seeds in seo/youtube/longform_seeds.json → suggestions + competition per seed
    and its best suggestion → seo/youtube/longform.json (for planning long videos; nothing is published)."""
    key = os.environ.get("YT_API_KEY", "").strip()
    S = jload(OUT / "longform_seeds.json", {"seeds": []})["seeds"]
    out = {"updated": str(TODAY), "topics": []}
    for sd in S:
        q, lang = sd["q"], sd.get("lang", "en")
        sug = [x for x in dict.fromkeys(suggest(q, lang)) if not BRANDS.search(x)][:15]
        comp = {}
        for qq in [q] + [x for x in sug if x != q][:1]:
            if not key:
                break
            try:
                comp[qq] = compete(qq, key, lang)
            except urllib.error.HTTPError as e:
                print("[yt-seo] search refused:", e.code)
                key = ""
        out["topics"].append(dict(sd, suggestions=sug, competition=comp))
    jsave(OUT / "longform.json", out)
    print(f"[yt-seo] long-video demand for {len(S)} seeds")


# ── views from the daily snapshots (reel-stats.yml) ──────────────────────────
def snapshots():
    out = {}
    for f in sorted(HIST.glob("*.json")):
        try:
            out[f.stem] = {k: v[0] for k, v in json.loads(f.read_text()).get("yt", {}).items()}
        except Exception:
            pass
    return out


def views_between(S, vid, a, b):
    """Views gained by vid from day a to day b (nearest snapshots inside the range), and the days covered."""
    days = sorted(k for k in S if a <= d(k) <= b and vid in S[k])
    if len(days) < 2:
        return None, 0
    return S[days[-1]][vid] - S[days[0]][vid], (d(days[-1]) - d(days[0])).days


def vpd(S, vid, a, b):
    v, n = views_between(S, vid, a, b)
    return (v / n) if v is not None and n >= 5 else None


# ── evaluate (GitHub) ────────────────────────────────────────────────────────
def search_views(token, vid, a, b):
    try:
        r = http(YTA, {"ids": channel_ids(token), "startDate": str(a), "endDate": str(b), "metrics": "views",
                       "dimensions": "insightTrafficSourceType", "filters": f"video=={vid}"}, token=token)
        return sum(row[1] for row in r.get("rows", []) if row[0] == "YT_SEARCH")
    except Exception:
        return None


def evaluate():
    CH = changes()
    S = snapshots()
    up = reels()
    tok = manage_token()
    changed_ids = {c.get("id") for c in CH["changes"] if c.get("applied")}
    verdicts = []
    for c in CH["changes"]:
        if c["status"] != "live" or not c.get("applied") or (TODAY - d(c["applied"])).days < EVAL_DAYS:
            continue
        a = d(c["applied"])
        before = (a - timedelta(days=EVAL_DAYS), a)
        after = (a + timedelta(days=1), a + timedelta(days=EVAL_DAYS))
        t_b, t_a = vpd(S, c["id"], *before), vpd(S, c["id"], *after)
        if t_b is None or t_a is None:
            c["verdict"] = {"date": str(TODAY), "result": "waiting", "why": "not enough daily view snapshots yet"}
            if (TODAY - a).days > 60:
                c["status"], c["verdict"]["result"] = "kept", "kept (could not be measured)"
            continue
        ser = up.get(c["key"], {}).get("series")
        ratios = []
        for r in up.values():
            if r["live"] and r["series"] == ser and r["id"] not in changed_ids and r["published"] and d(r["published"]) < before[0]:
                b_, a_ = vpd(S, r["id"], *before), vpd(S, r["id"], *after)
                if b_ and a_ is not None and b_ > 0:
                    ratios.append(a_ / b_)
        ctl = statistics.median(ratios) if len(ratios) >= 3 else None
        own = (t_a / t_b) if t_b > 0 else None
        lift = round(own / ctl, 2) if own is not None and ctl else None
        sv_b = search_views(tok, c["id"], *before) if tok else None
        sv_a = search_views(tok, c["id"], *after) if tok else None
        v = {"date": str(TODAY), "views_day_before": round(t_b, 2), "views_day_after": round(t_a, 2),
             "control_ratio": round(ctl, 2) if ctl else None, "lift": lift, "controls": len(ratios),
             "search_before": sv_b, "search_after": sv_a}
        search_up = sv_a is not None and sv_b is not None and sv_a >= max(5, sv_b * 1.3)
        if t_b < 1 and (sv_a or 0) < 5:
            v["result"] = "kept (too few views to judge — no harm done)"
            c["status"] = "kept"
        elif search_up or (lift is not None and lift >= 0.95) or (lift is None and t_a >= t_b):
            v["result"] = "kept"
            c["status"] = "kept"
        else:
            v["result"] = "roll back"
            c["status"] = "rollback"          # apply() puts the old title back
        c["verdict"] = v
        verdicts.append(f"{'✅' if c['status'] == 'kept' else '↩️'} {c['title'][:70]} — lift {lift}, search {sv_b}→{sv_a}")
    jsave(CHG, CH)
    print("[yt-seo] evaluated", len(verdicts))
    return verdicts


# ── apply (GitHub) ───────────────────────────────────────────────────────────
def yt_safe(s):
    return (s or "").replace("<", "＜").replace(">", "＞")


def new_description(old, head):
    old = old or ""
    if old.startswith(head):
        return old
    return yt_safe(head.strip() + "\n\n" + old)[:4900]


def put_snippet(tok, vid, title=None, desc=None, tags=None, restore=None):
    cur = http(YT + "videos", {"part": "snippet", "id": vid}, token=tok).get("items", [])
    if not cur:
        raise RuntimeError("video not found")
    sn = cur[0]["snippet"]
    before = {"title": sn.get("title", ""), "description": sn.get("description", ""), "tags": sn.get("tags", [])}
    if restore:
        sn.update(title=restore["title"], description=restore["description"], tags=restore.get("tags", []))
    else:
        sn["title"] = yt_safe(title)[:100]
        sn["description"] = new_description(sn.get("description", ""), desc)
        if tags:
            sn["tags"] = tags
    body = {"id": vid, "snippet": {k: sn[k] for k in ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in sn}}
    http(YT + "videos?part=snippet", body=body, token=tok, method="PUT")
    return before


def apply():
    CH = changes()
    allr = reels()
    tok = None
    msgs, waiting = [], 0
    week = sum(1 for c in CH["changes"] if c.get("applied") and c.get("id") and (TODAY - d(c["applied"])).days < 7 and c["status"] in ("live", "kept", "rollback", "rolled-back"))
    for c in CH["changes"]:
        r = allr.get(c["key"])
        if c["status"] == "verified" and r and not r["live"]:
            c["status"] = "queued"                       # youtube_upload.py uses it at upload time
            msgs.append(f"🕒 queued for upload: {c['title'][:80]}")
            continue
        if c["status"] == "queued" and r and r["live"]:
            c.update(status="uploaded", id=r["id"], applied=r["published"] or str(TODAY))
            continue
        if c["status"] not in ("verified", "rollback") or not r or not r["live"]:
            continue
        if c["status"] == "verified" and week >= WEEK_CAP:
            waiting += 1
            continue
        tok = tok or manage_token()
        if not tok:
            waiting += 1
            continue
        try:
            if c["status"] == "rollback":
                put_snippet(tok, r["id"], restore=c["old"])
                c["status"], c["rolled_back"] = "rolled-back", str(TODAY)
                msgs.append(f"↩️ old title back: {c['old']['title'][:80]}")
            else:
                c["old"] = put_snippet(tok, r["id"], c["title"], c["description_head"], c.get("tags"))
                c.update(status="live", id=r["id"], applied=str(TODAY))
                week += 1
                msgs.append(f"✏️ {c['old']['title'][:60]}\n   → {c['title'][:80]}\n   https://youtube.com/shorts/{r['id']}")
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:200]
            c["error"] = f"{e.code} {body}"
            if e.code in (401, 403):
                print("[yt-seo] YouTube refused the edit (permission):", body)
                waiting += 1
                tok = None
                break
            c["status"] = "failed"
        except Exception as e:
            c["status"], c["error"] = "failed", str(e)[:200]
    jsave(CHG, CH)
    if waiting and not tok and not manage_token():
        msgs.append(f"⏸ {waiting} verified title(s) for live reels are waiting: YouTube needs the owner's one-time "
                    f"'manage videos' permission (YT_MANAGE_REFRESH_TOKEN).")
    elif waiting:
        msgs.append(f"⏸ {waiting} waiting for next week (limit {WEEK_CAP} live reels a week)")
    return msgs


# ── used by youtube_upload.py at upload time ─────────────────────────────────
def upload_meta(drive_path, title, desc):
    """(title, description, tags) for a reel being uploaded now: the checked keyword title if there is one."""
    for c in changes()["changes"]:
        if c["key"] == drive_path and c["status"] in ("queued", "verified"):
            return yt_safe(c["title"])[:100], new_description(desc, c["description_head"]), c.get("tags")
    return title, desc, None


# ── writer / checker helpers ─────────────────────────────────────────────────
def next_work(n=15):
    R = jload(RES, {"reels": {}})
    C = changes()["changes"]
    blocked = {c["key"] for c in C if c["status"] in ("proposed", "verified", "queued") or
               (c.get("applied") and (TODAY - d(c["applied"])).days < COOLDOWN)}
    tried = {}
    for c in C:
        if c["status"] in ("rolled-back", "rejected", "rollback"):
            tried.setdefault(c["key"], []).append(c.get("keyword"))
    S = snapshots()
    days = sorted(S)
    allr = reels()
    items = []
    for k, x in R["reels"].items():
        r = allr.get(k)
        if not r or k in blocked or not x.get("suggestions"):
            continue
        rate = None
        if r["live"] and len(days) >= 2 and r["id"] in S[days[-1]]:
            v, nd = views_between(S, r["id"], d(days[max(0, len(days) - 8)]), d(days[-1]))
            rate = round(v / nd, 1) if v is not None and nd else None
        items.append(dict(key=k, live=r["live"], id=r["id"], current_title=r["title"], series=r["series"], group=r["group"],
                          goes_public=r["published"], views_day=rate, topic=x["topic"], suggestions=x["suggestions"],
                          competition={q: {kk: vv for kk, vv in v.items() if kk != "top"} | {"top_titles": [t["title"] for t in v.get("top", [])]}
                                       for q, v in x.get("competition", {}).items()},
                          already_tried=tried.get(k, [])))
    rates = sorted(i["views_day"] for i in items if i["views_day"] is not None)
    top = rates[int(len(rates) * 0.9)] if len(rates) >= 10 else None
    items = [i for i in items if not (top is not None and i["views_day"] is not None and i["views_day"] >= top)]   # winners stay as they are
    items.sort(key=lambda i: (i["live"], i["goes_public"]))
    return {"today": str(TODAY), "weekly_cap_live": WEEK_CAP, "items": items[:n],
            "channel_search_terms": (R.get("search_terms") or {}).get("rows", [])[:60]}


def check():
    C = changes()["changes"]
    allr = reels()
    probs, keys = [], {}
    for i, c in enumerate(C):
        w = f"#{i} {c.get('key', '?')[-50:]}"
        if c.get("status") not in STATUSES:
            probs.append(f"{w}: unknown status {c.get('status')}")
        for f in ("key", "keyword", "title", "description_head", "proposed"):
            if not c.get(f):
                probs.append(f"{w}: '{f}' missing")
        if c.get("status") in ("proposed", "verified", "queued"):
            if c["key"] in keys:
                probs.append(f"{w}: the same reel has two open changes")
            keys[c["key"]] = 1
            r = allr.get(c["key"])
            if not r:
                probs.append(f"{w}: no such reel in youtube/plan.json or uploaded.json")
                continue
            t, kw, head = c.get("title", ""), c.get("keyword", ""), c.get("description_head", "")
            if not (20 <= len(t) <= 100):
                probs.append(f"{w}: title must be 20–100 characters ({len(t)})")
            if not t.rstrip().endswith("#Shorts"):
                probs.append(f"{w}: title must end with #Shorts")
            if norm(kw) not in norm(t):
                probs.append(f"{w}: the keyword '{kw}' must appear in the title word for word")
            if norm(kw) not in norm(head):
                probs.append(f"{w}: the keyword must appear in description_head")
            if not (60 <= len(head) <= 320) or re.search(r"https?://|www\.", head):
                probs.append(f"{w}: description_head must be 60–320 characters and carry no link")
            if BANNED.search(t + " " + head) or BRANDS.search(t + " " + head + " " + kw):
                probs.append(f"{w}: no clickbait words and no other brands")
            if "<" in t + head or ">" in t + head:
                probs.append(f"{w}: no < or > (YouTube refuses them)")
            k_old = klass(r)
            if k_old and not re.search(rf"class {k_old}\b", t, re.I):
                probs.append(f"{w}: keep 'Class {k_old}' in the title")
            if r["hindi"] and not (hindi(t) or "hindi" in t.lower()):
                probs.append(f"{w}: a Hindi reel keeps Hindi in its title (Devanagari or the word Hindi)")
            tags = c.get("tags") or []
            if len(tags) > 12 or any(len(x) > 30 for x in tags) or sum(len(x) for x in tags) > 400:
                probs.append(f"{w}: at most 12 tags, each up to 30 characters")
            if r["live"]:
                last = [x for x in C if x is not c and x["key"] == c["key"] and x.get("applied")]
                if last and (TODAY - max(d(x["applied"]) for x in last)).days < COOLDOWN:
                    probs.append(f"{w}: this reel was changed less than {COOLDOWN} days ago")
    if probs:
        print("\n".join(probs))
        return False
    print(f"OK ({len(C)} changes)")
    return True


def to_verify():
    C = changes()["changes"]
    allr = reels()
    R = jload(RES, {"reels": {}})["reels"]
    out = []
    for c in C:
        if c["status"] == "proposed":
            r = allr.get(c["key"], {})
            out.append(dict(key=c["key"], live=r.get("live"), current_title=r.get("title"), series=r.get("series"), group=r.get("group"),
                            keyword=c["keyword"], title=c["title"], description_head=c["description_head"], tags=c.get("tags"),
                            why=c.get("why"), suggestions=R.get(c["key"], {}).get("suggestions", [])[:15]))
    return out


def verify(key, verdict, arg=None):
    CH = changes()
    hit = [c for c in CH["changes"] if c["key"] == key and c["status"] == "proposed"]
    if not hit:
        sys.exit(f"no proposed change for {key}")
    c = hit[0]
    if verdict == "ok":
        c.update(status="verified", verified=str(TODAY))
    elif verdict == "fix":
        fix = json.loads(arg)
        bad = set(fix) - {"title", "description_head", "tags", "keyword"}
        if bad:
            sys.exit(f"fix may change only title, description_head, tags, keyword — not {bad}")
        c.update(fix)
        c.update(status="verified", verified=str(TODAY), verify_note="corrected by the checker")
    elif verdict == "reject":
        c.update(status="rejected", verified=str(TODAY), verify_note=arg or "")
    else:
        sys.exit("verdict must be ok, fix or reject")
    jsave(CHG, CH)
    print(c["status"], c["title"])


def status():
    C = changes()["changes"]
    from collections import Counter
    print("changes:", dict(Counter(c["status"] for c in C)))
    R = jload(RES, {"reels": {}})
    print("researched reels:", len(R["reels"]), "· updated", R.get("updated"), "· search terms", len((R.get("search_terms") or {}).get("rows", [])))


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    cmd = a[0]
    if cmd == "research":
        research(int(a[a.index("--limit") + 1]) if "--limit" in a else 12)
    elif cmd == "evaluate":
        for line in evaluate():
            print(line)
    elif cmd == "apply":
        m = apply()
        if m:
            owner("📺 YouTube keyword engine\n\n" + "\n".join(m))
    elif cmd == "weekly":                       # Sunday: learn first, then research
        v = evaluate()
        m = apply()
        research(int(a[a.index("--limit") + 1]) if "--limit" in a else 12)
        if v or m:
            owner("📺 YouTube keyword engine — weekly\n\n" + "\n".join(v + m))
    elif cmd == "auth-check":                 # read-only: which permissions the manage token has
        tok = manage_token()
        if not tok:
            sys.exit("no manage token (YT_MANAGE_REFRESH_TOKEN missing or refused)")
        info = http("https://oauth2.googleapis.com/tokeninfo", {"access_token": tok})
        print("scopes:", info.get("scope"))
        ch = http(YT + "channels", {"part": "snippet", "mine": "true"}, token=tok).get("items", [])
        print("channel:", ch[0]["snippet"]["title"] if ch else "none", ch[0]["id"] if ch else "")
        vid = next((v["id"] for v in jload(UPLOADED, {}).values() if v.get("id")), None)
        if vid:
            it = http(YT + "videos", {"part": "snippet", "id": vid}, token=tok).get("items", [])
            print("reels channel:", it[0]["snippet"]["channelTitle"], it[0]["snippet"]["channelId"] if it else "?",
                  "| same channel:", bool(it and ch and it[0]["snippet"]["channelId"] == ch[0]["id"]))
        try:
            b = http(YTA, {"ids": channel_ids(tok), "startDate": str(TODAY - timedelta(days=28)), "endDate": str(TODAY - timedelta(days=1)),
                           "metrics": "views", "dimensions": "insightTrafficSourceType"}, token=tok)
            print("analytics traffic sources (28 days):", b.get("rows"))
        except urllib.error.HTTPError as e:
            print("analytics basic query refused:", e.code, e.read().decode()[:300])
        st = search_terms(tok)
        print("analytics search terms (28 days):", "not allowed" if st is None else len(st), (st or [])[:10])
    elif cmd == "longform":
        longform()
    elif cmd == "next":
        print(json.dumps(next_work(int(a[1]) if len(a) > 1 else 15), ensure_ascii=False, indent=1))
    elif cmd == "to-verify":
        print(json.dumps(to_verify(), ensure_ascii=False, indent=1))
    elif cmd == "verify":
        verify(a[1], a[2], a[3] if len(a) > 3 else None)
    elif cmd == "check":
        sys.exit(0 if check() else 1)
    else:
        status()
