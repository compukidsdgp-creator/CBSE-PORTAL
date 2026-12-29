"""Promote kits: weekly drafts the owner sends/posts by hand from the admin panel's Promote tab,
plus the Blogger blog that posts by itself.

  promote/outreach/<monday>.json   5 emails a week to schools / teacher blogs that keep a student-resources page
  promote/linkedin/<monday>.json   2 LinkedIn posts a week (owner's personal profile)
  promote/whatsapp/<monday>.json   2 share messages a week for teacher / parent / student groups
  promote/blogger/queue/<date>-<slug>.json   articles posted automatically on their date (blogger-post.yml)
  promote/blogger/posted.json      ledger {file: {"url":…, "date":…}}
  promote/status.json              ticks from admin {"<kind>/<week>/<id>": {"s": state, "d": date}}

Shapes
  outreach item: {id, org, type: school|coaching|teacher-blog|library, city, their_page, contact (email or contact-page URL),
                  contact_name (optional, only if public on their site), why, salutation: Sir|Madam, subject, body, link}
                  body = promote/outreach_template.txt with {Sir} → salutation, word for word (owner's approved text)
  linkedin item: {id, day: "Tue", text, image (optional, repo path), link}
  whatsapp item: {id, audience: teachers|parents|students, text, image (optional), link}
  blogger file : {date, title, labels: [...], html,
                  images: [{src, alt, caption, link?}],   # 1-4; src = repo path of a PUBLIC image (blog-img/, formula-board/img/,
                                                          #   */thumb/, pinterest/img/); placed where the html has <!--img:N-->
                  videos: [{yt, caption}]}               # 0-2 YouTube Shorts from youtube/uploaded.json, public by the post
                                                          #   date; placed where the html has <!--video:N-->
  Custom diagrams: draw with matplotlib (house style in tools/blog_fig_style.py), save as blog-img/<slug>-<n>.png
  (≤ 1400 px wide, ≤ 250 KB). The first image becomes the post's thumbnail on Blogger and in shares.

  python3 promote_kit.py next             # what is missing this/next week + everything already used
  python3 promote_kit.py check <file>     # validate a kit or blogger file
  python3 promote_kit.py media <words>    # find formula cards, reel thumbnails and YouTube Shorts for an article
  python3 promote_kit.py blogger-post     # post today's due article (needs BLOGGER_* secrets) — used by the workflow
  python3 promote_kit.py blogger-update <queue file>   # re-send an already posted article (after adding media)
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
P = ROOT / "promote"
IST = timezone(timedelta(hours=5, minutes=30))
SITE = "https://cbsemock.org.in/"
KINDS = {"outreach": (4, 6), "linkedin": (2, 3), "whatsapp": (2, 3)}
OFFICIAL = r"cbsemock\.org\.in|cbseacademic\.nic\.in|ncert\.nic\.in|cbse\.gov\.in|nta\.ac\.in"


def today():
    return datetime.now(IST).date()


def monday(d):
    return d - timedelta(days=d.weekday())


def local_path(url):
    url = url if url.startswith("http") else "https://" + url
    if not url.startswith(SITE):
        return None
    p = url[len(SITE):].split("#")[0].split("?")[0]
    if p == "" or p.endswith("/"):
        p += "index.html"
    return ROOT / p


def live(url):
    lp = local_path(url)
    return bool(lp and lp.exists())


def words(t):
    return len(re.findall(r"[A-Za-z0-9ऀ-ॿ]+", re.sub(r"<[^>]+>", " ", t)))


def kit_files(kind):
    return sorted((P / kind).glob("*.json"))


def next_cmd():
    t = today()
    for kind in KINDS:
        have = {f.stem for f in kit_files(kind)}
        want = [w.isoformat() for w in (monday(t), monday(t) + timedelta(days=7)) if w.isoformat() not in have]
        # a late run (Mon–Thu) fills the current week first; from Friday on, prepare next week
        pick = want[0] if want and t.weekday() <= 3 else (want[-1] if want else None)
        print(f"{kind}: " + (f"write promote/{kind}/{pick}.json" if pick else "nothing missing"))
    q = sorted((P / "blogger" / "queue").glob("*.json"))
    upcoming = [f.name for f in q if f.name[:10] >= t.isoformat()]
    print(f"blogger: {len(upcoming)} article(s) queued from today ({', '.join(upcoming) or 'none'}) — keep the next two Tue/Fri dates covered")
    print("\n## Organisations already contacted (never contact again):")
    for f in kit_files("outreach"):
        for a in json.loads(f.read_text())["items"]:
            print(f"- [{f.stem}] {a['org']} — {a['their_page']}")
    print("\n## LinkedIn / WhatsApp / Blogger topics already used:")
    for kind in ("linkedin", "whatsapp"):
        for f in kit_files(kind):
            for a in json.loads(f.read_text())["items"]:
                print(f"- {kind} [{f.stem}] {a['text'].splitlines()[0][:90]}")
    for f in q:
        print(f"- blogger [{f.name[:10]}] {json.loads(f.read_text())['title']}")
    print("\n(Portal pages to link: run `python3 quora_kit.py next` for the full list.)")


def check_kit(p, d, kind):
    errs = []
    lo, hi = KINDS[kind]
    if p.stem != d.get("week") or date.fromisoformat(d["week"]).weekday() != 0:
        errs.append("week must be a Monday and match the file name")
    items = d.get("items", [])
    if not lo <= len(items) <= hi:
        errs.append(f"{lo}-{hi} items")
    ids = set()
    for a in items:
        tag = a.get("id", "?")
        if tag in ids:
            errs.append(f"{tag}: duplicate id")
        ids.add(tag)
        if not live(a.get("link", "")):
            errs.append(f"{tag}: link is not a live portal page: {a.get('link')}")
        if a.get("image") and not (ROOT / a["image"]).exists():
            errs.append(f"{tag}: image not found")
        if kind == "outreach":
            for k in ("org", "type", "city", "their_page", "contact", "why", "subject", "body"):
                if not a.get(k):
                    errs.append(f"{tag}: missing {k}")
            done = {x["org"].lower() for f in kit_files("outreach") if f.resolve() != p.resolve()
                    for x in json.loads(f.read_text())["items"]}
            if a.get("org", "").lower() in done:
                errs.append(f"{tag}: {a['org']} was already contacted in an earlier week")
            tpl = (P / "outreach_template.txt").read_text().rstrip("\n")
            if a.get("salutation") not in ("Sir", "Madam"):
                errs.append(f"{tag}: salutation must be Sir or Madam")
            elif a.get("body") != tpl.replace("{Sir}", a["salutation"]):
                errs.append(f"{tag}: body must be promote/outreach_template.txt word for word (only Sir/Madam changes)")
        else:
            n = words(a.get("text", ""))
            rng = (60, 230) if kind == "linkedin" else (25, 90)
            if not rng[0] <= n <= rng[1]:
                errs.append(f"{tag}: {n} words (keep {rng[0]}-{rng[1]})")
            if len(re.findall(r"cbsemock\.org\.in", a.get("text", ""))) != 1:
                errs.append(f"{tag}: exactly one cbsemock.org.in link in the text")
            if kind == "whatsapp" and a.get("audience") not in ("teachers", "parents", "students"):
                errs.append(f"{tag}: audience teachers|parents|students")
            if kind == "linkedin" and a.get("day") not in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"):
                errs.append(f"{tag}: day Mon..Sun")
        txt = a.get("text", "")
        if re.search(r"https?://(?!(?:www\.)?(?:%s))" % OFFICIAL, txt):
            errs.append(f"{tag}: outside links not allowed")
    return errs


IMG_DIRS = ("blog-img/", "formula-board/img/", "jee-neet-why/thumb/", "jee-neet-why-hindi/thumb/", "why-reels/thumb/",
            "formula-reels/thumb/", "pinterest/img/")


def yt_uploads():
    try:
        return {v["id"]: v for v in json.loads((ROOT / "youtube" / "uploaded.json").read_text()).values()}
    except Exception:
        return {}


def render(d):
    """Article html with <!--img:N--> / <!--video:N--> markers expanded."""
    h = d["html"]
    for i, im in enumerate(d.get("images", [])):
        src = SITE + im["src"]
        tag = (f'<img src="{src}" alt="{_attr(im["alt"])}" style="max-width:100%;height:auto;border-radius:10px" loading="lazy">')
        if im.get("link"):
            tag = f'<a href="{im["link"]}">{tag}</a>'
        cap = f'<figcaption style="font-size:0.9em;color:#666;margin-top:6px">{im["caption"]}</figcaption>' if im.get("caption") else ""
        h = h.replace(f"<!--img:{i}-->", f'<figure style="margin:1.4em auto;text-align:center">{tag}{cap}</figure>')
    for i, v in enumerate(d.get("videos", [])):
        vid = v["yt"]
        cap = v.get("caption", "Watch the 1-minute explainer")
        h = h.replace(f"<!--video:{i}-->", (
            f'<div style="max-width:300px;margin:1.4em auto;text-align:center"><div style="position:relative;width:100%;padding-top:177.78%">'
            f'<iframe src="https://www.youtube.com/embed/{vid}" title="{_attr(cap)}" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;border-radius:12px" '
            f'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
            f'<p style="font-size:0.9em;margin:6px 0 0">▶ {cap} · <a href="https://youtube.com/shorts/{vid}">watch on YouTube</a></p></div>'))
    return h


def short(d, url):
    """Blogger's shorter version (owner, 29 Dec 2026): the intro, the key-idea section, the worked example, a list of
    what else the full article covers, and a link to the full article on cbsemock.org.in/blog/."""
    parts = re.split(r"(?=<h2[ >])", d["html"])
    intro, secs = parts[0], parts[1:]
    head = lambda x: re.sub(r"<[^>]+>", "", re.match(r"<h2[^>]*>(.*?)</h2>", x, re.S).group(1)).strip()
    worked = next((x for x in secs if re.search(r"worked example", head(x), re.I)), secs[1] if len(secs) > 1 else None)
    formula = lambda x: re.search(r"<p><b>[^<]*(?:<su[bp]>[^<]*</su[bp]>[^<]*)*[=→][^<]*(?:<su[bp]>[^<]*</su[bp]>[^<]*)*</b></p>", x)
    others = [x for x in secs if x is not worked]
    key = (next((x for x in others if re.search(r"formula|\brule\b|method|in one line", head(x), re.I)), None)
           or next((x for x in others if formula(x)), None) or (others[0] if others else None))
    keep = [x for x in secs if x is key or x is worked]
    rest = [head(x) for x in secs if x not in keep and not re.search(r"practi[sc]e|revise", head(x), re.I)]
    more = ("<p><b>Also in the full article:</b></p><ul>" + "".join(f"<li>{h}</li>" for h in rest) + "</ul>") if rest else ""
    cta = (f'<p style="margin:1.6em 0 0;padding:14px 16px;border-radius:12px;background:#0f2347;text-align:center">'
           f'<a href="{url}" style="color:#e8cc6a;font-weight:700;font-size:1.1em;text-decoration:none">'
           f'Read the full article on CBSEMock →</a></p>')
    return render(dict(d, html=intro + "".join(keep) + more + cta))


def _attr(t):
    return str(t).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def check_media(d):
    errs = []
    h = d.get("html", "")
    ims, vids = d.get("images", []), d.get("videos", [])
    if not 1 <= len(ims) <= 4:
        errs.append("1-4 images (the first is the post thumbnail)")
    if len(vids) > 2:
        errs.append("at most 2 videos")
    for i, im in enumerate(ims):
        src = im.get("src", "")
        if not src.startswith(IMG_DIRS) or not (ROOT / src).exists():
            errs.append(f"image {i}: not a public image in the repo: {src}")
        elif src.startswith("blog-img/") and (ROOT / src).stat().st_size > 250_000:
            errs.append(f"image {i}: over 250 KB")
        if not im.get("alt"):
            errs.append(f"image {i}: alt text missing")
        if h.count(f"<!--img:{i}-->") != 1:
            errs.append(f"image {i}: put <!--img:{i}--> exactly once in the html")
        if im.get("link") and "cbsemock.org.in" in im["link"] and not live(im["link"]):
            errs.append(f"image {i}: link not live")
    up = yt_uploads()
    for i, v in enumerate(vids):
        u = up.get(v.get("yt"))
        if not u:
            errs.append(f"video {i}: {v.get('yt')} is not one of our uploaded Shorts (youtube/uploaded.json)")
        elif (u.get("publish_at") or "")[:10] > d.get("date", ""):
            errs.append(f"video {i}: Short goes public {u['publish_at'][:10]}, after the post date")
        if h.count(f"<!--video:{i}-->") != 1:
            errs.append(f"video {i}: put <!--video:{i}--> exactly once in the html")
    if re.search(r"<!--(img|video):(\d+)-->", re.sub(r"<!--(img:\d+|video:\d+)-->", lambda m: "" if _known(m.group(1), d) else m.group(0), h)):
        errs.append("a media marker points to an image/video that is not listed")
    if "<img" in h:
        errs.append("no raw <img> in html — list images in 'images' and use markers")
    return errs


def _known(tok, d):
    k, n = tok.split(":")
    return int(n) < len(d.get("images" if k == "img" else "videos", []))


def media(words):
    w = [x.lower() for x in words]
    hit = lambda t: all(x in t.lower() for x in w)
    print("## Formula cards / thumbnails / pins (images.src)")
    for d in IMG_DIRS[1:]:
        for f in sorted((ROOT / d).glob("*")):
            if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp") and hit(f.stem.replace("_", " ").replace("-", " ")):
                print("  " + f.relative_to(ROOT).as_posix())
    print("## YouTube Shorts (videos.yt) — public date first")
    for v in sorted(yt_uploads().values(), key=lambda v: v.get("publish_at", "")):
        if hit(v["title"]):
            print(f"  {v['id']}  {v.get('publish_at','')[:10]}  {v['title']}")


def check_blogger(p, d):
    errs = check_media(d)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.json", p.name) or p.name[:10] != d.get("date"):
        errs.append("file name must be <date>-<slug>.json and match 'date'")
    for k in ("title", "labels", "html"):
        if not d.get(k):
            errs.append(f"missing {k}")
    h = render(d)
    n = words(h)
    if not 450 <= n <= 1000:
        errs.append(f"{n} words (keep 450-1000)")
    links = re.findall(r'href="([^"]+)"', h)
    ours = [u for u in links if "cbsemock.org.in" in u]
    if not 2 <= len(ours) <= 4:
        errs.append(f"2-4 links to cbsemock.org.in (found {len(ours)})")
    for u in ours:
        if not live(u):
            errs.append(f"not a live portal page: {u}")
    for u in links:
        if not re.match(r"https?://(?:www\.)?(?:%s|youtube\.com)" % OFFICIAL, u):
            errs.append(f"outside link not allowed: {u}")
    if re.search(r"<(script|iframe|style|form)", d.get("html", ""), re.I):
        errs.append("no script/iframe/style/form")
    if re.search(r"<h1", h, re.I):
        errs.append("no <h1> (Blogger shows the title) — use <h2>/<h3>")
    titles = {json.loads(f.read_text())["title"].lower() for f in (P / "blogger" / "queue").glob("*.json") if f.resolve() != p.resolve()}
    if d.get("title", "").lower() in titles:
        errs.append("title already used")
    return errs


def check(path):
    p = Path(path).resolve()
    d = json.loads(p.read_text())
    if "blogger" in p.parts:
        errs = check_blogger(p, d)
    else:
        kind = p.parent.name
        if kind not in KINDS:
            print("unknown kit folder"); return False
        errs = check_kit(p, d, kind)
    print("\n".join(errs) if errs else "OK")
    return not errs


# ── Blogger (automatic) ─────────────────────────────────────────────────────────────────────────────
def _post(url, data=None, token=None, form=False):
    body = urllib.parse.urlencode(data).encode() if form else (json.dumps(data).encode() if data is not None else None)
    req = urllib.request.Request(url, data=body, method="POST" if body is not None else "GET")
    req.add_header("Content-Type", "application/x-www-form-urlencoded" if form else "application/json")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


FOOTER = ('<p><i>Written by Biswarup Mukherjee, a CBSE teacher with 20 years\' experience. More free formula cards, '
          'mock papers and 1-minute concept videos at <a href="https://cbsemock.org.in/">CBSEMock</a>.</i></p>')


def _blog_auth():
    rt = os.environ.get("BLOGGER_REFRESH_TOKEN", "").strip()
    cid = os.environ.get("DRIVE_CLIENT_ID", "").strip()
    sec = os.environ.get("DRIVE_CLIENT_SECRET", "").strip()
    blog = os.environ.get("BLOGGER_BLOG_URL", "").strip()
    if not (rt and cid and sec and blog):
        return None, None
    tok = _post("https://oauth2.googleapis.com/token", {"client_id": cid, "client_secret": sec, "refresh_token": rt,
                                                        "grant_type": "refresh_token"}, form=True)["access_token"]
    b = _post("https://www.googleapis.com/blogger/v3/blogs/byurl?url=" + urllib.parse.quote(blog, safe=""), token=tok)
    return tok, b["id"]


def blogger_html(f, d):
    """Full article until the owner approves the site blog (blog/LIVE); then the short version that links to it."""
    if (P.parent / "blog" / "LIVE").exists():
        return short(d, "https://cbsemock.org.in/blog/" + re.sub(r"^\d{4}-\d\d-\d\d-", "", f.stem) + ".html")
    return render(d) + FOOTER


def blogger_update(name):
    f = P / "blogger" / "queue" / Path(name).name
    ledger = json.loads((P / "blogger" / "posted.json").read_text())
    if f.name not in ledger:
        print("not posted yet — it will go out with the new content on its date"); return
    d = json.loads(f.read_text())
    errs = check_blogger(f, d)
    if errs:
        print("fix first: " + "; ".join(errs)); sys.exit(1)
    tok, bid = _blog_auth()
    if not tok:
        print("::error::Blogger secrets missing"); sys.exit(1)
    path = urllib.parse.urlparse(ledger[f.name]["url"]).path
    post = _post(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts/bypath?path=" + urllib.parse.quote(path), token=tok)
    req = urllib.request.Request(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts/{post['id']}",
                                 data=json.dumps({"title": d["title"], "content": blogger_html(f, d), "labels": d["labels"]}).encode(),
                                 method="PATCH")
    req.add_header("Content-Type", "application/json"); req.add_header("Authorization", "Bearer " + tok)
    with urllib.request.urlopen(req, timeout=60) as r:
        print("updated:", json.loads(r.read()).get("url"))


def blogger_post():
    ledger_f = P / "blogger" / "posted.json"
    ledger = json.loads(ledger_f.read_text()) if ledger_f.exists() else {}
    due = [f for f in sorted((P / "blogger" / "queue").glob("*.json"))
           if f.name[:10] <= today().isoformat() and f.name not in ledger]
    if not due:
        print("nothing due"); return
    f = due[0]
    d = json.loads(f.read_text())
    errs = check_blogger(f, d)
    if errs:
        print("::warning::skipping " + f.name + ": " + "; ".join(errs)); return
    tok, bid = _blog_auth()
    if not tok:
        print("::notice::Blogger not set up yet (BLOGGER_REFRESH_TOKEN / BLOGGER_BLOG_URL secrets) — nothing posted"); return
    r = _post(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts",
              {"title": d["title"], "content": blogger_html(f, d), "labels": d["labels"]}, token=tok)
    ledger[f.name] = {"url": r.get("url"), "date": today().isoformat()}
    ledger_f.write_text(json.dumps(ledger, indent=1) + "\n")
    print("posted:", r.get("url"))

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["next"]:
        next_cmd()
    elif a[:1] == ["check"] and len(a) == 2:
        sys.exit(0 if check(a[1]) else 1)
    elif a[:1] == ["blogger-post"]:
        blogger_post()
    elif a[:1] == ["blogger-update"] and len(a) == 2:
        blogger_update(a[1])
    elif a[:1] == ["media"] and len(a) >= 2:
        media(a[1:])
    else:
        print(__doc__)
