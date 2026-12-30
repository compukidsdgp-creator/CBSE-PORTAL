"""Builds futurepath/careers/<id>.html (one guide per career family) from futurepath/data. Safe to run any time:
python3 fp_pages.py      — run by the data builder after each data change, and by pages-deploy before the sitemap."""
import json, pathlib, datetime, html
R = pathlib.Path(__file__).parent; D = R / "futurepath" / "data"; OUT = R / "futurepath" / "careers"
L = lambda n: json.loads((D / f"{n}.json").read_text(encoding="utf-8"))
import fp_wh
tax, streams, courses, exams, careers, engine = (L(n) for n in ["taxonomy", "streams", "courses", "exams", "careers", "engine"])
colleges = fp_wh.institutions()
E = lambda s: html.escape(str(s or ""), quote=True)
C = {c["id"]: c for c in courses}; X = {e["id"]: e for e in exams}; TH = {t["id"]: t for t in tax["themes"]}
today = datetime.date.today()
def fresh(c):
    try: return c.get("verified") and (today - datetime.date.fromisoformat(c["checked"])).days <= engine["stale_days"]
    except Exception: return False
LIVE = [c for c in colleges if fresh(c)]
def opens(course, st):
    have = set(st["subjects"])
    return all(n in have or n == "english" for n in course["needs"]) and (not course["alt_needs"] or any(all(n in have for n in s) for s in course["alt_needs"]))
TYPE = {"government": "Government", "private": "Private", "deemed": "Deemed university"}

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="article">
<meta name="theme-color" content="#14213d"><link rel="stylesheet" href="../fp.css">
<style>.g{{max-width:860px;margin:0 auto;padding:30px 20px 50px}}.g h1{{font-family:var(--display);font-size:clamp(1.7rem,4vw,2.4rem);line-height:1.15;margin:0 0 10px}}
.g h2{{margin-top:30px}}.g table{{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:.93rem}}
.g th,.g td{{text-align:left;padding:10px 12px;border-top:1px solid var(--line);vertical-align:top}}.g th{{background:var(--chalk);border-top:0}}
.ctab{{background:var(--ink);color:#fff;border-radius:22px;padding:22px 24px;margin:30px 0;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap}}
.ctab p{{margin:0;color:#cfd8ea}}.ctab b{{font-family:var(--display);font-size:1.15rem;color:#fff;display:block}}
@media(max-width:640px){{.g table,.g tbody,.g tr,.g td{{display:block}}.g thead{{display:none}}.g td{{border:0;padding:3px 12px}}.g tr{{border-top:1px solid var(--line);padding:8px 0}}}}</style>
<script type="application/ld+json">{ld}</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2810600896966939" crossorigin="anonymous"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-G9HPDB24Y7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G9HPDB24Y7');</script>
</head><body><div class="top"><div class="wrap"><a href="/">← CBSEMock</a><span aria-hidden="true" style="opacity:.4">|</span><a href="../"><b>FuturePath</b></a><span style="flex:1"></span><a href="../#explore">All careers</a></div></div>
"""

import fp_nirf
FIT = {}
for _cat, (_, _hints) in fp_nirf.CATS.items():
    for _h in _hints: FIT.setdefault(_h, []).append(_cat)
def nirf_fit(c, cid):
    ns = {n["category"]: n for n in c.get("nirf") or []}
    return next((ns[x] for x in FIT.get(cid, []) + ["Overall", "University", "College"] if x in ns), None)

def page(k):
    url = f"https://cbsemock.org.in/futurepath/careers/{k['id']}.html"
    main = C[k["courses"][0]]
    st_ok = [s for s in streams if opens(main, s)]
    stream_txt = "any stream" if len(st_ok) >= 7 else ", ".join(s["name"] for s in st_ok)
    exs = []; [exs.append(X[e]) for cid in k["courses"] for e in C[cid]["exams"] if X[e] not in exs]
    rows = []
    for c in LIVE:
        ps = [p for p in c["programmes"] if p["course"] in k["courses"]]
        if ps: rows.append((c, ps))
    rows.sort(key=lambda r: ((nirf_fit(r[0], r[1][0]["course"]) or {}).get("rank", 999), r[0]["name"]))
    title = f"{k['name']} after Class 12: stream, courses, entrance exams and colleges | CBSEMock FuturePath"
    desc = f"{k['blurb']} Which stream to choose after Class 10, the courses and entrance exams that lead to {k['name'].lower()}, and colleges in India with official links."[:300]
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://cbsemock.org.in/"},
            {"@type": "ListItem", "position": 2, "name": "FuturePath", "item": "https://cbsemock.org.in/futurepath/"},
            {"@type": "ListItem", "position": 3, "name": k["name"], "item": url}]},
        {"@type": "WebPage", "name": title, "url": url, "dateModified": max([r[0]["checked"] for r in rows] + ["2026-12-30"]), "publisher": {"@type": "EducationalOrganization", "name": "CBSE Mock", "url": "https://cbsemock.org.in"}}]})
    h = HEAD.format(title=E(title), desc=E(desc), url=url, ld=ld)
    h += f'<main class="g"><h1>{E(k["name"])}</h1><p class="sub2">{E(k["blurb"])}</p>'
    h += '<div class="tags">' + "".join(f'<span class="tag t">{E(TH[t]["name"])}</span>' for t in k["themes"]) + "</div>"
    h += f'<h2>What the work is like</h2><p>{E(k["day"])}</p>'
    h += f'<h2>Which stream after Class 10</h2><p>The main route, {E(main["name"])}, usually needs <b>{E(stream_txt)}</b>.</p><p class="hint">{E(main["eligibility_note"])}</p>'
    h += '<h2>Courses that lead here</h2><table><thead><tr><th>Course</th><th>Length</th><th>Usual subject rule</th></tr></thead><tbody>'
    h += "".join(f'<tr><td><b>{E(C[c]["name"])}</b></td><td>{E(C[c]["duration"])}</td><td>{E(C[c]["eligibility_note"])}</td></tr>' for c in k["courses"]) + "</tbody></table>"
    if exs:
        h += '<h2>Entrance exams</h2><table><thead><tr><th>Exam</th><th>Conducted by</th><th>Used for</th></tr></thead><tbody>'
        h += "".join(f'<tr><td><a href="{E(e["official_url"])}" target="_blank" rel="noopener"><b>{E(e["name"])}</b></a></td><td>{E(e["body"])}</td><td>{E(e["for"])}</td></tr>' for e in exs) + "</tbody></table>"
        h += '<p class="hint">Dates, syllabus and eligibility change every year. Read the current information bulletin on the official website.</p>'
    h += "<h2>Colleges in India</h2>"
    if rows:
        h += '<table><thead><tr><th>Institute</th><th>Location</th><th>Programme</th><th>Checked</th></tr></thead><tbody>'
        for c, ps in rows:
            nirf = nirf_fit(c, ps[0]["course"])
            h += (f'<tr><td><a href="{E(c["official_url"])}" target="_blank" rel="noopener"><b>{E(c["name"])}</b></a><br><span class="hint">{TYPE.get(c["type"], "")}'
                  + (f' · NIRF {E(nirf["category"])} rank {nirf["rank"]}' if nirf else "") + f'</span></td><td>{E(c["city"])}, {E(c["state"])}</td><td>'
                  + "<br>".join((f'<a href="{E(p["url"])}" target="_blank" rel="noopener">{E(p["name"])}</a>' if p.get("url") else E(p["name"])) for p in ps)
                  + f'</td><td>{E(c["checked"])}</td></tr>')
        h += "</tbody></table><p class=\"hint\">Listed only after the institute's official website was checked. NIRF ranks are from nirfindia.org. Report a mistake on the <a href=\"/contact.html\">contact page</a>.</p>"
    else:
        h += '<div class="empty">Colleges for this career are being verified against official websites and will appear here soon. The entrance exam websites above list participating institutes.</div>'
    h += '<h2>First steps</h2><ul class="why">' + "".join(f"<li>{E(s)}</li>" for s in k["first_steps"]) + "</ul>"
    if k["practice"]: h += '<h2>Practise on CBSEMock</h2><div class="tags">' + "".join(f'<a class="tag" href="{E(p["href"])}">{E(p["label"])}</a>' for p in k["practice"]) + "</div>"
    h += '<div class="ctab"><div><b>Not sure this is the one?</b><p>Take the 10-minute FuturePath check and see your best matches, with a PDF report.</p></div><a class="btn btn-gold" href="../">Start FuturePath</a></div>'
    top = max(k["themes"], key=k["themes"].get)
    rel = [x for x in careers if x["id"] != k["id"] and top in x["themes"]][:6]
    if rel: h += '<h2>Related careers</h2><div class="cgrid">' + "".join(f'<a class="cg" href="{x["id"]}.html"><b>{E(x["name"])}</b><span>{E(x["blurb"])}</span></a>' for x in rel) + "</div>"
    h += '<p class="note">FuturePath gives guidance, not a guarantee of admission, placement or salary. Not affiliated with CBSE, NTA or any institution.</p></main><script src="/share-fab.js" defer></script></body></html>\n'
    return h

OUT.mkdir(exist_ok=True)
n = 0
for k in careers:
    f = OUT / f"{k['id']}.html"; new = page(k)
    if not f.exists() or f.read_text(encoding="utf-8") != new: f.write_text(new, encoding="utf-8"); n += 1
print(f"FuturePath career pages: {len(careers)} ({n} changed), {len(LIVE)} live colleges")
