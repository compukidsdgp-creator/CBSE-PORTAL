#!/usr/bin/env python3
"""
voice_compress.py — narration clips (Parler-TTS WAV) → Opus, ~25× smaller, same sound in the final reel.

Folders: formula-posts/why/voice_hi, mistake_reels/voice, campaign_reels/voice. Each <clip>.wav becomes <clip>.opus
(mono, 48 kbps — transparent for speech; the reel's audio is AAC anyway). Readers (why_kit, generate_mistake_reel,
generate_hack_reel) and the "clip exists?" checks accept either extension, so nothing is re-voiced.

    python3 tools/voice_compress.py [--dry-run]
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = [ROOT / "formula-posts" / "why" / "voice_hi", ROOT / "mistake_reels" / "voice", ROOT / "campaign_reels" / "voice"]


def main(dry=False):
    n, before, after = 0, 0, 0
    for d in DIRS:
        for w in sorted(d.rglob("*.wav")) if d.exists() else []:
            o = w.with_suffix(".opus")
            if dry:
                print(w.relative_to(ROOT)); continue
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-ac", "1", "-c:a", "libopus", "-b:a", "48k",
                                "-application", "voip", str(o)], capture_output=True)
            if r.returncode or not o.exists() or o.stat().st_size < 1000:
                print(f"[voice] could not compress {w.relative_to(ROOT)}"); o.unlink(missing_ok=True); continue
            before += w.stat().st_size; after += o.stat().st_size
            w.unlink()
            n += 1
    print(f"[voice] {n} clip(s) → Opus: {before / 1e6:.0f} MB → {after / 1e6:.1f} MB")


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
