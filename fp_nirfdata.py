"""FuturePath placement data: reads each ranked institution's official NIRF data file (PDF) for undergraduate
placement figures, with the graduating year. Run by futurepath-finder.yml (needs pdftotext from poppler-utils).

Writes futurepath/warehouse/nirfdata/<key>.json  {"edition", "source", "placement": [...]}
and futurepath/warehouse/nirfdata/_log.json (what failed, so problems are visible without GitHub logs).
fp_wh.py merges "placement" into linked institution records. A file is fetched again only when the NIRF edition changes.

Usage: python3 fp_nirfdata.py [--limit N] [--text FILE]   (--text parses a saved pdftotext output, for testing)
"""
import json, sys, re, subprocess, urllib.request, tempfile, datetime, concurrent.futures as cf, time
import fp_wh

OUT = fp_wh.WH / "nirfdata"
PREF = ["Engineering", "Medical", "Pharmacy", "Law", "Architecture", "Agriculture", "Dental", "Management", "College", "University", "State Public University", "Overall", "Research"]
YR = r"\d{4}-\d{2}"
HEAD = re.compile(r"\b(UG|PG)[^\n]{0,40}?\[\s*(\d+(?:\.\d)?)\s*Years?\s*Program", re.I)

def parse_placement(text, source):
    """Return the latest row for each UG programme length found in the 'Placement & higher studies' tables."""
    lines = text.splitlines(); out = {}
    cur = None
    for ln in lines:
        h = HEAD.search(ln)
        if h:
            cur = (h.group(1).upper(), h.group(2)) if re.search(r"placement", ln, re.I) or re.search(r"higher stud", ln, re.I) else None
            continue
        if re.search(r"(Ph\.?D|Financial Resources|Sustainability|Sanctioned)", ln, re.I) and not re.search(YR, ln): cur = None
        if not cur or cur[0] != "UG": continue
        clean = re.sub(r"\((?:Rs\.?|Rupees)?\s*[A-Za-z][A-Za-z ,.\-]*\)?", " ", ln)
        toks = re.findall(rf"{YR}|\d[\d,]*", clean)
        if len(toks) < 7 or not re.fullmatch(YR, toks[0]): continue
        yi = [i for i, t in enumerate(toks) if re.fullmatch(YR, t)]
        g = yi[-1]                                   # graduation year is the last year on the row
        if g < 2: continue
        nums = [int(t.replace(",", "")) for t in toks[g + 1:g + 5]]
        if len(nums) < 3: continue
        grad, placed, median = nums[0], nums[1], nums[2]
        hs = nums[3] if len(nums) > 3 else None
        if placed > grad * 1.05 + 5 or median > 50_000_000: continue   # misread row; skip rather than guess
        row = {"programme": f"UG {cur[1]}-year", "year": toks[g], "graduates": grad, "placed": placed, "median_inr": median, "source": source}
        if hs is not None: row["higher_studies"] = hs
        k = row["programme"]
        if k not in out or out[k]["year"] < row["year"]: out[k] = row
    return sorted(out.values(), key=lambda r: r["programme"])

def nirf_files():
    eds = sorted(int(d.name) for d in (fp_wh.WH / "nirf").iterdir() if d.name.isdigit())
    if not eds: return None, {}
    ed = eds[-1]; by = {}
    for f in (fp_wh.WH / "nirf" / str(ed)).glob("*.json"):
        s = fp_wh.jload(f)
        for r in s["rows"]:
            if r.get("data_pdf"): by.setdefault(r["key"], {})[s["category"]] = r["data_pdf"]
    def variants(u):   # the server is case-sensitive and only the capitalised category folder answers for many files
        m = re.match(r"(.*/pdf/)([^/]+)(/.*)", u)
        return [m.group(1) + m.group(2).upper() + m.group(3), u] if m and m.group(2) != m.group(2).upper() else [u]
    return ed, {k: [x for c in PREF + sorted(v) if c in v for x in variants(v[c])] for k, v in by.items()}

def pdf_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
                                               "Referer": "https://www.nirfindia.org/", "Accept": "application/pdf,*/*"})
    with urllib.request.urlopen(req, timeout=90) as r, tempfile.NamedTemporaryFile(suffix=".pdf") as t:
        t.write(r.read()); t.flush()
        p = subprocess.run(["pdftotext", "-layout", t.name, "-"], capture_output=True, text=True, timeout=90)
        if p.returncode: raise RuntimeError("pdftotext: " + p.stderr[:200])
        return p.stdout

def main():
    if "--text" in sys.argv:
        f = sys.argv[sys.argv.index("--text") + 1]
        print(json.dumps(parse_placement(open(f, encoding="utf-8").read(), "test"), indent=1)); return 0
    ed, files = nirf_files()
    if not ed: print("no NIRF snapshot yet"); return 0
    # linked institutions first, then the queue order
    linked = {c.get("nirf_key") for c in fp_wh.institutions() if c.get("nirf_key")}
    queue = list(fp_wh.jload(fp_wh.WH / "queue.json", {}))
    order = [k for k in files if k in linked] + [k for k in queue if k in files and k not in linked]
    def due(k):
        o = fp_wh.jload(OUT / f"{k}.json") or {}
        return o.get("edition") != ed or (not o.get("placement") and o.get("tries", 0) < 3)
    todo = [k for k in order if due(k)]
    samples = fp_wh.WH / "nirfdata" / "_samples"; samples.mkdir(parents=True, exist_ok=True); nsamp = [0]
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 600
    todo = todo[:limit]
    log = {"run": datetime.date.today().isoformat(), "edition": ed, "tried": len(todo), "ok": 0, "empty": [], "failed": []}
    def one(k):
        errs = []; read = None
        for url in files[k]:
            try:
                txt = pdf_text(url); pl = parse_placement(txt, url); time.sleep(.3)
                if not pl and nsamp[0] < 3:
                    nsamp[0] += 1; (samples / f"{k}.txt").write_text(f"SOURCE {url}\n" + txt[:60000], encoding="utf-8")
                if pl: return k, url, pl, None
                read = read or url
            except Exception as e:
                errs.append(f"{type(e).__name__}: {e}"[:120])
        if read: return k, read, [], None
        return k, files[k][0], None, " | ".join(errs)[:200]
    with cf.ThreadPoolExecutor(4) as ex:
        for k, url, pl, e in ex.map(one, todo):
            if e: log["failed"].append({"key": k, "url": url, "error": e}); continue
            prev = fp_wh.jload(OUT / f"{k}.json") or {}
            fp_wh.jsave(OUT / f"{k}.json", {"edition": ed, "source": url, "placement": pl, "tries": (prev.get("tries", 0) + 1) if not pl else 0})
            if pl: log["ok"] += 1
            else: log["empty"].append(k)
    log["empty"] = log["empty"][:50]; log["failed"] = log["failed"][:50]
    fp_wh.jsave(OUT / "_log.json", log)
    print(f"NIRF data files: tried {log['tried']}, with placements {log['ok']}, no UG placement table {len(log['empty'])}, failed {len(log['failed'])}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
