"""Builds blog-links/related.json: for every chapter, the CBSEMock resources the blog
(cbsemockpaperportal.blogspot.com) shows under a post with that chapter's label —
virtual labs, chapter notes, chapter practice page, mock papers, Formula Board cards,
a 3-question quiz from the question bank, and long YouTube videos once they are public.

Run by pages-deploy before the site is copied, so the blog always reads fresh links:
    python3 blog_links.py
Manual picks win over the automatic matching: blog-links/overrides.json
    {"chemical kinetics|12": {"labs": ["chemistry/..."], "hide_labs": ["..."]}}
"""
import html, json, re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "blog-links"
SITE = "https://cbsemock.org.in/"
STOP = set("a an and the of in on to for with its it is are by from as at or class cbse notes important questions chapter".split())
SUBJ = {"science": "Science", "maths": "Maths", "physics": "Physics", "chemistry": "Chemistry", "biology": "Biology",
        "computer-applications": "Computer Applications", "social-science": "Social Science", "accountancy": "Accountancy",
        "business-studies": "Business Studies", "economics": "Economics"}
LAB_SUBJECTS = {"science": ["physics", "chemistry", "biology"], "physics": ["physics"], "chemistry": ["chemistry"],
                "biology": ["biology"], "maths": ["mathematics"], "computer-applications": ["computer-science", "ai-ml"]}
PAPERS = {("10", "science"): [("Class 10 Science mock tests", "cbse-class-10-science-mock-tests.html")],
          ("10", "maths"): [("Class 10 Maths Standard mock tests", "cbse-class-10-maths-standard-mock-tests.html"),
                            ("Class 10 Maths Basic mock tests", "cbse-class-10-maths-basic-mock-tests.html")],
          ("10", "social-science"): [("Class 10 Social Science mock tests", "cbse-class-10-social-science-mock-tests.html")],
          ("10", "computer-applications"): [("Class 10 Computer Applications mock tests", "cbse-class-10-computer-applications-mock-tests.html")],
          ("12", "physics"): [("Class 12 Physics mock papers", "cbse-class-12-physics-mock-papers.html")],
          ("12", "chemistry"): [("Class 12 Chemistry mock papers", "cbse-class-12-chemistry-mock-papers.html")],
          ("12", "biology"): [("Class 12 Biology mock papers", "cbse-class-12-biology-mock-papers.html")],
          ("12", "maths"): [("Class 12 Maths mock papers", "cbse-class-12-maths-mock-papers.html")]}
BANK = {("10", "maths"): "class10_maths", ("10", "science"): "class10_science", ("12", "biology"): "class12_biology",
        ("12", "chemistry"): "class12_chemistry", ("12", "maths"): "class12_maths", ("12", "physics"): "class12_physics"}


def norm(s):
    s = html.unescape(s).lower().replace("&", " and ")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def toks(s):
    return {w[:-1] if len(w) > 4 and w.endswith("s") else w for w in norm(s).split() if w not in STOP and len(w) > 2}


def text_of(path):
    return path.read_text(encoding="utf-8", errors="ignore")


def chapters():
    out = []
    for f in sorted(ROOT.glob("notes/class-*/*/*.html")):
        cls, subj = f.parts[-3].split("-")[1], f.parts[-2]
        if subj not in SUBJ:
            continue
        h = text_of(f)
        m = re.search(r"<title>(.*?)</title>", h, re.S)
        name = re.split(r"\s+Class\s+\d+|\s+\|", html.unescape(m.group(1)) if m else f.stem)[0].strip()
        heads = " ".join(re.sub("<[^>]+>", " ", x) for x in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", h, re.S)[:40])
        out.append({"name": name, "cls": cls, "subject_key": subj, "subject": SUBJ[subj],
                    "notes": SITE + f.relative_to(ROOT).as_posix(), "_kw": toks(name), "_kw2": toks(heads)})
    return out


def labs():
    import lab_registry as L
    res = []
    for l in L.labs():
        if l.get("state") != "live":
            continue
        f = ROOT / l["file"]
        if not f.exists():
            continue
        h = text_of(f)
        d = re.search(r'<meta name="description" content="([^"]*)"', h)
        res.append({"id": l["id"], "title": l["title"], "subject_key": l["subject_key"], "url": SITE + l["url"],
                    "desc": html.unescape(d.group(1)) if d else "", "_kw": toks(l["title"] + " " + (d.group(1) if d else ""))})
    return res


def practice_pages():
    out = {}
    for f in ROOT.glob("chapters/*.html"):
        if f.name == "index.html":
            continue
        m = re.match(r"(.+)-(\d+)\.html$", f.name)
        if m:
            out[(m.group(2), m.group(1))] = SITE + f.relative_to(ROOT).as_posix()
    return out


def formula_cards():
    out = []
    for f in sorted((ROOT / "formula-board" / "thumb").glob("*.webp")):
        t = re.sub(r"^\d+-formulaflash-", "", f.stem).replace("-", " ")
        nice = re.sub(r"\s*class\s*\d+$", "", re.sub(r"^\w*\d\w*\s+", "", t), flags=re.I)
        nice = re.sub(r"^(maths|physics|chemistry|biology|science)\s+", "", nice, flags=re.I)
        out.append({"title": nice.title() + " formula card", "img": SITE + f.relative_to(ROOT).as_posix(), "url": SITE + "formula-board/", "_kw": toks(t)})
    return out


def videos():
    try:
        plan = json.loads((ROOT / "longvid" / "plan.json").read_text())
    except Exception:
        return []
    items = plan if isinstance(plan, list) else plan.get("slots") or plan.get("items") or list(plan.values())
    today = date.today().isoformat()
    return [{"id": v["youtube_id"], "title": v.get("topic", ""), "date": v.get("date", ""), "cls": str(v.get("cls", "")),
             "subject": (v.get("subject") or "").lower(), "_kw": toks(v.get("topic", ""))}
            for v in items if isinstance(v, dict) and v.get("youtube_id") and v.get("date", "9999") <= today]


def quiz_for(ch):
    key = BANK.get((ch["cls"], ch["subject_key"]))
    if not key:
        return []
    try:
        qs = json.loads((ROOT / "question-bank" / f"{key}.json").read_text())["questions"]
    except Exception:
        return []
    mine = [q for q in qs if q.get("type") == "MCQ" and toks(q.get("chapter", "")) and
            len(toks(q.get("chapter", "")) & ch["_kw"]) >= max(1, min(len(ch["_kw"]), len(toks(q.get("chapter", "")))) - 0)
            and len(q.get("options", [])) == 4 and re.match(r"\(([A-D])\)", q.get("answer", ""))]
    mine = [q for q in mine if len(q["text"]) < 260 and "figure" not in q["text"].lower() and "diagram" not in q["text"].lower()]
    pick = mine[:: max(1, len(mine) // 3)][:3]
    return [{"q": q["text"], "o": [re.sub(r"^\([A-D]\)\s*", "", o) for o in q["options"]],
             "a": "ABCD".index(re.match(r"\(([A-D])\)", q["answer"]).group(1))} for q in pick]


def score(a, b, b2=frozenset()):
    return 3 * len(a & b) + len(a & b2)


def build():
    over = {}
    of = OUT / "overrides.json"
    if of.exists():
        over = json.loads(of.read_text())
    L, P, F, V = labs(), practice_pages(), formula_cards(), videos()
    byid = {l["id"]: l for l in L}
    out = []
    for ch in chapters():
        k = f"{norm(ch['name'])}|{ch['cls']}"
        o = over.get(k, {})
        cand = [l for l in L if l["subject_key"] in LAB_SUBJECTS.get(ch["subject_key"], [])]
        if ch["cls"] == "12":
            cand = [l for l in cand if "class 10" not in l["title"].lower()]
        ranked = sorted(((score(l["_kw"], ch["_kw"], ch["_kw2"]), l) for l in cand), key=lambda x: -x[0])
        best = [l for s, l in ranked if s >= 4 and l["id"] not in o.get("hide_labs", [])][:3]
        if "labs" in o:
            best = [byid[i] for i in o["labs"] if i in byid]
        practice = P.get((ch["cls"], next((s for (c, s) in P if c == ch["cls"] and toks(s.replace("-", " ")) and
                                            toks(s.replace("-", " ")) <= ch["_kw"] | toks("and")), "")))
        fc = sorted(((len(f["_kw"] & ch["_kw"]), f) for f in F), key=lambda x: -x[0])
        vids = [v for v in V if v["cls"] == ch["cls"] and len(v["_kw"] & ch["_kw"]) >= max(1, len(ch["_kw"]) - 1)]
        out.append({"name": ch["name"], "keys": sorted({norm(ch["name"])} | set(o.get("aliases", []))), "cls": ch["cls"],
                    "subject": ch["subject"], "notes": ch["notes"], "practice": practice,
                    "papers": [{"title": t, "url": SITE + u} for t, u in PAPERS.get((ch["cls"], ch["subject_key"]), [])],
                    "labs": [{"title": l["title"], "url": l["url"], "desc": l["desc"][:150], "subject": l["subject_key"],
                              "img": SITE + f"blog-links/img/{l['id'].replace('/', '__')}.webp"
                              if (OUT / "img" / f"{l['id'].replace('/', '__')}.webp").exists() else ""} for l in best],
                    "formula": [{"title": f["title"], "img": f["img"], "url": f["url"]} for s, f in fc if s >= 2][:1],
                    "videos": [{"id": v["id"], "title": v["title"]} for v in vids][:2],
                    "quiz": quiz_for(ch)})
    data = {"generated": date.today().isoformat(), "test_centre": SITE + "test-centre/", "telegram": "https://t.me/cbsemockportal",
            "chapters": out}
    OUT.mkdir(exist_ok=True)
    (OUT / "related.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return data


if __name__ == "__main__":
    d = build()
    print(f"blog links: {len(d['chapters'])} chapters, "
          f"{sum(1 for c in d['chapters'] if c['labs'])} with labs, {sum(1 for c in d['chapters'] if c['quiz'])} with a quiz, "
          f"{sum(1 for c in d['chapters'] if c['videos'])} with a video")
