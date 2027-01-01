#!/usr/bin/env python3
"""Deploy step: put each PUBLISHED long video on its chapter's notes page (owner, 2 Jan 2027).

    python3 longvid_embed.py --deploy     (pages-deploy, on the working copy before rsync)
    python3 longvid_embed.py --list

A video is published when its slot in longvid/plan.json has a youtube_id and its date + time (IST) has passed. Its page is
the notes link in the spec's seo.links. The block is a click-to-play card (YouTube's thumbnail; the player loads only on
tap, from youtube-nocookie.com) plus VideoObject structured data, so Google can show the video for the page.
Never touches the frozen pages."""
import html, json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
FROZEN = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
          "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
MARK = "<!-- LONGVID-EMBED -->"


def published():
    plan = json.loads((ROOT / "longvid/plan.json").read_text(encoding="utf-8"))
    out = []
    def walk(o):
        if isinstance(o, dict):
            if o.get("youtube_id") and o.get("spec") and o.get("date", "").startswith("20"):
                out.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(plan)
    now = datetime.now(IST)
    res = []
    for s in out:
        at = datetime.fromisoformat(f"{s['date']}T{s.get('time', '17:00')}").replace(tzinfo=IST)
        if at > now:
            continue
        spec = json.loads((ROOT / f"longvid/specs/{s['spec']}.json").read_text(encoding="utf-8"))
        url = next((u for _, u in spec.get("seo", {}).get("links", []) if "/notes/" in u), None)
        if not url:
            continue
        rel = re.sub(r"^https?://[^/]+/", "", url).split("#")[0]
        res.append({"page": rel, "id": s["youtube_id"], "at": at, "title": spec["seo"]["title"],
                    "desc": " ".join(spec["seo"].get("lead", [])[:2]), "cls": s.get("cls"), "subject": s.get("subject")})
    return res


def block(v):
    t = html.escape(v["title"])
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"][:480],
          "thumbnailUrl": [f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"], "uploadDate": v["at"].isoformat(),
          "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "contentUrl": f"https://www.youtube.com/watch?v={v['id']}",
          "publisher": {"@type": "Organization", "name": "CBSEMock", "url": "https://cbsemock.org.in/"}}
    return f"""{MARK}
<section class="lvx" aria-label="Video: important questions for this chapter"><style>
.lvx{{max-width:900px;margin:28px auto;padding:0 16px;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
.lvx h2{{font-size:20px!important;margin:0 0 10px!important;color:#14213d!important;font-family:inherit!important;border:0!important;padding:0!important}}
.lvx .v{{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:16px;overflow:hidden;background:#000 center/cover no-repeat;cursor:pointer;box-shadow:0 10px 30px rgba(20,33,61,.25)}}
.lvx .v:focus-visible{{outline:3px solid #f0a202;outline-offset:3px}}
.lvx .v i{{position:absolute;left:50%;top:50%;width:76px;height:54px;margin:-27px 0 0 -38px;border-radius:14px;background:#e62117;box-shadow:0 6px 20px rgba(0,0,0,.4)}}
.lvx .v i:after{{content:"";position:absolute;left:30px;top:15px;border-style:solid;border-width:12px 0 12px 20px;border-color:transparent transparent transparent #fff}}
.lvx iframe{{width:100%;aspect-ratio:16/9;border:0;border-radius:16px}}
.lvx p{{margin:8px 0 0;color:#5b6475;font-size:14px}}</style>
<h2>▶ Watch: {html.escape(v['cls'] and f"Class {v['cls']} " or '')}{html.escape(v['subject'] or '')} important questions, solved</h2>
<button type="button" class="v" style="background-image:url('https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg')" aria-label="Play video: {t}"
 onclick="var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/{v['id']}?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=this.getAttribute('aria-label');this.replaceWith(f)"><i></i></button>
<p>{t} · <a href="https://www.youtube.com/watch?v={v['id']}" target="_blank" rel="noopener">Open on YouTube</a></p>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</section>"""


def deploy():
    n = 0
    for v in published():
        p = ROOT / v["page"]
        if v["page"] in FROZEN or not p.exists():
            print("[longvid-embed] skip", v["page"]); continue
        s = p.read_text(encoding="utf-8")
        if MARK in s or v["id"] in s:
            continue
        b = block(v)
        for anchor in ("<!-- UP-NEXT:END -->", "<footer", "</body>"):
            i = s.find(anchor)
            if i >= 0:
                s = s[:i + len(anchor)] + "\n" + b + "\n" + s[i + len(anchor):] if anchor.startswith("<!--") else s[:i] + b + "\n" + s[i:]
                break
        p.write_text(s, encoding="utf-8"); n += 1
    print(f"[longvid-embed] {n} notes page(s) now show their video")


if __name__ == "__main__":
    if "--deploy" in sys.argv:
        deploy()
    else:
        for v in published(): print(v["page"], v["id"], v["at"].isoformat())
