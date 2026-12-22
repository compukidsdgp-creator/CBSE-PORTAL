#!/usr/bin/env python3
"""Builds the Virtual Labs index pages (virtual-labs/index.html and one per subject) from the lab files themselves.

    python3 labs_index.py          rewrite the 7 index pages (idempotent)

Each page keeps its own <head> (title, meta, structured data), ads, share buttons and FAQ; only the body content between
<!-- VLX:START --> and <!-- VLX:END --> is generated. Titles come from lab_registry, descriptions from each lab's
meta description, "Rebuilt" from the lab standard meta. The deploy workflow runs this on the build copy, so a lab that
goes live appears as rebuilt on the index the same day.
"""
import html
import json
import re
from pathlib import Path

import lab_registry as LR

ROOT = Path(__file__).resolve().parent
VL = ROOT / "virtual-labs"
SITE = "https://cbsemock.org.in/"

SUBJ = {
    "physics": dict(name="Physics", accent="#3b7ddd", soft="#e3eefc", blurb="Circuits, magnets, lenses, mirrors and the pendulum — on a real-looking bench where you take every reading yourself."),
    "chemistry": dict(name="Chemistry", accent="#0f9b86", soft="#ddf4f0", blurb="Indicators, pH, reactions, titration and organic tests — mix, observe, record and explain like the practical exam."),
    "biology": dict(name="Biology", accent="#3f9a3c", soft="#e4f3e2", blurb="Slides under a working microscope, osmosis, photosynthesis, respiration, mitosis and ecology fieldwork."),
    "mathematics": dict(name="Mathematics", accent="#c97a0e", soft="#fbefdc", blurb="Graph paper, paper cutting, the clinometer and dice — the lab activities for your maths practical file."),
    "computer-science": dict(name="Computer Science", accent="#6a4fd6", soft="#ece8fb", blurb="Real Python and real SQL running in the browser — files, stacks, queries and joins for the CS practical."),
    "ai-ml": dict(name="AI & Machine Learning", accent="#cf4778", soft="#fbe5ee", blurb="Train, test and audit real models in the browser — from problem scoping to neural networks and NLP."),
}

TOPICS = {
    "physics": [("Electricity", r"ohm|series|parallel|resistor|power and energy|heating"),
                ("Magnetism and induction", r"magnet|induction|generator|motor"),
                ("Light", r"lens|mirror|reflection|refraction|prism|eye|dispersion|internal"),
                ("Motion and matter", r"pendulum|speed|newton|friction|fall|work|mechanical|archimedes|density|pressure"),
                ("Sound and waves", r"sound|resonance|wave|doppler"),
                ("Heat", r"heat|thermal|latent")],
    "chemistry": [("Acids, bases and salts", r"acid|base|ph |ph of|neutral|salt|indicator"),
                  ("Separating mixtures", r"filtration|evaporation|distillation|chromatography|sublimation|solubility"),
                  ("Chemical reactions", r"reaction|displacement|precipitat|conservation|balancing|rate of|catalyst|redox|enthalpy|equilibrium|electroly|electroplat|gas tests|flame|metals with"),
                  ("Carbon compounds", r"ester|soap|organic|saturated|carbon|functional"),
                  ("Atoms and bonding", r"atomic|electronic|periodic|ionic|covalent"),
                  ("Water and everyday chemistry", r"hard|conductivity|food")],
    "biology": [("Cells and the microscope", r"microscope|cell|onion|cheek|tissue|mitosis|meiosis|plasmolysis|osmosis"),
                ("Plants", r"stomata|transpiration|photosynthesis|pigment|seed|root|xylem|pollen|flower"),
                ("Life processes", r"respiration|ferment|enzyme|amylase|catalase|food test|heart|breathing|pulse|reflex|nephron"),
                ("Genetics and DNA", r"dna|monohybrid|karyotype"),
                ("Ecology", r"quadrat|water from|biodiversity|food web")],
    "mathematics": [("Algebra", r"linear function|quadratic|pair of|progression"),
                    ("Coordinate geometry", r"distance|section|vector"),
                    ("Geometry", r"triangle|pythag|circle|tangent"),
                    ("Mensuration", r"cylinder|cone"),
                    ("Trigonometry", r"trigonometr|height"),
                    ("Statistics and probability", r"mean|probab|ogive|cumulative"),
                    ("Calculus and matrices", r"matri|integra|differen|area under")],
    "ai-ml": [("Project cycle", r"scoping|4ws|project cycle|acquisition"),
              ("Working with data", r"data|dataset|preprocess|feature"),
              ("Building models", r"classif|k-nearest|k-nn|decision tree|regression|neural|supervised|reinforcement|cluster|vision"),
              ("Testing models", r"accuracy|confusion|precision|train|overfit|monitor"),
              ("Language (NLP)", r"language|nlp|sentiment"),
              ("Responsible AI", r"ethic|bias|responsible")],
}
CS_RANGES = [(1, 7, "Computer systems"), (8, 12, "Logic and number systems"), (13, 16, "Problem solving"),
             (17, 39, "Python programming"), (40, 45, "Society, law and ethics"), (46, 55, "Functions, files and stacks"),
             (56, 66, "Computer networks"), (67, 78, "Databases and SQL")]


def topic_of(subject, lab):
    if subject == "computer-science":
        m = re.search(r"lab-(\d+)", lab["file"])
        n = int(m.group(1)) if m else 0
        return next((t for a, b, t in CS_RANGES if a <= n <= b), "More labs")
    t = lab["title"].lower()
    for name, rx in TOPICS.get(subject, []):
        if re.search(rx, t):
            return name
    return "More labs"


def describe(text):
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    d = html.unescape(m.group(1)) if m else ""
    d = re.sub(r"\s*(in this|for CBSE)[^.]*(virtual lab|students)[^.]*\.?\s*$", ".", d, flags=re.I)
    d = re.sub(r"^Explore this interactive .*? virtual lab for CBSE students\.\s*", "", d, flags=re.I)
    if d and d[0].islower():
        d = d[0].upper() + d[1:]
    if len(d) > 150:
        d = d[:150].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"
    return d


def collect():
    out = {k: [] for k in SUBJ}
    for lab in LR.labs():
        k = lab["subject_key"]
        f = ROOT / lab["file"]
        if not f.exists():          # a new lab (labs_content/new_labs.json) that is not published yet
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        title = html.unescape(lab["title"])
        if not title[1:2].isupper():
            title = title[:1].upper() + title[1:]
        out[k].append(dict(href=f.name, title=title, desc=describe(text), topic=topic_of(k, lab),
                           rebuilt=LR.STANDARD_META in text, subject=k))
    for k in out:
        order = [t for t, _ in TOPICS.get(k, [])] + [t for _, _, t in CS_RANGES] + ["More labs"]
        out[k].sort(key=lambda x: (order.index(x["topic"]) if x["topic"] in order else 99, not x["rebuilt"], x["href"]))
    return out


E = html.escape

WA = "917001186689"          # owner's WhatsApp for opt-in updates (promote/whatsapp/config.json)


def wa_box(page):
    import urllib.parse as U
    st = f"https://wa.me/{WA}?text=" + U.quote("Hi CBSEMock! Please send me new virtual labs and practical tips on WhatsApp. I am in Class: ")
    te = f"https://wa.me/{WA}?text=" + U.quote("Hi CBSEMock! I am a teacher. Please send me the new virtual labs for my students. School / city: ")
    ev = lambda who: f"if(window.gtag)gtag('event','wa_optin',{{who:'{who}',page:'{page}'}})"
    return (f'<div class="vlx-wa"><div><b>Get new labs on WhatsApp</b><span>New labs are added every week before the practicals. Send us one message and we will tell you when one is ready. Reply STOP any time. Or <a href="https://whatsapp.com/channel/0029Vb9ZtCe11ulGrCTN9t3i" target="_blank" rel="noopener" style="color:#12773c;font-weight:700">follow our WhatsApp Channel</a>.</span></div>'
            f'<div class="vlx-wab"><a class="g" href="{st}" target="_blank" rel="noopener" onclick="{ev("student")}">I\'m a student</a>'
            f'<a class="o" href="{te}" target="_blank" rel="noopener" onclick="{ev("teacher")}">I\'m a teacher</a></div></div>')

# ── one apparatus drawing per subject (inline SVG, drawn to read at small sizes) ──
SVG = {
"physics": """<svg viewBox="0 0 420 220" role="img" aria-label="Optical bench with a candle, a convex lens and a screen showing a sharp inverted flame"><title>Optical bench</title>
<g stroke="#9fc1ef" stroke-width="1.6" fill="none"><path d="M20 176h380"/><path d="M20 186h380" stroke-opacity=".5"/></g>
<g fill="#9fc1ef" font-size="9" font-family="Inter,Arial">""" + "".join(f'<path d="M{20+i*19} 176v{8 if i%5 else 14}" stroke="#9fc1ef"/>' for i in range(21)) + """</g>
<rect x="58" y="118" width="16" height="44" rx="2" fill="#f4efe1"/><path d="M66 118v-6" stroke="#333" stroke-width="2"/>
<path class="vlx-flame" d="M66 88c-8 10-8 18 0 24 8-6 8-14 0-24z" fill="#ffb02e"/><path class="vlx-flame" d="M66 98c-4 6-4 10 0 13 4-3 4-7 0-13z" fill="#fff3c4"/>
<path d="M66 162v14M196 162v14M330 162v14" stroke="#9fc1ef" stroke-width="3"/>
<ellipse cx="196" cy="112" rx="9" ry="44" fill="#bfe0ff" fill-opacity=".35" stroke="#d6ecff" stroke-width="2"/>
<g stroke="#ffd36b" stroke-width="1.3" stroke-opacity=".85" fill="none"><path d="M66 100L196 70L330 140"/><path d="M66 100L196 112L330 140"/><path d="M66 100L196 154L330 140" /></g>
<rect x="326" y="72" width="8" height="92" fill="#e9eef6"/><path d="M330 140c5-8 5-14 0-22-5 8-5 14 0 22z" fill="#ffb02e" class="vlx-img"/>
<text x="196" y="206" fill="#cfe0f7" font-size="12" font-family="Inter,Arial" text-anchor="middle" style="white-space:pre">u = 30.0 cm  ·  v = 60.0 cm  ·  f = 20.0 cm</text></svg>""",
"chemistry": """<svg viewBox="0 0 420 220" role="img" aria-label="Burette dripping into a conical flask during a titration"><title>Titration set-up</title>
<path d="M90 30v170M70 200h60" stroke="#9fd9cf" stroke-width="4"/><path d="M90 60h70" stroke="#9fd9cf" stroke-width="3"/>
<rect x="196" y="12" width="16" height="118" rx="4" fill="#e9fbf7" fill-opacity=".25" stroke="#d6f5ef" stroke-width="2"/>
<rect x="198" y="40" width="12" height="88" fill="#bdf0e6" fill-opacity=".45"/>""" + "".join(f'<path d="M212 {24+i*10}h-{6 if i%2 else 10}" stroke="#d6f5ef"/>' for i in range(10)) + """
<path d="M200 130h8l-2 18h-4z" fill="#d6f5ef"/><circle class="vlx-drop" cx="204" cy="156" r="3" fill="#ff8fb5"/>
<path d="M186 158h36v14l30 42h-96l30-42z" fill="#e9fbf7" fill-opacity=".18" stroke="#d6f5ef" stroke-width="2"/>
<path class="vlx-liquid" d="M160 200l14-20h60l14 20z" fill="#ff8fb5" fill-opacity=".75"/>
<text x="330" y="70" fill="#d6f5ef" font-size="12" font-family="Inter,Arial" text-anchor="middle">Burette</text><text x="330" y="88" fill="#9fd9cf" font-size="11" font-family="Inter,Arial" text-anchor="middle">0.1 M NaOH</text>
<text x="330" y="186" fill="#d6f5ef" font-size="12" font-family="Inter,Arial" text-anchor="middle">End point: pale pink</text></svg>""",
"biology": """<svg viewBox="0 0 420 220" role="img" aria-label="Compound microscope beside a magnified view of onion peel cells"><title>Microscope and onion cells</title>
<g fill="none" stroke="#bfe6b8" stroke-width="3" stroke-linejoin="round"><path d="M60 200h90"/><path d="M120 200v-60l-20-40"/><path d="M78 40l32 70"/><rect x="64" y="22" width="22" height="26" rx="3" transform="rotate(-24 75 35)"/><path d="M70 140h70"/><circle cx="128" cy="120" r="10"/></g>
<circle cx="290" cy="110" r="92" fill="#eaf7e6" fill-opacity=".12" stroke="#bfe6b8" stroke-width="2"/>
<clipPath id="vlxc"><circle cx="290" cy="110" r="90"/></clipPath><g clip-path="url(#vlxc)" stroke="#d9f2d3" stroke-width="1.6" fill="#a7dca0" fill-opacity=".12">""" + "".join(f'<rect x="{196+c*52+(r%2)*26}" y="{20+r*30}" width="50" height="28" rx="3"/>' for r in range(7) for c in range(4)) + """</g>
<g fill="#ff9d6b">""" + "".join(f'<circle class="vlx-nuc" cx="{214+c*52+(r%2)*26}" cy="{34+r*30}" r="4"/>' for r in range(7) for c in range(4)) + """</g>
<text x="290" y="214" fill="#d9f2d3" font-size="12" font-family="Inter,Arial" text-anchor="middle">Onion peel, 40×, stained</text></svg>""",
"mathematics": """<svg viewBox="0 0 420 220" role="img" aria-label="Right triangle with squares drawn on its three sides: 9 plus 16 equals 25"><title>Pythagoras theorem on graph paper</title>
<g stroke="#f3d7a8" stroke-opacity=".16">""" + "".join(f'<path d="M{6+i*16} 6v208"/>' for i in range(26)) + "".join(f'<path d="M6 {6+i*16}h400"/>' for i in range(14)) + """</g>
<path d="M150 150h64v64h-64z" fill="#ffd27a" fill-opacity=".22" stroke="#ffd27a" stroke-width="2"/>
<path d="M86 102h64v48h-64z" transform="translate(16 0) scale(1)" fill="none"/>
<path d="M102 102h48v48h-48z" fill="#ffb347" fill-opacity=".22" stroke="#ffb347" stroke-width="2"/>
<path class="vlx-hyp" d="M150 102L214 150L262 86L198 38z" fill="#ff8f5a" fill-opacity=".22" stroke="#ff8f5a" stroke-width="2"/>
<path d="M150 150h64L150 102z" fill="#fff" fill-opacity=".9"/><path d="M150 140h10v10" fill="none" stroke="#14233c" stroke-width="1.5"/>
<g font-family="Inter,Arial" font-weight="700" text-anchor="middle"><text x="182" y="188" fill="#ffe3b3" font-size="16">16</text><text x="126" y="131" fill="#ffe3b3" font-size="16">9</text><text x="206" y="98" fill="#ffe3b3" font-size="16">25</text></g>
<text x="340" y="120" fill="#ffd27a" font-size="17" font-family="Inter,Arial" text-anchor="middle">9 + 16 = 25</text><text x="340" y="142" fill="#f3d7a8" font-size="12" font-family="Inter,Arial" text-anchor="middle">a² + b² = c²</text></svg>""",
"computer-science": """<svg viewBox="0 0 420 220" role="img" aria-label="Code editor running a Python program and an SQL query"><title>Python and SQL running in the browser</title>
<rect x="20" y="16" width="380" height="190" rx="10" fill="#1b1540" stroke="#a796f0" stroke-width="1.5"/><circle cx="40" cy="32" r="5" fill="#ff6b6b"/><circle cx="56" cy="32" r="5" fill="#ffd36b"/><circle cx="72" cy="32" r="5" fill="#6bdc8a"/>
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-size="13">
<text x="40" y="68" fill="#c9bfff">with open("marks.csv") as f:</text><text x="60" y="88" fill="#e7e2ff">rows = list(csv.reader(f))</text>
<text x="40" y="108" fill="#c9bfff">stack.append(rows[-1])</text>
<text x="40" y="140" fill="#8fe3b4">SELECT class, AVG(marks)</text><text x="40" y="160" fill="#8fe3b4">FROM result GROUP BY class</text><text x="40" y="180" fill="#8fe3b4">HAVING AVG(marks) &gt; 70;</text>
<rect class="vlx-caret" x="234" y="168" width="8" height="15" fill="#e7e2ff"/></g>
<text x="390" y="196" fill="#a796f0" font-size="11" font-family="Inter,Arial" text-anchor="end">3 rows · 0.02 s</text></svg>""",
"ai-ml": """<svg viewBox="0 0 420 220" role="img" aria-label="A small neural network with an input layer, a hidden layer and an output deciding spam or not spam"><title>Neural network</title>
<g stroke="#f6b6cf" stroke-opacity=".5" stroke-width="1.4">""" + "".join(f'<path class="vlx-edge" style="animation-delay:{(i*3+j)%7*0.35:.2f}s" d="M90 {40+i*45}L210 {30+j*40}"/>' for i in range(4) for j in range(5)) + "".join(f'<path class="vlx-edge" style="animation-delay:{(j*2)%5*0.4:.2f}s" d="M210 {30+j*40}L330 {80+k*60}"/>' for j in range(5) for k in range(2)) + """</g>
<g fill="#2a1030" stroke="#f6b6cf" stroke-width="2">""" + "".join(f'<circle cx="90" cy="{40+i*45}" r="11"/>' for i in range(4)) + "".join(f'<circle cx="210" cy="{30+j*40}" r="11"/>' for j in range(5)) + """<circle cx="330" cy="80" r="13" fill="#cf4778"/><circle cx="330" cy="140" r="13"/></g>
<text x="352" y="84" fill="#ffd6e6" font-size="12" font-family="Inter,Arial">spam 0.91</text><text x="352" y="144" fill="#f6b6cf" font-size="12" font-family="Inter,Arial">not 0.09</text>
<text x="90" y="210" fill="#f6b6cf" font-size="11" font-family="Inter,Arial" text-anchor="middle">words in</text></svg>""",
}

ICON = {"physics": "🔦", "chemistry": "⚗️", "biology": "🔬", "mathematics": "📐", "computer-science": "💻", "ai-ml": "🧠"}

CSS = """
<!-- VLX-CSS:START -->
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style id="vlx-css">
:root{--ink:#0f2340;--ink2:#17335c;--grid:rgba(160,190,230,.13);--paper:#f6f8fc;--pgrid:#e3eaf5;--text:#14233c;--muted:#52627d;--gold:#f0bf3a;--line:#d8e1ee}
body{margin:0;background:var(--paper);color:var(--text);font-family:Inter,system-ui,Arial,sans-serif}
.vlx *{box-sizing:border-box}
.vlx{--acc:#3b7ddd;--soft:#e3eefc}
.vlx a{color:inherit}
.vlx-hero{position:relative;color:#fff;background-color:var(--ink);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px),linear-gradient(rgba(160,190,230,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(160,190,230,.05) 1px,transparent 1px);background-size:60px 60px,60px 60px,12px 12px,12px 12px;overflow:hidden}
.vlx-hero:after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:var(--acc)}
.vlx-hin{max-width:1180px;margin:0 auto;padding:44px 20px 40px;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:28px;align-items:center}
.vlx-crumb{font-size:14px;color:#b9cbe6;margin:0 0 14px}.vlx-crumb a{color:#dbe7fa;text-decoration:none;border-bottom:1px solid rgba(219,231,250,.35)}
.vlx h1{font-family:"Bricolage Grotesque",Inter,system-ui,sans-serif;font-weight:800;font-size:clamp(2.1rem,5vw,3.6rem);line-height:1.02;letter-spacing:-.02em;margin:0 0 14px;color:#fff}
.vlx-lead{font-size:1.08rem;line-height:1.6;color:#d4e0f2;margin:0 0 22px;max-width:36em}
.vlx-facts{display:flex;flex-wrap:wrap;gap:8px 18px;margin:0;padding:0;list-style:none;color:#c6d6ee;font-size:14.5px}
.vlx-facts b{color:#fff;font-size:17px}
.vlx-art{background:rgba(8,20,40,.55);border:1px solid rgba(160,190,230,.25);border-radius:18px;padding:14px}
.vlx-art svg{display:block;width:100%;height:auto}
.vlx-flame{transform-origin:66px 112px;animation:vlxFl 1.6s ease-in-out infinite alternate}
@keyframes vlxFl{to{transform:scale(.92,1.06)}}
.vlx-drop{animation:vlxDrop 1.8s ease-in infinite}@keyframes vlxDrop{0%{transform:translateY(-6px);opacity:0}20%{opacity:1}100%{transform:translateY(26px);opacity:0}}
.vlx-caret{animation:vlxBl 1s steps(1) infinite}@keyframes vlxBl{50%{opacity:0}}
.vlx-edge{animation:vlxEd 2.8s ease-in-out infinite}@keyframes vlxEd{50%{stroke:#ff8fb9;stroke-opacity:1;stroke-width:2.2}}
.vlx-nuc{animation:vlxN 3s ease-in-out infinite alternate}@keyframes vlxN{to{opacity:.55}}
@media (prefers-reduced-motion:reduce){.vlx-flame,.vlx-drop,.vlx-caret,.vlx-edge,.vlx-nuc{animation:none}}
.vlx-search{display:flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:6px 6px 6px 16px;max-width:560px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.vlx-search:focus-within{outline:3px solid var(--gold);outline-offset:2px}.vlx .vlx-search input:focus-visible{outline:0}.vlx-search input{flex:1;min-width:0;border:0;outline:0;font:500 16px Inter,system-ui,sans-serif;color:var(--text);padding:10px 0;background:transparent}
.vlx-search kbd{font:600 12px Inter,sans-serif;color:var(--muted);border:1px solid var(--line);border-radius:6px;padding:3px 7px}
.vlx-exam{max-width:1180px;margin:0 auto;padding:16px 20px;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline;font-size:15px;color:var(--text)}
.vlx-exam b{font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:19px}
.vlx-exam span{color:var(--muted)}
.vlx-body{background-image:linear-gradient(var(--pgrid) 1px,transparent 1px),linear-gradient(90deg,var(--pgrid) 1px,transparent 1px);background-size:24px 24px;background-position:-1px -1px;border-top:1px solid var(--line)}
.vlx-wrap{max-width:1180px;margin:0 auto;padding:30px 20px 56px}
.vlx h2{font-family:"Bricolage Grotesque",Inter,sans-serif;font-weight:800;font-size:clamp(1.45rem,3vw,1.9rem);letter-spacing:-.01em;margin:0 0 6px;color:var(--text)}
.vlx-sub{color:var(--muted);margin:0 0 20px;line-height:1.6;max-width:60em}
.vlx-bar{position:sticky;top:46px;z-index:20;background:rgba(246,248,252,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid var(--line);border-radius:14px;padding:10px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 24px}
.vlx-bar input{flex:1 1 220px;min-width:0;height:42px;border:1px solid var(--line);border-radius:10px;padding:0 12px;font:500 16px Inter,sans-serif;color:var(--text);background:#fff}
.vlx-chips{display:flex;gap:6px;flex-wrap:wrap}
.vlx-chip{height:36px;padding:0 13px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--text);font:600 13.5px Inter,sans-serif;cursor:pointer}
.vlx-chip[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#fff}
.vlx-toggle{white-space:nowrap;display:inline-flex;align-items:center;gap:8px;font:600 13.5px Inter,sans-serif;color:var(--text);cursor:pointer;padding:0 6px;min-height:36px}
.vlx-toggle input{width:20px;height:20px;accent-color:var(--acc)}
.vlx-count{font-size:13.5px;color:var(--muted);margin-left:auto;padding:0 6px}
.vlx-topic{margin:0 0 30px}
.vlx-topic h3{font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:1.2rem;font-weight:800;margin:0 0 12px;display:flex;align-items:baseline;gap:10px}
.vlx-topic h3 small{font:500 13.5px Inter,sans-serif;color:var(--muted)}
.vlx-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.vlx-lab{display:grid;grid-template-columns:6px 1fr;background:#fff;border:1px solid var(--line);border-radius:12px;text-decoration:none;overflow:hidden;min-height:100%}
.vlx-lab:before{content:"";background:var(--line)}
.vlx-lab.is-new:before{background:var(--acc)}
.vlx-lab>div{padding:14px 16px 14px 14px}
.vlx-lab b{display:block;font-size:16px;line-height:1.35;color:var(--text);margin:0 0 5px}
.vlx-lab p{margin:0;font-size:14px;line-height:1.5;color:var(--muted)}
.vlx-lab em{display:inline-block;font-style:normal;font-size:12.5px;font-weight:700;color:var(--acc);background:var(--soft);border-radius:6px;padding:3px 8px;margin:0 0 8px}
.vlx-lab:hover,.vlx-lab:focus-visible{border-color:var(--acc);box-shadow:0 6px 18px rgba(20,35,60,.1)}
.vlx-lab:hover b{text-decoration:underline;text-decoration-color:var(--acc);text-underline-offset:3px}
.vlx a:focus-visible,.vlx button:focus-visible,.vlx input:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.vlx-empty{background:#fff;border:1px dashed var(--line);border-radius:12px;padding:26px;text-align:center;color:var(--muted)}
.vlx-wa{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;background:#fff;border:1px solid var(--line);border-left:5px solid #25d366;border-radius:14px;padding:16px;margin:0 0 30px}.vlx-wa>div:first-child{flex:1 1 260px}.vlx-wa b{display:block;font-size:1.05rem;margin:0 0 3px}.vlx-wa span{font-size:14px;color:var(--muted);line-height:1.5}.vlx-wab{display:flex;flex-wrap:wrap;gap:8px}.vlx-wab a{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:10px;font-weight:700;text-decoration:none}.vlx-wab .g{background:#1fa855;color:#fff}.vlx-wab .o{border:2px solid #1fa855;color:#12773c;background:#fff}
.vlx-subjects{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:16px;margin:0 0 40px}
.vlx-subj{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:start;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;text-decoration:none;color:var(--text);border-top:5px solid var(--acc)}
.vlx-subj:hover,.vlx-subj:focus-visible{box-shadow:0 10px 26px rgba(20,35,60,.12)}
.vlx-subj .ic{width:96px;height:72px;border-radius:12px;background:var(--ink);display:grid;place-items:center;overflow:hidden}
.vlx-subj .ic svg{width:100%;height:auto}
.vlx-subj b{font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:1.3rem;font-weight:800;display:block;margin:0 0 4px}
.vlx-subj p{margin:0 0 10px;color:var(--muted);font-size:14px;line-height:1.5}
.vlx-subj span{font-size:13.5px;font-weight:700;color:var(--acc)}
.vlx-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin:0 0 40px;padding:0;list-style:none;counter-reset:s;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.vlx-steps li{padding:18px;border-left:1px solid var(--line);counter-increment:s}
.vlx-steps li:first-child{border-left:0}
.vlx-steps li:before{content:counter(s);display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;font:800 14px "Bricolage Grotesque",Inter,sans-serif;margin:0 0 10px}
.vlx-steps b{display:block;margin:0 0 4px}.vlx-steps p{margin:0;font-size:14px;color:var(--muted);line-height:1.5}
.vlx-results{margin:-6px 0 30px}
.vlx-results .vlx-lab em.sub{background:#eef2f8;color:var(--text)}
.sc-wrap{max-width:1180px!important;padding:0 20px!important}
@media (max-width:860px){.vlx-hin{grid-template-columns:1fr;padding:30px 16px 30px}.vlx-art{order:2;max-width:420px}.vlx-main .vlx-art,.vlx-search kbd{display:none}.vlx-wrap{padding:24px 16px 48px}.vlx-exam{padding:14px 16px}.vlx-steps{grid-template-columns:1fr 1fr}.vlx-steps li:nth-child(3){border-left:0}.vlx-steps li:nth-child(n+3){border-top:1px solid var(--line)}}
@media (max-width:860px){.vlx-bar{position:static}.vlx-chips{flex-wrap:nowrap;overflow-x:auto;width:100%;scrollbar-width:none;padding-bottom:2px}.vlx-chip{flex:0 0 auto}.vlx-chips::-webkit-scrollbar{display:none}}
@media (max-width:520px){.vlx-list,.vlx-subjects{grid-template-columns:1fr}.vlx-subj{grid-template-columns:72px 1fr;gap:12px}.vlx-subj .ic{width:72px;height:56px}.vlx-bar{top:44px}.vlx-count{margin-left:auto}.vlx-steps{grid-template-columns:1fr}.vlx-steps li{border-left:0;border-top:1px solid var(--line)}.vlx-steps li:first-child{border-top:0}}
</style>
<!-- VLX-CSS:END -->
"""

EXAM_JS = """<script>(function(){var e=document.getElementById('vlx-exam');if(!e)return;var now=new Date(),s=new Date('2027-01-01T00:00:00+05:30'),f=new Date('2027-02-13T23:59:59+05:30');var d=Math.ceil((s-now)/864e5);
e.querySelector('[data-when]').textContent=now<s?(d===1?'start tomorrow':'start in '+d+' days'):(now<=f?'are on now':'');if(now>f)e.style.display='none';})();</script>"""

FILTER_JS = """<script>(function(){var q=document.getElementById('vlx-q'),only=document.getElementById('vlx-new'),chips=[].slice.call(document.querySelectorAll('.vlx-chip')),
labs=[].slice.call(document.querySelectorAll('.vlx-lab')),tops=[].slice.call(document.querySelectorAll('.vlx-topic')),cnt=document.getElementById('vlx-count'),empty=document.getElementById('vlx-none'),topic='';
function run(){var t=(q.value||'').trim().toLowerCase(),n=0;labs.forEach(function(a){var ok=(!t||a.dataset.s.indexOf(t)>-1)&&(!only.checked||a.classList.contains('is-new'))&&(!topic||a.dataset.t===topic);a.hidden=!ok;if(ok)n++;});
tops.forEach(function(s){s.hidden=!s.querySelector('.vlx-lab:not([hidden])');});cnt.textContent=n+(n===1?' lab':' labs');empty.hidden=n>0;}
chips.forEach(function(c){c.addEventListener('click',function(){topic=c.getAttribute('aria-pressed')==='true'?'':c.dataset.t;chips.forEach(function(x){x.setAttribute('aria-pressed',x===c&&topic?'true':'false');});chips[0].setAttribute('aria-pressed',topic?'false':'true');run();});});
q.addEventListener('input',run);only.addEventListener('change',run);document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q&&!/input|textarea/i.test(document.activeElement.tagName)){e.preventDefault();q.focus();}});run();})();</script>"""

SEARCH_JS = """<script>(function(){var D=JSON.parse(document.getElementById('vlx-data').textContent),q=document.getElementById('vlx-q'),box=document.getElementById('vlx-res'),N={};
D.s.forEach(function(s){N[s[0]]=s;});function esc(x){return x.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function run(){var t=(q.value||'').trim().toLowerCase();if(t.length<2){box.hidden=true;box.innerHTML='';return;}var w=t.split(/\\s+/),r=D.l.filter(function(l){var s=(l[1]+' '+l[2]+' '+N[l[0]][1]).toLowerCase();return w.every(function(x){return s.indexOf(x)>-1;});}).slice(0,24);
box.hidden=false;box.innerHTML='<h2>'+(r.length?'Labs matching \\u201c'+esc(q.value.trim())+'\\u201d':'No lab matches \\u201c'+esc(q.value.trim())+'\\u201d')+'</h2>'+(r.length?'<div class="vlx-list">'+r.map(function(l){var s=N[l[0]];return '<a class="vlx-lab'+(l[4]?' is-new':'')+'" style="--acc:'+s[2]+';--soft:'+s[3]+'" href="'+l[0]+'/'+l[3]+'"><div><em class="sub">'+esc(s[1])+'</em><b>'+esc(l[1])+'</b><p>'+esc(l[2])+'</p></div></a>';}).join('')+'</div>':'<p class="vlx-sub">Try a shorter word, such as \\u201clens\\u201d, \\u201ctitration\\u201d or \\u201cSQL\\u201d, or open a subject below.</p>');}
q.addEventListener('input',run);document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();}});})();</script>"""


def subject_page(key, labs):
    s = SUBJ[key]
    n, new = len(labs), sum(l["rebuilt"] for l in labs)
    topics = []
    for l in labs:
        if l["topic"] not in topics:
            topics.append(l["topic"])
    chips = '<button type="button" class="vlx-chip" aria-pressed="true" data-t="">All</button>' + "".join(
        f'<button type="button" class="vlx-chip" aria-pressed="false" data-t="{E(t)}">{E(t)}</button>' for t in topics)
    sections = []
    for t in topics:
        L = [l for l in labs if l["topic"] == t]
        rows = "".join(
            f'<a class="vlx-lab{" is-new" if l["rebuilt"] else ""}" href="{E(l["href"])}" data-t="{E(t)}" data-s="{E((l["title"] + " " + l["desc"] + " " + t).lower())}"><div>'
            + ('<em>Rebuilt lab</em>' if l["rebuilt"] else "") + f'<b>{E(l["title"])}</b><p>{E(l["desc"])}</p></div></a>' for l in L)
        sections.append(f'<section class="vlx-topic" aria-labelledby="t-{re.sub(r'[^a-z]+', '-', t.lower()).strip('-')}"><h3 id="t-{re.sub(r'[^a-z]+', '-', t.lower()).strip('-')}">{E(t)} <small>{len(L)} labs</small></h3><div class="vlx-list">{rows}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{s['name']} virtual labs",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": l["title"], "url": f"{SITE}virtual-labs/{key}/{l['href']}"} for i, l in enumerate(labs)]}
    return f"""<div class="vlx" style="--acc:{s['accent']};--soft:{s['soft']}">
<section class="vlx-hero"><div class="vlx-hin"><div>
<p class="vlx-crumb"><a href="../">Virtual Labs</a> / {E(s['name'])}</p>
<h1>{E(s['name'])} labs</h1>
<p class="vlx-lead">{E(s['blurb'])}</p>
<ul class="vlx-facts"><li><b>{n}</b> labs</li><li><b>{new}</b> rebuilt to the new standard</li><li>Free, no login</li></ul>
</div><div class="vlx-art">{SVG[key]}</div></div></section>
<div class="vlx-exam" id="vlx-exam"><b>CBSE practicals <span data-when>start on 1 January</span></b><span>Do each experiment here first: the procedure, the readings, the result and the viva.</span></div>
<div class="vlx-body"><div class="vlx-wrap">
<div class="vlx-bar" role="search"><input id="vlx-q" type="search" placeholder="Search {E(s['name'])} labs" aria-label="Search {E(s['name'])} labs" autocomplete="off">
<label class="vlx-toggle"><input type="checkbox" id="vlx-new"> Rebuilt labs only</label><span class="vlx-count" id="vlx-count" aria-live="polite"></span>
<div class="vlx-chips" role="group" aria-label="Topics">{chips}</div></div>
{''.join(sections)}
{wa_box(key)}
<p class="vlx-empty" id="vlx-none" hidden>No lab matches. Try a shorter word, or choose All.</p>
</div></div></div>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{EXAM_JS}{FILTER_JS}"""


def mini(key):
    return SVG[key].replace('role="img"', 'aria-hidden="true" focusable="false"', 1).replace("<title>", "<!--").replace("</title>", "-->")


def main_page(all_labs):
    total = sum(len(v) for v in all_labs.values())
    new = sum(l["rebuilt"] for v in all_labs.values() for l in v)
    tiles = "".join(
        f'<a class="vlx-subj" style="--acc:{SUBJ[k]["accent"]}" href="{k}/"><span class="ic">{mini(k)}</span><div><b>{E(SUBJ[k]["name"])}</b>'
        f'<p>{E(SUBJ[k]["blurb"])}</p><span>{len(v)} labs, {sum(l["rebuilt"] for l in v)} rebuilt</span></div></a>' for k, v in all_labs.items())
    data = {"s": [[k, SUBJ[k]["name"], SUBJ[k]["accent"], SUBJ[k]["soft"]] for k in SUBJ],
            "l": [[k, l["title"], l["desc"], l["href"], 1 if l["rebuilt"] else 0] for k, v in all_labs.items() for l in v]}
    hero_svg = SVG["physics"]
    return f"""<div class="vlx vlx-main" style="--acc:#f0bf3a;--soft:#fdf3d6">
<section class="vlx-hero"><div class="vlx-hin"><div>
<h1>Do the practical before the practical.</h1>
<p class="vlx-lead">{total} virtual labs for CBSE Physics, Chemistry, Biology, Maths, Computer Science and AI. Set up the apparatus, take your own readings, draw the graph, then check your result and practise the viva.</p>
<div class="vlx-search" role="search"><span aria-hidden="true">🔎</span><input id="vlx-q" type="search" placeholder="Find a lab: lens, titration, stomata, SQL…" aria-label="Search all virtual labs" autocomplete="off"><kbd>/</kbd></div>
<ul class="vlx-facts" style="margin-top:18px"><li><b>{total}</b> labs</li><li><b>{new}</b> rebuilt to the new standard</li><li>Free, no login, works on a phone</li></ul>
</div><div class="vlx-art">{hero_svg}</div></div></section>
<div class="vlx-exam" id="vlx-exam"><b>CBSE practicals <span data-when>start on 1 January</span></b><span>Classes 10 and 12, until 13 February.</span></div>
<div class="vlx-body"><div class="vlx-wrap">
<div class="vlx-results" id="vlx-res" hidden aria-live="polite"></div>
<h2>Choose a subject</h2><p class="vlx-sub">Rebuilt labs follow the practical exactly as CBSE examines it. The rest are being rebuilt one by one.</p>
<div class="vlx-subjects">{tiles}</div>
{wa_box("virtual-labs")}
<h2>How every rebuilt lab works</h2><p class="vlx-sub">The same four stages as your practical record.</p>
<ol class="vlx-steps"><li><b>Set up</b><p>Arrange the apparatus on the bench, just as in the lab.</p></li><li><b>Measure</b><p>Read the scale, meter or screen yourself and type your readings.</p></li>
<li><b>Check</b><p>“Check my readings” explains any mistake, then shows the result and the % error.</p></li><li><b>Record</b><p>Answer the viva questions and print the practical record for your file.</p></li></ol>
</div></div></div>
<script type="application/json" id="vlx-data">{json.dumps(data, ensure_ascii=False)}</script>
{EXAM_JS}{SEARCH_JS}"""


DESIGN_STYLE_IDS = ("cbsemock-master-alignment", "biology-index-theme")


META = {
    "": ("CBSE Virtual Labs: Physics, Chemistry, Biology, Maths, CS and AI | CBSEMock",
         "Free CBSE virtual labs for Class 10 and 12 practicals: set up the apparatus, take readings, draw graphs, check results and practise viva questions. No login."),
    "physics": ("Physics Virtual Labs for CBSE Class 10 and 12 Practicals | CBSEMock",
                "Free physics practicals online: Ohm's law, resistors, magnetic fields, lenses, mirrors, glass slab, prism and pendulum, with readings, graphs and viva."),
    "chemistry": ("Chemistry Virtual Labs for CBSE Class 10 and 12 Practicals | CBSEMock",
                  "Free chemistry practicals online: indicators, pH, reactions, titration, esterification, soap and organic tests, with observations, results and viva."),
    "biology": ("Biology Virtual Labs for CBSE Class 10 and 12 Practicals | CBSEMock",
                "Free biology practicals online: onion and cheek cells, stomata, osmosis, photosynthesis, respiration, mitosis, pollen, DNA and ecology, with viva."),
    "mathematics": ("Maths Lab Activities for CBSE Class 10 and 12 | CBSEMock Virtual Labs",
                    "Free maths lab activities online: graphs, Pythagoras, AP, heights and distances, ogive, probability, matrices and area under a curve, with viva."),
    "computer-science": ("Computer Science Virtual Labs: Python and SQL in the Browser | CBSEMock",
                         "Free CBSE Computer Science labs with real Python and SQL in the browser: file handling, CSV, pickle, stacks, queries, GROUP BY, joins and more."),
    "ai-ml": ("AI and Machine Learning Virtual Labs for CBSE Classes 9 to 12 | CBSEMock",
              "Free AI labs: train and test real models in the browser, with classification, k-NN, decision trees, neural networks, NLP, bias and ethics."),
}


def set_meta(head, key):
    title, desc = META[key]
    head = re.sub(r"<title>.*?</title>", lambda m: f"<title>{E(title)}</title>", head, count=1, flags=re.S)
    for attr, val in (('name="description"', desc), ('property="og:title"', title), ('property="og:description"', desc),
                      ('name="twitter:title"', title), ('name="twitter:description"', desc)):
        head = re.sub(rf'<meta {attr} content="[^"]*">', lambda m: f'<meta {attr} content="{E(val)}">', head, count=1)
    return head


def rewrite(path, content, key=""):
    t = path.read_text(encoding="utf-8")
    head, body = t.split("<body", 1)
    # head: drop old page-design styles once; add ours
    def keep(m):
        attrs, css = m.group(1), m.group(2)
        if any(i in attrs for i in DESIGN_STYLE_IDS):
            return ""
        if len(css) > 1500 and "share-fab" not in css and "pp-leader" not in css and "vlx" not in attrs:
            return ""
        return m.group(0)
    head = re.sub(r"<style([^>]*)>(.*?)</style>", keep, head, flags=re.S)
    head = re.sub(r'<link rel="stylesheet" href="(assets/style\.css|\.\./portal-zones\.css)">', "", head)
    head = re.sub(r"\s*<!-- VLX-CSS:START -->.*?<!-- VLX-CSS:END -->\n?", "", head, flags=re.S)
    head = set_meta(head, key)
    head = head.replace("</head>", CSS + "</head>") if "</head>" in head else head + CSS
    gen = f"<!-- VLX:START (generated by labs_index.py — edit that, not this) -->\n{content}\n<!-- VLX:END -->"
    if "<!-- VLX:START" in body:
        body = re.sub(r"<!-- VLX:START.*?<!-- VLX:END -->", lambda m: gen, body, flags=re.S)
    else:
        i = body.index(">") + 1                                   # end of <body ...>
        top = re.match(r'\s*<!-- Vendor: Top Leaderboard -->\s*<div class="pp-leader"><div id="ad-leader-top"[^>]*></div></div>', body[i:])
        start = i + (top.end() if top else 0)
        ends = [body.find(m, start) for m in ('<div class="pp-leader"><div id="ad-leader-bottom"', '<!-- Vendor: Bottom Leaderboard', '<script src="../portal-shell.js"', '<script src="../../portal-shell.js"')]
        end = min(e for e in ends if e > 0)
        body = body[:start] + "\n" + gen + "\n" + body[end:]
    path.write_text(head + "<body" + body, encoding="utf-8")


def main():
    labs = collect()
    for k, v in labs.items():
        rewrite(VL / k / "index.html", subject_page(k, v), k)
    rewrite(VL / "index.html", main_page(labs))
    print("[labs_index] " + ", ".join(f"{k}: {len(v)} ({sum(l['rebuilt'] for l in v)} rebuilt)" for k, v in labs.items()))


if __name__ == "__main__":
    main()
