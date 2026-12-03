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
    "formula-posts/videos/posted/acids_bases_salts_part_1.mp4": ["generate_formula_reel_v3.py", "--topic", "acids_bases_cl10", "--part", "1", "OUTDIR"],
    "formula-posts/videos/posted/acids_bases_salts_part_2.mp4": ["generate_formula_reel_v3.py", "--topic", "acids_bases_cl10", "--part", "2", "OUTDIR"],
}


def main():
    man, lite = MB.manifest(), ML.lite_rows()
    conf = MB.rclone_conf()
    stage = Path(tempfile.mkdtemp(prefix="rerender_"))
    done = 0
    for rel, cmd in JOBS.items():
        out = stage / Path(rel).name
        print(f"[rerender] {rel} …", flush=True)
        if cmd[-1] == "OUTDIR":                    # older generators write <topic>_part_<n>.mp4 into a folder
            od = stage / ("od_" + out.stem)
            r = subprocess.run([sys.executable, str(ROOT / cmd[0]), *cmd[1:-1], "--out-dir", str(od)], cwd=ROOT)
            got = sorted(od.glob("*.mp4")) if od.exists() else []
            if got:
                got[0].rename(out)
        else:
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
