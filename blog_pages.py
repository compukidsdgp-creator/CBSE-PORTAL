#!/usr/bin/env python3
"""cbsemock.org.in/blog/ — the full articles on our own site (owner, 29 Dec 2026).

    python3 blog_pages.py            build blog/<slug>.html for every article dated today or earlier + blog/index.html
    python3 blog_pages.py --all      also future-dated articles (local preview only)
    python3 blog_pages.py --deploy   (pages-deploy only) also add a "Worked examples" box to each chapter's notes page

Source: promote/blogger/queue/<date>-<slug>.json (the same files Blogger posts from). Each page has the Exam
Notebook design (promote/blogger/theme/skin.css), the quiz / labs / notes / papers / videos blocks from
blog-links/related.json (theme related.js, the same script as on Blogger), Article + BreadcrumbList + VideoObject
structured data, and four ad slots that follow the admin Ads tab (ads.js): after the opening section, mid-article
(between sections, never inside the quiz or the worked example), at the end before the related blocks, and in the
sidebar. AdSense publisher pub-2810600896966939.

PREVIEW: while blog/LIVE does not exist every page is noindex (not in the sitemap, not in Google) so nothing competes
with the Blogger posts. When the owner approves, `touch blog/LIVE`: pages become indexable and Blogger gets the
short versions that link here.
"""
import html
import json
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
Q = ROOT / "promote" / "blogger" / "queue"
THEME = ROOT / "promote" / "blogger" / "theme"
OUT = ROOT / "blog"
SITE = "https://cbsemock.org.in/"
IST = timezone(timedelta(hours=5, minutes=30))
TODAY = datetime.now(IST).date().isoformat()
E = lambda s: html.escape(str(s), quote=True)
sys.path.insert(0, str(ROOT))
import promote_kit as PK

GA = "G-G9HPDB24Y7"
PUB = "ca-pub-2810600896966939"


def slug(f):
    return re.sub(r"^\d{4}-\d\d-\d\d-", "", f.stem)


def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def nice_date(d):
    x = datetime.fromisoformat(d)
    return f"{x.day} {x:%B %Y}"


def uploads():
    try:
        u = json.loads((ROOT / "youtube" / "uploaded.json").read_text(encoding="utf-8"))
        return {v["id"]: v for v in u.values()}
    except Exception:
        return {}


def ad(slot_id, cls="ad-inline-wrap"):
    return f'<div class="{cls} blog-ad"><div class="ad-slot" id="{slot_id}"></div></div>'


def place_ads(body):
    """Opening ad after the intro (before the first h2); one mid-article ad before a later h2 that does not start
    the worked example; nothing inside sections."""
    parts = re.split(r"(?=<h2[ >])", body)
    if len(parts) < 3:
        return body + ad("ad-inline-2")
    out = [parts[0], ad("ad-inline-1")] + parts[1:]
    heads = [i for i in range(3, len(out)) if not re.match(r"<h2[^>]*>\s*worked example", out[i], re.I)]
    if heads:
        mid = min(heads, key=lambda i: abs(i - (len(out) + 1) / 2))
        out.insert(mid, ad("ad-inline-2"))
    return "".join(out)


HEAD_JS = ("<script async src=\"https://www.googletagmanager.com/gtag/js?id=" + GA + "\"></script><script>window.dataLayer=window.dataLayer||[];"
           "function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','" + GA + "');</script>"
           f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={PUB}" crossorigin="anonymous"></script>')

NAV = f"""<a class="skip" href="#content">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{SITE}blog/">CBSE<b>Mock</b><small>The exam notebook</small></a>
<button aria-controls="nav" aria-expanded="false" class="menu-btn" id="menu-btn" type="button">Menu</button>
<nav aria-label="CBSEMock portal" class="nav" id="nav">
<a href="{SITE}test-centre/">Test Centre</a><a href="{SITE}free-mock-papers/">Mock Papers</a><a href="{SITE}notes/">Chapter Notes</a>
<a href="{SITE}formula-board/">Formula Board</a><a href="{SITE}mistake-bank/">Mistake Bank</a><a class="cta" href="{SITE}">Free mock tests</a>
</nav></div></header>"""

FOOT = f"""<footer class="foot"><div class="wrap">
<div><a class="brand" href="{SITE}">CBSE<b>Mock</b></a><br>Free study portal for CBSE Class 10 and 12, JEE and NEET.</div>
<nav aria-label="Footer"><a href="{SITE}blog/">Blog</a><a href="{SITE}test-centre/">Test Centre</a><a href="{SITE}notes/">Chapter Notes</a>
<a href="{SITE}formula-board/">Formula Board</a><a href="{SITE}why-reels/">WHY? Reels</a><a href="{SITE}about.html">About</a><a href="{SITE}privacy.html">Privacy</a></nav>
</div></footer>"""

MENU_JS = """<script>(function(){var b=document.getElementById('menu-btn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
var body=document.getElementById('post-body');if(body){[].forEach.call(body.querySelectorAll('p'),function(p){var k=p.children;
if(k.length===1&&k[0].tagName==='B'&&p.textContent.trim()===k[0].textContent.trim()&&/[=→]/.test(p.textContent)){p.className+=' formula';}});}})();</script>"""

EXTRA_CSS = """<style>.blog-ad{margin:1.4em 0}.blog-ad .ad-slot:empty{display:none}
.chapters h2{font:700 26px/1.2 var(--serif);margin:34px 0 14px}.chapters h2:first-child{margin-top:0}
.chapters ul{list-style:none;padding:0;margin:0 0 8px}.chapters li{padding:12px 0;border-bottom:1px solid var(--line);display:grid;grid-template-columns:128px 1fr;gap:16px;align-items:center}
.chapters .th{display:block;width:128px;aspect-ratio:16/9;border-radius:8px;overflow:hidden;background:var(--navy)}
.chapters .th img{width:100%;height:100%;object-fit:cover;display:block}
@media(max-width:560px){.chapters li{grid-template-columns:96px 1fr;gap:12px}.chapters .th{width:96px}.chapters li a{font-size:16.5px}}
.chapters li a{font:600 18px/1.35 var(--serif);color:var(--ink);text-decoration:none}.chapters li a:hover{color:var(--navy)}
.chapters li small{display:block;color:var(--muted);font:500 13px var(--sans);margin-top:3px}
.side .topics a{display:block;padding:6px 0;border-bottom:1px solid var(--line);font-size:15px}</style>"""


def head(title, desc, url, robots, ld, og_img):
    return (f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">'
            f'<meta name="robots" content="{robots}"><meta name="theme-color" content="#0f2347">'
            f'<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{og_img}"><meta name="twitter:card" content="summary_large_image">'
            f'<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="preconnect" href="https://fonts.googleapis.com">'
            f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@400;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="/blog/skin.css">{EXTRA_CSS}{HEAD_JS}'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>')


def side(topics):
    return (f'<aside class="side"><div class="box promo"><h3>Board exams are coming</h3><p>Practise with free CBSE mock tests, chapter notes '
            f'and the JEE / NEET Test Centre.</p><a class="btn" href="{SITE}">Visit CBSEMock</a></div>'
            f'<div class="box tg"><h3>Follow on Telegram</h3><p style="margin:0 0 10px;font-size:15px">New articles, papers and formula cards every week.</p>'
            f'<a class="btn" href="https://t.me/cbsemockportal" rel="noopener" target="_blank">Join the channel</a></div>'
            f'{ad("ad-right-1", "ad-sidebar-col")}'
            f'<div class="box topics"><h3>More from the notebook</h3>{topics}</div></aside>')


def article(f, d, others, robots, ups):
    s = slug(f)
    url = f"{SITE}blog/{s}.html"
    body = place_ads(PK.render(d))
    first = text(re.split(r"<h2", d["html"])[0])
    desc = (first[:152].rsplit(" ", 1)[0] + "…") if len(first) > 155 else first
    img = SITE + d["images"][0]["src"] if d.get("images") else SITE + "og-image.jpg"
    labels = d.get("labels", [])
    cls = "Class 10" if "CBSE Class 10" in labels else "Class 12" if "CBSE Class 12" in labels else ""
    subj = labels[1] if len(labels) > 1 else "Articles"
    graph = [
        {"@type": "Article", "@id": url + "#article", "headline": d["title"][:110], "description": desc, "url": url,
         "mainEntityOfPage": url, "datePublished": d["date"], "dateModified": d.get("updated", d["date"]),
         "image": [img], "inLanguage": "en-IN", "articleSection": subj, "keywords": ", ".join(labels),
         "wordCount": len(text(d["html"]).split()), "isAccessibleForFree": True,
         "author": {"@type": "Organization", "name": "CBSEMock", "url": SITE},
         "publisher": {"@type": "Organization", "name": "CBSEMock", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "og-image.jpg"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "CBSEMock", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "blog/"},
            {"@type": "ListItem", "position": 3, "name": d["title"], "item": url}]}]
    for v in d.get("videos", []):
        u = ups.get(v["yt"], {})
        graph.append({"@type": "VideoObject", "name": v.get("caption") or d["title"], "description": v.get("caption") or desc,
                      "thumbnailUrl": [f"https://i.ytimg.com/vi/{v['yt']}/hqdefault.jpg"], "embedUrl": f"https://www.youtube.com/embed/{v['yt']}",
                      "contentUrl": f"https://www.youtube.com/shorts/{v['yt']}",
                      "uploadDate": (u.get("publish_at") or d["date"])[:16] + ("" if len(u.get("publish_at") or "") > 16 else ":00+05:30") if u.get("publish_at") else d["date"]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    tags = "".join(f'<a class="tag" href="{SITE}blog/#{E(re.sub(r"[^a-z0-9]+", "-", l.lower()))}">{E(l)}</a>' for l in labels)
    topics = "".join(f'<a href="{o[0]}.html">{E(o[1])}</a>' for o in others[:6])
    return (head(d["title"] + " | CBSEMock", desc, url, robots, ld, img) +
            f'<body>{NAV}<div class="wrap main" id="content"><main><article class="post">'
            f'<div class="crumbs"><a href="{SITE}">Home</a> › <a href="{SITE}blog/">Blog</a> › {E(subj)}{(" · " + cls) if cls else ""}</div>'
            f'<h1>{E(d["title"])}</h1><div class="meta"><time datetime="{d["date"]}">{nice_date(d["date"])}</time>{tags}</div>'
            f'<div class="body" id="post-body">{body}</div>{ad("ad-leader-bottom", "ad-leader")}'
            f'<aside class="practice"><div><h3>Now try it under exam conditions</h3><p>Free chapter-wise mock tests with instant scores, full solutions and timed papers.</p></div>'
            f'<a href="{SITE}free-mock-papers/">Start a free mock test</a></aside>'
            f'<div class="share">Share: <a href="https://wa.me/?text={E(d["title"])}%20{url}" rel="noopener" target="_blank">WhatsApp</a>'
            f'<a href="https://t.me/share/url?url={url}" rel="noopener" target="_blank">Telegram</a>'
            f'<a href="https://www.facebook.com/sharer/sharer.php?u={url}" rel="noopener" target="_blank">Facebook</a></div>'
            f'</article></main>{side(topics)}</div>{FOOT}{MENU_JS}<script src="/blog/related.js" defer></script>'
            f'<script src="/ads.js" defer></script></body></html>')


def thumb(f, d):
    """A light 16:9 thumbnail (blog/thumb/<slug>.webp, 360×203) from the article's first picture, made once."""
    if not d.get("images"):
        return None
    src, out = ROOT / d["images"][0]["src"], OUT / "thumb" / f"{slug(f)}.webp"
    if not src.exists():
        return None
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        from PIL import Image
        out.parent.mkdir(exist_ok=True)
        im = Image.open(src).convert("RGB")
        w, h = im.size
        tw = min(w, int(h * 16 / 9)); th = int(tw * 9 / 16)
        im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((360, 203), Image.LANCZOS)
        im.save(out, "WEBP", quality=78)
    return f"thumb/{slug(f)}.webp"


def index(items, robots):
    url = SITE + "blog/"
    groups = {}
    for f, d in items:
        labels = d.get("labels", [])
        cls = "Class 10" if "CBSE Class 10" in labels else "Class 12" if "CBSE Class 12" in labels else "More"
        groups.setdefault(f"{cls} {labels[1] if len(labels) > 1 else ''}".strip(), []).append((f, d))
    order = sorted(groups, key=lambda g: (g.split()[1] if g.startswith("Class") else "99", g))
    body = ""
    for g in order:
        body += f'<h2 id="{re.sub(r"[^a-z0-9]+", "-", g.lower())}">{E(g)}</h2><ul>'
        for f, d in sorted(groups[g], key=lambda x: x[1]["date"], reverse=True):
            ch = d["labels"][2] if len(d.get("labels", [])) > 2 else ""
            t = thumb(f, d)
            img = (f'<a class="th" href="{slug(f)}.html" tabindex="-1" aria-hidden="true"><img src="{t}" alt="" width="360" height="203" loading="lazy"></a>'
                   if t else '<span class="th"></span>')
            body += f'<li>{img}<div><a href="{slug(f)}.html">{E(d["title"])}</a><small>{E(ch)}</small></div></li>'
        body += "</ul>"
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "CBSEMock Blog — worked examples and board-exam mistakes",
          "url": url, "hasPart": [{"@type": "Article", "headline": d["title"], "url": f"{SITE}blog/{slug(f)}.html"} for f, d in items]}
    desc = "Worked examples, formula revision and the small mistakes that cost board marks, chapter by chapter for CBSE Class 10 and 12."
    return (head("CBSEMock Blog — Worked Examples and Board-Exam Mistakes, Chapter by Chapter", desc, url, robots, ld, SITE + "og-image.jpg") +
            f'<body>{NAV}<section class="mast"><div class="wrap"><h1>Where marks are won and lost</h1><p>{desc} From a teacher with 20 years in '
            f'the CBSE classroom. Free.</p></div></section><div class="wrap main" id="content"><main class="chapters">{body}</main>'
            f'{side("".join(f"<a href=\"#{re.sub(r"[^a-z0-9]+", "-", g.lower())}\">{E(g)}</a>" for g in order))}</div>{FOOT}{MENU_JS}'
            f'<script src="/ads.js" defer></script></body></html>')


FROZEN = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
          "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
BOX_A, BOX_B = "<!-- BLOG-WORKED:START -->", "<!-- BLOG-WORKED:END -->"


def notes_boxes(items):
    """Deploy only: a "Worked examples" box on each chapter's notes page linking that chapter's blog articles."""
    try:
        D = json.loads((ROOT / "blog-links" / "related.json").read_text(encoding="utf-8"))
    except Exception:
        return 0
    stop = {"and", "of", "the", "in", "to", "a", "an", "its", "with", "class", "cbse"}
    toks = lambda x: [w for w in re.sub(r"[^a-z0-9]+", " ", x.lower().replace("&", " and ")).split() if len(w) > 2 and w not in stop]
    by_page = {}
    for f, d in items:
        labels = d.get("labels", [])
        cls = "10" if "CBSE Class 10" in labels else "12" if "CBSE Class 12" in labels else ""
        for lab in labels[2:3]:
            tk = toks(lab)
            for c in D.get("chapters", []):
                if cls and c.get("cls") != cls:
                    continue
                ct = toks(c["name"])
                if tk and all(w in ct for w in tk) and len(tk) >= min(2, len(ct)) and c.get("notes"):
                    rel = c["notes"].replace(SITE, "")
                    if rel not in FROZEN and not rel.endswith("index.html"):
                        by_page.setdefault(rel, []).append((slug(f), d["title"]))
                    break
    n = 0
    for rel, arts in by_page.items():
        page = ROOT / rel
        if not page.exists():
            continue
        h = page.read_text(encoding="utf-8")
        h = re.sub(re.escape(BOX_A) + r".*?" + re.escape(BOX_B), "", h, flags=re.S)
        links = "".join(f'<li><a href="/blog/{s}.html">{E(t)}</a></li>' for s, t in arts)
        box = (f'{BOX_A}<section style="max-width:900px;margin:28px auto;padding:18px 22px;border-radius:14px;background:#fffdf6;'
               f'border:1px solid #e8dcb0;border-left:5px solid #c9a227;font-family:Inter,system-ui,sans-serif">'
               f'<h2 style="margin:0 0 8px;font-size:1.15rem;color:#0f2347">✍️ Worked examples for this chapter</h2>'
               f'<ul style="margin:0;padding-left:1.1em;line-height:1.7">{links}</ul>'
               f'<p style="margin:8px 0 0;font-size:.85rem;color:#666">Step-by-step solutions and the mistakes that cost marks — '
               f'<a href="/blog/">all articles</a></p></section>{BOX_B}')
        if "</main>" in h:
            h = h.replace("</main>", box + "</main>", 1)
        elif "<footer" in h:
            h = h.replace("<footer", box + "<footer", 1)
        else:
            continue
        page.write_text(h, encoding="utf-8")
        n += 1
    return n


HS, HE = "<!-- BLOG-STRIP:START -->", "<!-- BLOG-STRIP:END -->"
SUBJ_BG = {"Maths": "#2f5aa8,#13284f", "Mathematics": "#2f5aa8,#13284f", "Physics": "#3b7f9e,#123548",
           "Chemistry": "#2f8a6e,#0f3a2e", "Biology": "#5f8f3a,#24391a", "Science": "#2f8a6e,#0f3a2e"}


def update_home(items):
    """Home page: a 'From the Exam Notebook' strip with the 3 newest articles, and a Blog chip in the top menu."""
    f = ROOT / "index.html"
    h = f.read_text(encoding="utf-8")
    newest = sorted(items, key=lambda x: x[1]["date"], reverse=True)[:3]
    cards = ""
    for g, d in newest:
        labels = d.get("labels", [])
        cls = "Class 10" if "CBSE Class 10" in labels else "Class 12" if "CBSE Class 12" in labels else ""
        subj = labels[1] if len(labels) > 1 else ""
        bg = SUBJ_BG.get(subj, "#1a3a6b,#0f2347")
        t = thumb(g, d)
        cards += (f'<a class="blg-card" href="blog/{slug(g)}.html" style="background:linear-gradient(145deg,{bg})">'
                  + (f'<img class="blg-th" src="blog/{t}" alt="" width="360" height="203" loading="lazy">' if t else "")
                  + f'<span class="blg-bd"><span class="blg-tag">{E(subj)} · {E(cls)}</span><span class="blg-t">{E(d["title"])}</span>'
                  f'<span class="blg-go">READ THE WORKED EXAMPLE →</span></span></a>')
    block = (HS + """
<style>
.blg{max-width:1100px;margin:30px auto 10px;padding:0 20px;}
.blg-head{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:14px;}
.blg-head h2{font-family:'Crimson Pro',serif;color:var(--gold,#c9a227);font-size:clamp(1.45rem,2.8vw,1.85rem);margin:0;}
.blg-head p{color:var(--muted,#666);font-size:.86rem;margin:2px 0 0;}
.blg-all{display:inline-block;padding:9px 18px;border-radius:99px;background:linear-gradient(135deg,#1a3a6b,#0f2347);color:#ffe4a0;font-weight:800;font-size:.78rem;letter-spacing:.04em;text-decoration:none;transition:transform .2s,background .2s;}
.blg-all:hover{transform:translateY(-3px);background:#c9a227;color:#0f2347;}
.blg-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;}
.blg-card{display:flex;flex-direction:column;border-radius:18px;overflow:hidden;text-decoration:none;color:#fff;border:1px solid rgba(255,255,255,.35);box-shadow:0 8px 0 rgba(10,28,54,.16),0 15px 26px rgba(10,28,54,.2);transition:transform .2s;}
.blg-card:hover{transform:translateY(-4px);}
.blg-th{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border-bottom:3px solid #c9a227;}
.blg-bd{display:flex;flex-direction:column;padding:14px 16px;flex:1;}
.blg-tag{font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#ffe4a0;}
.blg-t{font-family:'Crimson Pro',serif;font-size:1.15rem;font-weight:700;line-height:1.22;margin:6px 0 10px;}
.blg-go{margin-top:auto;font-size:.75rem;font-weight:800;color:#ffe4a0;letter-spacing:.05em;}
@media(max-width:860px){.blg-grid{grid-template-columns:1fr;}.blg-card{flex-direction:row;}.blg-th{width:38%;height:auto;align-self:stretch;aspect-ratio:auto;border-bottom:0;border-right:3px solid #c9a227;}}
</style>
<section class="blg" aria-label="Latest blog articles">
<div class="blg-head"><div><h2>✍️ From the Exam Notebook</h2><p>Worked examples and the small mistakes that cost board marks — chapter by chapter, new every Tuesday &amp; Friday.</p></div>
<a class="blg-all" href="blog/">ALL ARTICLES →</a></div>
<div class="blg-grid">""" + cards + """</div>
</section>
""" + HE)
    if HS in h:
        h = h[:h.index(HS)] + block + h[h.index(HE) + len(HE):]
    else:                                    # first run: right after the Learning Zones section
        i = h.index('<div class="zone-launch-grid"')
        j = h.index("</section>", i) + len("</section>")
        h = h[:j] + "\n\n" + block + h[j:]
    chip = '<a class="nav-chip" href="blog/">✍️ Blog</a>'
    if chip not in h:
        h = h.replace('<a class="nav-chip" href="notes/">📒 Chapter Notes</a>', '<a class="nav-chip" href="notes/">📒 Chapter Notes</a>' + chip, 1)
    f.write_text(h, encoding="utf-8")


def main():
    every = "--all" in sys.argv
    robots = "index, follow, max-image-preview:large" if (OUT / "LIVE").exists() else "noindex, follow"
    items = []
    for f in sorted(Q.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if every or d["date"] <= TODAY:
            items.append((f, d))
    OUT.mkdir(exist_ok=True)
    shutil.copy(THEME / "skin.css", OUT / "skin.css")
    shutil.copy(THEME / "related.js", OUT / "related.js")
    ups = uploads()
    keep = {"index.html", "skin.css", "related.js", "LIVE"}
    (OUT / "thumb").mkdir(exist_ok=True)
    for f, d in items:
        others = [(slug(g), e["title"]) for g, e in reversed(items) if g != f]
        (OUT / f"{slug(f)}.html").write_text(article(f, d, others, robots, ups), encoding="utf-8")
        keep.add(f"{slug(f)}.html")
    (OUT / "index.html").write_text(index(items, robots), encoding="utf-8")
    if robots.startswith("index") and items:
        update_home(items)
    for old in OUT.glob("*.html"):
        if old.name not in keep:
            old.unlink()
    if "--deploy" in sys.argv:
        print(f"[blog] worked-examples box on {notes_boxes(items)} notes page(s)")
    print(f"[blog] {len(items)} articles · {'LIVE (indexable)' if robots.startswith('index') else 'PREVIEW (noindex)'} → blog/")


if __name__ == "__main__":
    main()
