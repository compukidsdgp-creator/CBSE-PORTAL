"""FuturePath placement data: reads each ranked institution's official NIRF data file (PDF) for UG intake, graduates,
placements and median salary, with the academic year. Run by futurepath-finder.yml (needs pdftotext).
Writes futurepath/warehouse/nirfdata/<key>.json. fp_wh.py merges it into linked institution records as "placement"."""
import json, sys, re, subprocess, pathlib, urllib.request, tempfile
import fp_wh

def nirf_rows():
    eds = sorted(int(d.name) for d in (fp_wh.WH / "nirf").iterdir() if d.name.isdigit())
    if not eds: return {}
    out = {}
    for f in (fp_wh.WH / "nirf" / str(eds[-1])).glob("*.json"):
        s = fp_wh.jload(f)
        for r in s["rows"]:
            if r.get("data_pdf"): out.setdefault(r["key"], []).append((s["category"], r["data_pdf"]))
    return out

def text_of(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CBSEMock FuturePath; +https://cbsemock.org.in/futurepath/)"})
    with urllib.request.urlopen(req, timeout=60) as r, tempfile.NamedTemporaryFile(suffix=".pdf") as t:
        t.write(r.read()); t.flush()
        return subprocess.run(["pdftotext", "-layout", t.name, "-"], capture_output=True, text=True, timeout=60).stdout

def main():
    rows = nirf_rows()
    print(f"{len(rows)} institutions with NIRF data files")
    if "--sample" in sys.argv or not hasattr(sys.modules[__name__], "parse_placement"):
        d = fp_wh.WH / "nirf" / "sample"; d.mkdir(parents=True, exist_ok=True)
        picks = [k for k, v in rows.items() if any(c == "Engineering" for c, _ in v)][:2] + [k for k, v in rows.items() if any(c == "Medical" for c, _ in v)][:1] + [k for k, v in rows.items() if any(c == "College" for c, _ in v)][:1]
        for k in picks:
            url = rows[k][0][1]
            try: (d / f"{k}.txt").write_text(f"SOURCE {url}\n" + text_of(url), encoding="utf-8"); print("sample", k, url)
            except Exception as e: print("sample failed", k, url, e)
        return 0

if __name__ == "__main__":
    sys.exit(main())
