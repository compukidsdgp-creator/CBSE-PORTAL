"""FuturePath data checker. Run after every data edit:  python3 fp_check.py   (exit 1 on any error)
Rules (see futurepath/BUILDER.md): a college is public only when verified, with an official https site and a checked date;
fees show only with an official source and two independent confirmations; NIRF ranks only from nirfindia.org."""
import json, sys, datetime, pathlib, re
err, warn = [], []
from urllib.parse import urlparse
D = pathlib.Path(__file__).parent / "futurepath" / "data"
L = lambda n: json.loads((D / f"{n}.json").read_text(encoding="utf-8"))
import fp_wh
tax, courses, exams, careers, engine = (L(n) for n in ["taxonomy", "courses", "exams", "careers", "engine"])
colleges = fp_wh.institutions()
for f in fp_wh.INST.glob("*.json"):
    if f.stem != (fp_wh.jload(f) or {}).get("id"): err.append(f"{f.name}: file name must equal the record id")
today = datetime.date.today()
CID = {c["id"] for c in courses}; EID = {e["id"] for e in exams}
routes = L("routes"); RID = {r["id"] for r in routes}
ACC = {"NAAC", "NBA", "AICTE", "UGC", "NMC", "DCI", "BCI", "COA", "PCI", "INC", "ICAR", "NCTE", "VCI", "NCISM", "NCH", "AIU", "NIRF"}
for r_ in routes:
    if r_["status"] not in ("unknown", "not-open", "open", "closed", "results"): err.append(f"route {r_['id']}: bad status")
    for d_ in r_.get("dates", []):
        if not (d_.get("what") and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d_.get("date", "")) and str(d_.get("source", "")).startswith("https://")): err.append(f"route {r_['id']}: each date needs what, YYYY-MM-DD date and https source")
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
    if e.get("status", "unknown") not in ("unknown", "not-open", "open", "closed", "results"): err.append(f"exam {e['id']}: bad status")
    for d_ in e.get("dates", []):
        if not (d_.get("what") and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d_.get("date", "")) and str(d_.get("source", "")).startswith("https://")): err.append(f"exam {e['id']}: each date needs what, YYYY-MM-DD date and https source")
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
    # richer profile fields (all optional; when present they must carry an official https source)
    for p_ in c["programmes"]:
        if "years" in p_ and not (isinstance(p_["years"], (int, float)) and 1 <= p_["years"] <= 6.5): err.append(f"{w}: programme years must be 1 to 6.5")
        if len(p_.get("eligibility", "")) > 500: err.append(f"{w}: programme eligibility longer than 500 characters")
        if p_.get("apply_url") and not p_["apply_url"].startswith("https://"): err.append(f"{w}: apply_url must be https")
        for r_ in p_.get("routes", []):
            if r_ not in RID: err.append(f"{w}: unknown admission route {r_}")
    h_ = c.get("hostel")
    if h_ is not None:
        if h_.get("available") not in (True, False, None): err.append(f"{w}: hostel.available must be true, false or null")
        if not str(h_.get("source", "")).startswith("https://"): err.append(f"{w}: hostel needs an https source")
    for a_ in c.get("accreditation", []):
        if a_.get("body") not in ACC: err.append(f"{w}: accreditation body {a_.get('body')!r} not in {sorted(ACC)}")
        if not str(a_.get("source", "")).startswith("https://"): err.append(f"{w}: accreditation needs an https source")
    for s_ in c.get("scholarships", []):
        if not s_.get("name") or not str(s_.get("source", "")).startswith("https://"): err.append(f"{w}: scholarship needs name and https source")
    ao = c.get("admission_own")
    if ao:
        if ao.get("status") not in ("not-open", "open", "closed"): err.append(f"{w}: admission_own.status must be not-open, open or closed")
        for k_ in ("opens", "deadline", "checked"):
            if ao.get(k_): date_ok(ao[k_], f"{w} admission_own.{k_}") if k_ == "checked" else (None if re.fullmatch(r"\d{4}-\d{2}-\d{2}", ao[k_]) else err.append(f"{w}: admission_own.{k_} must be YYYY-MM-DD"))
        if not str(ao.get("source", "")).startswith("https://"): err.append(f"{w}: admission_own needs an https source")
    for pl in c.get("placement", []):
        if not re.fullmatch(r"\d{4}-\d{2}", str(pl.get("year", ""))): err.append(f"{w}: placement year must look like 2023-24")
        for k_ in ("graduates", "placed", "median_inr"):
            if k_ in pl and not isinstance(pl[k_], int): err.append(f"{w}: placement {k_} must be a whole number")
        if not str(pl.get("source", "")).startswith("https://"): err.append(f"{w}: placement needs an https source")
    for n in c.get("nirf", []):
        if host(n.get("source", "")) not in ("nirfindia.org",): err.append(f"{w}: NIRF rank needs a nirfindia.org source")
        if not isinstance(n.get("rank"), int): err.append(f"{w}: NIRF rank must be a number")
    for fe in c.get("fees", []):
        if not fe.get("source", "").startswith("https://"): err.append(f"{w}: fee without https source")
        if not isinstance(fe.get("annual_inr"), int): err.append(f"{w}: fee annual_inr must be a whole number of rupees")
        if fe.get("confirmed") and len(set(fe.get("checked_by", []))) < 2: err.append(f"{w}: fee marked confirmed needs two different checkers in checked_by")

nk = {}
for c in colleges:
    if c.get("nirf_key"):
        if c["nirf_key"] in nk: err.append(f"college {c['id']}: nirf_key {c['nirf_key']} also used by {nk[c['nirf_key']]}")
        nk[c["nirf_key"]] = c["id"]
queue = fp_wh.jload(fp_wh.WH / "queue.json", {})
for k, q in queue.items():
    if q.get("status") not in ("queued", "done", "skipped"): err.append(f"queue {k}: status must be queued, done or skipped")
    if q.get("status") == "done" and q.get("inst") not in {c["id"] for c in colleges}: err.append(f"queue {k}: done but inst {q.get('inst')!r} has no record")
    if q.get("status") == "skipped" and not q.get("reason"): err.append(f"queue {k}: skipped needs a reason")
meta, _ = fp_wh.build()
for x in warn: print("warn:", x)
for x in err: print("ERROR:", x)
print(f"FuturePath data: {meta['colleges']} live colleges, {meta['colleges_pending']} pending, {meta['exams_verified']}/{meta['exams']} exams verified; {len(err)} errors, {len(warn)} warnings")
sys.exit(1 if err else 0)
