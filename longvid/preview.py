#!/usr/bin/env python3
"""Review copies of the long videos in the owner's Google Drive (owner, 24 Dec 2026: "before I approve can I see
the video?"). Runs on GitHub Actions (workflow "Long videos — review copies"); the MP4s are not stored in the repo.

    python3 longvid/preview.py todo                 built videos with no review copy, or an outdated one
    python3 longvid/preview.py make <id> [<id> ...] render each (render.py --sting) and copy it to Drive
    python3 longvid/preview.py merge <file> ...       merge the parallel jobs' results into longvid/previews.json
    python3 longvid/preview.py chunks [n]             todo split into n groups (JSON, for the workflow matrix)

Each copy goes to "CBSEMock Reels/00 Long Videos (review)/<id>.mp4" in the owner's Drive; its Drive file id is kept
in longvid/previews.json, and the admin Long videos tab shows "▶ Watch" (opens in Google Drive, only for him).
A video rebuilt after "Needs changes" gets a new copy, because its built time is newer than the copy's.
"""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "previews.json"
FOLDER = "00 Long Videos (review)"
IST = timezone(timedelta(hours=5, minutes=30))


def jload(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


def voice_fp(sid):
    """Fingerprint of the owner's own-voice clips: a re-voiced greeting or closing tip makes a new review copy."""
    import hashlib
    h = hashlib.md5()
    for f in sorted((HERE / "voice" / sid).glob("me-*.*")):
        h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()[:12]


def todo():
    have = jload(OUT, {})
    out = []
    for f in sorted((HERE / "specs").glob("*.json")):
        b = (jload(f, {}).get("built") or {}).get("at")
        h = have.get(f.stem, {})
        if b and (f.stem not in have or h.get("built") != b or h.get("voice", voice_fp(f.stem)) != voice_fp(f.stem)):
            out.append(f.stem)
    return out


def make(ids):
    sys.path.insert(0, str(ROOT))
    import media_backup as MB
    conf, have, bad = MB.rclone_conf(), jload(OUT, {}), []
    for sid in ids:
        try:
            subprocess.run([sys.executable, str(HERE / "render.py"), sid, "--sting"], check=True, cwd=ROOT)
            mp4 = HERE / "build" / sid / f"{sid}.mp4"
            dest = f"{MB.REMOTE}/{FOLDER}/{sid}.mp4"
            subprocess.run(["rclone", "--config", str(conf), "copyto", str(mp4), dest, "--retries", "5"], check=True)
            st = json.loads(subprocess.run(["rclone", "--config", str(conf), "lsjson", "--stat", dest],
                                           check=True, capture_output=True, text=True).stdout)
            have[sid] = {"drive_id": st["ID"], "built": (jload(HERE / "specs" / f"{sid}.json", {}).get("built") or {}).get("at"),
                         "at": datetime.now(IST).strftime("%Y-%m-%dT%H:%M"), "mb": round(mp4.stat().st_size / 1e6, 1),
                         "voice": voice_fp(sid)}
            OUT.write_text(json.dumps(have, indent=1), encoding="utf-8")
            print(f"[preview] {sid}: https://drive.google.com/file/d/{st['ID']}/view")
        except Exception as e:
            bad.append(sid)
            print(f"[preview] {sid} FAILED: {e}")
    if bad:
        sys.exit(f"[preview] failed: {', '.join(bad)}")


if __name__ == "__main__":
    a = sys.argv[1:] or ["todo"]
    if a[0] == "todo":
        print(" ".join(todo()))
    elif a[0] == "chunks":
        t, n = todo(), int(a[1]) if len(a) > 1 else 6
        print(json.dumps([" ".join(t[i::n]) for i in range(n) if t[i::n]]))
    elif a[0] == "merge":
        have = jload(OUT, {})
        for f in a[1:]:
            have.update(jload(f, {}))
        OUT.write_text(json.dumps(have, indent=1), encoding="utf-8")
        print(f"[preview] {len(have)} review copies listed")
    elif a[0] == "make":
        make(a[1:])
