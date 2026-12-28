"""Blog analytics for the admin dashboard (Blog tab).

Sources:
  - Blogger API (BLOGGER_REFRESH_TOKEN + DRIVE_CLIENT_ID/SECRET + BLOGGER_BLOG_URL):
    post list, comment counts, Blogger's own pageview totals (7 days / 30 days / all time).
  - Google Analytics 4 (same property and service account as the portal):
      * blog traffic — needs the portal's measurement ID set in Blogger (Settings → Google Analytics);
        until then these come back empty and the tab says so;
      * visitors the blog sends to cbsemock.org.in (works now).
  - promote/blogger/queue + posted.json: what is scheduled next.
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
BLOG_HOST_HINT = "blogspot"


def _get(url, token):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def _blogger():
    rt = os.environ.get("BLOGGER_REFRESH_TOKEN", "").strip()
    cid = os.environ.get("DRIVE_CLIENT_ID", "").strip()
    sec = os.environ.get("DRIVE_CLIENT_SECRET", "").strip()
    url = os.environ.get("BLOGGER_BLOG_URL", "").strip()
    if not (rt and cid and sec and url):
        return {"error": "Blogger secrets not available to the dashboard workflow"}
    body = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": rt,
                                   "grant_type": "refresh_token"}).encode()
    tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", body), timeout=30))["access_token"]
    api = "https://www.googleapis.com/blogger/v3/blogs/"
    blog = _get(api + "byurl?url=" + urllib.parse.quote(url, safe=""), tok)
    bid = blog["id"]
    pv = {}
    try:
        r = _get(f"{api}{bid}/pageviews?range=7DAYS&range=30DAYS&range=all", tok)
        pv = {c["timeRange"]: int(c.get("count", 0)) for c in r.get("counts", [])}
    except Exception as e:
        print(f"[warn] blog pageviews: {e}", file=sys.stderr)
    posts, page = [], None
    while len(posts) < 200:
        q = {"maxResults": 50, "fetchBodies": "false", "status": "live",
             "fields": "nextPageToken,items(title,url,published,labels,replies/totalItems)"}
        if page:
            q["pageToken"] = page
        r = _get(f"{api}{bid}/posts?" + urllib.parse.urlencode(q), tok)
        for p in r.get("items", []):
            posts.append({"title": p.get("title", ""), "url": p.get("url", ""), "date": p.get("published", "")[:10],
                          "labels": p.get("labels", []), "comments": int((p.get("replies") or {}).get("totalItems", 0))})
        page = r.get("nextPageToken")
        if not page:
            break
    return {"name": blog.get("name"), "url": blog.get("url"), "total_posts": (blog.get("posts") or {}).get("totalItems", len(posts)),
            "pageviews": {"d7": pv.get("SEVEN_DAYS"), "d30": pv.get("THIRTY_DAYS"), "all": pv.get("ALL_TIME")}, "posts": posts}


def _ga(post_json, token_fn):
    prop = os.environ.get("GA4_PROPERTY_ID")
    tok = token_fn("https://www.googleapis.com/auth/analytics.readonly") if prop else None
    if not tok:
        return {"error": "Google Analytics not available"}
    url = f"https://analyticsdata.googleapis.com/v1beta/properties/{prop}:runReport"
    rng = [{"startDate": "27daysAgo", "endDate": "today"}]
    host = {"filter": {"fieldName": "hostName", "stringFilter": {"matchType": "CONTAINS", "value": BLOG_HOST_HINT}}}
    from_blog = {"filter": {"fieldName": "sessionSource", "stringFilter": {"matchType": "CONTAINS", "value": BLOG_HOST_HINT}}}
    not_blog_host = {"notExpression": host}

    def run(dims, mets, flt, order=None, limit=None):
        body = {"dateRanges": rng, "dimensions": [{"name": d} for d in dims], "metrics": [{"name": m} for m in mets],
                "dimensionFilter": flt}
        if order:
            body["orderBys"] = [{"metric": {"metricName": order}, "desc": True}]
        if limit:
            body["limit"] = limit
        rows = post_json(url, body, tok).get("rows", [])
        return [([d["value"] for d in r["dimensionValues"]], [float(m["value"]) for m in r["metricValues"]]) for r in rows]

    out = {}
    daily = run(["date"], ["screenPageViews", "activeUsers"], host)
    out["daily"] = sorted([{"date": f"{d[0][:4]}-{d[0][4:6]}-{d[0][6:]}", "views": int(m[0]), "users": int(m[1])} for d, m in daily],
                          key=lambda x: x["date"])
    out["pages"] = [{"path": d[0], "title": d[1], "views": int(m[0]), "users": int(m[1]), "avg_secs": round(m[2])}
                    for d, m in run(["pagePath", "pageTitle"], ["screenPageViews", "activeUsers", "userEngagementDuration"],
                                    host, "screenPageViews", 25)]
    for p in out["pages"]:
        p["avg_secs"] = round(p["avg_secs"] / p["users"]) if p["users"] else 0
    out["channels"] = [{"name": d[0], "sessions": int(m[0])} for d, m in run(["sessionDefaultChannelGroup"], ["sessions"], host, "sessions", 8)]
    out["devices"] = [{"name": d[0], "users": int(m[0])} for d, m in run(["deviceCategory"], ["activeUsers"], host, "activeUsers", 5)]
    out["regions"] = [{"name": d[0], "users": int(m[0])} for d, m in run(["region"], ["activeUsers"], host, "activeUsers", 8)]
    # visitors the blog sends to the portal
    to_portal = {"andGroup": {"expressions": [from_blog, not_blog_host]}}
    out["to_portal_daily"] = sorted([{"date": f"{d[0][:4]}-{d[0][4:6]}-{d[0][6:]}", "sessions": int(m[0]), "users": int(m[1])}
                                     for d, m in run(["date"], ["sessions", "activeUsers"], to_portal)], key=lambda x: x["date"])
    out["to_portal_pages"] = [{"path": d[0], "sessions": int(m[0])}
                              for d, m in run(["landingPage"], ["sessions"], to_portal, "sessions", 10)]
    return out


def _queue():
    q = ROOT / "promote" / "blogger" / "queue"
    led_f = ROOT / "promote" / "blogger" / "posted.json"
    led = json.loads(led_f.read_text()) if led_f.exists() else {}
    up = []
    for f in sorted(q.glob("*.json")):
        if f.name in led:
            continue
        d = json.loads(f.read_text())
        up.append({"date": f.name[:10], "title": d.get("title", ""), "labels": d.get("labels", [])})
    return {"upcoming": up, "posted": len(led), "today": date.today().isoformat()}


def _gsc(post_json, token_fn):
    prop = os.environ.get("BLOG_GSC_PROPERTY") or (os.environ.get("BLOGGER_BLOG_URL", "").strip().rstrip("/") + "/" if os.environ.get("BLOGGER_BLOG_URL") else "https://cbsemockpaperportal.blogspot.com/")
    prop = prop.replace("http://", "https://")
    tok = token_fn("https://www.googleapis.com/auth/webmasters.readonly")
    if not tok:
        return {"error": "Search Console not available"}
    url = f"https://www.googleapis.com/webmasters/v3/sites/{urllib.parse.quote(prop, safe='')}/searchAnalytics/query"
    end = date.today()
    rng = {"startDate": (end.fromordinal(end.toordinal() - 30)).isoformat(), "endDate": end.isoformat()}
    def q(dims, limit):
        return post_json(url, {**rng, "dimensions": dims, "rowLimit": limit}, tok).get("rows", [])
    tot = q([], 1)
    t = tot[0] if tot else {}
    return {"property": prop,
            "clicks": int(t.get("clicks", 0)), "impressions": int(t.get("impressions", 0)),
            "ctr": round(100 * t.get("ctr", 0), 1), "position": round(t.get("position", 0), 1),
            "queries": [{"q": r["keys"][0], "clicks": int(r["clicks"]), "impr": int(r["impressions"]), "pos": round(r["position"], 1)} for r in q(["query"], 15)],
            "pages": [{"url": r["keys"][0], "clicks": int(r["clicks"]), "impr": int(r["impressions"]), "pos": round(r["position"], 1)} for r in q(["page"], 10)]}


def build(post_json, token_fn):
    out = {}
    for key, fn in (("blogger", _blogger), ("ga", lambda: _ga(post_json, token_fn)), ("gsc", lambda: _gsc(post_json, token_fn)), ("queue", _queue)):
        try:
            out[key] = fn()
        except Exception as e:
            print(f"[warn] blog {key}: {e}", file=sys.stderr)
            out[key] = {"error": str(e)[:200]}
    return out
