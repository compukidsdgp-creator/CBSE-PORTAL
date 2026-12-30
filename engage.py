#!/usr/bin/env python3
"""Engagement and returning-visitor features (owner, 30 Dec 2026 — GA audit: raise returning users to 20–25 % and
average engagement from 58 s to 90–120 s, lower bounce on the home page, send more visitors to labs and tests).

    python3 engage.py            daily/challenge.json + home-page blocks + "Up next" box on every chapter test
    python3 engage.py --deploy   (pages-deploy only) also adds /engage.js to every public page

What it builds
  • daily/challenge.json — the 540 chapter-test MCQs (already live, each with its explanation), in a fixed shuffled
    order; engage.js shows one per day (same question for everyone that day, India time).
  • Home page: action buttons in the hero (chapter test, virtual lab, full papers), a "Continue where you left off"
    button, "Today's Challenge" with a streak, and "Your progress" (tests taken + best scores, labs opened).
  • chapters/*.html: an "Up next" box under the score — the next chapter's test in the same subject, that chapter's
    notes and its virtual lab (blog-links/related.json).
  • engage.js (site-wide): remembers, in the student's own browser only (localStorage, no login, nothing sent to us
    except anonymous GA events), the pages opened, chapter-test scores and the daily-challenge streak.
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FROZEN = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
          "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
UA, UB = "<!-- UP-NEXT:START -->", "<!-- UP-NEXT:END -->"
HA, HB = "<!-- HOME-ENGAGE:START -->", "<!-- HOME-ENGAGE:END -->"
CA, CB = "<!-- HERO-CTA:START -->", "<!-- HERO-CTA:END -->"


def chapters():
    js = r"""const fs=require('fs');const out=[];
for(const f of fs.readdirSync('chapters').filter(x=>x.endsWith('.html')).sort()){
 const s=fs.readFileSync('chapters/'+f,'utf8');const m=s.match(/const QUESTIONS\s*=\s*(\[[\s\S]*?\]);\s*\n/);if(!m)continue;
 let q;try{q=eval(m[1])}catch(e){continue}
 const t=(s.match(/<title>([^<]*)/)||[])[1]||f;out.push({page:'chapters/'+f,title:t,questions:q});}
process.stdout.write(JSON.stringify(out));"""
    return json.loads(subprocess.run(["node", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout)


def meta(title):
    """'Arithmetic Progressions MCQ | Class 10 Mathematics CBSE' → ('Arithmetic Progressions', '10', 'Mathematics')."""
    name = title.split("|")[0].replace("MCQ", "").strip(" –-")
    m = re.search(r"Class\s+(\d+)\s+(.*?)\s*(CBSE)?$", title.split("|")[-1].strip())
    return name, (m.group(1) if m else ""), (m.group(2).strip() if m else "")


def challenge(chs):
    items = []
    for c in chs:
        name, cls, subj = meta(c["title"])
        for q in c["questions"]:
            if len(q.get("opts", [])) == 4 and q.get("ans") in "ABCD" and q.get("exp"):
                items.append({"q": q["q"], "o": q["opts"], "a": "ABCD".index(q["ans"]), "e": q["exp"],
                              "p": "/" + c["page"], "c": name, "k": f"Class {cls} {subj}".strip()})
    rnd = random.Random(20261230)                 # fixed order: the same question for everyone on a given day
    rnd.shuffle(items)
    out = ROOT / "daily"
    (out / "q").mkdir(parents=True, exist_ok=True)
    for old in (out / "q").glob("*.json"):
        old.unlink()
    for i, it in enumerate(items):                 # one small file per day, so the home page stays light
        (out / "q" / f"{i}.json").write_text(json.dumps(it, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "challenge.json").write_text(json.dumps({"start": "2026-12-30", "count": len(items)}), encoding="utf-8")
    return len(items)


def up_next(chs):
    """'Up next' box on each chapter test: next chapter (same class + subject, home-page order), notes, lab."""
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    order = list(dict.fromkeys(re.findall(r'href="(chapters/[^"]+\.html)"', home)))
    rank = {p: i for i, p in enumerate(order)}
    try:
        rel = json.loads((ROOT / "blog-links" / "related.json").read_text(encoding="utf-8"))["chapters"]
    except Exception:
        rel = []
    by_practice = {}
    for c in rel:
        for u in (c.get("practice") or []) if isinstance(c.get("practice"), list) else [c.get("practice")]:
            if u:
                by_practice.setdefault(re.sub(r"^https?://[^/]+/", "", u), c)
    info = {c["page"]: meta(c["title"]) for c in chs}
    groups = {}
    for p, (n, cls, subj) in info.items():
        groups.setdefault((cls, subj), []).append(p)
    n_done = 0
    for p, (name, cls, subj) in info.items():
        sib = sorted(groups[(cls, subj)], key=lambda x: (rank.get(x, 999), x))
        nxt = sib[(sib.index(p) + 1) % len(sib)] if len(sib) > 1 else None
        r = by_practice.get(p, {})
        cards = []
        if nxt:
            cards.append(("📝", "Next chapter test", info[nxt][0], "/" + nxt))
        notes = r.get("notes")
        if notes and re.sub(r"^https?://[^/]+/", "", notes) not in FROZEN:
            cards.append(("📒", "Revise the notes", name, notes))
        for lab in (r.get("labs") or [])[:1]:
            cards.append(("🔬", "Do the virtual lab", lab["title"], lab["url"]))
        cards.append(("🧪", "Full mock paper", f"Class {cls} {subj} board-pattern papers", "/mock-zone/"))
        box = (f'{UA}<section class="upnext" style="margin:22px 0 8px;padding:18px 18px 8px;border-radius:14px;background:#0f2347;color:#fff">'
               f'<h2 style="margin:0 0 4px;font-size:1.15rem;color:#e8cc6a">Up next</h2>'
               f'<p style="margin:0 0 12px;font-size:.88rem;opacity:.85">Keep the streak going — each takes about 10 minutes.</p>'
               f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin-bottom:10px">'
               + "".join(f'<a href="{u}" style="display:block;padding:12px 14px;border-radius:12px;background:rgba(255,255,255,.08);'
                         f'border:1px solid rgba(232,204,106,.35);color:#fff;text-decoration:none"><span style="font-size:.75rem;'
                         f'font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#e8cc6a">{i} {h}</span>'
                         f'<b style="display:block;margin-top:4px;font-size:.98rem;line-height:1.3">{t}</b></a>' for i, h, t, u in cards)
               + f'</div></section>{UB}')
        f = ROOT / p
        s = f.read_text(encoding="utf-8")
        s = re.sub(re.escape(UA) + r".*?" + re.escape(UB), "", s, flags=re.S)
        anchor = "<!-- Also Study -->"
        m = re.search(r'<div id="score-bar">.*?</p>\s*</div>', s, re.S)
        if anchor in s:
            s = s.replace(anchor, box + "\n\n  " + anchor, 1)
        elif m:
            s = s[:m.end()] + "\n" + box + s[m.end():]
        else:
            continue
        f.write_text(s, encoding="utf-8")
        n_done += 1
    return n_done


HERO_CTA = CA + """
<style>.hero-cta{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:18px auto 6px;max-width:720px}
.hero-cta a{display:inline-flex;align-items:center;gap:8px;padding:14px 24px;border-radius:999px;font-weight:800;font-size:1rem;text-decoration:none;transition:transform .15s}
.hero-cta a:hover{transform:translateY(-2px)}.hero-cta a:focus-visible{outline:3px solid #fff;outline-offset:3px}
.hc-main{background:linear-gradient(180deg,#ffd75a,#f0b01e);color:#10244d;box-shadow:0 6px 0 #a87a10,0 10px 22px rgba(0,0,0,.25)}
.hc-alt{background:#fff;color:#10244d;box-shadow:0 6px 0 rgba(0,0,0,.18)}
.hc-link{width:100%;text-align:center;font-size:.9rem}.hc-link a{color:#ffe4a0;font-weight:700;padding:0;box-shadow:none;background:none}
#cbsm-continue:empty{display:none}#cbsm-continue{margin:10px auto 0;text-align:center}
#cbsm-continue a{display:inline-block;padding:9px 18px;border-radius:999px;background:rgba(0,0,0,.28);border:1px solid rgba(255,228,160,.5);color:#fff;text-decoration:none;font-size:.9rem}
@media(max-width:520px){.hero-cta a{width:100%;justify-content:center}}</style>
<div class="hero-cta"><a class="hc-main" href="#chapter-mcq">📝 Take a 10-minute chapter test</a><a class="hc-alt" href="virtual-labs/index.html">🔬 Try a Virtual Lab</a>
<div class="hc-link"><a href="mock-zone/">or open a full board-pattern mock paper →</a></div></div>
<div id="cbsm-continue"></div>
""" + CB

HOME = HA + """
<style>.eng{max-width:1100px;margin:26px auto 6px;padding:0 20px;display:grid;grid-template-columns:1.35fr 1fr;gap:16px}
.eng-c{border-radius:18px;padding:18px 20px;background:#fff;border:1px solid #e4dccb;box-shadow:0 8px 0 rgba(10,28,54,.08),0 14px 24px rgba(10,28,54,.1)}
.eng-c h2{font-family:'Crimson Pro',serif;font-size:1.45rem;margin:0;color:#0f2347}.eng-c .sub{color:#666;font-size:.85rem;margin:2px 0 12px}
.dc-q{font-weight:600;font-size:1.02rem;line-height:1.45;margin:0 0 10px;color:#1b2a44}
.dc-o{display:grid;gap:8px}.dc-o button{text-align:left;padding:11px 14px;border-radius:12px;border:1.5px solid #d9d2c2;background:#fbfaf6;font:inherit;font-size:.95rem;cursor:pointer;min-height:44px;color:#1b2a44}
.dc-o button:hover{border-color:#1a3a6b}.dc-o button.ok{background:#e3f6ea;border-color:#2e9b5e}.dc-o button.no{background:#fdeaea;border-color:#d45050}
.dc-o button:disabled{cursor:default}.dc-e{display:none;margin-top:12px;padding:12px 14px;border-radius:12px;background:#f3f1ed;font-size:.92rem;line-height:1.5}
.dc-e.on{display:block}.dc-meta{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;align-items:center;font-size:.8rem;color:#666;margin-bottom:10px}
.dc-tag{font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#b0891c}.dc-streak{font-weight:800;color:#0f2347}
.eng-btn{display:inline-block;margin-top:10px;padding:9px 16px;border-radius:999px;background:#0f2347;color:#ffe4a0;font-weight:800;font-size:.82rem;text-decoration:none}
.pg-list{list-style:none;margin:0;padding:0}.pg-list li{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid #eee;font-size:.92rem}
.pg-list a{color:#1a3a6b;text-decoration:none;font-weight:600}.pg-k{font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#888;white-space:nowrap}
.pg-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px}.pg-stats div{background:#f3f1ed;border-radius:12px;padding:10px;text-align:center}
.pg-stats b{display:block;font-size:1.35rem;color:#0f2347}.pg-stats span{font-size:.72rem;color:#666}
@media(max-width:860px){.eng{grid-template-columns:1fr}}</style>
<section class="eng" aria-label="Today's challenge and your progress">
<div class="eng-c" id="cbsm-daily"><h2>🔥 Today's Challenge</h2><p class="sub">One board-style question a day. Answer it, read why, keep your streak.</p><div id="dc-body">Loading today's question…</div></div>
<div class="eng-c" id="cbsm-progress"><h2>📈 Your progress</h2><p class="sub">Saved on this device only — no login needed.</p><div id="pg-body"></div></div>
</section>
""" + HB


def home():
    f = ROOT / "index.html"
    s = f.read_text(encoding="utf-8")
    s = re.sub(re.escape(CA) + r".*?" + re.escape(CB), "", s, flags=re.S)
    s = re.sub(re.escape(HA) + r".*?" + re.escape(HB), "", s, flags=re.S)
    old_sub = re.search(r'<p class="hero-sub">.*?</p>', s, re.S)
    sub = ('<p class="hero-sub">Free practice for CBSE Class 10 &amp; 12 — chapter tests with instant scores and explanations, '
           'virtual labs, full board-pattern papers and JEE / NEET mock tests. No login, no fees.</p>')
    s = s[:old_sub.start()] + sub + "\n" + HERO_CTA + s[old_sub.end():]
    i = s.index("</nav>", s.index('<nav class="nav-strip">')) + len("</nav>")
    s = s[:i] + "\n\n" + HOME + s[i:]
    if '<script src="/engage.js" defer></script>' not in s:
        s = s.replace("</body>", '<script src="/engage.js" defer></script>\n</body>', 1)
    f.write_text(s, encoding="utf-8")


def deploy_tags():
    """Deploy only: /engage.js on every public page (progress + scores remembered site-wide)."""
    n = 0
    skip = ("admin/", "_site/", "node_modules/", ".git/", "longvid/", "tools/", "promote/", "archive/")
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel in FROZEN or rel.startswith(skip) or "/_drafts/" in rel:
            continue
        s = f.read_text(encoding="utf-8", errors="ignore")
        if "/engage.js" in s or "</body>" not in s:
            continue
        f.write_text(s.replace("</body>", '<script src="/engage.js" defer></script>\n</body>', 1), encoding="utf-8")
        n += 1
    return n


def main():
    chs = chapters()
    print(f"[engage] daily challenge: {challenge(chs)} questions")
    print(f"[engage] up-next box on {up_next(chs)} chapter tests")
    home()
    print("[engage] home: hero buttons, continue, Today's Challenge, Your progress")
    if "--deploy" in sys.argv:
        print(f"[engage] engage.js added to {deploy_tags()} pages")


if __name__ == "__main__":
    main()
