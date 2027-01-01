#!/usr/bin/env python3
"""Give already-uploaded long videos the current thumbnail and title from their spec (owner, 2 Jan 2027: face thumbnails
and the "🔥 Most Expected" title). Only the title and thumbnail change; description, tags and schedule stay as they are.

    python3 longvid/refresh_live.py [--dry-run]      (GitHub: YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN)
Log: longvid/refresh_log.json"""
import json, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import youtube_upload as Y
from upload import set_thumbnail, API


def live():
    out = []
    def walk(o):
        if isinstance(o, dict):
            if o.get("youtube_id") and o.get("spec"): out.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(json.loads((HERE / "plan.json").read_text(encoding="utf-8")))
    return out


def main():
    dry = "--dry-run" in sys.argv
    tok = None if dry else Y.access_token()
    log_f = HERE / "refresh_log.json"
    log = json.loads(log_f.read_text()) if log_f.exists() else {}
    for s in live():
        spec = json.loads((HERE / "specs" / f"{s['spec']}.json").read_text(encoding="utf-8"))
        title, vid, jpg = spec["seo"]["title"], s["youtube_id"], HERE / "thumbs" / f"{s['spec']}.jpg"
        print(s["spec"], vid, "→", title)
        if dry: continue
        h = {"Authorization": f"Bearer {tok}"}
        with urllib.request.urlopen(urllib.request.Request(f"{API}/youtube/v3/videos?part=snippet&id={vid}", headers=h), timeout=30) as r:
            sn = json.load(r)["items"][0]["snippet"]
        res = "same"
        if sn["title"] != title:
            body = {"id": vid, "snippet": {"title": title, "description": sn["description"], "tags": sn.get("tags", []),
                                           "categoryId": sn["categoryId"], "defaultLanguage": sn.get("defaultLanguage", "hi"),
                                           "defaultAudioLanguage": sn.get("defaultAudioLanguage", "hi")}}
            req = urllib.request.Request(f"{API}/youtube/v3/videos?part=snippet", data=json.dumps(body).encode(), method="PUT",
                                         headers={**h, "Content-Type": "application/json"})
            try:
                urllib.request.urlopen(req, timeout=30); res = "updated"
            except urllib.error.HTTPError as e:
                res = f"NOT updated — {e.code} {e.read().decode()[:200]}"
        th = set_thumbnail(tok, vid, jpg)
        log[s["spec"]] = {"id": vid, "title": res, "thumbnail": th, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        print("  title:", res, "| thumbnail:", th)
    if not dry:
        log_f.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
