#!/usr/bin/env python3
"""Long-video topic finder for the CBSEMock YouTube channel (owner's request, 21 Dec 2026).

Ranks every CBSE Class 10 / 12 chapter (syllabus.py) and every subject-wide search by what students have been
watching on YouTube in the LAST 6 MONTHS, how open the competition is, and our own signals. Exact search volumes
are not public (Google's numbers sit behind an ads account), so demand is measured the way YouTube itself shows it:

  • format    — which long-video formats students type for the chapter (YouTube search suggestions, India):
                "important questions", "one shot", "pyq", "revision", "explained" … and how high they rank
  • demand    — median views per day of the top 10 YouTube results PUBLISHED IN THE LAST 6 MONTHS for the best
                format phrase (videos made for this exam season, not old evergreen hits)
  • gap       — how many of those top 10 titles use the exact phrase (0 = wide open)
  • long      — share of long videos in that top 10 (high = students want long videos for this search)
  • ours      — Search Console impressions of our own notes page for the chapter (last 6 months), and the real
                YouTube searches that already bring viewers to our channel (Analytics, last 28 days)

score = demand (log) × gap × long-video intent × (1 + our signals). Nothing is published; this only plans.

  python3 longvid_topics.py run [--limit 40]   GitHub (needs YT_API_KEY; GSC + YouTube Analytics optional)
  python3 longvid_topics.py report [--top 30]  ranked list (text) — also written to seo/youtube/topics_report.md
  python3 longvid_topics.py status
  python3 longvid_topics.py fill [--target 40]  research engine: tops up longvid/plan.json pool (+ SEO pack per topic)

Quota: one YouTube search costs 100 of the 10,000 daily units, so each run checks --limit topics (oldest first)
and a full cycle of ~215 topics takes about 5 daily runs; after that each topic is refreshed every week or so.
Data: seo/youtube/topics.json
"""
import json
import math
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "seo" / "youtube" / "topics.json"
REPORT = ROOT / "seo" / "youtube" / "topics_report.md"
IST = timezone(timedelta(hours=5, minutes=30))
NOW = datetime.now(IST)
TODAY = NOW.date()
YT = "https://www.googleapis.com/youtube/v3/"
SIX_MONTHS = (datetime.now(timezone.utc) - timedelta(days=183)).strftime("%Y-%m-%dT00:00:00Z")
BOARD = ("10", "12")
SUBJECT_SEARCH = {  # subject-wide searches students type (subject key → spoken name)
    "class10/science": "class 10 science", "class10/maths": "class 10 maths", "class10/social-science": "class 10 sst",
    "class12/physics": "class 12 physics", "class12/chemistry": "class 12 chemistry", "class12/maths": "class 12 maths",
    "class12/biology": "class 12 biology", "class12/accountancy": "class 12 accountancy",
    "class12/economics": "class 12 economics", "class12/business-studies": "class 12 business studies",
    "class10/english": "class 10 english", "class12/english": "class 12 english",
    "class10/ai": "class 10 ai", "class12/computer-science": "class 12 computer science",
    "class11/computer-science": "class 11 computer science",
    "class10/hindi-a": "class 10 hindi", "class12/hindi-core": "class 12 hindi",
    "class12/informatics-practices": "class 12 ip", "class12/physical-education": "class 12 physical education",
    "class12/applied-maths": "class 12 applied maths", "class10/computer-applications": "class 10 computer applications",
}
# Language chapters that syllabus.py keeps as one block are searched lesson by lesson (owner 21 Dec 2026: split them).
# (subject, chapter number) → [(uid, lesson, search seed)]. Lists follow the CBSE 2026–27 syllabus (deleted lessons left out).
SPLIT = {
    ("class10/english-ll", 13): [
        ("p1", "Dust of Snow", "dust of snow class 10"), ("p2", "Fire and Ice", "fire and ice class 10"),
        ("p3", "A Tiger in the Zoo", "a tiger in the zoo class 10"), ("p4", "How to Tell Wild Animals", "how to tell wild animals class 10"),
        ("p5", "The Ball Poem", "the ball poem class 10"), ("p6", "Amanda!", "amanda class 10"),
        ("p7", "The Trees", "the trees class 10"), ("p8", "Fog", "fog poem class 10"),
        ("p9", "The Tale of Custard the Dragon", "the tale of custard the dragon class 10"),
        ("p10", "For Anne Gregory", "for anne gregory class 10")],
    ("class10/english-ll", 14): [
        ("f1", "A Triumph of Surgery", "a triumph of surgery class 10"), ("f2", "The Thief's Story", "the thief's story class 10"),
        ("f3", "The Midnight Visitor", "the midnight visitor class 10"), ("f4", "A Question of Trust", "a question of trust class 10"),
        ("f5", "Footprints without Feet", "footprints without feet class 10"),
        ("f6", "The Making of a Scientist", "the making of a scientist class 10"), ("f7", "The Necklace", "the necklace class 10"),
        ("f8", "Bholi", "bholi class 10"), ("f9", "The Book That Saved the Earth", "the book that saved the earth class 10")],
    ("class12/english-core", 11): [
        ("p1", "My Mother at Sixty-Six", "my mother at sixty six class 12"), ("p2", "Keeping Quiet", "keeping quiet class 12"),
        ("p3", "A Thing of Beauty", "a thing of beauty class 12"), ("p4", "A Roadside Stand", "a roadside stand class 12"),
        ("p5", "Aunt Jennifer's Tigers", "aunt jennifer's tigers class 12")],
    ("class10/hindi-a", 4): [
        ("k1", "सूरदास के पद", "surdas ke pad class 10"),
        ("k2", "राम-लक्ष्मण-परशुराम संवाद", "ram lakshman parshuram samvad class 10"),
        ("k3", "आत्मकथ्य", "atmakathya class 10"), ("k4", "उत्साह और अट नहीं रही है", "utsah class 10"),
        ("k5", "यह दंतुरित मुसकान और फसल", "yah danturit muskan class 10"), ("k6", "संगतकार", "sangatkar class 10")],
    ("class10/hindi-a", 5): [
        ("g1", "नेताजी का चश्मा", "netaji ka chashma class 10"), ("g2", "बालगोबिन भगत", "balgobin bhagat class 10"),
        ("g3", "लखनवी अंदाज़", "lakhnavi andaz class 10"), ("g4", "एक कहानी यह भी", "ek kahani yah bhi class 10"),
        ("g5", "नौबतखाने में इबादत", "naubatkhane mein ibadat class 10"), ("g6", "संस्कृति", "sanskriti class 10")],
    ("class10/hindi-a", 6): [
        ("r1", "माता का अँचल", "mata ka anchal class 10"), ("r2", "साना साना हाथ जोड़ि", "sana sana hath jodi class 10"),
        ("r3", "मैं क्यों लिखता हूँ", "main kyon likhta hoon class 10")],
}
# Frozen subjects (owner 21 Dec 2026: include them in the video pool). Their site pages stay untouched — videos only
# READ resources/ai-x.html and resources/cs-xii.html for material. Units from the CBSE 2026–27 syllabus PDFs
# (417 AI Class X; 083 Computer Science Class XII).
EXTRA = {
    "class10/ai": ("10", "Artificial Intelligence", "resources/ai-x.html", "cbse-class-10-ai-mock-papers.html", [
        ("u1", "AI Project Cycle and Ethical Frameworks for AI", "ai project cycle class 10"),
        ("u2", "Advanced Concepts of Modeling in AI", "modelling in ai class 10"),
        ("u3", "Evaluating Models", "evaluation class 10 ai"),
        ("u4", "Statistical Data", "statistical data class 10 ai"),
        ("u5", "Computer Vision", "computer vision class 10"),
        ("u6", "Natural Language Processing", "natural language processing class 10"),
        ("u7", "Advance Python", "python class 10 ai")]),
    "class12/computer-science": ("12", "Computer Science", "resources/cs-xii.html", "cbse-class-12-computer-science-mock-papers.html", [
        ("u1a", "Python Revision Tour", "python revision tour class 12"),
        ("u1b", "Functions in Python", "functions in python class 12"),
        ("u1c", "Exception Handling", "exception handling class 12"),
        ("u1d", "File Handling: Text Files", "file handling class 12"),
        ("u1e", "Binary Files (pickle)", "binary file handling class 12"),
        ("u1f", "CSV Files", "csv file handling class 12"),
        ("u1g", "Stack using Lists", "stack in python class 12"),
        ("u2", "Computer Networks", "computer networks class 12"),
        ("u3a", "Database Concepts and Relational Model", "database concepts class 12"),
        ("u3b", "SQL Queries, Functions and Joins", "sql class 12"),
        ("u3c", "Interface Python with MySQL", "interface python with mysql class 12")]),
    # Class 11 CS (083) — owner 21 Dec 2026: core topics that carry into Class 12 and are searched all year
    "class11/computer-science": ("11", "Computer Science", "resources/cs-xii.html", "cbse-class-12-computer-science-mock-papers.html", [
        ("u1a", "Boolean Logic and Logic Gates", "boolean algebra class 11"),
        ("u1b", "Number Systems and Conversions", "number system class 11 computer science"),
        ("u1c", "Encoding Schemes (ASCII, ISCII, Unicode)", "encoding schemes class 11"),
        ("u2a", "Flow of Control in Python", "flow of control class 11"),
        ("u2b", "Strings in Python", "strings in python class 11"),
        ("u2c", "Lists in Python", "list in python class 11"),
        ("u2d", "Tuples in Python", "tuples in python class 11"),
        ("u2e", "Dictionaries in Python", "dictionary in python class 11"),
        ("u2f", "Python Modules (math, random, statistics)", "python modules class 11"),
        ("u3", "Society, Law and Ethics", "society law and ethics class 11")]),
    # Owner 21 Dec 2026: subjects the site does not cover yet, added for videos (units from the CBSE 2026–27 syllabus).
    "class12/informatics-practices": ("12", "Informatics Practices", None, None, [
        ("u1a", "Pandas Series", "pandas series class 12 ip"),
        ("u1b", "Pandas DataFrame", "dataframe class 12 ip"),
        ("u1c", "Importing and Exporting CSV with Pandas", "csv pandas class 12 ip"),
        ("u1d", "Data Visualisation with Matplotlib", "data visualisation class 12 ip"),
        ("u2a", "SQL Functions (Math, Text, Date)", "sql functions class 12 ip"),
        ("u2b", "SQL Aggregates, GROUP BY, ORDER BY and Joins", "group by sql class 12 ip"),
        ("u3", "Introduction to Computer Networks", "computer networks class 12 ip"),
        ("u4", "Societal Impacts", "societal impacts class 12 ip")]),
    "class12/physical-education": ("12", "Physical Education", None, None, [
        ("u1", "Management of Sporting Events", "management of sporting events class 12"),
        ("u2", "Children and Women in Sports", "children and women in sports class 12"),
        ("u3", "Yoga as Preventive Measure for Lifestyle Disease", "yoga as preventive measure class 12"),
        ("u4", "Physical Education and Sports for CWSN", "cwsn class 12 physical education"),
        ("u5", "Sports and Nutrition", "sports and nutrition class 12"),
        ("u6", "Test and Measurement in Sports", "test and measurement in sports class 12"),
        ("u7", "Physiology and Injuries in Sports", "physiology and injuries in sports class 12"),
        ("u8", "Biomechanics and Sports", "biomechanics and sports class 12"),
        ("u9", "Psychology and Sports", "psychology and sports class 12"),
        ("u10", "Training in Sports", "training in sports class 12")]),
    "class12/applied-maths": ("12", "Applied Mathematics", None, None, [
        ("u1", "Numbers, Quantification and Numerical Applications", "numerical applications class 12 applied maths"),
        ("u2", "Algebra: Matrices and Determinants", "matrices class 12 applied maths"),
        ("u3", "Calculus", "calculus class 12 applied maths"),
        ("u4", "Probability Distributions", "probability distribution class 12 applied maths"),
        ("u5", "Inferential Statistics", "inferential statistics class 12 applied maths"),
        ("u6", "Index Numbers and Time-based Data", "time based data class 12 applied maths"),
        ("u7", "Financial Mathematics", "financial mathematics class 12 applied maths"),
        ("u8", "Linear Programming", "linear programming class 12 applied maths")]),
    "class12/hindi-core": ("12", "Hindi Core", None, None, [
        ("a1", "आत्म-परिचय, एक गीत (हरिवंश राय बच्चन)", "aatma parichay class 12"),
        ("a2", "पतंग (आलोक धन्वा)", "patang class 12 hindi"),
        ("a3", "कविता के बहाने, बात सीधी थी पर (कुँवर नारायण)", "kavita ke bahane class 12"),
        ("a4", "कैमरे में बंद अपाहिज (रघुवीर सहाय)", "camere mein band apahij class 12"),
        ("a5", "उषा (शमशेर बहादुर सिंह)", "usha class 12 hindi"),
        ("a6", "बादल राग (निराला)", "badal raag class 12"),
        ("a7", "कवितावली, लक्ष्मण-मूर्च्छा और राम का विलाप (तुलसीदास)", "kavitavali class 12"),
        ("a8", "रुबाइयाँ, गज़ल (फ़िराक़ गोरखपुरी)", "rubaiyan class 12"),
        ("a9", "छोटा मेरा खेत, बगुलों के पंख (उमाशंकर जोशी)", "chhota mera khet class 12"),
        ("b1", "भक्तिन", "bhaktin class 12"), ("b2", "बाज़ार दर्शन", "bazar darshan class 12"),
        ("b3", "काले मेघा पानी दे", "kale megha pani de class 12"), ("b4", "पहलवान की ढोलक", "pahalwan ki dholak class 12"),
        ("b5", "शिरीष के फूल", "shirish ke phool class 12"), ("b6", "श्रम-विभाजन और जाति-प्रथा", "shram vibhajan aur jati pratha class 12"),
        ("v1", "सिल्वर वैडिंग", "silver wedding class 12"), ("v2", "जूझ", "joojh class 12"),
        ("v3", "अतीत में दबे पाँव", "ateet mein dabe paon class 12")]),
}
FORMATS = [("important questions", 1.0), ("one shot", 0.95), ("pyq", 0.9), ("revision", 0.85), ("previous year questions", 0.9),
           ("most important questions", 1.0), ("explained", 0.7), ("full chapter", 0.8), ("numericals", 0.85), ("derivations", 0.85),
           ("case study", 0.8), ("mcq", 0.75), ("question answer", 0.8)]
WE_MAKE = {"important questions", "most important questions", "pyq", "previous year questions"}   # our long-video format
UNFIT = re.compile(r"pdf|notes|handwritten|ppt|mind ?map|\bisc\b|\bicse\b|\bup board\b|\bbihar\b|\bmp board\b|\brbse\b|\bhbse\b|"
                   r"\bwbbse\b|\bmaharashtra\b|\bstate board\b|\bssc\b|\bhsc\b|[^\x00-\x7Fऀ-ॿ]", re.I)
BRANDS = re.compile(r"\b(pw|physics ?wallah|vedantu|unacademy|byju|allen|aakash|magnet ?brains|toppr|doubtnut|"
                    r"khan ?academy|dear ?sir|vidyakul|educart|one ?roof|teachoo|learn ?cbse|apni ?kaksha|next toppers)\b", re.I)


def jload(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


def get(url, params):
    url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def suggest(q):
    for _ in range(2):
        try:
            d = get("https://suggestqueries.google.com/complete/search", {"client": "firefox", "ds": "yt", "hl": "en", "gl": "in", "q": q})
            time.sleep(0.4)
            return [x for x in d[1] if isinstance(x, str)]
        except Exception:
            time.sleep(2)
    return []


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", (s or "").lower())).strip()


# ── the topics ───────────────────────────────────────────────────────────────
def short_title(t):
    t = re.sub(r"\(.*?\)", "", t)
    t = t.replace("&", "and")
    return re.sub(r"\s+", " ", t).strip(" ,.-").lower()


def topics():
    import syllabus
    out = {}
    for c in syllabus.chapters():
        if c["subject"] in syllabus.FROZEN or c["class"] not in BOARD:
            continue
        lessons = SPLIT.get((c["subject"], c["number"]))
        if lessons:
            for uid, title, seed in lessons:
                out[f"{c['id']}/{uid}"] = {"kind": "chapter", "subject": c["subject"], "subject_name": c["subject_name"],
                                           "class": c["class"], "number": f"{c['number']}.{uid}", "title": title,
                                           "seed": seed, "part_of": c["title"]}
            continue
        key = c["id"]
        out[key] = {"kind": "chapter", "subject": c["subject"], "subject_name": c["subject_name"], "class": c["class"],
                    "number": c["number"], "title": c["title"], "seed": f"{short_title(c['title'])} class {c['class']}",
                    "notes": f"notes/class-{c['class']}/{c['subject'].split('/')[1]}/{c['slug']}.html"}
    for sk, (cls, name, source, practice, units) in EXTRA.items():
        for uid, title, seed in units:
            out[f"{sk}/{uid}"] = {"kind": "chapter", "subject": sk, "subject_name": name, "class": cls, "number": uid,
                                  "title": title, "seed": seed, "source": source, "practice": practice}
    for sk, spoken in SUBJECT_SEARCH.items():
        out[f"subject/{sk}"] = {"kind": "subject", "subject": sk, "class": sk[5:7], "title": spoken, "seed": spoken}
    return out


# ── signals ──────────────────────────────────────────────────────────────────
def best_format(seed, sug):
    """Which long-video format phrases students type for this seed, scored by suggestion rank and format weight."""
    found = []
    for i, s in enumerate(sug):
        ns = norm(s)
        if UNFIT.search(s) or BRANDS.search(s) or not ns.startswith(norm(seed).split(" class")[0][:12]):
            continue
        for f, w in FORMATS:
            if f in ns:
                found.append((round(w * (1 - i / 20), 3), s, f))
                break
    found.sort(reverse=True)
    return found


def compete(q, key):
    s = get(YT + "search", {"part": "snippet", "q": q, "type": "video", "maxResults": 10, "regionCode": "IN",
                            "relevanceLanguage": "en", "publishedAfter": SIX_MONTHS, "key": key})
    items = [i for i in s.get("items", []) if i.get("id", {}).get("videoId")]
    ids = [i["id"]["videoId"] for i in items]
    stats = {}
    if ids:
        v = get(YT + "videos", {"part": "statistics,snippet,contentDetails", "id": ",".join(ids), "key": key})
        for x in v.get("items", []):
            pub = datetime.fromisoformat(x["snippet"]["publishedAt"].replace("Z", "+00:00"))
            age = max(1, (datetime.now(timezone.utc) - pub).days)
            dur = x["contentDetails"].get("duration", "")
            m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", dur)
            secs = (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 0
            stats[x["id"]] = {"vpd": int(x["statistics"].get("viewCount", 0)) / age, "secs": secs,
                              "title": x["snippet"]["title"], "channel": x["snippet"]["channelTitle"]}
    nq = norm(q)
    rows = [stats[i] | {"exact": nq in norm(stats[i]["title"])} for i in ids if i in stats]
    vpd = [r["vpd"] for r in rows]
    return {"results": len(rows), "vpd_median": round(statistics.median(vpd), 1) if vpd else 0,
            "vpd_top": round(max(vpd), 1) if vpd else 0, "exact": sum(r["exact"] for r in rows),
            "long_share": round(sum(1 for r in rows if r["secs"] >= 600) / len(rows), 2) if rows else 0,
            "top": [{"title": r["title"][:90], "channel": r["channel"][:40], "vpd": round(r["vpd"]), "min": round(r["secs"] / 60)} for r in rows[:5]],
            "checked": str(TODAY)}


def gsc_pages():
    """Impressions per notes page, last 6 months (needs GSC_SERVICE_ACCOUNT_JSON)."""
    try:
        import build_admin_data as B
        tok = B.google_token("https://www.googleapis.com/auth/webmasters.readonly")
        site = os.environ.get("GSC_PROPERTY") or "https://cbsemock.org.in/"
        url = f"https://www.googleapis.com/webmasters/v3/sites/{urllib.parse.quote(site, safe='')}/searchAnalytics/query"
        body = {"startDate": str(TODAY - timedelta(days=183)), "endDate": str(TODAY - timedelta(days=3)), "dimensions": ["page"], "rowLimit": 5000}
        rows = B.post_json(url, body, tok).get("rows", [])
        return {r["keys"][0].split("cbsemock.org.in/")[-1]: r["impressions"] for r in rows}
    except Exception as e:
        print("[topics] Search Console skipped:", str(e)[:120])
        return {}


def channel_terms():
    try:
        import yt_seo
        tok = yt_seo.manage_token()
        return yt_seo.search_terms(tok) or [] if tok else []
    except Exception as e:
        print("[topics] channel search terms skipped:", str(e)[:120])
        return []


# ── score ────────────────────────────────────────────────────────────────────
def score(t):
    c = t.get("competition")
    if not c or not c.get("results"):
        return None
    demand = math.log10(1 + c["vpd_median"])                 # 1 000 views/day → 3.0
    gap = 0.35 + 0.65 * (10 - min(10, c["exact"])) / 10     # 0 exact → 1.0, 10 exact → 0.35
    long_intent = 0.5 + 0.5 * c["long_share"]                # all long videos → 1.0
    ours = 1 + min(0.5, math.log10(1 + t.get("gsc_impr", 0)) / 8) + (0.3 if t.get("channel_hits") else 0)
    return round(demand * gap * long_intent * ours * t.get("format_weight", 0.8), 3)


def run(limit):
    key = os.environ.get("YT_API_KEY", "").strip()
    D = jload(OUT, {"topics": {}})
    T = topics()
    for k in [k for k in D["topics"] if k not in T]:   # a block that was split into lessons, or a dropped topic
        del D["topics"][k]
    for k, v in T.items():
        D["topics"].setdefault(k, {}).update({kk: vv for kk, vv in v.items()})
    gsc = gsc_pages()
    terms = channel_terms()
    if gsc:
        for k, t in D["topics"].items():
            if t.get("notes"):
                t["gsc_impr"] = gsc.get(t["notes"], 0)
    if terms:
        D["channel_terms"] = terms
        for t in D["topics"].values():
            words = [w for w in norm(t["title"]).split() if len(w) > 3][:3]
            t["channel_hits"] = [q for q, n in terms if words and all(w in norm(q) for w in words[:2])]
    order = sorted(D["topics"], key=lambda k: D["topics"][k].get("checked", "0000"))
    done = 0
    for k in order[:limit]:
        t = D["topics"][k]
        sug = suggest(t["seed"]) + suggest(t["seed"] + " important") + suggest(t["seed"] + " one shot")
        sug = list(dict.fromkeys(sug))
        fmts = best_format(t["seed"], sug)
        t["suggestions"] = [s for s in sug if not UNFIT.search(s) and not BRANDS.search(s)][:20]
        t["formats"] = [{"phrase": s, "format": f, "w": w} for w, s, f in fmts[:6]]
        # Demand is measured on the format we make (owner, 2 Jan 2027 — seo/youtube/compare/real10: Real Numbers was picked
        # on "one shot" demand, ~6,000 views/day, but our important-questions video competes where the median is ~340).
        ours = [x for x in fmts if x[2] in WE_MAKE]
        q = ours[0][1] if ours else f"{t['seed']} important questions"
        t["keyword"], t["format_weight"] = q, (ours[0][0] if ours else 0.6)
        if key:
            try:
                t["competition"] = compete(q, key)
            except urllib.error.HTTPError as e:
                print("[topics] YouTube search refused:", e.code, e.read().decode()[:150])
                break
        t["checked"] = str(TODAY)
        t["score"] = score(t)
        done += 1
    for t in D["topics"].values():
        t["score"] = score(t)
    D["updated"] = str(TODAY)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_report(D)
    print(f"[topics] checked {done} topics · {sum(1 for t in D['topics'].values() if t.get('score'))}/{len(D['topics'])} scored")


def write_report(D, top=40):
    rows = sorted([t for t in D["topics"].values() if t.get("score")], key=lambda t: -t["score"])
    L = [f"# Long-video topics ranked by YouTube demand (last 6 months)", "",
         f"Updated {D.get('updated')} · {len(rows)} of {len(D['topics'])} topics measured so far. "
         "Demand = median views/day of the top 10 YouTube results published in the last 6 months (India) for the keyword; "
         "exact = how many of those titles already use the keyword; long = share of videos ≥ 10 min.", "",
         "| # | Topic | Class | Keyword | Views/day | Exact | Long | Our notes impr. | Score |", "|---|---|---|---|---|---|---|---|---|"]
    for i, t in enumerate(rows[:top], 1):
        c = t["competition"]
        L.append(f"| {i} | {t['title']} | {t['class']} | {t['keyword']} | {c['vpd_median']:,.0f} | {c['exact']} | {int(c['long_share'] * 100)}% | "
                 f"{t.get('gsc_impr', '–')} | {t['score']} |")
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    return L


# ---------- research engine: keep the long-video ready pool full (owner's request, 23 Dec 2026) ----------
PLAN = ROOT / "longvid" / "plan.json"
CORE = {"class10/science", "class10/maths", "class12/physics", "class12/chemistry", "class12/maths", "class12/biology"}
STUDY = set("class th cbse board important questions question answers answer topics topic revision rapid one shot pyq pyqs "
            "previous year hindi english chapter ch numericals numerical mcq mcqs explained explanation derivation derivations "
            "ncert solutions solution extra full complete short long exam marks most expected case based assertion reason "
            "and of the in for with a to all part lecture 10 12 10th 12th maths math science".split())
YEAR = re.compile(r"\b20\d\d\b|\b\d\d-\d\d\b")


def weight(t):
    """Board importance on top of YouTube demand, so a crowded but essential chapter is never left out."""
    if t["class"] not in BOARD:
        return 0.5
    if t["subject"] in CORE:
        return 1.3
    if re.search(r"hindi|physical-education|applied", t["subject"]):
        return 0.85
    return 1.0


def research(t):
    """The SEO pack a video build starts from: real student searches only, no year, no other channel's name."""
    clean = lambda q: re.sub(r"\s+", " ", YEAR.sub("", q)).strip()
    own = set(norm(t["title"] + " " + t.get("seed", "") + " " + (t.get("subject_name") or "")).split())
    fits = lambda q: all(w in own or w in STUDY for w in norm(q).split())      # drops teacher / channel names, JEE / NEET
    searches = list(dict.fromkeys(clean(q) for q in t.get("suggestions", []) if clean(q) and fits(clean(q))))[:12]
    name, cls = re.sub(r"\s+", " ", re.sub(r"\(.*?\)|^[A-Za-z]+: ", "", t["title"])).strip(" ,.-?"), t["class"]
    subj = (t.get("subject_name") or "").split(" (")[0]
    tags = list(dict.fromkeys([f"{name.lower()} class {cls}", f"{name.lower()} important questions",
                               f"class {cls} {subj.lower()} important questions"]
                              + [q for q in searches if not re.search(r"one shot|full|complete|lecture", q)][:7] + [f"cbse board {subj.lower()}"]))
    return {"keyword": clean(t.get("keyword") or f"{name} class {cls} important questions"), "searches": searches,
            "title": f"{name} Class {cls} Important Questions + 3 Mistakes | CBSE Board",
            "tags": tags[:12], "hashtags": [f"#CBSEClass{cls}", "#" + re.sub(r"[^A-Za-z]", "", subj.title()), "#CBSEBoard"],
            "measured": t.get("checked")}


def fill(target=40, most=10):
    """Add the best-ranked chapters that no slot or pool entry covers yet, until `target` pool topics are unclaimed;
    refresh the research pack of every unclaimed pool entry. Builds take pool entries in list order."""
    D, P = jload(OUT, {"topics": {}}), jload(PLAN, {})
    pool = P.setdefault("pool", [])
    key = lambda c, s: (c, re.sub(r"[^a-z0-9]", "", s.split("—")[0].lower()))
    have = {key(x["cls"], x["topic"]) for x in P.get("slots", []) + pool if x.get("topic")}
    by_title = {key(t["class"], short_title(t["title"])): t for t in D["topics"].values() if t["kind"] == "chapter"}
    by_title.update({key(t["class"], t["title"]): t for t in D["topics"].values() if t["kind"] == "chapter"})
    for x in pool:
        t = by_title.get(key(x["cls"], x["topic"]))
        if t and not x.get("spec") and t.get("suggestions"):
            x["research"] = research(t)
    rank = sorted((t for t in D["topics"].values() if t["kind"] == "chapter" and t.get("score") and t["class"] in BOARD
                   and key(t["class"], t["title"]) not in have and key(t["class"], short_title(t["title"])) not in have),
                  key=lambda t: -t["score"] * weight(t))
    open_ = sum(1 for x in pool if not x.get("spec"))
    k = max([x["k"] for x in pool] or [0])
    added = []
    for t in rank:
        if open_ >= target or len(added) >= most:
            break
        k += 1
        subj = (t.get("subject_name") or "").split(" (")[0]
        pool.append({"k": k, "topic": f"{research(t)['title'].split(' Class ')[0]} — Important Questions", "cls": t["class"], "subject": subj,
                     "spec": None, "date": "pool", "why": f"research engine {TODAY}: score {t['score']} × weight {weight(t)}",
                     "research": research(t)})
        open_ += 1
        added.append(pool[-1]["topic"] + f" (Class {t['class']})")
    PLAN.write_text(json.dumps(P, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[fill] {len(added)} added · {open_} pool topics waiting", *("  + " + a for a in added), sep="\n")


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    if a[0] == "run":
        run(int(a[a.index("--limit") + 1]) if "--limit" in a else 40)
    elif a[0] == "fill":
        fill(int(a[a.index("--target") + 1]) if "--target" in a else 40)
    elif a[0] == "report":
        D = jload(OUT, {"topics": {}})
        print("\n".join(write_report(D, int(a[a.index("--top") + 1]) if "--top" in a else 30)))
    else:
        D = jload(OUT, {"topics": {}})
        T = topics()
        print(f"{len(T)} topics · measured {sum(1 for t in D['topics'].values() if t.get('competition'))} · updated {D.get('updated')}")
