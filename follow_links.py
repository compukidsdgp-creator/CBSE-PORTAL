#!/usr/bin/env python3
"""Deploy step: wherever a page invites readers to the Telegram channel, add the WhatsApp Channel next to it
(first, in the same style). Runs on the build copy only, so every page — hand-made or generated, today's or future —
gets it, and nothing in the source changes.

    python3 follow_links.py deploy [dir]     (default: current directory = the build checkout)
    python3 follow_links.py preview FILE     print what one page would get

Button-style links (with a class or style) get a green twin button; links in running text get
"WhatsApp channel, Telegram channel"; plain stand-alone links get the WhatsApp link on its own line above.
The frozen pages are skipped.
"""
import re
import sys
from pathlib import Path

CHANNEL = "https://whatsapp.com/channel/0029Vb9ZtCe11ulGrCTN9t3i"
SKIP = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
        "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
TG = re.compile(r'<a\b([^>]*?)href="https://t\.me/cbsemockportal/?"([^>]*)>(.*?)</a>', re.S)
WA_PATH = ("M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 004.74 1.21h.01c5.46 0 9.91-4.45 "
           "9.91-9.91A9.85 9.85 0 0012.04 2zm5.8 14.03c-.24.68-1.42 1.3-1.95 1.34-.5.05-.97.23-3.26-.68-2.76-1.09-4.5-3.91-4.64-4.09-.13-.18-1.1-1.47"
           "-1.1-2.8s.7-1.99.95-2.26c.24-.27.53-.34.71-.34l.51.01c.16.01.38-.06.6.46.22.53.75 1.85.82 1.98.07.13.11.29.02.47-.09.18-.13.29-.27.45l-.4.47c-.13.13"
           "-.27.28-.12.55.16.27.7 1.15 1.5 1.86 1.03.92 1.9 1.2 2.17 1.34.27.13.42.11.58-.07.16-.18.67-.78.85-1.05.18-.27.35-.22.6-.13.24.09 1.55.73 1.82.86"
           ".27.13.44.2.51.31.07.11.07.64-.17 1.32z")
CSS = ('<style id="wa-ch-css">a.wa-ch{background:#25D366!important;border-color:#25D366!important;color:#fff!important}'
       'a.wa-ch *{color:#fff}</style>')


def twin_inner(inner):
    t = re.sub(r"<svg\b[^>]*>.*?</svg>", lambda m: re.sub(r">.*</svg>$", f'><path fill="currentColor" d="{WA_PATH}"/></svg>',
                                                          re.sub(r'viewBox="[^"]*"', 'viewBox="0 0 24 24"', m.group(0)), flags=re.S), inner, flags=re.S)
    t = t.replace("@cbsemockportal", "our WhatsApp Channel").replace("✈️", "📢").replace("✈", "📢")
    t = t.replace("Join Telegram", "Follow on WhatsApp")
    t = re.sub(r"Telegram", "WhatsApp", t)
    return t


def process(text):
    if "data-wach" in text or "t.me/cbsemockportal" not in text:
        return text, 0
    n = 0

    def sub(m):
        nonlocal n
        pre, post, inner = m.group(1), m.group(2), m.group(3)
        attrs = (pre + post)
        styled = bool(re.search(r'\b(class|style)="', attrs))
        start = m.start()
        before = text[max(0, start - 40):start]
        if styled:
            a2 = attrs
            if 'class="' in a2:
                a2 = re.sub(r'class="([^"]*)"', lambda c: f'class="{c.group(1)} wa-ch"', a2, count=1)
            else:
                a2 += ' class="wa-ch"'
            a2 = re.sub(r"#(229ED9|0088cc|0088CC|229ed9)", "#25D366", a2)
            sep = re.search(r"(\s*)$", before).group(1) or ""
            wa = f'<a{a2.rstrip()} href="{CHANNEL}" data-wach>{twin_inner(inner)}</a>'
            out = wa + sep + m.group(0)
        else:
            wa = f'<a href="{CHANNEL}" target="_blank" rel="noopener" data-wach>{twin_inner(inner)}</a>'
            if re.search(r"</a>\s*$", before):      # in a row of links: same separator as the row
                out = wa + (re.search(r"(\s*)$", before).group(1) or " ") + m.group(0)
            elif re.search(r">\s*$", before):        # stands on its own (start of a block)
                out = wa + "<br>" + m.group(0)
            else:                                     # inside a sentence
                out = wa + ", " + m.group(0)
        n += 1
        return out

    text = TG.sub(sub, text)
    if n:
        text = text.replace("</head>", CSS + "</head>", 1) if "wa-ch-css" not in text else text
    return text, n


def deploy(root):
    pages = links = 0
    for f in root.rglob("*.html"):
        rel = f.relative_to(root).as_posix()
        if rel in SKIP or "/_drafts/" in rel or rel.startswith(("admin/", ".git/", "_site/", "node_modules/")):
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        new, n = process(t)
        if n:
            f.write_text(new, encoding="utf-8")
            pages += 1
            links += n
    print(f"[follow_links] WhatsApp Channel added beside {links} Telegram link(s) on {pages} page(s)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "deploy"
    if cmd == "preview":
        t = Path(sys.argv[2]).read_text(encoding="utf-8")
        new, n = process(t)
        for m in re.finditer(r".{0,80}<a[^>]*data-wach[^>]*>.*?</a>.{0,120}", new, re.S):
            print(re.sub(r"\s+", " ", m.group(0))[:400], "\n")
    else:
        deploy(Path(sys.argv[2]) if len(sys.argv) > 2 else Path("."))
