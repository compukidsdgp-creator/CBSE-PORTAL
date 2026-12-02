#!/usr/bin/env python3
"""
rerender_lost.py — the 8 reels whose full-quality original could not be recovered (not in git history, and Google
Drive refused to release the old revision) are rendered again from their source at full quality and uploaded to
their Drive path. The light copy in the repository stays as it is; lite.csv / the manifest get the new original.

    python3 tools/rerender_lost.py      (needs RCLONE_DRIVE_TOKEN, ffmpeg, Kokoro)
"""
import csv
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import media_backup as MB  # noqa: E402
import media_lite as ML  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))
JOBS = {  # repo path → command (the output path is appended after --out)
    "campaign_reels/video/01-step-marking.mp4": ["generate_hack_reel.py", "1", "--lang", "en"],
    "formula-posts/videos/posted/atoms_nuclei_part_1.mp4": ["generate_voice_reel.py", "--topic", "atoms_nuclei", "--part", "1"],
    "formula-posts/videos/posted/atoms_nuclei_part_2.mp4": ["generate_voice_reel.py", "--topic", "atoms_nuclei", "--part", "2"],
    "formula-posts/why/posted/01_why_circle_area_pi_r_squared.mp4": ["why_kit.py", "--reel", "circle_area"],
    "formula-posts/why/posted/04_why_trig_identity.mp4": ["why_kit.py", "--reel", "trig_identity"],
    "mistake_reels/video/001-class10-chemistry-subscripts-en.mp4": ["generate_mistake_reel.py", "1", "--lang", "en"],
    "mistake_reels/video/001-class10-chemistry-subscripts-hi.mp4": ["generate_mistake_reel.py", "1", "--lang", "hi"],
    "mistake_reels/video/002-class10-chemistry-ph-backwards-hi.mp4": ["generate_mistake_reel.py", "2", "--lang", "hi"],
}


def main():
    man, lite = MB.manifest(), ML.lite_rows()
    conf = MB.rclone_conf()
    stage = Path(tempfile.mkdtemp(prefix="rerender_"))
    done = 0
    for rel, cmd in JOBS.items():
        out = stage / Path(rel).name
        print(f"[rerender] {rel} …", flush=True)
        r = subprocess.run([sys.executable, str(ROOT / cmd[0]), *cmd[1:], "--out", str(out)], cwd=ROOT)
        if r.returncode or not out.exists() or out.stat().st_size < 100_000:
            print(f"[rerender] ✗ render failed: {rel}"); continue
        drive = man[rel]["drive_path"]
        subprocess.run(["rclone", "--config", str(conf), "copyto", str(out), f"{MB.REMOTE}/{drive}"], check=True)
        h, size = MB.md5(out), out.stat().st_size
        ls = subprocess.run(["rclone", "--config", str(conf), "lsjson", "--hash", f"{MB.REMOTE}/{drive}"],
                            capture_output=True, text=True).stdout
        if h not in ls:
            print(f"[rerender] ✗ Drive MD5 check failed: {drive}"); continue
        now = datetime.now(IST).isoformat(timespec="seconds")
        man[rel].update({"md5": h, "bytes": size, "backed_up_at": now, "source": "re-rendered (original lost)"})
        if rel in lite:
            lite[rel].update({"original_md5": h, "original_bytes": size})
        done += 1
        print(f"[rerender] ✓ {drive} ({size / 1e6:.1f} MB, verified)")
    MB.save_manifest(man)
    ML.save(lite)
    print(f"[rerender] {done}/{len(JOBS)} re-rendered and stored in Drive")


if __name__ == "__main__":
    main()
