#!/usr/bin/env python3
"""Deploy step: drop reel videos from the website build that no page uses.

    python3 site_prune.py _site [--dry-run]

Reel videos stay in the repository (posting workflows read them from there, and full-quality originals live in
Google Drive); the website only needs the ones a page or script actually plays. A video is kept when its file name
appears in any .html or .js file of the build. Saves ~150–200 MB of the 1 GB GitHub Pages limit.
"""
import re
import sys
from pathlib import Path


def main():
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    dry = "--dry-run" in sys.argv
    used = set()
    for f in site.rglob("*"):
        if f.suffix in (".html", ".js") and f.is_file():
            used.update(re.findall(r"([\w.\-]+\.mp4)", f.read_text(encoding="utf-8", errors="ignore")))
    n, saved = 0, 0
    for v in site.rglob("*.mp4"):
        if v.name not in used and "promo-posters" not in v.parts:   # campaign videos: downloaded from the admin page
            n += 1
            saved += v.stat().st_size
            if not dry:
                v.unlink()
    print(f"[prune] {'would drop' if dry else 'dropped'} {n} unused reel video(s) from the website build, {saved / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
