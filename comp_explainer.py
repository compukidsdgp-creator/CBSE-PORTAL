#!/usr/bin/env python3
"""
comp_explainer.py — one explainer page per JEE / NEET WHY? reel:  /jee-neet-why/<slug>/

Each page: the question as H1, the reel (YouTube embed once the Short is public, the site's own video before that)
with an English / हिंदी switch, the short answer, a step-by-step explanation built from the reel's beats, the Hindi
explanation, exam angle + links to notes and mock papers, more reels from the same subject, and VideoObject +
FAQPage + BreadcrumbList structured data.

    python3 comp_explainer.py          build / refresh every page (idempotent; run after renders, posts, uploads)
"""
import html
import importlib
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import competitive as C

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "jee-neet-why"
SITE = "https://cbsemock.org.in"
IST = timezone(timedelta(hours=5, minutes=30))
SUBJ = {   # subject → (accent, notes page, mock papers page)
    "JEE Physics": ("#5cb8ff", "resources/physics-xii-new.html", "cbse-class-12-physics-mock-papers.html"),
    "JEE Chemistry": ("#ff8f8f", "resources/chemistry-xii.html", "cbse-class-12-chemistry-mock-papers.html"),
    "JEE Maths": ("#ffd43b", "resources/maths-xii.html", "cbse-class-12-maths-mock-papers.html"),
    "NEET Biology": ("#6fdc8c", "resources/biology-xii.html", "cbse-class-12-biology-mock-papers.html"),
}
E = html.escape


def slugify(s, n=70):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().replace("°", " degree").replace("'", "")).strip("-")
    return s[:n].rsplit("-", 1)[0] if len(s) > n else s


def yt_video(drive_prefix, fname):
    """YouTube id of an uploaded Short, but only once it is public (scheduled Shorts can't be embedded yet)."""
    try:
        up = json.loads((ROOT / "youtube" / "uploaded.json").read_text(encoding="utf-8"))
    except Exception:
        return None
    now = datetime.now(IST)
    for k, v in up.items():
        if k.startswith(drive_prefix) and k.endswith("/" + fname):
            try:
                pub = datetime.fromisoformat(v.get("publish_at", "2000-01-01T00:00+05:30"))
            except ValueError:
                pub = now
            if pub <= now:
                return v["id"], pub
    return None


def first_date(path):
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%aI", "-1", "--", str(path)], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
        return out or datetime.now(IST).isoformat(timespec="seconds")
    except Exception:
        return datetime.now(IST).isoformat(timespec="seconds")


def entries():
    lib = C.sync_library()
    by_id = {e["id"]: e for e in lib["ideas"]}
    out, changed = [], False
    for name, (exam, cid) in C.modules().items():
        en = C.video(name)
        if not en:
            continue
        mod = importlib.import_module(f"why_reels.{name}")
        e = by_id.get(cid, {})
        q = e.get("title") or mod.TITLE
        if e and not e.get("slug"):
            e["slug"], changed = slugify(q), True
        slug = e.get("slug") or slugify(q)
        subj = mod.TAGS.split("·")[0].strip()
        chapter = mod.TAGS.split("·", 1)[-1].strip()
        hi = C.hindi_video(name)
        out.append({"name": name, "mod": mod, "exam": exam, "id": cid, "q": q, "slug": slug, "subj": subj,
                    "chapter": chapter, "en": en, "hi": hi, "n": int(en.name.split("_", 1)[0]),
                    "num": en.name.split("_", 1)[0]})
    if changed:
        C.save_library(lib)
    out.sort(key=lambda d: d["n"])
    return out


def beats_text(mod, hindi=False):
    rows = []
    for name, say, cap, _ in mod.BEATS:
        if name in ("challenge", "end"):
            continue
        if hindi:
            cap = mod.HINDI["beats"][name][1]
        rows.append(cap.strip())
    return rows


def player(d, lang):
    """A 9:16 player: lite YouTube embed when public, else the site's own MP4."""
    fname = (d["hi"] if lang == "hi" else d["en"]).name if (d["hi"] if lang == "hi" else d["en"]) else None
    if not fname:
        return ""
    yt = yt_video("11 JEE & NEET WHY - Hindi/" if lang == "hi" else "10 JEE & NEET WHY/", fname)
    src = d["hi"] if lang == "hi" else d["en"]
    thumb = f"../thumb/{d['num']}-{d['name']}.jpg"
    if lang == "hi" and (ROOT / "jee-neet-why-hindi" / "thumb" / f"{d['num']}-{d['name']}-hi.jpg").exists():
        thumb = f"../../jee-neet-why-hindi/thumb/{d['num']}-{d['name']}-hi.jpg"
    label = "हिंदी" if lang == "hi" else "English"
    if yt:
        vid = yt[0]
        return (f'<div class="pv" data-lang="{lang}"><button class="yt" data-id="{vid}" aria-label="Play the {label} reel">'
                f'<img src="https://i.ytimg.com/vi/{vid}/hq720.jpg" onerror="this.src=\'{thumb}\'" alt="{E(d["q"])} — {label} reel" '
                f'loading="lazy" width="360" height="640"><span class="pl"></span></button></div>')
    rel = "../../" + str(src.relative_to(ROOT))
    return (f'<div class="pv" data-lang="{lang}"><video controls playsinline preload="none" poster="{thumb}" '
            f'width="360" height="640"><source src="{rel}" type="video/mp4"></video></div>')


def page(d, all_items):
    mod, subj = d["mod"], d["subj"]
    acc, notes, mock = SUBJ.get(subj, ("#4da3ff", "", ""))
    steps = beats_text(mod)
    short = steps[-1] if steps else ""
    has_hi = bool(d["hi"]) and getattr(mod, "HINDI", None)
    steps_hi = beats_text(mod, hindi=True) if has_hi else []
    aud = {"NEET Biology": "NEET", "JEE Maths": "JEE Main"}.get(subj, "JEE Main & NEET")
    url = f"{SITE}/jee-neet-why/{d['slug']}/"
    desc = f"{d['q']} — {short} Watch the 1-minute {d['exam']} WHY? reel (English & Hindi) and read the step-by-step explanation."
    desc = re.sub(r"\s+", " ", desc)[:300]
    yt = yt_video("10 JEE & NEET WHY/", d["en"].name)
    thumb_abs = f"{SITE}/jee-neet-why/thumb/{d['num']}-{d['name']}.jpg"
    video_ld = {"@type": "VideoObject", "name": d["q"], "description": desc, "thumbnailUrl": [thumb_abs],
                "uploadDate": (yt[1].isoformat() if yt else first_date(d["en"])), "inLanguage": "en",
                "publisher": {"@type": "Organization", "name": "CBSEMock", "url": SITE}}
    if yt:
        video_ld["embedUrl"] = f"https://www.youtube.com/embed/{yt[0]}"
        video_ld["thumbnailUrl"].insert(0, f"https://i.ytimg.com/vi/{yt[0]}/hq720.jpg")
    else:
        video_ld["contentUrl"] = f"{SITE}/{d['en'].relative_to(ROOT)}"
    ld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "CBSEMock", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "JEE & NEET WHY?", "item": SITE + "/jee-neet-why/"},
            {"@type": "ListItem", "position": 3, "name": d["q"], "item": url}]},
        {"@context": "https://schema.org", **video_ld},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": d["q"], "acceptedAnswer": {"@type": "Answer", "text": " ".join(steps)}}]},
    ]
    more = [x for x in all_items if x["subj"] == subj and x["name"] != d["name"]][:6]
    if len(more) < 3:
        more += [x for x in all_items if x["subj"] != subj and x["name"] != d["name"]][:6 - len(more)]
    more_html = "".join(
        f'<a class="mc" href="../{x["slug"]}/"><img src="../thumb/{x["num"]}-{x["name"]}.jpg" alt="" loading="lazy" '
        f'width="120" height="213"><span><b>{E(x["q"])}</b><small>{E(x["subj"])} · {E(x["chapter"])}</small></span></a>'
        for x in more)
    tabs = ('<div class="tabs" role="tablist"><button class="on" data-t="en" role="tab">English</button>'
            '<button data-t="hi" role="tab" lang="hi">हिंदी</button></div>') if has_hi else ""
    hi_block = ""
    if has_hi:
        hi_block = (f'<details class="card" id="hi" lang="hi"><summary>हिंदी में समझें — {E(mod.HINDI["title"])}</summary><ol>'
                    + "".join(f"<li>{E(s)}</li>" for s in steps_hi) + "</ol></details>")
    links = []
    if notes:
        links.append(f'<a href="../../{notes}">📒 Class 12 {E(subj.split()[-1])} notes</a>')
    if mock:
        links.append(f'<a href="../../{mock}">📝 Class 12 {E(subj.split()[-1])} mock papers</a>')
    links.append('<a href="../">🎯 All JEE &amp; NEET WHY? reels</a>')
    if has_hi:
        links.append('<a href="../../jee-neet-why-hindi/" lang="hi">🇮🇳 हिंदी रील</a>')
    return TEMPLATE.format(
        title=E(d["q"]), desc=E(desc), url=url, acc=acc, exam=E(d["exam"]), subj=E(subj), chapter=E(d["chapter"]),
        aud=E(aud), short=E(short), steps="".join(f"<li>{E(s)}</li>" for s in steps), tabs=tabs,
        players=player(d, "en") + (player(d, "hi") if has_hi else ""), hi_block=hi_block, links="".join(links),
        more=more_html, ld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), og=thumb_abs)


def main():
    items = entries()
    keep = set()
    for d in items:
        dest = OUT / d["slug"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        new = page(d, items)
        if not dest.exists() or dest.read_text(encoding="utf-8") != new:
            dest.write_text(new, encoding="utf-8")
            print(f"[explainer] /jee-neet-why/{d['slug']}/")
        keep.add(d["slug"])
    for p in OUT.iterdir() if OUT.exists() else []:
        if p.is_dir() and p.name != "thumb" and p.name not in keep and (p / "index.html").exists():
            (p / "index.html").unlink()
            try:
                p.rmdir()
            except OSError:
                pass
    try:
        import favicon_tags
        for f in OUT.glob("*/index.html"):
            favicon_tags.add(f)
    except Exception:
        pass
    print(f"[explainer] {len(keep)} page(s)")
    return items


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {exam} WHY? Explained | CBSEMock</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title} | {exam} WHY?">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="video.other">
<meta property="og:image" content="{og}">
<meta name="theme-color" content="#0a1730">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@600;700&family=Inter:wght@400;500;600;700;800&family=Noto+Sans+Devanagari:wght@500;700&display=swap" rel="stylesheet">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2810600896966939" crossorigin="anonymous"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-G9HPDB24Y7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G9HPDB24Y7');</script>
<script type="application/ld+json">{ld}</script>
<style>
:root{{--ink:#0a1730;--ink2:#0f2347;--acc:{acc};--gold:#e8cc6a;--text:#eef2fb;--muted:#a9b8d6;--line:rgba(255,255,255,.14)}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--ink);color:var(--text);font-family:'Inter',system-ui,Arial,sans-serif;line-height:1.6;overflow-x:hidden}}
[lang=hi]{{font-family:'Noto Sans Devanagari','Inter',sans-serif}}
a{{color:inherit}}button{{font:inherit;color:inherit}}
.top{{padding:14px 16px}}.top-in{{max-width:980px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px}}
.brand{{font-weight:700;font-size:1.05rem;text-decoration:none;color:#fff}}.brand b{{color:var(--gold)}}
.back{{font-size:.82rem;text-decoration:none;border:1px solid rgba(255,255,255,.3);border-radius:20px;padding:5px 14px;white-space:nowrap}}
.hero{{background:radial-gradient(900px 420px at 50% -10%,#28509a 0%,rgba(40,80,154,0) 65%);padding:6px 16px 0}}
.wrap{{max-width:980px;margin:0 auto}}
.crumb{{font-size:.78rem;color:var(--muted);margin:0 0 10px}}.crumb a{{text-decoration:none}}.crumb a:hover{{color:#fff}}
.pills{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}}
.pill{{font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;border-radius:20px;padding:3px 11px;background:var(--acc);color:var(--ink2)}}
.pill.o{{background:transparent;color:var(--text);border:1px solid var(--line);text-transform:none;letter-spacing:0;font-weight:600}}
h1{{font-family:'Crimson Pro',Georgia,serif;font-size:clamp(1.7rem,5.4vw,2.6rem);line-height:1.12;margin:0 0 8px}}
.lead{{color:var(--muted);margin:0 0 18px;font-size:.95rem}}
.grid{{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:28px;align-items:start;padding-bottom:30px}}
.player{{position:sticky;top:12px}}
.tabs{{display:flex;gap:6px;margin-bottom:10px}}
.tabs button{{flex:1;border:1px solid var(--line);background:rgba(255,255,255,.05);border-radius:12px;padding:8px;font-weight:700;cursor:pointer;min-height:42px}}
.tabs button.on{{background:var(--acc);color:var(--ink2);border-color:var(--acc)}}
.pv{{display:none;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#101f3f;border:1px solid rgba(255,255,255,.2);box-shadow:0 22px 40px rgba(0,0,0,.45)}}
.pv.on{{display:block}}
.pv video,.pv iframe,.pv img{{width:100%;height:100%;display:block;object-fit:cover;border:0}}
.yt{{position:relative;display:block;width:100%;height:100%;padding:0;border:0;background:#000;cursor:pointer}}
.pl{{position:absolute;left:50%;top:50%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;background:rgba(10,23,48,.75);border:2px solid #fff;display:grid;place-items:center}}
.pl:before{{content:"";border-left:22px solid #fff;border-top:13px solid transparent;border-bottom:13px solid transparent;margin-left:6px}}
.card{{background:rgba(255,255,255,.045);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin-bottom:16px}}
.card h2{{font-family:'Crimson Pro',Georgia,serif;font-size:1.35rem;margin:0 0 8px}}
.answer{{border-color:var(--acc);background:linear-gradient(135deg,rgba(255,255,255,.07),rgba(255,255,255,.02))}}
.answer p{{margin:0;font-size:1.08rem;font-weight:600}}
ol{{margin:0;padding-left:22px}}li{{margin:6px 0}}
details summary{{cursor:pointer;font-weight:700;font-size:1.05rem;min-height:40px;display:flex;align-items:center}}
details ol{{margin-top:8px}}
.links{{display:flex;flex-wrap:wrap;gap:8px}}
.links a{{text-decoration:none;border:1px solid var(--line);border-radius:12px;padding:9px 13px;font-size:.88rem;font-weight:600;background:rgba(255,255,255,.04);min-height:42px;display:inline-flex;align-items:center}}
.links a:hover{{border-color:var(--acc)}}
.cta{{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}}
.cta a{{text-decoration:none;border-radius:12px;padding:10px 14px;font-weight:800;font-size:.88rem;min-height:44px;display:inline-flex;align-items:center}}
.cta .y{{background:#ff0033;color:#fff}}.cta .t{{background:#229ed9;color:#fff}}.cta .p{{background:#E60023;color:#fff}}
.more{{max-width:980px;margin:0 auto;padding:0 16px 46px}}
.more h2{{font-family:'Crimson Pro',Georgia,serif;font-size:1.5rem;margin:0 0 12px}}
.mrow{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}}
.mc{{display:flex;gap:12px;align-items:center;text-decoration:none;border:1px solid var(--line);border-radius:14px;padding:8px;background:rgba(255,255,255,.04)}}
.mc:hover{{border-color:var(--acc)}}
.mc img{{width:64px;height:114px;object-fit:cover;border-radius:10px;flex:none}}
.mc b{{display:block;font-size:.9rem;line-height:1.3}}.mc small{{color:var(--muted);font-size:.76rem}}
footer{{text-align:center;color:var(--muted);font-size:.8rem;padding:20px 16px 40px;border-top:1px solid var(--line)}}
@media(max-width:760px){{.grid{{grid-template-columns:1fr;gap:18px}}.player{{position:static;max-width:340px;margin:0 auto;width:100%}}}}
</style>
</head>
<body>
<header class="top"><div class="top-in"><a class="brand" href="/">CBSE<b>Mock</b></a><a class="back" href="../">← All WHY? reels</a></div></header>
<section class="hero"><div class="wrap">
<nav class="crumb"><a href="/">Home</a> › <a href="../">JEE &amp; NEET WHY?</a> › {subj}</nav>
<div class="pills"><span class="pill">{exam} WHY?</span><span class="pill o">{subj} · {chapter}</span><span class="pill o">For {aud}</span></div>
<h1>{title}</h1>
<p class="lead">Watch the 1-minute reel, then read the step-by-step explanation below.</p>
<div class="grid">
<div class="player">{tabs}{players}</div>
<div>
<div class="card answer"><h2>The short answer</h2><p>{short}</p></div>
<div class="card"><h2>Step by step</h2><ol>{steps}</ol></div>
{hi_block}
<div class="card"><h2>In the exam</h2><p style="margin:0 0 10px">Chapter: <b>{chapter}</b> · Relevant for <b>{aud}</b> (Class 11–12 NCERT).</p><div class="links">{links}</div></div>
<div class="card"><h2>Get one new WHY? every day</h2><div class="cta"><a class="y" href="https://www.youtube.com/@CBSEMOCK?sub_confirmation=1" rel="noopener" target="_blank">▶ Subscribe on YouTube</a><a class="t" href="https://t.me/cbsemockportal" rel="noopener" target="_blank">✈ Join Telegram</a><a class="p" href="https://www.pinterest.com/cbsemock_official/" rel="noopener" target="_blank">📌 Follow on Pinterest</a></div></div>
</div>
</div>
</div></section>
<section class="more"><h2>More WHY? reels</h2><div class="mrow">{more}</div></section>
<footer>© CBSEMock · Free CBSE, JEE &amp; NEET preparation · <a href="/">cbsemock.org.in</a></footer>
<script>
(function(){{
  var pv=[].slice.call(document.querySelectorAll('.pv'));
  function show(l){{pv.forEach(function(p){{var on=p.getAttribute('data-lang')===l;p.classList.toggle('on',on);if(!on){{var v=p.querySelector('video');if(v)v.pause();var f=p.querySelector('iframe');if(f)f.remove();}}}});
    [].forEach.call(document.querySelectorAll('.tabs button'),function(b){{b.classList.toggle('on',b.getAttribute('data-t')===l);}});}}
  show(location.hash==='#hi'&&document.querySelector('.pv[data-lang=hi]')?'hi':'en');
  [].forEach.call(document.querySelectorAll('.tabs button'),function(b){{b.addEventListener('click',function(){{show(b.getAttribute('data-t'));}});}});
  [].forEach.call(document.querySelectorAll('.yt'),function(b){{b.addEventListener('click',function(){{
    var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.getAttribute('data-id')+'?autoplay=1&rel=0&playsinline=1';
    f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=document.title;b.replaceWith(f);
    if(window.gtag)try{{gtag('event','explainer_play',{{reel:b.getAttribute('data-id')}});}}catch(e){{}}}});}});
  [].forEach.call(document.querySelectorAll('video'),function(v){{v.addEventListener('play',function(){{if(window.gtag)try{{gtag('event','explainer_play',{{page:location.pathname}});}}catch(e){{}}}},{{once:true}});}});
}})();
</script>
<script src="/share-fab.js" defer></script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
