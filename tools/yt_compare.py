#!/usr/bin/env python3
"""Compare one of our long videos with the top YouTube videos students find for the same searches.

    python3 tools/yt_compare.py <spec-id>        (GitHub: needs YT_API_KEY; YT_MANAGE_REFRESH_TOKEN for our analytics)

For each search phrase (the spec's keyword + the chapter's main suggestions) it records the top 25 results, all-time and
published in the last 6 months: title, channel, subscribers, views, views/day, likes, comments, length, age, language,
description head, chapter markers, and downloads the thumbnails of the leaders. It also records our own video's public
numbers and, if the token allows, its YouTube Analytics (views, watch time, average view %, traffic sources, retention).
Writes seo/youtube/compare/<spec-id>/data.json and thumbs/*.jpg. Read-only: changes nothing on YouTube."""
import json, os, re, sys, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
API = "https://www.googleapis.com/youtube/v3/"
KEY = os.environ.get("YT_API_KEY", "")


def get(url, params, tok=None):
    url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    h = {"User-Agent": "Mozilla/5.0"}
    if tok: h["Authorization"] = "Bearer " + tok
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def iso_min(d):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m: return 0
    dd, h, mi, s = (int(x or 0) for x in m.groups())
    return round(dd * 1440 + h * 60 + mi + s / 60, 1)


def videos(ids):
    out = {}
    for i in range(0, len(ids), 50):
        r = get(API + "videos", {"part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i + 50]), "key": KEY})
        for v in r.get("items", []):
            sn, st = v["snippet"], v.get("statistics", {})
            pub = datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
            age = max((datetime.now(timezone.utc) - pub).total_seconds() / 86400, 0.05)
            views = int(st.get("viewCount", 0))
            desc = sn.get("description", "")
            out[v["id"]] = {"id": v["id"], "title": sn["title"], "channel": sn["channelTitle"], "channel_id": sn["channelId"],
                            "published": sn["publishedAt"][:10], "age_days": round(age, 1), "views": views, "vpd": round(views / age),
                            "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0)),
                            "min": iso_min(v["contentDetails"]["duration"]), "lang": sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "",
                            "chapters": len(re.findall(r"(?m)^\s*\(?\d{1,2}:\d{2}(?::\d{2})?\)?\s", desc)),
                            "desc_head": desc[:400], "tags": sn.get("tags", [])[:15],
                            "thumb": (sn.get("thumbnails", {}).get("high") or sn.get("thumbnails", {}).get("medium") or {}).get("url")}
    return out


def channels(ids):
    out = {}
    ids = list(dict.fromkeys(ids))
    for i in range(0, len(ids), 50):
        r = get(API + "channels", {"part": "statistics", "id": ",".join(ids[i:i + 50]), "key": KEY})
        for c in r.get("items", []):
            out[c["id"]] = int(c["statistics"].get("subscriberCount", 0))
    return out


def search(q, after=None):
    p = {"part": "snippet", "q": q, "type": "video", "maxResults": 25, "regionCode": "IN", "relevanceLanguage": "hi", "key": KEY}
    if after: p["publishedAfter"] = after
    return [x["id"]["videoId"] for x in get(API + "search", p).get("items", [])]


def analytics(vid, tok, start):
    base = "https://youtubeanalytics.googleapis.com/v2/reports"
    q = {"ids": "channel==MINE", "startDate": start, "endDate": datetime.now().strftime("%Y-%m-%d"), "filters": f"video=={vid}"}
    res = {}
    for name, extra in {
        "totals": {"metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained"},
        "traffic": {"metrics": "views", "dimensions": "insightTrafficSourceType"},
        "retention": {"metrics": "audienceWatchRatio,relativeRetentionPerformance", "dimensions": "elapsedVideoTimeRatio"},
        "devices": {"metrics": "views", "dimensions": "deviceType"},
    }.items():
        try:
            r = get(base, {**q, **extra}, tok)
            res[name] = {"cols": [c["name"] for c in r.get("columnHeaders", [])], "rows": r.get("rows", [])}
        except Exception as e:
            res[name] = {"error": str(e)[:200]}
    return res


def main():
    sid = sys.argv[1]
    spec = json.loads((ROOT / f"longvid/specs/{sid}.json").read_text(encoding="utf-8"))
    plan = json.loads((ROOT / "longvid/plan.json").read_text(encoding="utf-8"))
    ours = {}
    def walk(o):
        if isinstance(o, dict):
            if o.get("spec") == sid and o.get("youtube_id"): ours.update(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(plan)
    seo = spec.get("seo", {})
    queries = list(dict.fromkeys([seo.get("keyword", "").lower(), (ours.get("demand") or {}).get("keyword", ""), *(seo.get("related") or [])[:1]]))
    queries = [q for q in queries if q]
    after = (datetime.now(timezone.utc) - timedelta(days=183)).strftime("%Y-%m-%dT%H:%M:%SZ")
    S = {}
    for q in queries:
        S[q] = {"all": search(q), "recent": search(q, after)}
        print(f"[compare] {q}: {len(S[q]['all'])} + {len(S[q]['recent'])}")
    ids = list(dict.fromkeys([i for q in S.values() for k in q.values() for i in k] + ([ours["youtube_id"]] if ours.get("youtube_id") else [])))
    V = videos(ids)
    subs = channels([v["channel_id"] for v in V.values()])
    for v in V.values(): v["subs"] = subs.get(v["channel_id"], 0)
    out_dir = ROOT / f"seo/youtube/compare/{sid}"
    (out_dir / "thumbs").mkdir(parents=True, exist_ok=True)
    lead = list(dict.fromkeys(S[queries[0]]["recent"][:10] + S[queries[0]]["all"][:6] + (S[queries[1]]["recent"][:6] if len(queries) > 1 else [])))
    if ours.get("youtube_id"): lead.append(ours["youtube_id"])
    for i in lead:
        u = V.get(i, {}).get("thumb")
        if u:
            try:
                urllib.request.urlretrieve(u, out_dir / "thumbs" / f"{i}.jpg")
            except Exception as e:
                print("[compare] thumb", i, e)
    an = {}
    try:
        import yt_seo
        tok = yt_seo.manage_token()
        if tok and ours.get("youtube_id"):
            an = analytics(ours["youtube_id"], tok, ours.get("date") or "2027-01-01")
    except Exception as e:
        an = {"error": str(e)[:200]}
    data = {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "spec": sid, "ours": ours.get("youtube_id"),
            "our_title": seo.get("title") or spec.get("title"), "queries": S, "videos": V, "analytics": an, "thumbs_for": lead}
    (out_dir / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    o = V.get(ours.get("youtube_id"), {})
    print("[compare] ours:", o.get("views"), "views,", o.get("min"), "min,", o.get("likes"), "likes")
    print("[compare] analytics:", json.dumps(an)[:600])


if __name__ == "__main__":
    main()
