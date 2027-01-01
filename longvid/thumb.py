#!/usr/bin/env python3
"""Thumbnails for CBSEMock long videos — one consistent series look, 1280×720 JPEG (< 2 MB, YouTube's limit).

    python3 longvid/thumb.py <spec id> [--out file.jpg]

Reads the spec's "thumb" block:
  {"class": "12", "subject": "Chemistry", "big": ["COORDINATION", "COMPOUNDS"], "tag": "IMPORTANT QUESTIONS",
   "stamp": "CBSE BOARD", "visual": "<svg …>", "theme": "chemistry"}
Style "bold" (the default for CBSEMock since 22 Dec 2026) reads instead:
  {"style": "bold", "pill": "Class 12 Chemistry", "title": ["Coordination", "Compounds"], "num": "5",
   "num_label": ["HIGH-YIELD", "QUESTIONS"], "badge": "3 Common Mistakes", "stamp": "CBSE BOARD",
   "molecule": {"center": "Co³⁺", "ligand": "NH₃"} (or "visual": "<svg …>"), "hook": "μ = 0 or 4.90?"}
Rules that keep it readable on a phone: at most 2 big lines of ≤ 13 characters, one tag line, one visual.
Optional "hook": a short question bubble over the visual (e.g. "μ = 4.90 BM?") — a curiosity hook for click-through.
No exam year anywhere (stamp says "CBSE BOARD"), so a video stays relevant in later years.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEMES = {  # subject accent colours (glow, pill)
    "chemistry": ("#19c3a6", "#0f8f7a"), "physics": ("#4d9bff", "#2563c9"), "maths": ("#a77bff", "#6d3fe0"),
    "biology": ("#4fd36b", "#239a3d"), "science": ("#19c3a6", "#0f8f7a"), "excel": ("#2fbf71", "#1e7b4f"),
    "accountancy": ("#ff9f43", "#d9731a"), "economics": ("#ffcc4d", "#c99400"), "computer science": ("#38bdf8", "#0e7bbf"),
    "default": ("#f2b544", "#c98a12"),
}

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;font-family:'Inter Display',Inter,sans-serif;background:#081627;position:relative}}
.glow{{position:absolute;inset:0;background:radial-gradient(760px 620px at 86% 46%,{g}55 0%,transparent 62%),radial-gradient(900px 500px at -10% 120%,#f2b54430 0%,transparent 60%),linear-gradient(160deg,#0b1f3a 0%,#060f1d 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:48px 48px;mask-image:linear-gradient(90deg,#000 0%,transparent 70%)}}
.vis{{position:absolute;right:-10px;top:50%;transform:translateY(-50%);width:560px;height:560px;filter:drop-shadow(0 0 40px {g}88)}}
.vis svg{{width:100%;height:100%}}
.left{{position:absolute;left:58px;top:58px;bottom:52px;width:760px;display:flex;flex-direction:column}}
.pill{{align-self:flex-start;background:{p};color:#fff;font:800 34px 'Inter Display';letter-spacing:.5px;padding:10px 24px;border-radius:14px;box-shadow:0 6px 0 #00000055}}
.big{{align-self:flex-start;margin-top:26px;color:#fff;font:900 {bs}px/0.98 'Inter Display';letter-spacing:-2px;text-shadow:0 6px 0 #000000aa,0 0 40px #00000088}}
.tag{{align-self:flex-start;margin-top:26px;background:#f2b544;color:#0b1a2e;font:900 50px 'Inter Display';letter-spacing:-.5px;padding:10px 26px 12px;border-radius:12px;transform:rotate(-1.5deg);box-shadow:0 8px 0 #8a5d0a}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:18px}}
.stamp{{border:4px solid #fff;color:#fff;font:900 34px 'Inter Display';padding:6px 18px;border-radius:10px;transform:rotate(-3deg)}}
.hook{{position:absolute;right:46px;top:44px;background:#fff;color:#0b1a2e;font:900 58px 'Inter Display';letter-spacing:-1px;padding:12px 28px 14px;border-radius:22px;transform:rotate(4deg);box-shadow:0 10px 0 #00000066,0 0 0 6px {g};z-index:3}}
.hook::after{{content:"";position:absolute;left:46px;bottom:-26px;border:16px solid transparent;border-top:18px solid #fff;border-left:22px solid #fff}}
.brand{{position:absolute;right:40px;bottom:32px;font:800 30px 'Inter Display';color:#fff;background:#0b1a2ecc;padding:8px 20px;border-radius:40px;border:2px solid #ffffff33}}
.brand i{{font-style:normal;color:#f2b544}}
</style></head><body>
<div class="glow"></div><div class="grid"></div>
<div class="vis">{visual}</div>
<div class="left">
 <div class="pill">{pill}</div>
 <div class="big">{big}</div>
 <div class="tag">{tag}</div>
 <div class="foot">{stamp}</div>
</div>
{hook}<div class="brand">{brand}</div>
<script>const b=document.querySelector('.big');let f=parseFloat(getComputedStyle(b).fontSize);b.style.display='inline-block';b.style.whiteSpace='nowrap';while(b.scrollWidth>{maxw}&&f>60){{f-=2;b.style.fontSize=f+'px'}}</script>
</body></html>"""


# ── "bold" style (owner's pick, 22 Dec 2026): big 3D subject title, a giant number on a red brush stroke, a warning
# badge for the mistakes, a glossy visual and one question bubble. Busy enough to compete in Indian board-exam search,
# but every word stays readable at phone size (≈ 246 px wide): no feature checklists, no generic slogans.
FONTS = HERE / "assets" / "fonts"


def _brush(w, h, seed, rough=10, n=26):
    """A clip-path polygon with ragged top and bottom edges, like a paint stroke (same every time for a seed)."""
    import random
    r = random.Random(seed)
    top = [(100 * i / n, r.uniform(0, rough)) for i in range(n + 1)]
    bot = [(100 * (n - i) / n, 100 - r.uniform(0, rough)) for i in range(n + 1)]
    ends = [(r.uniform(0, 2.5), 50)]
    pts = top + [(100 - r.uniform(0, 2.5), 50)] + bot + ends
    return "polygon(" + ",".join(f"{x:.1f}% {y:.1f}%" for x, y in pts) + ")"


def molecule(center="Co³⁺", ligand="NH₃"):
    """Glossy octahedral complex: metal ion in the middle, six ligands, faint octahedron faces."""
    P = {"t": (250, 62), "b": (250, 438), "ul": (88, 178), "ur": (412, 178), "ll": (88, 322), "lr": (412, 322)}
    faces = [("t", "ul", "ur"), ("t", "ll", "lr"), ("t", "ul", "ll"), ("t", "ur", "lr"),
             ("b", "ul", "ur"), ("b", "ll", "lr"), ("b", "ul", "ll"), ("b", "ur", "lr")]
    poly = "".join(f'<polygon points="{" ".join(f"{P[k][0]},{P[k][1]}" for k in f)}"/>' for f in faces)
    bonds = "".join(f'<line x1="250" y1="250" x2="{x}" y2="{y}"/>' for x, y in P.values())
    balls = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="url(#lg)"/><ellipse cx="{x - 9}" cy="{y - 11}" rx="10" ry="6" fill="#fff" opacity=".75"/>' for x, y in P.values())
    lab = {"t": (250, 16, "middle"), "b": (250, 494, "middle"), "ul": (56, 128, "end"), "ur": (444, 128, "start"),
           "ll": (56, 384, "end"), "lr": (444, 384, "start")}
    labels = "".join(f'<text x="{x}" y="{y}" text-anchor="{a}">{ligand}</text>' for x, y, a in lab.values())
    return f'''<svg viewBox="-60 -30 620 560" xmlns="http://www.w3.org/2000/svg"><defs>
<radialGradient id="lg" cx="35%" cy="30%"><stop offset="0" stop-color="#e8f7ff"/><stop offset=".35" stop-color="#36b6ff"/><stop offset="1" stop-color="#0a4fa8"/></radialGradient>
<radialGradient id="mg" cx="35%" cy="30%"><stop offset="0" stop-color="#e9d9ff"/><stop offset=".4" stop-color="#7b3df0"/><stop offset="1" stop-color="#2a0b6e"/></radialGradient>
<linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".5" stop-color="#f4f7fb"/><stop offset="1" stop-color="#8794a8"/></linearGradient></defs>
<g fill="#5fd0ff" fill-opacity=".07" stroke="#7fdcff" stroke-opacity=".55" stroke-width="2.5">{poly}</g>
<g stroke="url(#bd)" stroke-width="13" stroke-linecap="round">{bonds}</g>{balls}
<circle cx="250" cy="250" r="88" fill="url(#mg)"/><ellipse cx="222" cy="214" rx="34" ry="20" fill="#fff" opacity=".35"/>
<text x="250" y="272" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="62" fill="#fff" stroke="#1b0650" stroke-width="3" paint-order="stroke">{center}</text>
<g font-family="Poppins" font-weight="800" font-size="40" fill="#fff" stroke="#06101f" stroke-width="6" paint-order="stroke">{labels}</g></svg>'''


BOLD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PB;font-weight:900;font-style:italic;src:url('{fonts}/poppins-latin-900-italic.woff2')}}
@font-face{{font-family:PB;font-weight:800;font-style:italic;src:url('{fonts}/poppins-latin-800-italic.woff2')}}
@font-face{{font-family:PB;font-weight:900;font-style:normal;src:url('{fonts}/poppins-latin-900-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;position:relative;font-family:PB,'Inter Display',sans-serif;background:#040b1c}}
.bg{{position:absolute;inset:0;background:radial-gradient(520px 420px at 76% 46%,{g}66 0%,transparent 70%),radial-gradient(600px 380px at 10% 8%,#1f6bff40 0%,transparent 70%),radial-gradient(500px 300px at 0% 100%,#00b3ff2e 0%,transparent 70%),linear-gradient(160deg,#08183a 0%,#030814 100%)}}
.hex{{position:absolute;inset:0;opacity:.13;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='84' height='146'%3E%3Cpath d='M42 0l42 24v48L42 97 0 72V24zM42 97v49' fill='none' stroke='%2389d4ff' stroke-width='2'/%3E%3C/svg%3E");mask-image:radial-gradient(closest-side at 50% 50%,transparent 40%,#000 100%)}}
.logo{{position:absolute;left:30px;top:22px;font:900 italic 38px PB;color:#fff;letter-spacing:-1px;text-shadow:0 3px 0 #000a}}
.logo i{{color:#ffc928}}
.pill{{position:absolute;left:400px;top:16px;background:linear-gradient(#ffe45c,#ffc21a);color:#120c00;font:800 italic 40px PB;padding:4px 30px 6px;border-radius:40px;border:3px solid #8a6400;box-shadow:0 6px 0 #000a}}
.stamp{{position:absolute;right:24px;top:18px;background:linear-gradient(#e8262b,#a80d14);color:#fff;font:900 italic 40px PB;padding:10px 28px 12px;transform:rotate(-5deg);clip-path:{brush1};text-shadow:0 3px 0 #5a0006}}
.tbox{{position:absolute;left:26px;top:100px;max-width:{tw}px;padding:14px 30px 22px;border-radius:34px;border:4px solid #3fb8ff;box-shadow:0 0 26px #1e9bff,inset 0 0 30px #1e9bff55;background:#06122acc}}
.t{{display:inline-block;padding-right:.12em;font:900 italic {ts}px/1.02 PB;letter-spacing:-2px;white-space:nowrap;-webkit-text-stroke:5px #071430;paint-order:stroke fill;filter:drop-shadow(0 6px 0 #00000099) drop-shadow(0 0 18px #00000088)}}
.t1{{background:linear-gradient(#ffffff 30%,#c9d2de 60%,#8f9bab);-webkit-background-clip:text;color:transparent}}
.t2{{background:linear-gradient(#fff48a 10%,#ffc400 55%,#ff8a00);-webkit-background-clip:text;color:transparent}}
.band{{position:absolute;left:96px;top:{by}px;width:700px;height:176px;background:linear-gradient(#e52a2f,#9d0c12);clip-path:{brush2};transform:rotate(-4deg)}}
.num{{position:absolute;left:112px;top:{ny}px;display:flex;align-items:center;gap:16px;transform:rotate(-4deg)}}
.num b{{font:900 italic 214px/0.8 PB;background:linear-gradient(#fff58c 15%,#ffc400 60%,#ff8a00);-webkit-background-clip:text;color:transparent;-webkit-text-stroke:6px #3d0004;paint-order:stroke fill;filter:drop-shadow(0 8px 0 #00000099)}}
.num span{{display:flex;flex-direction:column;font:900 italic 64px/1 PB;letter-spacing:-1px;-webkit-text-stroke:4px #3d0004;paint-order:stroke fill;filter:drop-shadow(0 5px 0 #00000099)}}
.num span em{{font-style:italic;color:#fff}}.num span u{{text-decoration:none;color:#ffd21f}}
.badge{{position:absolute;left:150px;top:{gy}px;display:flex;align-items:center;gap:16px;padding:16px 34px 18px 24px;background:linear-gradient(#fff6c2,#ffd45a);clip-path:{brush3};transform:rotate(-2deg)}}
.badge svg{{width:96px;height:86px;flex:none}}
.badge span{{font:900 italic 52px/0.98 PB;color:#7a0d0d;letter-spacing:-1px}}
.vis{{position:absolute;right:24px;top:118px;width:480px;height:434px;filter:drop-shadow(0 0 30px {g}aa)}}
.vis svg{{width:100%;height:100%}}
.hook{{position:absolute;right:40px;top:{hy}px;background:#fff;color:#0a1630;font:900 56px 'Inter Display',PB;letter-spacing:-1px;padding:14px 32px 16px;border-radius:24px;transform:rotate(-3deg);box-shadow:0 10px 0 #000a,0 0 0 6px #ffc400}}
</style></head><body><div class="bg"></div><div class="hex"></div>
<div class="logo">CBSE<i>Mock</i></div><div class="pill">{pill}</div>{stamp}
<div class="tbox"><div class="t t1">{t1}</div><br><div class="t t2">{t2}</div></div>
<div class="band"></div><div class="num"><b>{num}</b><span>{numl}</span></div>
{badge}<div class="vis">{visual}</div>{hook}
<script>for(const el of document.querySelectorAll('.t')){{let f=parseFloat(getComputedStyle(el).fontSize);while(el.getBoundingClientRect().width>{tmax}&&f>60){{f-=2;el.style.fontSize=f+'px'}}}}</script>
</body></html>"""

WARN = ('<svg viewBox="0 0 100 90"><path d="M50 6L95 84H5z" fill="#fff" stroke="#d3131b" stroke-width="10" stroke-linejoin="round"/>'
        '<rect x="45" y="32" width="10" height="28" rx="4" fill="#d3131b"/><circle cx="50" cy="70" r="6" fill="#d3131b"/></svg>')


def build_bold(t):
    g, _ = THEMES.get(t.get("theme", "default"), THEMES["default"])
    t1, t2 = (t["title"] + [""])[:2]
    longest = max(len(t1), len(t2))
    ts = 124 if longest <= 11 else 112 if longest <= 13 else 98
    ts = t.get("title_size", ts)  # optional per-spec override for wide words
    nl = t.get("num_label", ["BOARD", "QUESTIONS"])
    numl = f"<em>{nl[0]}</em><u>{nl[1]}</u>" if len(nl) > 1 else f"<u>{nl[0]}</u>"
    bw = t.get("badge", "").rsplit(" ", 1)
    badge = f'<div class="badge">{WARN}<span>{"<br>".join(bw)}</span></div>' if t.get("badge") else ""
    stamp = f'<div class="stamp">{t["stamp"]}</div>' if t.get("stamp") else ""
    hook = f'<div class="hook">{t["hook"]}</div>' if t.get("hook") else ""
    mol = t.get("molecule")
    visual = molecule(**mol) if mol else t.get("visual", "")
    return BOLD.format(fonts=FONTS.as_uri(), g=g, pill=t.get("pill") or f"Class {t['class']} {t['subject']}", stamp=stamp,
                       t1=t1, t2=t2, ts=ts, tw=740, tmax=670, by=372, ny=376, gy=548, hy=592, num=t.get("num", "5"),
                       numl=numl, badge=badge, visual=visual, hook=hook,
                       brush1=_brush(1, 1, 1, 12), brush2=_brush(1, 1, 2, 14, 34), brush3=_brush(1, 1, 3, 9))


# ── "face" style (owner, 2 Jan 2027): the owner's photo blended in on the right, three text blocks only ──────────
# Comparison with the top YouTube videos (seo/youtube/compare/real10): 9 of 10 leading thumbnails show the teacher's
# face and use 2–4 huge words. Blocks: small class pill + logo, the 2-line chapter title, one red band with the number
# of questions and a Hindi punch line. The photo gets a subject-colour rim light and a glow, so it sits in the scene.
OWNER = HERE / "assets" / "owner_cutout.png"
DEVA = (HERE.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.woff2")
FACE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PB;font-weight:900;font-style:italic;src:url('{fonts}/poppins-latin-900-italic.woff2')}}
@font-face{{font-family:PB;font-weight:800;font-style:italic;src:url('{fonts}/poppins-latin-800-italic.woff2')}}
@font-face{{font-family:DV;font-weight:700;src:url('{deva}')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;position:relative;font-family:PB,DV,sans-serif;background:#040b1c}}
.bg{{position:absolute;inset:0;background:radial-gradient(560px 520px at 80% 52%,{g}88 0%,{g}22 45%,transparent 72%),radial-gradient(520px 360px at 8% 10%,#1f6bff3a 0%,transparent 70%),linear-gradient(160deg,#0a1b40 0%,#030814 100%)}}
.rays{{position:absolute;left:560px;top:-120px;width:900px;height:900px;opacity:.16;background:repeating-conic-gradient(from 0deg at 50% 50%,{g} 0deg 6deg,transparent 6deg 18deg);mask-image:radial-gradient(closest-side,#000 20%,transparent 75%)}}
.hex{{position:absolute;inset:0;opacity:.10;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='84' height='146'%3E%3Cpath d='M42 0l42 24v48L42 97 0 72V24zM42 97v49' fill='none' stroke='%2389d4ff' stroke-width='2'/%3E%3C/svg%3E")}}
.me{{position:absolute;right:-96px;bottom:-34px;height:770px;filter:drop-shadow(0 0 2px {g}) drop-shadow(0 0 22px {g}aa) drop-shadow(-18px 10px 30px #000c)}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:90px;background:linear-gradient(transparent,#030814cc)}}
.logo{{position:absolute;left:30px;top:22px;font:900 italic 38px PB;color:#fff;letter-spacing:-1px;text-shadow:0 3px 0 #000a}}
.logo i{{color:#ffc928}}
.pill{{position:absolute;left:290px;top:18px;background:linear-gradient(#ffe45c,#ffc21a);color:#120c00;font:800 italic 38px PB;padding:4px 28px 6px;border-radius:40px;border:3px solid #8a6400;box-shadow:0 6px 0 #000a}}
.tit{{position:absolute;left:28px;top:104px;width:700px}}
.t{{display:block;width:max-content;padding-right:.12em;font:900 italic {ts}px/1.0 PB;letter-spacing:-3px;white-space:nowrap;-webkit-text-stroke:6px #071430;paint-order:stroke fill;filter:drop-shadow(0 7px 0 #000000aa) drop-shadow(0 0 22px #000000aa)}}
.t1{{background:linear-gradient(#ffffff 30%,#d2dae6 62%,#93a0b2);-webkit-background-clip:text;color:transparent}}
.t2{{background:linear-gradient(#fff48a 10%,#ffc400 55%,#ff8a00);-webkit-background-clip:text;color:transparent}}
.band{{position:absolute;left:10px;top:{by}px;width:720px;height:196px;background:linear-gradient(#ee2b30,#9d0c12);clip-path:{brush2};transform:rotate(-3deg);box-shadow:0 0 0 4px #000}}
.num{{position:absolute;left:44px;top:{ny}px;display:flex;align-items:center;gap:18px;transform:rotate(-3deg)}}
.num b{{font:900 italic 200px/0.8 PB;background:linear-gradient(#fff58c 15%,#ffc400 60%,#ff8a00);-webkit-background-clip:text;color:transparent;-webkit-text-stroke:6px #3d0004;paint-order:stroke fill;filter:drop-shadow(0 8px 0 #00000099)}}
.num span{{display:flex;flex-direction:column;gap:4px}}
.num span em{{font:700 76px/1.05 DV;font-style:normal;color:#fff;-webkit-text-stroke:5px #3d0004;paint-order:stroke fill;filter:drop-shadow(0 5px 0 #00000099)}}
.num span u{{text-decoration:none;font:700 46px/1.1 DV;color:#ffd21f;-webkit-text-stroke:4px #3d0004;paint-order:stroke fill}}
</style></head><body><div class="bg"></div><div class="rays"></div><div class="hex"></div>
<img class="me" src="{owner}"><div class="fade"></div>
<div class="logo">CBSE<i>Mock</i></div><div class="pill">{pill}</div>
<div class="tit"><div class="t t1">{t1}</div><div class="t t2">{t2}</div></div>
<div class="band"></div><div class="num"><b>{num}</b><span><em>{hi1}</em>{hi2}</span></div>
<script>for(const el of document.querySelectorAll('.t')){{let f=parseFloat(getComputedStyle(el).fontSize);while(el.getBoundingClientRect().width>{tmax}&&f>60){{f-=2;el.style.fontSize=f+'px'}}}}</script>
</body></html>"""


def build_face(t):
    g, _ = THEMES.get(t.get("theme", "default"), THEMES["default"])
    t1, t2 = (t["title"] + [""])[:2]
    longest = max(len(t1), len(t2))
    ts = 138 if longest <= 9 else 122 if longest <= 11 else 106 if longest <= 13 else 94
    hi1 = t.get("punch") or "ज़रूरी सवाल"                      # Hindi punch line; must stay true to the video
    mis = t.get("badge", "")
    n_mis = "".join(c for c in mis if c.isdigit())
    hi2 = t.get("punch2") or (f"+ {n_mis} आम गलतियाँ" if n_mis else "")
    return FACE.format(fonts=FONTS.as_uri(), deva=DEVA.as_uri(), owner=OWNER.as_uri(), g=g,
                       pill=t.get("pill") or f"Class {t['class']} {t['subject']}", t1=t1, t2=t2, ts=ts, tmax=660,
                       by=430, ny=446, num=t.get("num", "5"), hi1=hi1, hi2=f"<u>{hi2}</u>" if hi2 else "",
                       brush2=_brush(1, 1, 2, 14, 34))


def build(spec):
    t = spec["thumb"]
    if t.get("style") in ("bold", "face") and OWNER.exists() and not t.get("no_face"):
        return build_face(t)               # owner's choice, 2 Jan 2027: every long video gets the face thumbnail
    if t.get("style") == "bold":
        return build_bold(t)
    g, p = THEMES.get(t.get("theme", "default"), THEMES["default"])
    big = "<br>".join(t["big"])
    longest = max(len(x) for x in t["big"])
    bs = 128 if longest <= 9 else 112 if longest <= 11 else 98 if longest <= 13 else 86
    pill = t.get("pill") or f"CLASS {t['class']} · {t['subject'].upper()}"
    stamp = f'<span class="stamp">{t["stamp"]}</span>' if t.get("stamp") else ""
    brand = t.get("brand", "cbse<i>mock</i>.org.in")
    hook = f'<div class="hook">{t["hook"]}</div>' if t.get("hook") else ""      # a question bubble over the visual
    return PAGE.format(maxw=t.get("max_width", 660), g=g, p=p, bs=bs, big=big, pill=pill, tag=t["tag"], stamp=stamp, visual=t.get("visual", ""), brand=brand, hook=hook)


def main():
    sid = sys.argv[1]
    spec = json.loads((HERE / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
    out = Path(sys.argv[sys.argv.index("--out") + 1]).resolve() if "--out" in sys.argv else HERE / "build" / sid / "thumb.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    page = out.with_suffix(".html")
    page.write_text(build(spec), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.goto(page.as_uri())
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out), type="jpeg", quality=90)
        b.close()
    print("[thumb]", out, f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
