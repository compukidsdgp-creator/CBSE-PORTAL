"""FuturePath finder: reads the official NIRF ranking tables and keeps the warehouse queue full.

Run by .github/workflows/futurepath-finder.yml (weekly). No Claude needed.
- Finds the latest published NIRF edition.
- Parses every category table into futurepath/warehouse/nirf/<edition>/<Category>.json.
- Links ranked institutions to existing warehouse records (by nirf_key, else by name and state) and refreshes their
  NIRF ranks with the official page as source.
- Adds every other ranked institution to warehouse/queue.json for the scheduled Claude builder to enrich.
Usage: python3 fp_nirf.py [--html-dir DIR]   (--html-dir reads saved pages, for testing)
"""
import re, sys, json, datetime, pathlib, urllib.request, html as htmlmod
from html.parser import HTMLParser
import fp_wh

BASE = "https://www.nirfindia.org/Rankings/{ed}/{page}"
# category -> (page, course families it signals)
CATS = {
 "Overall": ("OverallRanking.html", []),
 "University": ("UniversityRanking.html", ["bsc-sci", "ba-hum", "bcom", "ba-eco"]),
 "College": ("CollegeRanking.html", ["bcom", "ba-hum", "bsc-sci", "ba-eco", "ba-psych"]),
 "Research": ("ResearchRanking.html", ["bs-ms"]),
 "Engineering": ("EngineeringRanking.html", ["btech-cse", "btech-core", "btech-ai"]),
 "Management": ("ManagementRanking.html", ["bba", "ipm"]),
 "Pharmacy": ("PharmacyRanking.html", ["bpharm"]),
 "Medical": ("MedicalRanking.html", ["mbbs"]),
 "Dental": ("DentalRanking.html", ["bds"]),
 "Law": ("LawRanking.html", ["ballb"]),
 "Architecture": ("ArchitectureRanking.html", ["barch"]),
 "Agriculture": ("AgricultureRanking.html", ["bsc-agri"]),
 "State Public University": ("StatePublicUniversityRanking.html", ["bsc-sci", "ba-hum", "bcom"]),
 "Open University": ("OpenUniversityRanking.html", []),
 "Skill University": ("SkillUniversityRanking.html", []),
 "Innovation": ("InnovationRanking.html", []),
}
STATE_ALIAS = {"orissa": "Odisha", "pondicherry": "Puducherry", "new delhi": "Delhi", "nct of delhi": "Delhi", "delhi ncr": "Delhi",
               "jammu kashmir": "Jammu and Kashmir", "jammu & kashmir": "Jammu and Kashmir", "uttaranchal": "Uttarakhand",
               "chattisgarh": "Chhattisgarh", "tamilnadu": "Tamil Nadu", "telengana": "Telangana", "andaman and nicobar": "Andaman and Nicobar Islands"}
ID_RE = re.compile(r"^IR-([A-Z])-([A-Z])-(\d+)$")

class Leaf(HTMLParser):
    """Collects each <td>/<th> cell's own text (not text of tables nested inside it), in the order the cells start."""
    def __init__(self):
        super().__init__(); self.stack = []; self.cells = []; self.links = []
    def handle_starttag(self, tag, a):
        if tag in ("td", "th"):
            self.cells.append(""); self.stack.append(len(self.cells) - 1)
        elif tag == "a" and self.stack:
            h = dict(a).get("href") or ""
            if h: self.links.append((self.stack[-1], h))
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.stack: i = self.stack.pop(); self.cells[i] = " ".join(self.cells[i].split())
    def handle_data(self, d):
        if self.stack: self.cells[self.stack[-1]] += d

def parse(page_html, states, base=""):
    from urllib.parse import urljoin
    p = Leaf(); p.feed(page_html); cells = [htmlmod.unescape(c) for c in p.cells]
    out, i = [], 0
    while i < len(cells):
        m = ID_RE.match(cells[i])
        if not m: i += 1; continue
        j = i + 1
        while j < len(cells) and not ID_RE.match(cells[j]): j += 1
        block = [c for c in cells[i + 1:j] if c]
        name = block[0] if block else ""
        rank = score = city = state = None
        # from the end: rank (int), score (float), state, city
        tail = [c for c in block[1:] if not re.fullmatch(r"(more details|details|pdf|.*\(100\))", c, re.I)]
        name = clean_name(name)
        for k in range(len(tail) - 1, 2, -1):
            if re.fullmatch(r"\d{1,3}", tail[k]) and re.fullmatch(r"\d{1,3}\.\d+", tail[k - 1]):
                rank, score, state, city = int(tail[k]), float(tail[k - 1]), tail[k - 2], tail[k - 3]; break
        st = canon_state(state, states)
        if name and rank and st:
            pdf = next((urljoin(base, h) for ci, h in p.links if i <= ci < j and h.lower().split("?")[0].endswith(".pdf")), "")
            out.append({"nid": cells[i], "key": f"IR-{m.group(2)}-{m.group(3)}", "name": name, "city": city, "state": st, "score": score, "rank": rank, "data_pdf": pdf})
        i = j
    return out

def clean_name(n):
    n = re.split(r"\s*More\s*Details", n or "", flags=re.I)[0]
    return " ".join(n.replace("|", " ").split()).strip(" -,")

def canon_state(s, states):
    if not s: return None
    t = " ".join(s.replace("&", "and").split()).lower()
    t = STATE_ALIAS.get(t, t)
    for x in states:
        if x.lower() == t.lower(): return x
    return None

def fuzzy(e, insts, taken):
    """Same state, same city, and names that are near-identical once common words are dropped."""
    import difflib
    n = fp_wh.norm(e["name"]); best, score = None, 0
    for c in insts:
        if c.get("nirf_key") or c["state"] != e["state"]: continue
        if fp_wh.norm(c.get("city", "")) != fp_wh.norm(e.get("city", "")) and fp_wh.norm(e.get("city", "")) not in fp_wh.norm(c["name"]): continue
        for cand in {fp_wh.norm(c["name"]), fp_wh.norm(c.get("short", ""))} - {""}:
            s = difflib.SequenceMatcher(None, n, cand).ratio()
            a, b = set(n.split()), set(cand.split())
            if (a <= b or b <= a) and min(len(a), len(b)) >= 3 and min(len(a), len(b)) / max(len(a), len(b)) >= .6: s = max(s, .9)
            if s > score: best, score = c, s
    return best if score >= .88 else None

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CBSEMock FuturePath finder; +https://cbsemock.org.in/futurepath/)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")

def main():
    tax, zone_of = fp_wh.taxonomy(); states = sorted(zone_of)
    html_dir = sys.argv[sys.argv.index("--html-dir") + 1] if "--html-dir" in sys.argv else None
    today = datetime.date.today()
    get = (lambda ed, page: (pathlib.Path(html_dir) / page).read_text(encoding="utf-8")) if html_dir else (lambda ed, page: fetch(BASE.format(ed=ed, page=page)))
    snap = "--from-snapshots" in sys.argv
    edition = None
    if snap:
        eds = sorted(int(d.name) for d in (fp_wh.WH / "nirf").iterdir() if d.name.isdigit())
        edition = eds[-1] if eds else None
    for ed in ([] if snap else ([today.year] if html_dir else range(today.year, today.year - 4, -1))):
        try:
            if len(parse(get(ed, CATS["Overall"][0]), states, BASE.format(ed=ed, page=CATS["Overall"][0]))) >= 20: edition = ed; break
        except Exception as e:
            print(f"edition {ed}: {e}")
    if not edition: print("no NIRF edition found"); return 1
    print("NIRF edition", edition)
    ranked = {}
    for cat, (page, _) in CATS.items():
        try:
            if snap:
                s = fp_wh.jload(fp_wh.WH / "nirf" / str(edition) / f"{cat.replace(' ', '')}.json")
                if not s: continue
                rows = [{**r, "name": clean_name(r["name"])} for r in s["rows"]]
            else: rows = parse(get(edition, page), states, BASE.format(ed=edition, page=page))
        except Exception as e: print(f"  {cat}: skipped ({e})"); continue
        print(f"  {cat}: {len(rows)} rows")
        if not rows: continue
        fp_wh.jsave(fp_wh.WH / "nirf" / str(edition) / f"{cat.replace(' ', '')}.json", {"edition": edition, "category": cat, "source": BASE.format(ed=edition, page=page), "rows": rows})
        for r in rows: ranked.setdefault(r["key"], []).append({**r, "category": cat, "source": BASE.format(ed=edition, page=page)})

    insts = fp_wh.institutions()
    by_key = {c["nirf_key"]: c for c in insts if c.get("nirf_key")}
    by_name = {}
    for c in insts:
        for n in {fp_wh.norm(c["name"]), fp_wh.norm(c.get("short", ""))} - {""}: by_name.setdefault((n, c["state"]), c)
    queue = fp_wh.jload(fp_wh.WH / "queue.json", {})
    linked = refreshed = added = 0
    for key, entries in ranked.items():
        e0 = min(entries, key=lambda x: x["rank"])
        rec = by_key.get(key) or next((by_name.get((fp_wh.norm(x["name"]), x["state"])) for x in entries if by_name.get((fp_wh.norm(x["name"]), x["state"]))), None)
        if not rec: rec = fuzzy(e0, insts, set(by_key))
        nirf = sorted(({"category": x["category"], "rank": x["rank"], "source": x["source"]} for x in entries if x["category"] != "Innovation"), key=lambda n: n["rank"])
        if rec:
            if not rec.get("nirf_key"): rec["nirf_key"] = key; by_key[key] = rec; linked += 1
            if nirf and rec.get("nirf") != nirf: rec["nirf"] = nirf; refreshed += 1
            fp_wh.save_institution(rec)
            q = queue.get(key) or {}
            queue[key] = {**q, "name": e0["name"], "city": e0["city"], "state": e0["state"], "status": "done", "inst": rec["id"], "last_seen": today.isoformat()}
            queue[key].setdefault("first_seen", today.isoformat())
        else:
            q = queue.get(key)
            hints = sorted({h for x in entries for h in CATS[x["category"]][1]})
            new = {"name": e0["name"], "city": e0["city"], "state": e0["state"], "nirf": {x["category"]: x["rank"] for x in entries}, "edition": edition,
                   "courses_hint": hints, "suggested_id": fp_wh.slug(e0["name"]), "first_seen": (q or {}).get("first_seen", today.isoformat()), "last_seen": today.isoformat()}
            if q and q.get("status") in ("done", "skipped"): new.update({k: q[k] for k in ("status", "inst", "reason") if k in q})
            else: new["status"] = "queued"; added += 0 if q else 1
            queue[key] = new
    # priority for the builder: best rank in course-signalling categories, thin states first
    by_state = {s: sum(1 for c in insts if c["state"] == s) for s in states}
    for key, q in queue.items():
        if q.get("status") != "queued": q.pop("priority", None); continue
        best = min([r for c, r in q.get("nirf", {}).items() if CATS.get(c, (0, []))[1]] or [200])
        q["priority"] = round(best + 3 * by_state.get(q["state"], 0), 1)
    queue = dict(sorted(queue.items(), key=lambda kv: (kv[1].get("status") != "queued", kv[1].get("priority", 999), kv[0])))
    fp_wh.jsave(fp_wh.WH / "queue.json", queue)
    print(f"linked {linked}, NIRF refreshed {refreshed}, newly queued {added}, queue now {sum(1 for q in queue.values() if q['status'] == 'queued')} waiting")
    return 0

if __name__ == "__main__":
    sys.exit(main())
