"""Exam guides for the Mock Zone pages (and a few hub pages) — owner-approved before they go live.

  page_guides/<stem>.json      {"page": "cbse-class-12-physics-mock-papers.html", "title": "...", "html": "<section …>…</section>"}
  page_guides/approvals.json   {"<stem>": {"status": "approved" | "changes", "note": "...", "at": "..."}}   (written by Admin)
  page_guides/index.json       list for the admin panel (python3 page_guides.py index)

  python3 page_guides.py index     rebuild index.json (run after adding or editing a guide)
  python3 page_guides.py check     word counts, links, structure
  python3 page_guides.py deploy    (pages-deploy only, on the build copy) — approved guides are injected into their pages
                                   between <!-- PAGE-GUIDE:START/END -->; every other guide gets a hidden preview page at
                                   _drafts/guides/<stem>.html (noindex) for the owner to read.
Injection happens at deploy time, so pages that robots regenerate (PYQ hub, weekly focus …) always carry their guide.
"""
import html as H
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIR = ROOT / "page_guides"
A, B = "<!-- PAGE-GUIDE:START -->", "<!-- PAGE-GUIDE:END -->"
SITE = "https://cbsemock.org.in/"

CSS = """<style>
.pg-guide{max-width:980px;margin:28px auto;padding:0 18px;line-height:1.65;font-size:16px}
.pg-guide h2{font-size:1.45em;margin:0 0 10px;line-height:1.3}
.pg-guide h3{font-size:1.12em;margin:22px 0 8px}
.pg-guide p,.pg-guide li{margin:0 0 8px}
.pg-guide ol,.pg-guide ul{padding-left:22px;margin:0 0 10px}
.pg-guide .pg-tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:6px 0 12px}
.pg-guide table{border-collapse:collapse;width:100%;min-width:320px;font-size:.95em}
.pg-guide th,.pg-guide td{border:1px solid rgba(127,127,127,.35);padding:7px 10px;text-align:left;vertical-align:top}
.pg-guide th{background:rgba(127,127,127,.12);font-weight:600}
.pg-guide td.n,.pg-guide th.n{text-align:right;white-space:nowrap}
.pg-guide .pg-src{font-size:.85em;opacity:.8;margin-top:14px}
.pg-guide a{text-decoration:underline}
</style>"""


def guides():
    return {f.stem: json.loads(f.read_text()) for f in sorted(DIR.glob("*.json")) if f.stem not in ("approvals", "index")}


def approvals():
    try:
        return json.loads((DIR / "approvals.json").read_text())
    except Exception:
        return {}


def text_words(h):
    t = H.unescape(re.sub(r"(?s)<[^>]+>", " ", h))
    return len(re.findall(r"[A-Za-zऀ-ॿঀ-৿]{2,}", t))


LINK = '<link rel="stylesheet" href="/assets/portal-blocks.css" id="portal-blocks">'


def block(g):
    return f"{A}\n{g['html'].strip()}\n{B}"


def add_link(page_html):
    if 'id="portal-blocks"' in page_html or not re.search(r'class="(sc-wrap|share-fab|pg-guide)', page_html):
        return page_html
    return re.sub(r"</head>", LINK + "\n</head>", page_html, count=1, flags=re.I)


def inject(page_html, g):
    page_html = re.sub(re.escape(A) + r".*?" + re.escape(B), "", page_html, flags=re.S)
    b = block(g)
    m = re.search(r'<section class="sc-wrap"[^>]*>.*?</section>', page_html, re.S)      # after "About these papers"
    if m:
        return page_html[:m.end()] + "\n" + b + page_html[m.end():]
    if "seo-fallback" in page_html:                     # app pages hide their fallback <main> once loaded
        return re.sub(r"</body>", b + "\n</body>", page_html, count=1, flags=re.I)
    for pat in (r"</main>", r"<footer\b"):
        m = re.search(pat, page_html, re.I)
        if m:
            return page_html[:m.start()] + b + "\n" + page_html[m.start():]
    return re.sub(r"</body>", b + "\n</body>", page_html, count=1, flags=re.I)


def preview(stem, g, state):
    note = state.get("note", "")
    bar = ("Changes requested: " + H.escape(note)) if state.get("status") == "changes" else "Draft — not live yet. Approve it in Admin → Content tracker → Page guides."
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Preview: {H.escape(g['title'])}</title>
{LINK}<style>body{{margin:0;font-family:Inter,system-ui,sans-serif;background:#f3f1ed;color:#1b1f24}}
.bar{{background:#fff4ce;border-bottom:1px solid #e9c46a;padding:10px 18px;font-size:14px}}
.ctx{{max-width:980px;margin:18px auto 0;padding:0 18px;font-size:14px;color:#555}}</style></head><body>
<div class="bar">{bar}</div>
<div class="ctx">This section will appear on <a href="{SITE}{H.escape(g['page'])}">{H.escape(g['page'])}</a>, below “About these papers”.</div>
{block(g)}
</body></html>"""


def deploy():
    ap, n_live, n_prev = approvals(), 0, 0
    out = ROOT / "_drafts" / "guides"
    for stem, g in guides().items():
        st = ap.get(stem, {})
        page = ROOT / g["page"]
        if st.get("status") == "approved" and page.exists():
            page.write_text(inject(page.read_text(encoding="utf-8"), g), encoding="utf-8")
            n_live += 1
        else:
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{stem}.html").write_text(preview(stem, g, st), encoding="utf-8")
            n_prev += 1
    styled = 0                                              # shared look for robot-added blocks on every page
    for f in ROOT.rglob("*.html"):
        if any(x in f.parts for x in (".git", "node_modules", "_site", "archive", "tools")):
            continue
        h = f.read_text(encoding="utf-8", errors="ignore")
        h2 = add_link(h)
        if h2 != h:
            f.write_text(h2, encoding="utf-8"); styled += 1
    print(f"[guides] {n_live} live · {n_prev} previews · shared block style linked on {styled} pages")


def index():
    rows = [{"id": s, "page": g["page"], "title": g["title"], "words": text_words(g["html"]),
             "preview": f"_drafts/guides/{s}.html"} for s, g in guides().items()]
    (DIR / "index.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    print(f"[guides] index: {len(rows)}")


def check():
    sys.path.insert(0, str(ROOT))
    from comments_kit import live
    bad = 0
    for s, g in guides().items():
        errs = []
        if not (ROOT / g["page"]).exists():
            errs.append("page missing")
        w = text_words(g["html"])
        if not 220 <= w <= 650:
            errs.append(f"{w} words (220–650)")
        if not re.match(r'\s*<section class="pg-guide"', g["html"]):
            errs.append('must start with <section class="pg-guide">')
        if len(re.findall(r"<h2\b", g["html"])) != 1:
            errs.append("exactly one <h2>")
        for u in re.findall(r'href="([^"]+)"', g["html"]):
            if u.startswith(SITE) and not live(u):
                errs.append("dead/hidden link " + u)
            elif u.startswith("/") or (not u.startswith("http")):
                errs.append("use absolute links " + u)
        if re.search(r"<(script|style|img)\b", g["html"]):
            errs.append("no script/style/img inside")
        print(("OK  " if not errs else "ERR ") + f"{s:60s} {w:4d}w " + "; ".join(errs))
        bad += bool(errs)
    return not bad


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "deploy":
        deploy()
    elif cmd == "index":
        index()
    elif cmd == "check":
        sys.exit(0 if check() else 1)
    else:
        print(__doc__)
