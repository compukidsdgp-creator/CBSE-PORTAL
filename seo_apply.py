#!/usr/bin/env python3
"""Applies seo/overrides.json to the website build at publish time (pages-deploy). Source files are never edited.

    python3 seo_apply.py deploy [site_dir]     apply to the build copy (default _site)
    python3 seo_apply.py check                 validate overrides.json against the rules, change nothing

seo/overrides.json:
{"pages": {"notes/class-10/science/electricity.html": {
    "query": "ohm's law class 10 notes",                 the search this change is for
    "since": "2026-12-21", "status": "testing",          testing | kept | rolled-back (strategy_builder decides)
    "title": "…", "description": "…",                     optional; title ≤ 65 chars, description 70–160 chars
    "answers": [{"q": "…", "a": "…"}],                     optional; 1–4 short, exact answers shown on the page
    "inbound": [{"from": "notes/index.html", "text": "…"}] optional; links to this page from related pages
}}}

Rules: resources/physics-xii-new.html is never touched. The four frozen Class 10 AI / Class 12 CS pages only get
additive changes (answers, inbound links) — never a new title or description. "rolled-back" entries apply nothing.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OVR = ROOT / "seo" / "overrides.json"
NEVER = {"resources/physics-xii-new.html"}
ADDITIVE_ONLY = {"resources/ai-x.html", "resources/cs-xii.html", "cbse-class-10-ai-mock-papers.html",
                 "cbse-class-12-computer-science-mock-papers.html"}
E = html.escape


def load():
    return json.loads(OVR.read_text(encoding="utf-8")) if OVR.exists() else {"pages": {}}


def problems(o, site=ROOT):
    out = []
    for page, e in o.get("pages", {}).items():
        w = page
        if page in NEVER:
            out.append(f"{w}: this page is never changed")
        if not (site / page).exists():
            out.append(f"{w}: no such page")
        if page in ADDITIVE_ONLY and (e.get("title") or e.get("description")):
            out.append(f"{w}: frozen page — answers and inbound links only, no title/description")
        t, d = e.get("title", ""), e.get("description", "")
        if t and not (20 <= len(t) <= 65):
            out.append(f"{w}: title must be 20–65 characters ({len(t)})")
        if d and not (70 <= len(d) <= 160):
            out.append(f"{w}: description must be 70–160 characters ({len(d)})")
        if e.get("status", "testing") not in ("testing", "kept", "rolled-back"):
            out.append(f"{w}: status must be testing / kept / rolled-back")
        if (t or d) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", e.get("since", "")):
            out.append(f"{w}: 'since' (YYYY-MM-DD) is required with a title or description")
        A = e.get("answers", [])
        if len(A) > 4:
            out.append(f"{w}: at most 4 answers")
        for a in A:
            if not a.get("q", "").strip().endswith("?"):
                out.append(f"{w}: answer question must end with '?': {a.get('q', '')[:40]}")
            n = len(a.get("a", "").split())
            if not 15 <= n <= 90:
                out.append(f"{w}: answers must be 15–90 words ({n}): {a.get('q', '')[:40]}")
            if re.search(r"<(?!/?(b|i|sub|sup)>)", a.get("a", "")):
                out.append(f"{w}: answers may use only <b> <i> <sub> <sup>")
        for l in e.get("inbound", []):
            f = l.get("from", "")
            if f in NEVER or not (site / f).exists():
                out.append(f"{w}: inbound link source missing or not allowed: {f}")
            if not 2 <= len(l.get("text", "").split()) <= 12:
                out.append(f"{w}: inbound link text must be 2–12 words")
    return out


def rel_href(src, dst):
    a = Path(src).parent.parts
    b = Path(dst).parts
    i = 0
    while i < len(a) and i < len(b) - 1 and a[i] == b[i]:
        i += 1
    return "/".join([".."] * (len(a) - i) + list(b[i:]))


CSS = ('<style id="seo-ans-css">.seo-ans{max-width:880px;margin:28px auto;padding:18px 20px;border:1px solid rgba(127,140,160,.35);'
       'border-radius:14px;background:rgba(127,140,160,.07);color:inherit;font-family:inherit}.seo-ans h2{margin:0 0 10px;font-size:1.25rem}'
       '.seo-ans details{border-top:1px solid rgba(127,140,160,.3);padding:10px 0}.seo-ans details:first-of-type{border-top:0}'
       '.seo-ans summary{cursor:pointer;font-weight:700;line-height:1.45}.seo-ans p{margin:8px 0 0;line-height:1.6}'
       '.seo-rel{max-width:880px;margin:22px auto;padding:14px 18px;border-left:4px solid #f0bf3a;background:rgba(127,140,160,.07);border-radius:10px;color:inherit}'
       '.seo-rel b{display:block;margin:0 0 6px}.seo-rel a{color:inherit;text-decoration:underline;text-underline-offset:3px}'
       '.seo-rel ul{margin:0;padding-left:18px;line-height:1.7}@media(max-width:600px){.seo-ans,.seo-rel{margin:20px 12px}}</style>')


def insert_block(t, block):
    for m in ("<!-- STATIC-CONTENT:START", "</main>", "<footer", "</body>"):
        i = t.find(m)
        if i > 0:
            return t[:i] + block + "\n" + t[i:]
    return t + block


def apply(site):
    o = load()
    bad = problems(o, site)
    skip = {p.split(":")[0] for p in bad}
    for b in bad:
        print(f"[seo_apply] skipped — {b}")
    inbound = {}
    n_t = n_a = n_l = 0
    for page, e in o.get("pages", {}).items():
        if page in skip or e.get("status") == "rolled-back":
            continue
        f = site / page
        t = f.read_text(encoding="utf-8")
        if page not in ADDITIVE_ONLY:
            if e.get("title"):
                t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{E(e['title'])}</title>", t, count=1, flags=re.S)
                for a in ('property="og:title"', 'name="twitter:title"'):
                    t = re.sub(rf'<meta {a} content="[^"]*"\s*/?>', lambda m: f'<meta {a} content="{E(e["title"])}">', t, count=1)
                n_t += 1
            if e.get("description"):
                for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
                    t = re.sub(rf'<meta {a} content="[^"]*"\s*/?>', lambda m: f'<meta {a} content="{E(e["description"])}">', t, count=1)
        A = e.get("answers") or []
        if A and "<!-- SEO-ANSWERS" not in t:
            items = "".join(f"<details><summary>{E(a['q'])}</summary><p>{a['a']}</p></details>" for a in A)
            block = f'<!-- SEO-ANSWERS -->{CSS if "seo-ans-css" not in t else ""}<section class="seo-ans" aria-label="Quick answers"><h2>Quick answers</h2>{items}</section>'
            if "FAQPage" not in t:
                ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": a["q"], "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a["a"])}} for a in A]}
                block += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
            t = insert_block(t, block)
            n_a += 1
        f.write_text(t, encoding="utf-8")
        for l in e.get("inbound", []):
            if l["from"] not in skip:
                inbound.setdefault(l["from"], []).append((page, l["text"]))
    for src, links in inbound.items():
        f = site / src
        if not f.exists() or src in NEVER:
            continue
        t = f.read_text(encoding="utf-8")
        if "<!-- SEO-RELATED -->" in t:
            continue
        lis = "".join(f'<li><a href="{E(rel_href(src, dst))}">{E(text)}</a></li>' for dst, text in links[:6])
        block = f'<!-- SEO-RELATED -->{CSS if "seo-ans-css" not in t else ""}<nav class="seo-rel" aria-label="Students also look for"><b>Students also look for</b><ul>{lis}</ul></nav>'
        f.write_text(insert_block(t, block), encoding="utf-8")
        n_l += len(links[:6])
    print(f"[seo_apply] {n_t} title/description change(s), {n_a} answer block(s), {n_l} inbound link(s)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "deploy":
        apply(Path(sys.argv[2]) if len(sys.argv) > 2 else Path("_site"))
    else:
        p = problems(load())
        print("\n".join(p) if p else "OK")
        sys.exit(1 if p else 0)
