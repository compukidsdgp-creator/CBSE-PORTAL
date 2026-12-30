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
        clean = re.sub(r"\([^)]*\)", " ", ln)
        toks = re.findall(rf"{YR}|\d[\d,]*", clean)
        if len(toks) >= 8 and re.fullmatch(YR, toks[0]) and re.fullmatch(YR, toks[4]):
            nums = [int(t.replace(",", "")) for t in toks[5:9] if not re.fullmatch(YR, t)]
            if len(nums) < 3: continue
            grad, placed, median = nums[0], nums[1], nums[2]
            hs = nums[3] if len(nums) > 3 else None
            if placed > grad * 1.05 + 5 or median > 50_000_000: continue   # misread row; skip rather than guess
            row = {"programme": f"UG {cur[1]}-year", "year": toks[4], "graduates": grad, "placed": placed, "median_inr": median, "source": source}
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
    return ed, {k: v[next(c for c in PREF + list(v) if c in v)] for k, v in by.items()}

def pdf_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CBSEMock FuturePath; +https://cbsemock.org.in/futurepath/)"})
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
    todo = [k for k in order if (fp_wh.jload(OUT / f"{k}.json") or {}).get("edition") != ed]
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 600
    todo = todo[:limit]
    log = {"run": datetime.date.today().isoformat(), "edition": ed, "tried": len(todo), "ok": 0, "empty": [], "failed": []}
    def one(k):
        url = files[k]
        try:
            pl = parse_placement(pdf_text(url), url); time.sleep(.3)
            return k, url, pl, None
        except Exception as e:
            return k, url, None, f"{type(e).__name__}: {e}"[:160]
    with cf.ThreadPoolExecutor(4) as ex:
        for k, url, pl, e in ex.map(one, todo):
            if e: log["failed"].append({"key": k, "url": url, "error": e}); continue
            fp_wh.jsave(OUT / f"{k}.json", {"edition": ed, "source": url, "placement": pl})
            if pl: log["ok"] += 1
            else: log["empty"].append(k)
    log["empty"] = log["empty"][:50]; log["failed"] = log["failed"][:50]
    fp_wh.jsave(OUT / "_log.json", log)
    print(f"NIRF data files: tried {log['tried']}, with placements {log['ok']}, no UG placement table {len(log['empty'])}, failed {len(log['failed'])}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
