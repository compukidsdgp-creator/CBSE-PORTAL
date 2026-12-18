"""Collect public performance numbers for every reel we have posted → stats/reel_stats.json
   YouTube: views, likes, comments (Data API).  Instagram: likes, comments + insights (reach, views, saves, shares)
   where the token allows.  Facebook: reel/video views where the token allows.  Read-only; posts nothing.
       python3 reel_stats.py
"""
import csv, json, os, sys, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
G = "https://graph.facebook.com/v21.0/"
LOGS = {"why": "formula-posts/why/why_log.csv", "why-hindi": "formula-posts/why/hindi/hindi_log.csv",
        "jee-neet": "formula-posts/competitive/comp_log.csv", "jee-neet-hindi": "formula-posts/competitive/comp_hi_log.csv",
        "formula-reel": "formula-posts/reel_log.csv", "pyq": "pyq_src/post_log.csv"}
notes = []


def get(url, params):
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=40) as r:
        return json.loads(r.read())


def err(e):
    try:
        return json.loads(e.read()).get("error", {}).get("message", str(e))[:160]
    except Exception:
        return str(e)[:160]


def youtube():
    import comments_kit as ck
    up = json.loads((ROOT / "youtube/uploaded.json").read_text())
    ids = {v["id"]: dict(file=k.split("/")[-1], series=k.split("/")[0], title=v.get("title"), published=v.get("publish_at")) for k, v in up.items() if v.get("id")}
    out, L = [], list(ids)
    for i in range(0, len(L), 50):
        d = ck.yt_read("videos", {"part": "statistics,contentDetails,status", "id": ",".join(L[i:i + 50])})
        for v in d.get("items", []):
            s = v.get("statistics", {})
            out.append(dict(ids[v["id"]], id=v["id"], views=int(s.get("viewCount", 0)), likes=int(s.get("likeCount", 0)),
                            comments=int(s.get("commentCount", 0)), duration=v["contentDetails"].get("duration"),
                            privacy=v.get("status", {}).get("privacyStatus")))
    return sorted(out, key=lambda x: -x["views"])


def meta():
    ig_tok = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip(); fb_tok = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    out, ig_fail, fb_fail = [], 0, 0
    for series, path in LOGS.items():
        f = ROOT / path
        if not f.exists():
            continue
        for r in csv.DictReader(f.open(encoding="utf-8")):
            if str(r.get("dry_run")).lower() == "true":
                continue
            row = dict(series=series, date=r.get("date_ist"), time=r.get("time_ist"), file=r.get("filename") or r.get("topic_id"), ig_id=r.get("ig_media_id"), fb_id=r.get("fb_video_id"))
            ig, fb = (r.get("ig_media_id") or "").strip(), (r.get("fb_video_id") or "").strip()
            if ig.isdigit() and ig_tok:
                try:
                    d = get(G + ig, {"fields": "like_count,comments_count,permalink", "access_token": ig_tok})
                    row.update(ig_likes=d.get("like_count"), ig_comments=d.get("comments_count"), ig_url=d.get("permalink"))
                except urllib.error.HTTPError as e:
                    ig_fail += 1; notes.append("ig basic: " + err(e)) if ig_fail == 1 else None
                for metrics in ("views,reach,saved,shares,total_interactions", "reach,saved,shares", "plays,reach,saved,shares"):
                    try:
                        d = get(G + ig + "/insights", {"metric": metrics, "access_token": ig_tok})
                        for m in d.get("data", []):
                            row["ig_" + m["name"]] = (m.get("values") or [{}])[0].get("value", m.get("total_value", {}).get("value"))
                        break
                    except urllib.error.HTTPError as e:
                        last = err(e)
                else:
                    if not any(n.startswith("ig insights") for n in notes):
                        notes.append("ig insights: " + last)
            if fb.isdigit() and fb_tok:
                try:
                    d = get(G + fb + "/video_insights", {"metric": "blue_reels_play_count,post_impressions_unique,fb_reels_total_plays,post_video_avg_time_watched", "access_token": fb_tok})
                    for m in d.get("data", []):
                        row["fb_" + m["name"]] = (m.get("values") or [{}])[0].get("value")
                except urllib.error.HTTPError as e:
                    fb_fail += 1
                    if fb_fail == 1:
                        notes.append("fb insights: " + err(e))
                    try:
                        d = get(G + fb, {"fields": "views,likes.summary(true).limit(0),comments.summary(true).limit(0)", "access_token": fb_tok})
                        row.update(fb_views=d.get("views"), fb_likes=d.get("likes", {}).get("summary", {}).get("total_count"),
                                   fb_comments=d.get("comments", {}).get("summary", {}).get("total_count"))
                    except urllib.error.HTTPError as e2:
                        if fb_fail == 1:
                            notes.append("fb basic: " + err(e2))
            out.append(row)
    return out


def history(res):
    """Compact daily snapshot (stats/history/YYYY-MM-DD.json, 120 days kept) so the Admin Engagement tab can show
    what changed in the last 7 days: per post id → [views, likes, comments, shares, saves]."""
    day = datetime.now(timezone.utc).astimezone(__import__("datetime").timezone(__import__("datetime").timedelta(hours=5, minutes=30))).date().isoformat()
    snap = {"yt": {v["id"]: [v.get("views", 0), v.get("likes", 0), v.get("comments", 0), 0, 0] for v in res.get("youtube", [])},
            "ig": {r["ig_id"]: [r.get("ig_views") or 0, r.get("ig_likes") or 0, r.get("ig_comments") or 0, r.get("ig_shares") or 0, r.get("ig_saved") or 0]
                   for r in res.get("meta", []) if r.get("ig_id")},
            "fb": {r["fb_id"]: [r.get("fb_views") or 0, r.get("fb_likes") or 0, r.get("fb_comments") or 0, 0, 0]
                   for r in res.get("meta", []) if r.get("fb_id")}}
    h = ROOT / "stats" / "history"
    h.mkdir(parents=True, exist_ok=True)
    (h / f"{day}.json").write_text(json.dumps(snap, separators=(",", ":")) + "\n", encoding="utf-8")
    for old in sorted(h.glob("*.json"))[:-120]:
        old.unlink()


def main():
    res = {"generated": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    for name, fn in (("youtube", youtube), ("meta", meta)):
        try:
            res[name] = fn()
        except Exception as e:
            res[name] = []; notes.append(f"{name}: {e}"[:200])
    res["notes"] = notes
    (ROOT / "stats").mkdir(exist_ok=True)
    (ROOT / "stats/reel_stats.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    history(res)
    print(f"youtube {len(res['youtube'])} · meta {len(res['meta'])} · notes {notes}")


if __name__ == "__main__":
    main()
