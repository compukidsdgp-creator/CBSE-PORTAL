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

   probe   — prints which of the above our tokens allow (no secrets printed).

Rules (enforced by check): one cbsemock.org.in link at most per reply (with ?ref=… tracking), no other links,
no two replies alike, 6–8 doubt replies a day, a reply must answer the doubt in itself.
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


def _post(url, data, headers=None, as_json=False):
    body = json.dumps(data).encode() if as_json else urllib.parse.urlencode(data).encode()
    h = dict(headers or {})
    if as_json:
        h["Content-Type"] = "application/json"
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h), timeout=40) as r:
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
    return _post(YT + path + "?" + urllib.parse.urlencode(params), body, h, as_json=True)


def yt_read(path, params):
    """Public reads: try OAuth, fall back to an API key (comments.list may refuse an upload-scoped token)."""
    try:
        return yt(path, params)
    except urllib.error.HTTPError as e:
        key = os.environ.get("YT_API_KEY", "").strip()
        if e.code == 403 and key:
            return _get(YT + path, dict(params, key=key))
        raise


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


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["probe"]:
        probe()
    else:
        print(__doc__)
