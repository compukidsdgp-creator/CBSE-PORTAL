"""FuturePath link health (bad = the site answered 404/410: a dead link; unreachable = refused or errored from GitHub's servers, often just blocking foreign traffic): opens every official and programme link in the warehouse and records what answered.
Run by .github/workflows/futurepath-finder.yml. The scheduled checker run re-verifies records with broken links first.
Never hides a record by itself (college sites are often briefly down); it only flags."""
import json, datetime, urllib.request, urllib.error, ssl, concurrent.futures as cf
import fp_wh

def probe(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CBSEMock FuturePath link check; +https://cbsemock.org.in/futurepath/)"})
    for ctx in (None, ssl._create_unverified_context()):   # many .ac.in sites have broken certificate chains; note it, don't fail on it
        try:
            with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
                return r.status, ctx is not None
        except urllib.error.HTTPError as e:
            return e.code, ctx is not None
        except ssl.SSLError:
            continue
        except Exception as e:
            return f"error: {type(e).__name__}", ctx is not None
    return "error: ssl", True

def main():
    today = datetime.date.today().isoformat()
    jobs = {}
    for c in fp_wh.institutions():
        for u in [c["official_url"]] + [p["url"] for p in c["programmes"] if p.get("url")]:
            jobs.setdefault(u, set()).add(c["id"])
    with cf.ThreadPoolExecutor(8) as ex:
        res = dict(zip(jobs, ex.map(probe, jobs)))
    old = fp_wh.jload(fp_wh.WH / "health.json", {})
    out = {}
    for url, ids in jobs.items():
        st, badcert = res[url]
        ok = isinstance(st, int) and st < 400
        if not ok and not (isinstance(st, int) and st in (404, 410)):   # network refusals (many .gov.in/.nic.in sites block foreign servers), 403/5xx: not proof of a dead link
            for i in ids: out.setdefault(i, {"checked": today, "bad": [], "bad_cert": [], "unreachable": []}).setdefault("unreachable", []).append({"url": url, "status": st})
            continue
        for i in ids:
            o = out.setdefault(i, {"checked": today, "bad": [], "bad_cert": [], "unreachable": []})
            if not ok:
                prev = next((b for b in old.get(i, {}).get("bad", []) if b["url"] == url), None)
                o["bad"].append({"url": url, "status": st, "since": prev["since"] if prev else today})
            elif badcert: o["bad_cert"].append(url)
    out = {k: v for k, v in sorted(out.items()) if v["bad"] or v["bad_cert"] or v.get("unreachable")}
    fp_wh.jsave(fp_wh.WH / "health.json", out)
    nb = sum(len(v["bad"]) for v in out.values())
    print(f"link health: {len(jobs)} links checked, {nb} broken across {sum(1 for v in out.values() if v['bad'])} institutions")

if __name__ == "__main__":
    main()
