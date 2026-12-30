"""FuturePath notice watcher: opens every entrance-exam and admission-route official site daily and notes when its
list of notices changes. Free (GitHub workflow). The scheduled Claude checker reads the changed sites first and
updates status and dates from the official notice.

Writes futurepath/warehouse/notices.json (with the new notice titles, for the checker) and
futurepath/data/serve/notices.json (only "site updated" dates, for the page; titles can carry exam years, which the
site does not show)."""
import re, json, hashlib, datetime, urllib.request, ssl, html as H, concurrent.futures as cf
import fp_wh

KEY = re.compile(r"notice|notification|schedule|counsel|result|registration|admit card|date|round|seat|allot|bulletin|brochure|announce|press|advert|merit|cut.?off|choice|answer key", re.I)

def links(page):
    out = set()
    for m in re.finditer(r"<a\b[^>]*>(.*?)</a>", page, re.I | re.S):
        t = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).split())
        if 12 <= len(t) <= 220 and KEY.search(t): out.add(t)
    return out

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CBSEMock FuturePath notice watcher; +https://cbsemock.org.in/futurepath/)"})
    for ctx in (None, ssl._create_unverified_context()):
        try:
            with urllib.request.urlopen(req, timeout=30, context=ctx) as r: return r.read().decode("utf-8", "replace")
        except ssl.SSLError: continue
    raise RuntimeError("ssl")

def main():
    today = datetime.date.today().isoformat()
    targets = {e["id"]: e["official_url"] for e in fp_wh.jload(fp_wh.DATA / "exams.json")}
    targets.update({r["id"]: r["official_url"] for r in fp_wh.jload(fp_wh.DATA / "routes.json") if r.get("official_url")})
    old = fp_wh.jload(fp_wh.WH / "notices.json", {})
    def one(item):
        k, url = item
        try: return k, url, links(fetch(url)), None
        except Exception as e: return k, url, None, f"{type(e).__name__}"
    out = {}
    with cf.ThreadPoolExecutor(6) as ex:
        for k, url, ls, e in ex.map(one, targets.items()):
            o = old.get(k, {})
            if ls is None or not ls:
                out[k] = {**o, "url": url, "ok": False, "error": e or "no notice links found", "tried": today}; continue
            h = hashlib.sha1("\n".join(sorted(ls)).encode()).hexdigest()[:16]
            prev = set(o.get("titles", []))
            new = sorted(ls - prev) if prev else []
            changed = o.get("changed") if o.get("hash") == h else (today if o.get("hash") else o.get("changed"))
            out[k] = {"url": url, "ok": True, "hash": h, "seen": today, "changed": changed, "new": new[:15] if changed == today else o.get("new", []), "titles": sorted(ls)[:120]}
    fp_wh.jsave(fp_wh.WH / "notices.json", dict(sorted(out.items())))
    fp_wh.jsave(fp_wh.SERVE / "notices.json", {k: {"changed": v.get("changed"), "seen": v.get("seen")} for k, v in sorted(out.items()) if v.get("ok")}, compact=True)
    ok = sum(1 for v in out.values() if v.get("ok")); ch = sum(1 for v in out.values() if v.get("changed") == today)
    print(f"notices: {ok}/{len(out)} sites read, {ch} changed today")

if __name__ == "__main__":
    main()
