"""FuturePath across the portal: a career card on every relevant page, matched to the page's subject.
Deploy only (pages-deploy runs it on the working copy before publishing; source files are not committed with it):
    python3 fp_links.py --deploy        add the card
    python3 fp_links.py --dry           count what would change
The card links three career guides for the subject and the 10-minute check. For students who have already done
FuturePath it turns into "Your FuturePath": their top match and a link back to their dashboard (read on the device only)."""
import json, re, sys, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
FROZEN = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
          "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
SKIP = ("admin/", "futurepath/", "promote/", "archive/", "node_modules/", "_site/", "tools/", "longvid/", "go/", "ads/", "seo/", "page_guides/", "pinterest/")
MARK = "<!-- FUTUREPATH-CARD -->"
CAREERS = json.loads((ROOT / "futurepath/data/careers.json").read_text(encoding="utf-8"))
COURSES = {c["id"]: c for c in json.loads((ROOT / "futurepath/data/courses.json").read_text(encoding="utf-8"))}

SUBJECTS = [  # (title / path pattern, subject id, display name)
    (r"computer science|informatics|computer applications|\bai\b|artificial intelligence|machine learning|computer-science|ai-ml", "cs", "Computer Science"),
    (r"physics", "physics", "Physics"), (r"chemistry", "chem", "Chemistry"), (r"biology|botany|zoology|biotech", "bio", "Biology"),
    (r"mathematics|\bmaths?\b", "maths", "Mathematics"), (r"accountancy|business studies", "accounts", "Commerce"),
    (r"economics", "eco", "Economics"), (r"social science|history|geography|political science|civics", "social", "Social Science"),
    (r"english", "english", "English"), (r"physical education", "pe", "Physical Education"), (r"hindi|bengali|sanskrit", "lang", "Languages"),
    (r"\bscience\b", "science", "Science")]

PICK = {"science": ["medicine", "core-eng", "research"], "physics": ["core-eng", "electronics", "research"], "chem": ["medicine", "pharmacy", "biotech"],
        "bio": ["medicine", "biotech", "veterinary"], "maths": ["software", "ai-data", "statistics"], "cs": ["software", "ai-data", "animation"]}
def careers_for(sid):
    if sid in PICK:
        return [k for i in PICK[sid] for k in CAREERS if k["id"] == i]
    hits = [(k["subjects"].index(sid), -max(k["themes"].values()), n, k) for n, k in enumerate(CAREERS) if sid in k["subjects"]]
    return [h[3] for h in sorted(hits)[:3]]

def careers_exam(exam):
    out = [k for k in CAREERS if any(exam in COURSES[c]["exams"] for c in k["courses"][:1])]
    return out[:3]

def classify(rel, title):
    t = title.lower(); p = rel.lower()
    if p.startswith("virtual-labs/"):
        sub = p.split("/")[1] if p.count("/") >= 2 else ""
        for pat, sid, name in SUBJECTS:
            if re.search(pat, sub): return "lab", sid, name
        return "lab", None, "science"
    if "neet" in t or "neet" in p: return "exam", "neet-ug", "NEET"
    if "jee" in t or "jee" in p or p.startswith(("test-centre/", "competitive/")): return "exam", "jee-main", "JEE"
    kind = "blog" if p.startswith("blog/") else "study"
    for pat, sid, name in SUBJECTS:
        if re.search(pat, t) or re.search(pat, p.replace("-", " ")): return kind, sid, name
    return kind, None, ""

def card(kind, sid, name, ref):
    E = lambda s: html.escape(s, quote=True)
    if kind == "exam":
        ks = careers_exam(sid)
        head = f"Which college could your {name} rank take you to?"
        sub = "FuturePath matches your interests to careers, then shows the colleges that fit you and the ones near home, with NIRF ranks and published placements."
    elif sid:
        ks = careers_for(sid)
        head = f"Enjoy this experiment? See where {name} can take you." if kind == "lab" else f"Where can {name} take you?"
        sub = "Take the free 10-minute check to see which careers fit you, the exams they need and the colleges near home."
    else:
        ks = [k for k in CAREERS if k["id"] in ("software", "medicine", "law")]
        head = "Not sure which stream or career suits you?"
        sub = "Take the free 10-minute FuturePath check: streams, careers, entrance exams and colleges near home, with the reasons and a PDF report."
    chips = "".join(f'<a href="/futurepath/careers/{k["id"]}.html?ref={ref}">{E(k["name"])}</a>' for k in ks[:3])
    return f"""{MARK}
<aside class="fpx" aria-label="FuturePath career guide"><style>
.fpx{{max-width:1060px;margin:28px auto;padding:0 16px;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
.fpx .in{{position:relative;overflow:hidden;background:#14213d;color:#fff;border-radius:20px;padding:22px 24px;display:grid;grid-template-columns:auto 1fr auto;gap:18px;align-items:center;box-shadow:0 10px 30px rgba(20,33,61,.22)}}
.fpx .ic{{width:54px;height:54px;border-radius:16px;background:rgba(240,162,2,.16);display:grid;place-items:center;color:#f0a202}}
.fpx .k{{font-size:12.5px;font-weight:700;color:#f0a202;margin:0 0 3px}}
.fpx h2{{font-size:clamp(18px,2.4vw,22px)!important;line-height:1.25!important;margin:0 0 6px!important;color:#fff!important;font-weight:700!important;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important;letter-spacing:0!important;text-transform:none!important;border:0!important;padding:0!important}}
.fpx p,.fpx a{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important}}
.fpx p{{margin:0;color:#cfd8ea;font-size:14.5px;line-height:1.5}}
.fpx .ch{{display:flex;flex-wrap:wrap;gap:7px;margin-top:10px}}
.fpx .ch a{{font-size:12.5px;font-weight:600;color:#fff;text-decoration:none;border:1.5px solid #46598a;border-radius:99px;padding:5px 11px}}.fpx .ch a:hover{{border-color:#f0a202;color:#f0a202}}
.fpx .go{{background:#f0a202;color:#14213d!important;font-weight:800;text-decoration:none;border-radius:99px;padding:12px 20px;white-space:nowrap;font-size:15px}}.fpx .go:hover{{background:#ffb81f}}
.fpx svg.pth{{position:absolute;right:-8px;top:-8px;opacity:.16;pointer-events:none}}
@media(max-width:720px){{.fpx .in{{grid-template-columns:1fr;gap:12px;padding:18px}}.fpx .ic{{width:42px;height:42px;border-radius:12px}}.fpx .go{{justify-self:start}}.fpx svg.pth{{display:none}}}}
</style><div class="in"><svg class="pth" width="170" height="70" viewBox="0 0 220 90" aria-hidden="true"><path d="M4 84 C 70 84, 60 40, 120 40 S 180 6, 216 6" fill="none" stroke="#f0a202" stroke-width="4" stroke-linecap="round"/></svg>
<span class="ic"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg></span>
<div><p class="k">FuturePath · free career guide</p><h2 data-fp="h">{E(head)}</h2><p data-fp="p">{E(sub)}</p><div class="ch" data-fp="c">{chips}</div></div>
<a class="go" data-fp="a" href="/futurepath/?ref={ref}">Find my path</a></div>
<script>(function(){{try{{var s=JSON.parse(localStorage.getItem('cbsm_fp_summary')||'null');if(!s||!s.top||!s.top.length)return;var r=document.currentScript.closest('.fpx'),t=s.top[0];
r.querySelector('[data-fp=h]').textContent='Your FuturePath: '+t.name;
r.querySelector('[data-fp=p]').textContent='Open your dashboard to see your shortlist, compare colleges, follow your 12-month plan and download your report.';
r.querySelector('[data-fp=c]').innerHTML=s.top.slice(0,3).map(function(x){{return '<a href="/futurepath/careers/'+x.id+'.html?ref={ref}">'+x.name.replace(/[<>&"]/g,'')+'</a>'}}).join('');
var a=r.querySelector('[data-fp=a]');a.textContent='Open my dashboard';a.href='/futurepath/?ref={ref}';}}catch(e){{}}}})();</script></aside>
"""

def run(write):
    n = 0; by = {}
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel in FROZEN or rel.startswith(SKIP) or "/_drafts/" in rel or rel == "index.html": continue
        s = f.read_text(encoding="utf-8", errors="ignore")
        if MARK in s or "</body>" not in s or "<h1" not in s.lower(): continue
        if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', s, re.I) or re.search(r'http-equiv=["\']refresh', s, re.I): continue
        m = re.search(r"<title>(.*?)</title>", s, re.S | re.I); title = html.unescape(m.group(1)) if m else ""
        kind, sid, name = classify(rel, title)
        ref = "fpcard-" + (kind if kind != "study" else (rel.split("/")[0] if "/" in rel else "page"))
        block = card(kind, sid, name, re.sub(r"[^a-z0-9-]", "", ref.lower())[:30])
        if "<!-- UP-NEXT:END -->" in s: s2 = s.replace("<!-- UP-NEXT:END -->", "<!-- UP-NEXT:END -->\n" + block, 1)
        elif re.search(r"<footer\b", s, re.I): s2 = re.sub(r"(<footer\b)", block + r"\1", s, count=1, flags=re.I)
        else: s2 = s.replace("</body>", block + "</body>", 1)
        if write: f.write_text(s2, encoding="utf-8")
        n += 1; by[kind] = by.get(kind, 0) + 1
    return n, by

if __name__ == "__main__":
    n, by = run("--deploy" in sys.argv)
    print(f"[futurepath] career card on {n} pages {by}" + ("" if "--deploy" in sys.argv else " (dry run)"))
