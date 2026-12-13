"""Instagram catch-up: reels that reached Facebook but whose Instagram upload failed (ig_media_id = FAILED in a post log).
Posts ONE missed reel to Instagram per run, oldest first, and writes the new Instagram id back into the log.
Owner approved on 13 Dec 2026 ("one a day").  Never touches Facebook.
    python3 ig_catchup.py status
    python3 ig_catchup.py post [--dry-run]
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FP = ROOT / "formula-posts"
# log → folder that holds the posted video + caption (.txt); None = PYQ (fetched from Drive, caption from the spec)
LOGS = [(FP / "why/why_log.csv", FP / "why/posted"), (FP / "why/hindi/hindi_log.csv", FP / "why/hindi/posted"),
        (FP / "competitive/comp_log.csv", FP / "competitive/posted"), (FP / "competitive/comp_hi_log.csv", FP / "competitive/hindi/posted"),
        (ROOT / "pyq_src/post_log.csv", None)]


def missed():
    out = []
    for log, folder in LOGS:
        if not log.exists():
            continue
        for r in csv.DictReader(log.open(encoding="utf-8")):
            if str(r.get("dry_run")).lower() == "true" or r.get("ig_media_id") != "FAILED" or r.get("fb_video_id") in ("FAILED", "", None):
                continue
            out.append((r["date_ist"], r["time_ist"], r["filename"], log, folder))
    return sorted(out, key=lambda x: (x[0], x[1]))


def material(name, folder):
    """(video path, caption) for a missed reel, or (None, reason)."""
    if folder is not None:
        v, t = folder / name, (folder / name).with_suffix(".txt")
        if not v.exists():
            return None, f"video not found: {v}"
        if not t.exists():
            return None, f"caption not found: {t}"
        return v, t.read_text(encoding="utf-8").strip()
    import pyq_series as PY
    pid, lang = name[:-4].rsplit("_", 1)
    cap = PY.specs()[pid]["lang"][lang].get("caption", "").strip()
    if not cap:
        return None, "no caption in the PYQ spec"
    return PY.fetch(pid, lang), cap


def write_back(log, name, date, ig_id):
    rows = list(csv.reader(log.open(encoding="utf-8")))
    head = rows[0]; fi, di, ii = head.index("filename"), head.index("date_ist"), head.index("ig_media_id")
    for r in rows[1:]:
        if r[fi] == name and r[di] == date and r[ii] == "FAILED":
            r[ii] = ig_id
            break
    with log.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    dry = "--dry-run" in sys.argv
    M = missed()
    if cmd == "status":
        print(f"{len(M)} reel(s) on Facebook but missing from Instagram")
        for d, t, n, *_ in M:
            print(" ", d, n)
        return
    if not M:
        print("[catch-up] nothing left — every reel is on Instagram"); return
    import post_formula_reel as P
    import social_links as SL
    for date, _, name, log, folder in M:          # first one that can be posted
        video, cap = material(name, folder) if not (dry and folder is None) else (Path("/dev/null"), "(PYQ caption)")
        if video is None:
            print(f"::warning::[catch-up] skipping {name}: {cap}"); continue
        print(f"[catch-up] {name} (first posted {date}; {len(M)} missing)\n{cap[:160]}\n")
        ig = P._upload_reel_instagram(Path(video), SL.ig_caption(cap), dry_run=dry)
        if ig and not dry:
            write_back(log, name, date, ig)
            print(f"[catch-up] on Instagram now: {ig} · {len(M) - 1} left")
        elif not dry:
            print("::error::[catch-up] Instagram refused it again — will try the same reel tomorrow"); sys.exit(1)
        return
    print("::warning::[catch-up] nothing could be posted")


if __name__ == "__main__":
    main()
