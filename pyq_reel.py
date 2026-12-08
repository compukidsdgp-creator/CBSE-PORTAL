"""Render a PYQ reel (explainer or flash) from pyq_src/specs/<id>.json.

  python3 pyq_reel.py PYQ-001 --lang en --out /tmp/pyq001.mp4 [--preview 1,4.5,9]

English narration: Kokoro (voiceover.synth). Hindi narration: pyq_src/voice/<id>/hi/<beat>.wav, made on GitHub Actions
by tools/parler_voice.py (Indic Parler-TTS). The 3D scene runs in headless Chromium (Three.js + KaTeX), frame by
frame, split across parallel browser pages; frames + voice + background music → MP4 (1080×1920, 30 fps).
Needs pyq_src/engine/node_modules (npm i three@0.170.0 katex@0.16.11 in pyq_src/engine).
"""
import argparse
import functools
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import tempfile
import threading
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
ENGINE = ROOT / "pyq_src" / "engine"
SPECS = ROOT / "pyq_src" / "specs"
VOICE = ROOT / "pyq_src" / "voice"
MUSIC = ROOT / "formula-posts" / "bg_music.mp3"
FPS, SR = 30, 24000
GAP, PAUSE_EXPLAINER, PAUSE_FLASH, TAIL = 0.35, 5.0, 3.5, 1.4


def load(pid):
    return json.loads((SPECS / f"{pid}.json").read_text(encoding="utf-8"))


def voice_clips(spec, lang):
    """[(beat key, audio)] for every beat of this language."""
    L = spec["lang"][lang]
    out = []
    if lang == "en":
        import voiceover as V
        for b in L["beats"]:
            out.append((b["k"], V.synth(b["say"])))
    else:
        import soundfile as sf
        for b in L["beats"]:
            f = VOICE / spec["id"] / lang / f"{b['k']}.wav"
            if not f.exists():
                raise SystemExit(f"missing Hindi voice {f} — run the PYQ workflow (it makes the voice first)")
            a, sr = sf.read(str(f), dtype="float32")
            if sr != SR:
                import scipy.signal as ss
                a = ss.resample_poly(a, SR, sr).astype(np.float32)
            out.append((b["k"], a))
    return out


def timeline(spec, clips):
    """Beat start/end times from the voice; a thinking pause after each question."""
    flash = spec["kind"] == "flash"
    TL, t = {}, 0.3
    for k, a in clips:
        d = len(a) / SR
        TL[k] = [round(t, 3), round(t + d, 3)]
        t += d + GAP
        if (not flash and k == "options"):
            t += PAUSE_EXPLAINER
        if flash and k.startswith("q"):
            t += PAUSE_FLASH
        if flash and k.startswith("a"):
            t += 1.0          # time to read the key idea
    return TL, round(t - GAP + TAIL, 3)


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    h = functools.partial(_Quiet, directory=str(ENGINE))
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def _worker(args):
    port, page, spec, lang, TL, times, frame_dir, start = args
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/{page}")
        pg.wait_for_function("window.loaded === true", timeout=60000)
        pg.evaluate("([s, l, tl]) => window.init(s, l, tl)", [spec, lang, TL])
        pg.wait_for_function("window.ready === true", timeout=60000)
        pg.wait_for_timeout(400)
        for i, t in enumerate(times):
            pg.evaluate("t => window.renderAt(t)", t)
            pg.screenshot(path=str(Path(frame_dir) / f"f{start + i:05d}.jpg"), type="jpeg", quality=93)
        b.close()
        if errs:
            raise RuntimeError("page errors: " + "; ".join(errs[:3]))


def frames(spec, lang, TL, times, frame_dir, workers):
    page = "explainer.html" if spec["kind"] == "explainer" else "flash.html"
    shutil.copy(ROOT / "apple-touch-icon.png", ENGINE / "logo.png")
    srv = serve()
    try:
        n = len(times)
        k = max(1, min(workers, n))
        chunk = (n + k - 1) // k
        jobs = [(srv.server_address[1], page, spec, lang, TL, times[i:i + chunk], frame_dir, i) for i in range(0, n, chunk)]
        with Pool(len(jobs)) as pool:
            pool.map(_worker, jobs)
    finally:
        srv.shutdown()


def mux(frame_dir, voice_wav, total, out):
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(Path(frame_dir) / "f%05d.jpg"), "-i", str(voice_wav)]
    if MUSIC.exists():
        cmd += ["-stream_loop", "-1", "-i", str(MUSIC), "-filter_complex",
                f"[2:a]volume=0.08,afade=t=in:st=0:d=1.5,afade=t=out:st={total - 2:.2f}:d=2[m];[1:a]volume=1.0[v];"
                f"[v][m]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-map", "0:v", "-map", "1:a"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-ar", "44100", "-b:a", "160k", "-t", f"{total:.2f}", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])


def build(pid, lang="en", out=None, preview=None, workers=None):
    spec = load(pid)
    clips = voice_clips(spec, lang)
    TL, total = timeline(spec, clips)
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    with tempfile.TemporaryDirectory() as tmp:
        if preview:
            frames(spec, lang, TL, preview, tmp, min(workers, len(preview)))
            pdir = Path(out or f"/tmp/{pid}_{lang}_preview"); pdir.mkdir(parents=True, exist_ok=True)
            for i, t in enumerate(preview):
                shutil.copy(Path(tmp) / f"f{i:05d}.jpg", pdir / f"t{t:05.1f}.jpg")
            print(json.dumps({"timeline": TL, "total": total, "preview": str(pdir)}))
            return
        voice = np.zeros(int(total * SR) + SR, dtype=np.float32)
        for k, a in clips:
            i0 = int(TL[k][0] * SR); voice[i0:i0 + len(a)] += a
        voice = voice[:int(total * SR)]
        voice *= 0.95 / max(1e-6, np.abs(voice).max())
        import soundfile as sf
        sf.write(str(Path(tmp) / "voice.wav"), voice, SR)
        times = [i / FPS for i in range(int(total * FPS))]
        frames(spec, lang, TL, times, tmp, workers)
        out = Path(out or f"pyq_{pid}_{lang}.mp4")
        mux(tmp, Path(tmp) / "voice.wav", total, out)
        info = {"out": str(out), "total": total, "timeline": TL}
        print(json.dumps(info))
        return info


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pid")
    ap.add_argument("--lang", default="en", choices=["en", "hi"])
    ap.add_argument("--out")
    ap.add_argument("--preview", help="comma-separated times (s) → stills only")
    ap.add_argument("--workers", type=int)
    a = ap.parse_args()
    build(a.pid, a.lang, a.out, [float(x) for x in a.preview.split(",")] if a.preview else None, a.workers)
