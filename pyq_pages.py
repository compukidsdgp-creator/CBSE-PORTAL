"""PYQ Zone pages: /pyq/ hub + /pyq/<slug>/ per explainer PYQ (question, options, show-answer, 10-second shortcut,
trap, embedded YouTube Short in English / Hindi). A page appears once its English Short is public on YouTube
(owner's rule: no video copies in the repo — the page embeds YouTube).
    python3 pyq_pages.py
"""
import html
import json
import re
from datetime import datetime
from pathlib import Path

import pyq_series as PQ

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "pyq"
SITE = "https://cbsemock.org.in"
E = html.escape


def public_id(drive):
    try:
        up = json.loads((ROOT / "youtube" / "uploaded.json").read_text(encoding="utf-8"))
    except Exception:
        return None
    v = up.get(drive)
    if not v:
        return None
    try:
        if datetime.fromisoformat(v.get("publish_at", "2000-01-01T00:00+05:30")) > datetime.now(PQ.IST):
            return None
    except ValueError:
        pass
    return v["id"]


def plain(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = re.sub(r"\$([^$]+)\$", lambda m: m.group(1).replace("\\", "").replace("{", "").replace("}", ""), s)
    return html.unescape(s).strip()


def items():
    L, S = PQ.ledger(), PQ.specs()
    out = []
    for pid, s in S.items():
        if s["kind"] != "explainer" or f"{pid}/en" not in L:
            continue
        yid = public_id(L[f"{pid}/en"]["drive"])
        posted = L[f"{pid}/en"].get("fbig")          # the Facebook comment links here the moment the reel is posted
        if not yid and not posted:
            continue
        hid = public_id(L[f"{pid}/hi"]["drive"]) if f"{pid}/hi" in L else None
        poster = L[f"{pid}/en"].get("poster")
        hposter = L.get(f"{pid}/hi", {}).get("poster")
        if not yid and not (poster and (ROOT / poster).exists()):
            continue
        out.append({"pid": pid, "s": s, "yid": yid, "hid": hid, "slug": PQ.slug(pid), "date": posted or L[f"{pid}/en"].get("rendered", ""),
                    "img": f"https://i.ytimg.com/vi/{yid}/hq720.jpg" if yid else f"{SITE}/{poster}",
                    "himg": hposter if (hposter and (ROOT / hposter).exists()) else None})
    return sorted(out, key=lambda d: d["date"], reverse=True)


def player(vid, lang, label, alt):
    return (f'<div class="pv" data-lang="{lang}"><button class="yt" data-id="{vid}" aria-label="Play the {label} reel">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hq720.jpg" alt="{E(alt)} — {label}" loading="lazy" width="360" height="640"><span class="pl"></span></button></div>')


def still(path, lang, label, alt):
    """Before the Short is public on YouTube: the reel's poster (no play button)."""
    return (f'<div class="pv still" data-lang="{lang}"><img src="/{path}" alt="{E(alt)} — {label}" loading="lazy" width="360" height="640">'
            f'<span class="hint">Try it first — the answer shows when you tap “Show the answer”</span></div>')


def page(d, all_items):
    s, en = d["s"], d["s"]["lang"]["en"]
    hi = s["lang"].get("hi")
    q = plain(en["question"])
    title = f"{s['badge'].title().replace('Jee', 'JEE').replace('Neet', 'NEET')} PYQ — {s.get('chapter', '')}"
    url = f"{SITE}/pyq/{d['slug']}/"
    ans = "ABCD"[s["answer"]]
    desc = f"{title}: {q[:150]} Answer ({ans}) with a 10-second shortcut, the common trap, and a 1-minute video in English and Hindi."
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "CBSEMock", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "PYQ Zone", "item": SITE + "/pyq/"},
              {"@type": "ListItem", "position": 3, "name": title, "item": url}]},
          *([] if not d["yid"] else [{"@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": desc,
           "thumbnailUrl": [f"https://i.ytimg.com/vi/{d['yid']}/hq720.jpg"], "uploadDate": d["date"] or datetime.now(PQ.IST).date().isoformat(),
           "embedUrl": f"https://www.youtube.com/embed/{d['yid']}", "publisher": {"@type": "Organization", "name": "CBSEMock", "url": SITE}}]),
          {"@context": "https://schema.org", "@type": "Quiz", "name": title, "about": s.get("chapter", ""), "hasPart": [{
              "@type": "Question", "eduQuestionType": "Multiple choice", "text": q,
              "acceptedAnswer": {"@type": "Answer", "text": f"({ans}) " + plain(en["options"][s["answer"]])},
              "suggestedAnswer": [{"@type": "Answer", "text": f"({'ABCD'[i]}) " + plain(o)} for i, o in enumerate(en["options"]) if i != s["answer"]]}]}]
    opts = "".join(f'<li data-i="{i}"><b>{"ABCD"[i]}</b><span>{o}</span></li>' for i, o in enumerate(en["options"]))
    steps = "".join(f"<li>{x}</li>" for x in en["steps"])
    trap = f'<div class="card trap"><h2>❌ The trap: option {"ABCD"[s["trap"]]}</h2><p>{en.get("trap_note", "")}</p></div>' if en.get("trap_note") else ""
    hi_block = ""
    if hi:
        hi_block = (f'<details class="card" lang="hi"><summary>हिंदी में देखें</summary><p>{hi["question"]}</p><ol>'
                    + "".join(f"<li>{x}</li>" for x in hi["steps"]) + "</ol></details>")
    en_p = player(d["yid"], "en", "English", title) if d["yid"] else still(d["img"].replace(SITE + "/", ""), "en", "English", title)
    hi_p = player(d["hid"], "hi", "हिंदी", title) if d["hid"] else (still(d["himg"], "hi", "हिंदी", title) if (d["himg"] and not d["yid"]) else "")
    tabs = ('<div class="tabs"><button class="on" data-t="en">English</button><button data-t="hi" lang="hi">हिंदी</button></div>' if hi_p else "")
    more = [x for x in all_items if x["pid"] != d["pid"] and x["s"].get("subject") == s.get("subject")][:6]
    more += [x for x in all_items if x["pid"] != d["pid"] and x not in more][:6 - len(more)]
    more_html = "".join(f'<a class="mc" href="../{x["slug"]}/"><img src="{x["img"].replace("hq720", "mqdefault")}" alt="" loading="lazy" width="120" height="68">'
                        f'<span><b>{E(x["s"]["badge"])}</b><small>{E(x["s"].get("subject", ""))} · {E(x["s"].get("chapter", ""))}</small></span></a>' for x in more)
    return TEMPLATE.format(title=E(title), desc=E(desc), url=url, ld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
                           og=d["img"], badge=E(s["badge"]), subj=E(s.get("subject", "")),
                           chapter=E(s.get("chapter", "")), exam=E(s.get("exam", "JEE")), question=en["question"], opts=opts, ans=s["answer"],
                           ansl=ans, steps=steps, trap=trap, hi_block=hi_block, tabs=tabs,
                           players=en_p + hi_p,
                           more=more_html)


def hub(all_items):
    subs = sorted({d["s"].get("subject", "") for d in all_items})
    chips = '<button class="on" data-f="all">All</button>' + "".join(f'<button data-f="{E(x)}">{E(x)}</button>' for x in subs)
    cards = "".join(f'<a class="hc" data-s="{E(d["s"].get("subject", ""))}" href="{d["slug"]}/"><img src="{d["img"]}" alt="" loading="lazy" width="270" height="480">'
                    f'<span><small>{E(d["s"]["badge"])}</small><b>{E(plain(d["s"]["lang"]["en"]["question"])[:110])}</b><i>{E(d["s"].get("subject", ""))} · {E(d["s"].get("chapter", ""))}</i></span></a>'
                    for d in all_items) or '<p class="empty">The first PYQ reels are on their way — a new one every day.</p>'
    return HUB.format(chips=chips, cards=cards, n=len(all_items))


def main():
    its = items()
    OUT.mkdir(exist_ok=True)
    keep = set()
    for d in its:
        f = OUT / d["slug"] / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        new = page(d, its)
        if not f.exists() or f.read_text(encoding="utf-8") != new:
            f.write_text(new, encoding="utf-8"); print(f"[pyq] /pyq/{d['slug']}/")
        keep.add(d["slug"])
    (OUT / "index.html").write_text(hub(its), encoding="utf-8")
    try:
        import favicon_tags
        for f in [OUT / "index.html", *OUT.glob("*/index.html")]:
            favicon_tags.add(f)
    except Exception:
        pass
    print(f"[pyq] {len(keep)} PYQ page(s) + hub")


HEAD = """<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@600;700&family=Inter:wght@400;500;600;700;800&family=Noto+Sans+Devanagari:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.11/katex.min.css">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.11/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.11/contrib/auto-render.min.js" onload="renderMathInElement(document.body,{{delimiters:[{{left:'$',right:'$',display:false}}],throwOnError:false}})"></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2810600896966939" crossorigin="anonymous"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-G9HPDB24Y7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G9HPDB24Y7');</script>
<meta name="theme-color" content="#0a1730">"""
CSS = """:root{{--ink:#0a1730;--ink2:#0f2347;--acc:#ffd36b;--text:#eef2fb;--muted:#a9b8d6;--line:rgba(255,255,255,.14);--ok:#3ddc97;--bad:#ff6b6b}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--ink);color:var(--text);font-family:'Inter',system-ui,Arial,sans-serif;line-height:1.6;overflow-x:hidden}}
[lang=hi]{{font-family:'Noto Sans Devanagari','Inter',sans-serif}}a{{color:inherit}}button{{font:inherit;color:inherit}}
.top{{padding:14px 16px}}.top-in{{max-width:980px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px}}
.brand{{font-weight:700;font-size:1.05rem;text-decoration:none;color:#fff}}.brand b{{color:var(--acc)}}
.back{{font-size:.82rem;text-decoration:none;border:1px solid rgba(255,255,255,.3);border-radius:20px;padding:5px 14px;white-space:nowrap}}
.hero{{background:radial-gradient(900px 420px at 50% -10%,#28509a 0%,rgba(40,80,154,0) 65%);padding:6px 16px 0}}.wrap{{max-width:980px;margin:0 auto}}
.crumb{{font-size:.78rem;color:var(--muted);margin:0 0 10px}}.crumb a{{text-decoration:none}}
.pills{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}}.pill{{font-size:.72rem;font-weight:800;letter-spacing:.05em;border-radius:20px;padding:3px 11px;background:var(--acc);color:#1b1300}}
.pill.o{{background:transparent;color:var(--text);border:1px solid var(--line);font-weight:600}}
h1{{font-family:'Crimson Pro',Georgia,serif;font-size:clamp(1.6rem,5vw,2.4rem);line-height:1.15;margin:0 0 14px}}
.card{{background:rgba(255,255,255,.045);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin-bottom:16px}}
.card h2{{font-family:'Crimson Pro',Georgia,serif;font-size:1.3rem;margin:0 0 8px}}
.q{{font-size:1.08rem;font-weight:600}}
ol.opts{{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:8px}}
ol.opts li{{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:rgba(255,255,255,.03);min-height:48px}}
ol.opts b{{flex:none;width:32px;height:32px;border-radius:9px;display:grid;place-items:center;background:rgba(255,255,255,.12)}}
.shown ol.opts li.ok{{border-color:var(--ok);background:rgba(61,220,151,.14)}}.shown ol.opts li.ok b{{background:var(--ok);color:#06210f}}
.reveal{{margin-top:12px;background:var(--acc);color:#1b1300;border:0;border-radius:12px;padding:12px 18px;font-weight:800;cursor:pointer;min-height:46px}}
.after{{display:none}}.shown .after{{display:block}}.shown .reveal{{display:none}}
.trap{{border-color:rgba(255,107,107,.6)}}.trap h2{{color:#ffb3bd}}
ol{{padding-left:22px}}li{{margin:6px 0}}
.grid{{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:28px;align-items:start;padding-bottom:30px}}
.player{{position:sticky;top:12px}}.tabs{{display:flex;gap:6px;margin-bottom:10px}}
.tabs button{{flex:1;border:1px solid var(--line);background:rgba(255,255,255,.05);border-radius:12px;padding:8px;font-weight:700;cursor:pointer;min-height:42px}}
.tabs button.on{{background:var(--acc);color:#1b1300;border-color:var(--acc)}}
.pv{{display:none;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#101f3f;border:1px solid rgba(255,255,255,.2)}}.pv.on{{display:block}}
.pv iframe,.pv img{{width:100%;height:100%;display:block;object-fit:cover;border:0}}
.pv.still{{position:relative}}.pv.still img{{filter:blur(16px);transform:scale(1.08);transition:filter .4s}}.rev .pv.still img{{filter:none;transform:none}}
.pv.still .hint{{position:absolute;left:12px;right:12px;top:50%;transform:translateY(-50%);text-align:center;font-weight:700;background:rgba(10,23,48,.78);border:1px solid var(--line);border-radius:14px;padding:12px}}.rev .pv.still .hint{{display:none}}
.yt{{position:relative;display:block;width:100%;height:100%;padding:0;border:0;background:#000;cursor:pointer}}
.pl{{position:absolute;left:50%;top:50%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;background:rgba(10,23,48,.75);border:2px solid #fff;display:grid;place-items:center}}
.pl:before{{content:"";border-left:22px solid #fff;border-top:13px solid transparent;border-bottom:13px solid transparent;margin-left:6px}}
details summary{{cursor:pointer;font-weight:700;min-height:40px;display:flex;align-items:center}}
.cta{{display:flex;gap:10px;flex-wrap:wrap}}.cta a{{text-decoration:none;border-radius:12px;padding:10px 14px;font-weight:800;font-size:.88rem;min-height:44px;display:inline-flex;align-items:center}}
.cta .y{{background:#ff0033;color:#fff}}.cta .t{{background:#229ed9;color:#fff}}.cta .p{{background:#E60023;color:#fff}}
.more{{max-width:980px;margin:0 auto;padding:0 16px 46px}}.more h2{{font-family:'Crimson Pro',Georgia,serif;font-size:1.5rem;margin:0 0 12px}}
.mrow{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}}
.mc{{display:flex;gap:12px;align-items:center;text-decoration:none;border:1px solid var(--line);border-radius:14px;padding:8px;background:rgba(255,255,255,.04)}}
.mc img{{width:96px;height:54px;object-fit:cover;border-radius:8px;flex:none}}.mc b{{display:block;font-size:.85rem}}.mc small{{color:var(--muted);font-size:.76rem}}
footer{{text-align:center;color:var(--muted);font-size:.8rem;padding:20px 16px 40px;border-top:1px solid var(--line)}}
@media(max-width:760px){{.grid{{grid-template-columns:1fr;gap:18px}}.player{{position:static;max-width:340px;margin:0 auto;width:100%}}}}"""
JS = """<script>
(function(){{var pv=[].slice.call(document.querySelectorAll('.pv'));
function show(l){{pv.forEach(function(p){{var on=p.getAttribute('data-lang')===l;p.classList.toggle('on',on);if(!on){{var f=p.querySelector('iframe');if(f)f.remove();}}}});
[].forEach.call(document.querySelectorAll('.tabs button'),function(b){{b.classList.toggle('on',b.getAttribute('data-t')===l);}});}}
if(pv.length)show(location.hash==='#hi'&&document.querySelector('.pv[data-lang=hi]')?'hi':'en');
[].forEach.call(document.querySelectorAll('.tabs button'),function(b){{b.addEventListener('click',function(){{show(b.getAttribute('data-t'));}});}});
[].forEach.call(document.querySelectorAll('.yt'),function(b){{b.addEventListener('click',function(){{var f=document.createElement('iframe');
f.src='https://www.youtube-nocookie.com/embed/'+b.getAttribute('data-id')+'?autoplay=1&rel=0&playsinline=1';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=document.title;b.replaceWith(f);
if(window.gtag)try{{gtag('event','pyq_play',{{v:b.getAttribute('data-id')}});}}catch(e){{}}}});}});
var r=document.querySelector('.reveal');if(r)r.addEventListener('click',function(){{var c=document.getElementById('qcard');c.classList.add('shown');document.body.classList.add('rev');
var li=c.querySelector('li[data-i="'+c.getAttribute('data-a')+'"]');if(li)li.classList.add('ok');if(window.gtag)try{{gtag('event','pyq_reveal',{{p:location.pathname}});}}catch(e){{}}}});
[].forEach.call(document.querySelectorAll('.chips button'),function(b){{b.addEventListener('click',function(){{var f=b.getAttribute('data-f');
[].forEach.call(document.querySelectorAll('.chips button'),function(x){{x.classList.toggle('on',x===b);}});
[].forEach.call(document.querySelectorAll('.hc'),function(c){{c.style.display=(f==='all'||c.getAttribute('data-s')===f)?'':'none';}});}});}});
}})();
</script><script src="/share-fab.js" defer></script>"""
TEMPLATE = ("<!doctype html><html lang=\"en\"><head>" + HEAD + """
<title>{title} | Solution in 10 seconds | CBSEMock</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:type" content="video.other">
<script type="application/ld+json">{ld}</script><style>""" + CSS + """</style></head><body>
<header class="top"><div class="top-in"><a class="brand" href="/">CBSE<b>Mock</b></a><a class="back" href="../">← PYQ Zone</a></div></header>
<section class="hero"><div class="wrap"><nav class="crumb"><a href="/">Home</a> › <a href="../">PYQ Zone</a> › {subj}</nav>
<div class="pills"><span class="pill">PYQ · {badge}</span><span class="pill o">{subj} · {chapter}</span></div>
<h1>{title}</h1>
<div class="grid"><div class="player">{tabs}{players}</div><div>
<div class="card" id="qcard" data-a="{ans}"><h2>The question</h2><div class="q">{question}</div><ol class="opts">{opts}</ol>
<button class="reveal" type="button">Show the answer</button>
<div class="after"><p style="margin:14px 0 0;font-weight:700">✅ Answer: option {ansl}</p></div></div>
<div class="card"><h2>⚡ The 10-second shortcut</h2><ol>{steps}</ol></div>{trap}{hi_block}
<div class="card"><h2>A new PYQ every day</h2><div class="cta"><a class="y" href="https://www.youtube.com/@CBSEMOCK?sub_confirmation=1" rel="noopener" target="_blank">▶ Subscribe on YouTube</a><a class="t" href="https://t.me/cbsemockportal" rel="noopener" target="_blank">✈ Join Telegram</a><a class="p" href="https://www.pinterest.com/cbsemock_official/" rel="noopener" target="_blank">📌 Follow on Pinterest</a></div></div>
</div></div></div></section>
<a href="/test-centre/?ref=pyq" style="display:flex;align-items:center;gap:14px;text-decoration:none;color:#fff;background:linear-gradient(145deg,#12336f,#0a1838);border:1px solid rgba(255,255,255,.3);border-radius:16px;padding:16px 18px;margin:22px 0;box-shadow:0 6px 0 #06102a"><span style="font-size:2rem">🎯</span><span style="flex:1"><b style="display:block;color:#ffd24a;font-size:1.08rem">Now attempt a full mock on the real exam screen</b><span style="font-size:.86rem;opacity:.92">JEE &amp; NEET Test Centre — timer, palette, on-screen keypad, instant scorecard. Free, no login.</span></span><span style="font-weight:800;white-space:nowrap">Start →</span></a>
<section class="more"><h2>More PYQs</h2><div class="mrow">{more}</div></section>
<footer>© CBSEMock · Free CBSE, JEE &amp; NEET preparation · <a href="/">cbsemock.org.in</a></footer>""" + JS + "</body></html>")
HUB = ("<!doctype html><html lang=\"en\"><head>" + HEAD + """
<title>PYQ Zone — JEE Main &amp; NEET Previous Year Questions with 10-second tricks | CBSEMock</title>
<meta name="description" content="Real JEE Main and NEET previous-year questions (PYQs), each with the answer, a 10-second shortcut, the common trap and a 1-minute 3D video in English and Hindi. A new PYQ every day.">
<link rel="canonical" href="https://cbsemock.org.in/pyq/"><style>""" + CSS + """
.chips{{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 18px}}.chips button{{border:1px solid var(--line);background:rgba(255,255,255,.05);border-radius:999px;padding:7px 14px;font-weight:700;cursor:pointer;min-height:40px}}
.chips button.on{{background:var(--acc);color:#1b1300;border-color:var(--acc)}}
.hgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;padding-bottom:40px}}
.hc{{display:flex;flex-direction:column;text-decoration:none;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:rgba(255,255,255,.04)}}
.hc img{{width:100%;aspect-ratio:9/16;object-fit:cover;max-height:300px}}.hc span{{padding:10px 12px;display:flex;flex-direction:column;gap:4px}}
.hc small{{color:var(--acc);font-weight:800;font-size:.7rem;letter-spacing:.04em}}.hc b{{font-size:.9rem;line-height:1.35}}.hc i{{font-style:normal;color:var(--muted);font-size:.78rem}}
.empty{{color:var(--muted)}}</style></head><body>
<header class="top"><div class="top-in"><a class="brand" href="/">CBSE<b>Mock</b></a><a class="back" href="/">← Home</a></div></header>
<section class="hero"><div class="wrap"><div class="pills"><span class="pill">PYQ ZONE</span><span class="pill o">{n} PYQs · a new one every day</span></div>
<h1>JEE Main &amp; NEET PYQs — solved in 10 seconds</h1>
<p style="color:var(--muted);margin:0 0 6px">Real previous-year questions with the answer, the shortcut and the trap most students fall for — each with a 1-minute 3D video in English and हिंदी.</p>
<a href="/test-centre/?ref=pyqhub" style="display:flex;align-items:center;gap:14px;text-decoration:none;color:#fff;background:linear-gradient(145deg,#12336f,#0a1838);border:1px solid rgba(255,255,255,.3);border-radius:16px;padding:16px 18px;margin:22px 0;box-shadow:0 6px 0 #06102a"><span style="font-size:2rem">🎯</span><span style="flex:1"><b style="display:block;color:#ffd24a;font-size:1.08rem">Now attempt a full mock on the real exam screen</b><span style="font-size:.86rem;opacity:.92">JEE &amp; NEET Test Centre — timer, palette, on-screen keypad, instant scorecard. Free, no login.</span></span><span style="font-weight:800;white-space:nowrap">Start →</span></a>
<div class="chips">{chips}</div><div class="hgrid">{cards}</div></div></section>
<footer>© CBSEMock · Free CBSE, JEE &amp; NEET preparation · <a href="/">cbsemock.org.in</a></footer>""" + JS + "</body></html>")

if __name__ == "__main__":
    main()
