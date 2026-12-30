"""FuturePath data checker. Run after every data edit:  python3 fp_check.py   (exit 1 on any error)
Rules (see futurepath/BUILDER.md): a college is public only when verified, with an official https site and a checked date;
fees show only with an official source and two independent confirmations; NIRF ranks only from nirfindia.org."""
import json, sys, datetime, pathlib, re
from urllib.parse import urlparse
D = pathlib.Path(__file__).parent / "futurepath" / "data"
L = lambda n: json.loads((D / f"{n}.json").read_text(encoding="utf-8"))
tax, courses, exams, careers, colleges, engine = (L(n) for n in ["taxonomy", "courses", "exams", "careers", "colleges", "engine"])
err, warn = [], []
today = datetime.date.today()
CID = {c["id"] for c in courses}; EID = {e["id"] for e in exams}
zone_of = {s: z for z, ss in tax["zones"].items() for s in ss}
OFFICIAL = re.compile(r"(\.ac\.in|\.edu\.in|\.gov\.in|\.nic\.in|\.res\.in|\.edu|\.org\.in|\.ac\.uk)$")

def host(u): return (urlparse(u).hostname or "").lower().removeprefix("www.")
def same_site(a, b):
    ha, hb = host(a), host(b)
    return ha == hb or ha.endswith("." + hb) or hb.endswith("." + ha) or ".".join(ha.split(".")[-3:]) == ".".join(hb.split(".")[-3:])
def date_ok(s, where):
    try: d = datetime.date.fromisoformat(s)
    except Exception: err.append(f"{where}: bad date {s!r}"); return None
    if d > today: err.append(f"{where}: date in the future {s}")
    return d

for k in careers:
    for c in k["courses"]:
        if c not in CID: err.append(f"career {k['id']}: unknown course {c}")
for c in courses:
    for e in c["exams"]:
        if e not in EID: err.append(f"course {c['id']}: unknown exam {e}")
for e in exams:
    if not e["official_url"].startswith("https://"): err.append(f"exam {e['id']}: official_url must be https")
    if e.get("verified") and not e.get("checked"): err.append(f"exam {e['id']}: verified without checked date")
    if e.get("checked"): date_ok(e["checked"], f"exam {e['id']}")

seen = set()
for c in colleges:
    w = f"college {c.get('id')}"
    for f in ["id", "name", "city", "state", "zone", "type", "official_url", "programmes", "checked", "verified"]:
        if f not in c: err.append(f"{w}: missing {f}")
    if any(f not in c for f in ["id", "state", "official_url", "programmes"]): continue
    if c["id"] in seen: err.append(f"{w}: duplicate id")
    seen.add(c["id"])
    if not re.fullmatch(r"[a-z0-9-]+", c["id"]): err.append(f"{w}: id must be lowercase-hyphen")
    if c["state"] not in zone_of: err.append(f"{w}: unknown state {c['state']}")
    elif c.get("zone") != zone_of[c["state"]]: err.append(f"{w}: zone should be {zone_of[c['state']]}")
    if c.get("type") not in ("government", "private", "deemed"): err.append(f"{w}: type must be government/private/deemed")
    if not c["official_url"].startswith("https://"): err.append(f"{w}: official_url must be https")
    elif not OFFICIAL.search(host(c["official_url"])) and not c.get("official_domain_note"):
        warn.append(f"{w}: {host(c['official_url'])} is not an .ac.in/.edu.in/.gov.in domain; add official_domain_note saying how it was confirmed")
    d = date_ok(c.get("checked", ""), w)
    if d and c.get("verified") and (today - d).days > engine["stale_days"]: warn.append(f"{w}: stale, last checked {d} (hidden on the site until re-checked)")
    g = c.get("geo") or {}
    if not (isinstance(g.get("lat"), (int, float)) and 6 <= g["lat"] <= 37.6 and isinstance(g.get("lon"), (int, float)) and 68 <= g["lon"] <= 97.6):
        err.append(f"{w}: geo needs lat/lon inside India")
    elif g.get("precision") not in ("campus", "city"): err.append(f"{w}: geo precision must be campus or city")
    if not c["programmes"]: err.append(f"{w}: no programmes")
    for p in c["programmes"]:
        if p.get("course") not in CID: err.append(f"{w}: unknown course {p.get('course')}")
        if not p.get("name"): err.append(f"{w}: programme without name")
        if p.get("url") and not same_site(p["url"], c["official_url"]): err.append(f"{w}: programme url {p['url']} is not on the official site")
        for e in p.get("exams", []):
            if e not in EID: err.append(f"{w}: unknown exam {e}")
    for n in c.get("nirf", []):
        if host(n.get("source", "")) not in ("nirfindia.org",): err.append(f"{w}: NIRF rank needs a nirfindia.org source")
        if not isinstance(n.get("rank"), int): err.append(f"{w}: NIRF rank must be a number")
    for fe in c.get("fees", []):
        if not fe.get("source", "").startswith("https://"): err.append(f"{w}: fee without https source")
        if not isinstance(fe.get("annual_inr"), int): err.append(f"{w}: fee annual_inr must be a whole number of rupees")
        if fe.get("confirmed") and len(set(fe.get("checked_by", []))) < 2: err.append(f"{w}: fee marked confirmed needs two different checkers in checked_by")

live = [c for c in colleges if c.get("verified")]
meta = {"careers": len(careers), "courses": len(courses), "exams": len(exams), "exams_verified": sum(1 for e in exams if e.get("verified")),
        "colleges": len(live), "colleges_pending": len(colleges) - len(live),
        "by_course": {cid: sum(1 for c in live if any(p["course"] == cid for p in c["programmes"])) for cid in sorted(CID)},
        "by_state": {s: sum(1 for c in live if c["state"] == s) for s in sorted(zone_of)},
        "updated": today.isoformat()}
(D / "meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
for x in warn: print("warn:", x)
for x in err: print("ERROR:", x)
print(f"FuturePath data: {meta['colleges']} live colleges, {meta['colleges_pending']} pending, {meta['exams_verified']}/{meta['exams']} exams verified; {len(err)} errors, {len(warn)} warnings")
sys.exit(1 if err else 0)
