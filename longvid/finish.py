#!/usr/bin/env python3
"""Mark a long video as built (owner's request, 23 Dec 2026: see finished videos in the admin, not only as a push).

  python3 longvid/finish.py <id>

Run as the last step of a build (RUNBOOK step 4), after meta.py prints OK. It
  • writes "built": {"at", "seconds", "questions"} into specs/<id>.json,
  • saves a small preview of the thumbnail to thumbs/<id>.jpg (≈ 40 KB) for the admin build feed,
  • commits both with the message "longvid: <id> built — ready for review" and pushes.
The admin Long videos tab reads these commits live and shows the video under "Ready for your review".
"""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))


def git(*a):
    return subprocess.run(["git", "-C", str(HERE.parent), *a], check=True, capture_output=True, text=True).stdout


def main(sid):
    sp = HERE / "specs" / f"{sid}.json"
    spec = json.loads(sp.read_text(encoding="utf-8"))
    mp4 = HERE / "build" / sid / f"{sid}.mp4"
    if not mp4.exists():
        sys.exit(f"{mp4} not found — render first")
    secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                                capture_output=True, text=True, check=True).stdout.strip())
    qs = [s.get("label", "") for s in spec["scenes"] if s["id"].startswith("q") and s["id"][1:].isdigit()]
    if (spec.get("changes") or {}).get("done") is False:
        spec["changes"]["done"] = True                 # the owner's requested changes are in this build
        spec["changes"]["fixed"] = datetime.now(IST).strftime("%Y-%m-%dT%H:%M")
    spec["built"] = {"at": datetime.now(IST).strftime("%Y-%m-%dT%H:%M"), "seconds": round(secs), "questions": qs}
    sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    th = next((p for p in (HERE / "build" / sid / "thumb.jpg", HERE / "build" / sid / "thumb_bold.jpg") if p.exists()), None)
    out = HERE / "thumbs" / f"{sid}.jpg"
    if th:
        out.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(th), "-vf", "scale=480:-2", "-q:v", "6", str(out)], check=True)
    git("add", str(sp), *([str(out)] if th else []))
    git("commit", "-q", "-m", f"longvid: {sid} built — ready for review\n\nCo-Authored-By: Claude <noreply@anthropic.com>")
    for _ in range(5):
        try:
            git("pull", "-q", "--rebase")
            git("push", "-q")
            break
        except subprocess.CalledProcessError:
            continue
    print(f"[finish] {sid}: built {spec['built']['at']} · {round(secs) // 60} min {round(secs) % 60} s · preview {'saved' if th else 'missing'}")


if __name__ == "__main__":
    main(sys.argv[1])
