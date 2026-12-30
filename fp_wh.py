"""FuturePath college data warehouse.

Layout (source of truth, edited by the finder and the scheduled Claude runs):
  futurepath/warehouse/institutions/<id>.json   one institution per file (small diffs, no merge clashes)
  futurepath/warehouse/queue.json               finder queue: institutions found but not yet enriched
  futurepath/warehouse/nirf/<edition>/<cat>.json  NIRF ranking snapshots read by fp_nirf.py
  futurepath/warehouse/health.json              link-check results from fp_health.py

Serving files (built, never edited by hand), loaded by the FuturePath page:
  futurepath/data/serve/index.json              every live college in one compact columnar table (map + filters)
  futurepath/data/serve/course/<course>.json    full rows for one course family, fetched only when needed
  futurepath/data/meta.json                     counts by course and state (read by the scheduled runs)

Usage:  python3 fp_wh.py build      (rebuild serving files)
        python3 fp_wh.py stats      (print counts)
"""
import json, pathlib, datetime, sys, re, unicodedata
R = pathlib.Path(__file__).parent
FP = R / "futurepath"; WH = FP / "warehouse"; INST = WH / "institutions"; DATA = FP / "data"; SERVE = DATA / "serve"
TYPES = ["government", "private", "deemed"]

def jload(p, default=None):
    try: return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError: return default
def jsave(p, obj, compact=False):
    p = pathlib.Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    txt = json.dumps(obj, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=False)
    new = txt + "\n"
    if not p.exists() or p.read_text(encoding="utf-8") != new: p.write_text(new, encoding="utf-8"); return True
    return False

def institutions():
    return [jload(f) for f in sorted(INST.glob("*.json"))]
def save_institution(rec):
    return jsave(INST / f"{rec['id']}.json", rec)

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s).replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return " ".join(w for w in s.split() if w not in {"the", "of", "and", "at", "for"})
def slug(s): return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", norm(s))).strip("-")[:60]

def taxonomy():
    t = jload(DATA / "taxonomy.json"); return t, {s: z for z, ss in t["zones"].items() for s in ss}
def engine(): return jload(DATA / "engine.json")

def fresh(c, today=None):
    today = today or datetime.date.today()
    try: return bool(c.get("verified")) and (today - datetime.date.fromisoformat(c["checked"])).days <= engine()["stale_days"]
    except Exception: return False

def best_nirf(c):
    n = sorted(c.get("nirf") or [], key=lambda x: (x.get("rank") or 9999))
    return n[0] if n else None

PROFILE_FIELDS = ["eligibility", "routes", "apply", "hostel", "accreditation", "scholarships", "placement", "fees"]
def completeness(c):
    ps = c["programmes"]
    have = {"eligibility": all(p.get("eligibility") for p in ps), "routes": all(p.get("routes") for p in ps),
            "apply": any(p.get("apply_url") for p in ps) or bool((c.get("admission_own") or {}).get("apply_url")),
            "hostel": "hostel" in c, "accreditation": "accreditation" in c, "scholarships": "scholarships" in c,
            "placement": bool(c.get("placement")) or "placement_note" in c, "fees": bool(c.get("fees")) or "fees_note" in c}
    return have

def placement_from_nirf(c):
    if c.get("placement") or not c.get("nirf_key"): return c.get("placement") or []
    d = jload(WH / "nirfdata" / f"{c['nirf_key']}.json")
    return (d or {}).get("placement", [])

def build():
    tax, zone_of = taxonomy()
    courses = [c["id"] for c in jload(DATA / "courses.json")]
    states = sorted(zone_of)
    live = [c for c in institutions() if fresh(c) and c.get("geo")]
    # index: one row per live college, columnar
    idx_rows = []
    for c in live:
        cs = sorted({courses.index(p["course"]) for p in c["programmes"] if p["course"] in courses})
        n = best_nirf(c)
        idx_rows.append([c["id"], c.get("short") or c["name"], round(c["geo"]["lat"], 3), round(c["geo"]["lon"], 3),
                         states.index(c["state"]), TYPES.index(c["type"]), cs, n["rank"] if n else 0])
    built = datetime.date.today().isoformat()
    changed = jsave(SERVE / "index.json", {"v": 1, "built": built, "states": states, "courses": courses, "types": TYPES,
                     "f": ["id", "short", "lat", "lon", "state", "type", "courses", "nirf"], "r": idx_rows}, compact=True)
    # shards: per course family; show the NIRF category that fits the course (Law for law, Medical for MBBS...)
    import fp_nirf
    fit = {}
    for cat, (_, hints) in fp_nirf.CATS.items():
        for h in hints: fit.setdefault(h, []).append(cat)
    def nirf_for(c, cid):
        ns = {n["category"]: n for n in c.get("nirf") or []}
        for cat in fit.get(cid, []) + ["Overall", "University", "College"]:
            if cat in ns: return ns[cat]
        return None
    for cid in courses:
        rows = []
        for c in live:
            ps = [p for p in c["programmes"] if p["course"] == cid]
            if not ps: continue
            n = nirf_for(c, cid)
            fee = next((f for f in c.get("fees", []) if f.get("course") == cid and f.get("confirmed")), None)
            rows.append([c["id"], c["name"], c["city"], c["official_url"], c["checked"],
                         [n["category"], n["rank"]] if n else 0,
                         [[p["name"], p.get("url", ""), p.get("exams", [])] for p in ps],
                         [fee["annual_inr"], fee.get("what", "")] if fee else 0])
        rows.sort(key=lambda r: (r[5][1] if r[5] else 9999, r[1]))
        f = SERVE / "course" / f"{cid}.json"
        if rows:
            changed |= jsave(f, {"v": 1, "course": cid, "f": ["id", "name", "city", "official_url", "checked", "nirf", "programmes", "fee"], "r": rows}, compact=True)
        elif f.exists(): f.unlink(); changed = True
    # per-college detail files: everything the profile, compare tool and PDF show
    routes = {r["id"]: r for r in jload(DATA / "routes.json")}
    keep = set()
    for c in live:
        pub = {k: v for k, v in c.items() if k not in ("checked_by", "official_domain_note")}
        pub["placement"] = placement_from_nirf(c)
        pub["fees"] = [f for f in c.get("fees", []) if f.get("confirmed")]
        pub["complete"] = completeness({**c, "placement": pub["placement"]})
        keep.add(f"{c['id']}.json")
        changed |= jsave(SERVE / "college" / f"{c['id']}.json", pub, compact=True)
    for f in (SERVE / "college").glob("*.json"):
        if f.name not in keep: f.unlink(); changed = True
    # depth queue: live colleges still missing profile fields, most important first (course-fit NIRF rank, then thin states)
    def importance(c):
        n = best_nirf(c); return (n["rank"] if n else 300)
    depth = sorted((c for c in live if not all(completeness({**c, "placement": placement_from_nirf(c)}).values())), key=importance)
    if not (SERVE / "notices.json").exists():
        n = jload(WH / "notices.json", {})
        jsave(SERVE / "notices.json", {k: {"changed": v.get("changed"), "seen": v.get("seen")} for k, v in n.items() if v.get("ok")}, compact=True)
    q = jload(WH / "queue.json", {})
    meta = {"careers": len(jload(DATA / "careers.json")), "courses": len(courses),
            "exams": len(jload(DATA / "exams.json")), "exams_verified": sum(1 for e in jload(DATA / "exams.json") if e.get("verified")),
            "colleges": len(live), "colleges_pending": len(institutions()) - len(live),
            "queue": {s: sum(1 for v in q.values() if v.get("status") == s) for s in ("queued", "done", "skipped")},
            "by_course": {cid: sum(1 for c in live if any(p["course"] == cid for p in c["programmes"])) for cid in courses},
            "by_state": {s: sum(1 for c in live if c["state"] == s) for s in states},
            "with_placement": sum(1 for c in live if placement_from_nirf(c)),
            "full_profiles": sum(1 for c in live if all(completeness({**c, "placement": placement_from_nirf(c)}).values())),
            "depth_next": [{"id": c["id"], "missing": [k for k, v in completeness({**c, "placement": placement_from_nirf(c)}).items() if not v]} for c in depth[:40]]}
    jsave(DATA / "meta.json", meta)
    return meta, changed

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    meta, ch = build()
    print(f"warehouse: {meta['colleges']} live colleges, {meta['colleges_pending']} not live, queue {meta['queue']}; serving files {'updated' if ch else 'unchanged'}")
    if cmd == "stats": print(json.dumps(meta, indent=1))
