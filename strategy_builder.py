#!/usr/bin/env python3
"""Strategy builder — a closed search loop for cbsemock.org.in: sense → decide → act → learn.

Every week (strategy.yml, Monday morning) this reads what students actually typed into Google, finds where the site
is close to winning, and writes a ranked to-do list. A writer run (scheduled task "CBSEMock SEO strategist") turns
the top items into changes in seo/overrides.json; seo_apply.py puts them on the pages at publish time (source files
are never edited, so every change is reversible). Three weeks later this script measures each change against the
three weeks before it and keeps it or rolls it back by itself.

  python3 strategy_builder.py run              fetch Search Console (needs GSC_SERVICE_ACCOUNT_JSON) + analyse + evaluate
  python3 strategy_builder.py analyse          re-run the analysis on the saved demand data (no network)
  python3 strategy_builder.py status           print the current plan

Files (all in seo/strategy/):
  demand.json        query × page rows, last 28 days and the 28 before (Search Console)
  latest.json        the plan: summary, ranked opportunities, content briefs, season calendar, experiment results
  experiments.json   every measured change and its verdict (kept / rolled back / extended)

Opportunity types (estimated extra clicks a month decide the order):
  near-top      a page ranks 4–20 for a query with real impressions → answer block + title/description that uses
                the student's words + links from related strong pages
  low-ctr       a page ranks 1–5 but gets far fewer clicks than that position normally earns → title/description test
  gap           students search for something no page answers well (best position > 20) → content brief for the
                right channel (chapter notes, WHY reel, blog article, Quora answer)
  split         two pages compete for the same query → strengthen one, link the other to it
  season        an exam event is 2–6 weeks away → pages for it are refreshed and linked from the home page first
  asks          what students type into Google about each chapter / lab (Google's own search suggestions), so a
                page can answer those exact questions before it ranks for them — works even while Search Console
                data is still thin for a young site
"""
import json
import os
import re
import sys
import urllib.parse
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "seo" / "strategy"
OVR = ROOT / "seo" / "overrides.json"
IST = timezone(timedelta(hours=5, minutes=30))
TODAY = datetime.now(IST).date()
SITE = "https://cbsemock.org.in"

# Typical organic click-through rate by position (blend of public studies) — used to size opportunities and to
# judge experiments fairly when a page's position moves.
CTR = {1: .28, 2: .155, 3: .11, 4: .08, 5: .062, 6: .048, 7: .039, 8: .032, 9: .027, 10: .024}


def exp_ctr(pos):
    p = max(1.0, float(pos))
    if p <= 10:
        lo, hi = int(p), min(10, int(p) + 1)
        return CTR[lo] + (CTR[hi] - CTR[lo]) * (p - lo)
    return max(.002, .02 * (0.8 ** (p - 10)))


# CBSE / JEE / NEET calendar 2026–27 (dates from official notices where published; check yearly)
SEASON = [
    ("2027-01-01", "2027-02-13", "CBSE practical exams (Classes 10 and 12)", r"virtual-labs/|/lab|practical"),
    ("2027-01-21", "2027-01-30", "JEE Main session 1", r"test-centre|jee|pyq"),
    ("2027-02-17", "2027-03-20", "CBSE board theory exams", r"mock-(papers|tests)|notes/|formula|sample"),
    ("2027-04-02", "2027-04-09", "JEE Main session 2", r"test-centre|jee|pyq"),
    ("2027-05-02", "2027-05-02", "NEET UG", r"test-centre|neet|biology|pyq"),
]

FROZEN_STRICT = {"resources/physics-xii-new.html"}
FROZEN_ADDITIVE = {"resources/ai-x.html", "resources/cs-xii.html", "cbse-class-10-ai-mock-papers.html",
                   "cbse-class-12-computer-science-mock-papers.html"}


def rel(url):
    p = urllib.parse.urlparse(url).path.lstrip("/")
    return p + "index.html" if (p == "" or p.endswith("/")) else p


def load(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


# ── sense ──────────────────────────────────────────────────────────────────────────────────────────────────
def gsc(body):
    import build_admin_data as B
    tok = B.google_token("https://www.googleapis.com/auth/webmasters.readonly")
    if not tok:
        raise SystemExit("[strategy] no Search Console credentials (GSC_SERVICE_ACCOUNT_JSON)")
    prop = os.environ.get("GSC_PROPERTY") or SITE + "/"
    url = f"https://www.googleapis.com/webmasters/v3/sites/{urllib.parse.quote(prop, safe='')}/searchAnalytics/query"
    rows, start = [], 0
    while True:
        r = B.post_json(url, {**body, "rowLimit": 25000, "startRow": start}, tok).get("rows", [])
        rows += r
        if len(r) < 25000:
            return rows
        start += 25000


def fetch():
    end = TODAY - timedelta(days=2)
    cur = (end - timedelta(days=27), end)
    prev = (cur[0] - timedelta(days=28), cur[0] - timedelta(days=1))
    def grab(a, b):
        return [{"q": r["keys"][0], "p": rel(r["keys"][1]), "c": r["clicks"], "i": r["impressions"], "pos": round(r["position"], 1)}
                for r in gsc({"startDate": str(a), "endDate": str(b), "dimensions": ["query", "page"]})]
    d = {"fetched": datetime.now(IST).isoformat(timespec="minutes"), "range": [str(cur[0]), str(cur[1])],
         "prev_range": [str(prev[0]), str(prev[1])], "rows": grab(*cur), "prev": grab(*prev)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "demand.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[strategy] Search Console: {len(d['rows'])} query×page rows (28 days), {len(d['prev'])} the 28 before")
    return d


def page_window(page, a, b):
    rows = gsc({"startDate": str(a), "endDate": str(b), "dimensions": ["page"],
                "dimensionFilterGroups": [{"filters": [{"dimension": "page", "operator": "equals",
                                                        "expression": SITE + "/" + (page[:-10] if page.endswith("index.html") else page)}]}]})
    if not rows:
        return {"c": 0, "i": 0, "pos": 0}
    r = rows[0]
    return {"c": r["clicks"], "i": r["impressions"], "pos": round(r["position"], 1)}


# ── sense, part 2: what students ask about each chapter and lab (Google search suggestions) ──
def _suggest(q):
    import time
    import urllib.request
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "hl": "en", "gl": "in", "q": q})
    for _ in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
                data = json.loads(r.read().decode("utf-8", "ignore"))
            time.sleep(0.6)
            return [x for x in data[1] if x.lower() != q.lower()]
        except Exception:
            time.sleep(3)
    return []


def live_page(path):
    f = ROOT / path
    if not f.exists():
        return False
    head = f.read_text(encoding="utf-8", errors="ignore")[:6000]
    return "noindex" not in head


def suggest_all(limit=None):
    import syllabus
    import lab_registry as LR
    seeds = []
    for c in syllabus.chapters():
        page = f"notes/class-{c['class']}/{c['subject'].split('/')[1]}/{c['slug']}.html"
        if not live_page(page):
            continue
        t, n = c["title"], c["class"]
        seeds.append((page, f"{t} chapter (Class {n} {c['subject_name']})", [f"{t} class {n}", f"{t} class {n} important questions", f"what is {t.lower()}"]))
    for lab in LR.labs():
        if lab["state"] == "live":
            seeds.append((lab["file"], f"{lab['title']} lab", [f"{lab['title']} experiment", f"{lab['title']} practical"]))
    seeds = seeds[:limit] if limit else seeds
    out = {}
    for page, label, qs in seeds:
        got = []
        for q in qs:
            for x in _suggest(q):
                if x not in got:
                    got.append(x)
        if got:
            out[page] = {"label": label, "asks": got[:15]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "suggest.json").write_text(json.dumps({"fetched": str(TODAY), "pages": out}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"[strategy] search suggestions: {sum(len(v['asks']) for v in out.values())} student searches for {len(out)} chapter/lab pages")
    return out


# ── decide ─────────────────────────────────────────────────────────────────────────────────────────────────
def channel_for(q):
    s = q.lower()
    if s.startswith("why ") or " why " in s:
        return "WHY reel + blog article"
    if re.search(r"formula|identit|equation", s):
        return "formula card + chapter notes"
    if re.search(r"jee|neet|mock test|test series|pyq|previous year", s):
        return "Test Centre / PYQ page"
    if re.search(r"lab|practical|experiment|activity", s):
        return "virtual lab"
    if re.search(r"class\s*(9|10|11|12)|chapter|notes|ncert|cbse", s):
        return "chapter notes + Quora answer"
    return "blog article + Quora answer"


def analyse(d):
    rows, prev = d.get("rows", []), d.get("prev", [])
    ovr = load(OVR, {"pages": {}})["pages"]
    pages = [p for p in (ROOT.rglob("*.html")) if ".git" not in p.parts and "_site" not in p.parts]
    exists = {str(p.relative_to(ROOT)) for p in pages}
    by_q = defaultdict(list)
    for r in rows:
        by_q[r["q"]].append(r)
    prev_q = defaultdict(lambda: [0, 0])
    for r in prev:
        prev_q[r["q"]][0] += r["c"]
        prev_q[r["q"]][1] += r["i"]
    ops = []
    small = sum(r["i"] for r in rows) < 3000           # young site: act on smaller signals
    for q, rs in by_q.items():
        best = min(rs, key=lambda r: r["pos"])
        imp = sum(r["i"] for r in rs)
        clicks = sum(r["c"] for r in rs)
        page = best["p"]
        if page in FROZEN_STRICT or page not in exists:
            continue
        trend = imp - prev_q[q][1]
        if 4 <= best["pos"] <= 20 and best["i"] >= (3 if small else 10):
            gain = best["i"] * (exp_ctr(3) - exp_ctr(best["pos"]))
            ops.append({"type": "near-top", "query": q, "page": page, "impressions": best["i"], "clicks": best["c"],
                        "position": best["pos"], "trend": trend, "gain": round(gain, 1),
                        "do": "answer block for this exact question + title/description in the student's words + 2–3 links from related pages"})
        elif best["pos"] < 4 and best["i"] >= 40 and best["c"] / best["i"] < 0.5 * exp_ctr(best["pos"]):
            gain = best["i"] * (exp_ctr(best["pos"]) - best["c"] / best["i"])
            ops.append({"type": "low-ctr", "query": q, "page": page, "impressions": best["i"], "clicks": best["c"],
                        "position": best["pos"], "trend": trend, "gain": round(gain, 1),
                        "do": "test a clearer title and description that promise exactly what the page gives"})
        elif best["pos"] > 20 and imp >= 15:
            ops.append({"type": "gap", "query": q, "page": page, "impressions": imp, "clicks": clicks, "position": best["pos"],
                        "trend": trend, "gain": round(imp * exp_ctr(8), 1), "channel": channel_for(q),
                        "do": "new content that answers this search directly, then link it from the closest page"})
        competing = [r for r in rs if r["i"] >= 10]
        if len(competing) >= 2 and imp >= 30:
            ops.append({"type": "split", "query": q, "page": page, "others": [r["p"] for r in competing if r["p"] != page][:3],
                        "impressions": imp, "clicks": clicks, "position": best["pos"], "trend": trend,
                        "gain": round(imp * 0.3 * exp_ctr(best["pos"]), 1),
                        "do": "make the best page the clear answer; link the others to it with the query as link text"})
    for o in ops:
        st = ovr.get(o["page"], {})
        o["acted"] = bool(st) and o["query"].lower() in json.dumps(st, ensure_ascii=False).lower()
        o["frozen"] = o["page"] in FROZEN_ADDITIVE
    ops.sort(key=lambda o: -o["gain"])
    # one entry per page for page-level work, keep all gaps
    seen, plan = set(), []
    for o in ops:
        k = (o["type"], o["page"]) if o["type"] != "gap" else ("gap", o["query"])
        if k in seen:
            continue
        seen.add(k)
        plan.append(o)
    season = []
    for a, b, name, rx in SEASON:
        da, db = date.fromisoformat(a), date.fromisoformat(b)
        lead = (da - TODAY).days
        if -1 * (db - da).days <= lead <= 45:
            hot = sorted({r["p"] for r in rows if re.search(rx, r["p"])}, key=lambda p: -sum(x["i"] for x in rows if x["p"] == p))[:6]
            season.append({"event": name, "from": a, "to": b, "days_to_go": lead, "pages": hot})
    sug = load(OUT / "suggest.json", {"pages": {}})["pages"]
    gsc_pages = defaultdict(int)
    for r in rows:
        gsc_pages[r["p"]] += r["i"]
    asks = []
    for page, v in sug.items():
        done = {a.get("q", "").lower() for a in ovr.get(page, {}).get("answers", [])}
        asks.append({"type": "asks", "page": page, "label": v["label"], "asks": v["asks"], "answered": len(done),
                     "impressions": gsc_pages.get(page, 0),
                     "board": 1 if re.search(r"notes/class-(10|12)/(science|maths|physics|chemistry|biology|social-science)", page) else 0})
    asks.sort(key=lambda a: (a["answered"] > 0, -a["board"], -a["impressions"], -len(a["asks"])))
    tot = lambda R: (sum(r["c"] for r in R), sum(r["i"] for r in R))
    c1, i1 = tot(rows)
    c0, i0 = tot(prev)
    return {"built": datetime.now(IST).isoformat(timespec="minutes"), "range": d.get("range"),
            "summary": {"clicks": c1, "impressions": i1, "clicks_prev": c0, "impressions_prev": i0,
                        "queries": len(by_q), "pages": len({r["p"] for r in rows}),
                        "counts": {t: sum(1 for o in plan if o["type"] == t) for t in ("near-top", "low-ctr", "gap", "split")},
                        "est_gain": round(sum(o["gain"] for o in plan if o["type"] != "gap"))},
            "opportunities": [o for o in plan if o["type"] != "gap"][:60],
            "gaps": [o for o in plan if o["type"] == "gap"][:40],
            "season": season,
            "asks": asks[:80],
            "rising": sorted([{"query": q, "impressions": sum(r["i"] for r in rs), "was": prev_q[q][1]} for q, rs in by_q.items()
                              if sum(r["i"] for r in rs) >= 20 and sum(r["i"] for r in rs) >= 2 * (prev_q[q][1] or 1)],
                             key=lambda x: -x["impressions"])[:15]}


# ── learn ──────────────────────────────────────────────────────────────────────────────────────────────────
def evaluate(network=True):
    o = load(OVR, {"pages": {}})
    log = load(OUT / "experiments.json", {"experiments": []})
    changed = False
    for page, e in o["pages"].items():
        if e.get("status", "testing") != "testing" or not e.get("since") or not (e.get("title") or e.get("description")):
            continue
        since = date.fromisoformat(e["since"])
        if (TODAY - since).days < 23:
            continue
        if not network:
            continue
        end = TODAY - timedelta(days=2)
        a0 = since + timedelta(days=3)
        span = (end - a0).days + 1
        after = page_window(page, a0, end)
        before = page_window(page, since - timedelta(days=span), since - timedelta(days=1))
        if min(after["i"], before["i"]) < 150:
            if (TODAY - since).days > 70:
                e["status"] = "kept"
                e["verdict"] = "not enough searches to measure after 10 weeks — kept"
                changed = True
            continue
        q1 = (after["c"] / after["i"]) / exp_ctr(after["pos"])
        q0 = (before["c"] / before["i"]) / exp_ctr(before["pos"]) if before["c"] else 0.0001
        lift = q1 / q0 if q0 else 9.99
        verdict = "kept" if (lift >= 0.95 or after["c"] > before["c"] * 1.15) else ("rolled-back" if lift < 0.85 else "kept")
        e["status"] = verdict
        e["verdict"] = f"clicks {before['c']}→{after['c']}, impressions {before['i']}→{after['i']}, position {before['pos']}→{after['pos']}, position-adjusted CTR ×{lift:.2f}"
        log["experiments"].append({"page": page, "since": e["since"], "decided": str(TODAY), "status": verdict,
                                   "title": e.get("title"), "description": e.get("description"), "before": before,
                                   "after": after, "lift": round(lift, 2)})
        changed = True
    if changed:
        OVR.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (OUT / "experiments.json").write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return changed, log


def write_plan(plan, log):
    plan["experiments"] = {"testing": [{"page": p, "since": e.get("since"), "query": e.get("query")}
                                       for p, e in load(OVR, {"pages": {}})["pages"].items() if e.get("status", "testing") == "testing"],
                           "decided": log["experiments"][-20:]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "latest.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    s = plan["summary"]
    print(f"[strategy] {s['queries']} searches over {s['pages']} pages · clicks {s['clicks_prev']}→{s['clicks']} · "
          f"impressions {s['impressions_prev']}→{s['impressions']} · {s['counts']} · ~{s['est_gain']} extra clicks/month on the table")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "run":
        try:
            suggest_all()
        except Exception as e:
            print(f"[strategy] search suggestions skipped: {e}")
        d = fetch()
        changed, log = evaluate(True)
        write_plan(analyse(d), log)
        print(f"[strategy] experiments decided this run: {'yes' if changed else 'none'}")
    elif cmd == "suggest":
        suggest_all(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    elif cmd == "analyse":
        write_plan(analyse(load(OUT / "demand.json", {"rows": [], "prev": []})), load(OUT / "experiments.json", {"experiments": []}))
    else:
        p = load(OUT / "latest.json", None)
        if not p:
            print("no plan yet — run: python3 strategy_builder.py run")
            return
        print(json.dumps(p["summary"], indent=1))
        for o in p["opportunities"][:12]:
            print(f"  {o['type']:8} +{o['gain']:>5} {o['position']:>5}  {o['query'][:50]:50} {o['page']}{'  (done)' if o['acted'] else ''}")


if __name__ == "__main__":
    main()
