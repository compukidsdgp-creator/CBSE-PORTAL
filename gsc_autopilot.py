"""Search Console autopilot — runs daily on GitHub (gsc-autopilot.yml).

  probe   — what the service account may do (no secrets printed)
  daily   — 1) URL Inspection API on up to 300 sitemap URLs a day (new/changed first, then not-indexed, then a
               14-day rotation of the rest) → seo/index_status.json
            2) re-submits sitemap.xml to Search Console when it has changed since Google last read it
            3) pings IndexNow (Bing, Yandex, Seznam, Naver …) with new/changed URLs
            4) owner Telegram: only when something needs action — new problems + up to 10 URLs to
               "Request indexing" by hand (the one step Google does not allow to be automated for normal pages)

Google's Indexing API is NOT used: Google allows it only for job postings and livestream videos.
Quotas: URL Inspection 2,000/day and 600/minute per property — we stay at ≤ 300/day.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://cbsemock.org.in"
STATE = ROOT / "seo" / "index_status.json"
IST = timezone(timedelta(hours=5, minutes=30))
INDEXNOW_KEY = "de126820ade305f141b2f703adfe020d"          # public by design: served at /<key>.txt
DAILY = int(os.environ.get("GSC_DAILY", "300"))
RO = "https://www.googleapis.com/auth/webmasters.readonly"
RW = "https://www.googleapis.com/auth/webmasters"
PRIORITY = re.compile(r"/(notes|virtual-labs|pyq|jee-neet-why|formula-board|free-mock-papers)/|mock-(papers|tests)\.html")


_PROP = {}


def prop():
    """The property the service account can actually open (env GSC_PROPERTY if it has access to it)."""
    if "p" in _PROP:
        return _PROP["p"]
    want = os.environ.get("GSC_PROPERTY", "").strip()
    try:
        have = [x["siteUrl"] for x in call("GET", "https://www.googleapis.com/webmasters/v3/sites", token(RO)).get("siteEntry", [])
                if x.get("permissionLevel") != "siteUnverifiedUser"]
    except Exception:
        have = []
    _PROP["p"] = want if want in have or not have else next((h for h in have if "cbsemock" in h), have[0])
    return _PROP["p"]


def token(scope):
    raw = os.environ.get("GSC_SERVICE_ACCOUNT_JSON")
    if not raw:
        return None
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request
    c = service_account.Credentials.from_service_account_info(json.loads(raw), scopes=[scope])
    c.refresh(Request())
    return c.token


def call(method, url, tok, body=None):
    data = json.dumps(body).encode() if body is not None else None
    h = {"Authorization": f"Bearer {tok}"}
    if data:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw.strip() else {}


def err(e):
    try:
        b = json.loads(e.read().decode()).get("error", {})
        why = b.get("message", "")
        reason = ",".join(x.get("reason", "") for x in b.get("errors", []) or b.get("details", []) if isinstance(x, dict))
        return f"{e.code} {b.get('status','')} {reason} :: " + re.sub(r"[\w.-]+@[\w.-]+", "<account>", why)[:300]
    except Exception:
        return str(e)[:200]


def sitemap_urls():
    s = (ROOT / "sitemap.xml").read_text()
    return dict(re.findall(r"<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+)</lastmod>)?", s))


def jload(p, d):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return d


def owner(msg):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("SEO_REPORT_CHAT_ID")
    if not (tok and chat):
        print(msg); return
    data = urllib.parse.urlencode({"chat_id": chat, "text": msg[:4000], "disable_web_page_preview": "true"}).encode()
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/sendMessage", data=data, timeout=30)
    except Exception as e:
        print("[telegram]", e)


SC = lambda p: "https://www.googleapis.com/webmasters/v3/sites/" + urllib.parse.quote(p, safe="")


def probe():
    p = prop()
    print("property:", p)
    tok = token(RO)
    for label, fn in (("sites", lambda: call("GET", "https://www.googleapis.com/webmasters/v3/sites", tok).get("siteEntry", [])),
                      ("sitemaps", lambda: [(x["path"], x.get("lastSubmitted", "")[:10], x.get("lastDownloaded", "")[:10], x.get("errors"))
                                             for x in call("GET", SC(p) + "/sitemaps", tok).get("sitemap", [])]),
                      ("inspect", lambda: call("POST", "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", tok,
                                               {"inspectionUrl": SITE + "/", "siteUrl": p})["inspectionResult"]["indexStatusResult"].get("coverageState"))):
        try:
            print(label, ":", fn())
        except urllib.error.HTTPError as e:
            print(label, ": FAILED", err(e))
    try:
        print("URL inspection: (see above)")
        sm = call("GET", SC(p) + "/sitemaps", tok).get("sitemap", [])
        print("sitemaps:", [(x["path"], x.get("lastSubmitted", "")[:10], x.get("lastDownloaded", "")[:10]) for x in sm])
        sites = call("GET", "https://www.googleapis.com/webmasters/v3/sites", tok).get("siteEntry", [])
        print("permission:", [(x["siteUrl"], x["permissionLevel"]) for x in sites])
    except urllib.error.HTTPError as e:
        print("read: FAILED", err(e))
    try:
        token(RW)
        print("write scope token: ok (sitemap submit works only if permission is siteFullUser/siteOwner)")
    except Exception as e:
        print("write scope: FAILED", e)


def pick(urls, st, today):
    def age(u):
        c = st.get(u, {}).get("checked")
        return (today - date.fromisoformat(c)).days if c else 10**4
    asked = jload(ROOT / "seo" / "requests.json", {})        # pages the owner requested in Search Console (admin)
    requested, new, changed, notidx, rot = [], [], [], [], []
    for u, lm in urls.items():
        r = st.get(u)
        if asked.get(u, {}).get("s") == "requested" and (r or {}).get("verdict") != "PASS" and age(u) >= 2:
            requested.append(u)
        elif not r:
            new.append(u)
        elif lm and lm > r.get("checked", ""):
            changed.append(u)
        elif r.get("verdict") != "PASS" and age(u) >= 3:
            notidx.append(u)
        elif age(u) >= 14:
            rot.append(u)
    key = lambda u: (not PRIORITY.search(u), -age(u))
    out = []
    for grp in (requested, new, changed, notidx, rot):
        out += sorted(grp, key=key)
    return out[:DAILY]


def daily():
    today = datetime.now(IST).date()
    p = prop()
    urls = sitemap_urls()
    st = jload(STATE, {})
    for u in [u for u in st if u not in urls]:        # left the sitemap (now noindex / removed)
        st.pop(u)
    before = {u: (r.get("verdict"), r.get("coverage")) for u, r in st.items()}
    tok = token(RO)
    done, fails, t0 = 0, 0, time.time()
    todo = pick(urls, st, today)
    print(f"[inspect] {len(todo)} URLs to check", flush=True)
    for u in todo:
        if time.time() - t0 > 20 * 60:
            print("[inspect] time budget used — the rest tomorrow", flush=True); break
        try:
            res = call("POST", "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", tok,
                       {"inspectionUrl": u, "siteUrl": p})["inspectionResult"]
        except urllib.error.HTTPError as e:
            fails += 1
            print("[inspect]", u, err(e))
            if e.code in (401, 403, 429) or fails > 10:
                break
            continue
        ix = res.get("indexStatusResult", {})
        st[u] = {"checked": today.isoformat(), "verdict": ix.get("verdict", ""), "coverage": ix.get("coverageState", ""),
                 "crawled": (ix.get("lastCrawlTime") or "")[:10], "fetch": ix.get("pageFetchState", ""),
                 "robots": ix.get("robotsTxtState", ""), "google_canonical": ix.get("googleCanonical", ""),
                 "rich": res.get("richResultsResult", {}).get("verdict", "")}
        done += 1
        if done % 25 == 0:
            STATE.parent.mkdir(exist_ok=True)
            STATE.write_text(json.dumps(dict(sorted(st.items())), indent=1) + "\n")
            print(f"[inspect] {done} done ({time.time() - t0:.0f}s)", flush=True)
        time.sleep(0.2)
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(dict(sorted(st.items())), indent=1) + "\n")
    print(f"[inspect] {done} URLs checked · {len(st)}/{len(urls)} known")

    # sitemap: resubmit when changed since Google last downloaded it
    newest = max((v for v in urls.values() if v), default="")
    sm_note = ""
    try:
        sm = {x["path"]: x for x in call("GET", SC(p) + "/sitemaps", tok).get("sitemap", [])}
        cur = sm.get(SITE + "/sitemap.xml", {})
        last = (cur.get("lastDownloaded") or cur.get("lastSubmitted") or "")[:10]
        if cur.get("errors") not in (None, "0", 0):
            sm_note = f"⚠️ Search Console reports {cur['errors']} sitemap error(s)."
        if not last or newest > last:
            try:
                call("PUT", SC(p) + "/sitemaps/" + urllib.parse.quote(SITE + "/sitemap.xml", safe=""), token(RW))
                print("[sitemap] resubmitted")
            except urllib.error.HTTPError as e:
                print("[sitemap] submit not permitted:", err(e))
        else:
            print(f"[sitemap] Google read it {last}; newest page {newest} — nothing to do")
    except urllib.error.HTTPError as e:
        print("[sitemap]", err(e))

    # IndexNow: new/changed URLs since the last ping
    pinged = jload(ROOT / "seo" / "indexnow.json", {})
    fresh = [u for u, lm in urls.items() if lm and lm > pinged.get(u, "")][:9000]
    if fresh:
        try:
            body = json.dumps({"host": "cbsemock.org.in", "key": INDEXNOW_KEY,
                               "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt", "urlList": fresh}).encode()
            urllib.request.urlopen(urllib.request.Request("https://www.bing.com/indexnow", data=body,
                                   headers={"Content-Type": "application/json; charset=utf-8"}), timeout=60)
            for u in fresh:
                pinged[u] = urls[u]
            (ROOT / "seo" / "indexnow.json").write_text(json.dumps(dict(sorted(pinged.items())), indent=1) + "\n")
            print(f"[indexnow] {len(fresh)} URLs sent")
        except urllib.error.HTTPError as e:
            print("[indexnow]", e.code, e.read().decode(errors="ignore")[:300])
        except Exception as e:
            print("[indexnow]", e)

    # owner message — only when there is something to do
    from collections import Counter
    cov = Counter(r.get("coverage", "?") for r in st.values())
    indexed = sum(1 for r in st.values() if r.get("verdict") == "PASS")
    problems = [u for u, r in st.items() if r.get("verdict") != "PASS" and before.get(u, ("PASS",))[0] == "PASS"
                and u in before]
    canon = [u for u, r in st.items() if r.get("google_canonical") and r["google_canonical"].rstrip("/") != u.rstrip("/")]
    unknown = [u for u, r in st.items() if r.get("coverage") == "URL is unknown to Google"]
    blocked = [u for u, r in st.items() if u not in unknown and (r.get("robots") == "DISALLOWED" or r.get("fetch") not in ("", "SUCCESSFUL"))]
    asked = jload(ROOT / "seo" / "requests.json", {})
    ask = [u for u, r in st.items() if r.get("verdict") != "PASS" and PRIORITY.search(u) and asked.get(u, {}).get("s") != "requested"
           and r.get("coverage") in ("URL is unknown to Google", "Discovered - currently not indexed", "Crawled - currently not indexed")]
    ask = sorted(ask, key=lambda u: urls.get(u, ""), reverse=True)[:10]
    lines = [f"🔎 Search Console autopilot — {today.strftime('%a %d %b')}",
             f"Indexed {indexed} of {len(st)} checked ({len(urls)} in sitemap). Checked today: {done}."]
    if sm_note:
        lines.append(sm_note)
    if problems:
        lines += ["", f"⚠️ Dropped out of the index ({len(problems)}):"] + ["• " + u for u in problems[:8]]
    if blocked:
        lines += ["", f"⛔ Google could not fetch ({len(blocked)}):"] + ["• " + u for u in blocked[:8]]
    if unknown:
        lines += ["", f"🕓 Not crawled by Google yet ({len(unknown)}) — in the sitemap, waiting for a first visit; nothing is broken."]
    if canon:
        lines += ["", f"🔀 Google picked a different canonical ({len(canon)}):"] + ["• " + u for u in canon[:5]]
    if ask and today.weekday() in (0, 3):           # Mon + Thu: a short hand-list, never more than 10
        lines += ["", "👉 Today's indexing list is in Admin → Google indexing (Search Console → Request indexing, then tick it there):"] + ["• " + u for u in ask]
    lines += ["", "Status: " + " · ".join(f"{k}: {v}" for k, v in cov.most_common(5))]
    if problems or blocked or canon or sm_note or (ask and today.weekday() in (0, 3)):
        owner("\n".join(lines))
    else:
        print("\n".join(lines))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"probe": probe, "daily": daily}.get(cmd, lambda: print(__doc__))()
