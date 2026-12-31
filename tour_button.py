#!/usr/bin/env python3
"""Deploy step: the floating "Portal tour" button (/tour/tour.js) on the home page and the main zone pages.

    python3 tour_button.py --deploy      (pages-deploy, on the working copy before rsync)
    python3 tour_button.py --list        which pages get it

Never touches the frozen pages, admin, embedded tools, or pages that already have it."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FROZEN = {"resources/physics-xii-new.html", "resources/ai-x.html", "resources/cs-xii.html",
          "cbse-class-10-ai-mock-papers.html", "cbse-class-12-computer-science-mock-papers.html"}
PAGES = ["index.html", "study-zone/index.html", "study-zone/classes-9-10.html", "study-zone/classes-11-12.html",
         "mock-zone/index.html", "mock-zone/classes-9-10.html", "mock-zone/classes-11-12.html", "free-mock-papers/index.html",
         "virtual-labs/index.html", "test-centre/index.html", "pyq/index.html", "quest/index.html", "booster/index.html",
         "weekly-focus/index.html", "formula-board/index.html", "formula-reels/index.html", "why-reels/index.html",
         "jee-neet-why/index.html", "jee-neet-why-hindi/index.html", "board-plan/index.html", "mistake-bank/index.html",
         "notes/index.html", "learn/index.html", "blog/index.html", "news.html", "tour/index.html"]
TAG = '<script src="/tour/tour.js" defer></script>'


def targets():
    for rel in PAGES:
        p = ROOT / rel
        if rel in FROZEN or not p.exists():
            continue
        yield rel, p


def deploy():
    n = 0
    for rel, p in targets():
        s = p.read_text(encoding="utf-8")
        if "/tour/tour.js" in s or "</body>" not in s:
            continue
        i = s.rfind("</body>")
        p.write_text(s[:i] + TAG + "\n" + s[i:], encoding="utf-8")
        n += 1
    print(f"[tour] button added to {n} page(s)")


if __name__ == "__main__":
    if "--deploy" in sys.argv:
        deploy()
    else:
        print("\n".join(r for r, _ in targets()))
