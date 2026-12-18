#!/usr/bin/env python3
"""Render a long video: longvid/templates/<id>.html (scenes) + narration clips → MP4 (1920×1080).

    python3 longvid/render.py <id> --voice <dir with <scene>_<i>.wav> [--out file.mp4] [--fps 25] [--preview t1,t2]
    --estimate  : no voice yet — estimate each clip's length from its text (for layout previews)

Timing: each narration clip is followed by a short pause; a scene's items with data-s=<k> appear when clip k starts.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR = 44100
GAP, SCENE_GAP, LEAD, TAIL = 0.45, 0.9, 0.8, 1.6


def load(sid):
    return json.loads((HERE / "specs" / f"{sid}.json").read_text(encoding="utf-8"))


def resample(a, sr):
    if sr == SR:
        return a
    x = np.linspace(0, len(a) - 1, int(len(a) * SR / sr))
    return np.interp(x, np.arange(len(a)), a).astype(np.float32)


def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(0.03 * SR)): idx[-1] + int(0.08 * SR)]


def timeline(spec, voice=None, estimate=False):
    clips, scenes, t = [], [], LEAD
    for sc in spec["scenes"]:
        steps = []
        start = t - (LEAD if not scenes else 0)
        for i, text in enumerate(sc["say"]):
            k = f"{sc['id']}_{i}"
            if estimate:
                a = np.zeros(int(SR * max(2.0, len(text) * 0.075)), np.float32)
            else:
                a, sr = sf.read(Path(voice) / f"{k}.wav", dtype="float32")
                if a.ndim > 1:
                    a = a.mean(axis=1)
                a = trim(resample(a, sr))
                a = a / max(1e-6, np.abs(a).max()) * 0.89
            steps.append(round(t, 3))
            clips.append((t, a))
            t += len(a) / SR + GAP
        t += SCENE_GAP
        scenes.append({"id": sc["id"], "start": round(start, 3), "end": round(t - SCENE_GAP / 2, 3), "steps": steps})
    total = t + TAIL
    audio = np.zeros(int(total * SR) + SR, np.float32)
    for st, a in clips:
        i = int(st * SR)
        audio[i:i + len(a)] += a
    return scenes, total, audio


def page_html(sid, scenes):
    tpl = (HERE / "templates" / f"{sid}.html").read_text(encoding="utf-8")
    eng = (HERE / "engine.js").read_text(encoding="utf-8")
    inject = f"<script>window.__TL={json.dumps({'scenes': scenes})};</script><script>{eng}</script>"
    return tpl.replace("</body>", inject + "</body>")


def main():
    a = sys.argv[1:]
    sid = a[0]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    fps = int(opt("--fps", 25))
    spec = load(sid)
    scenes, total, audio = timeline(spec, opt("--voice"), "--estimate" in a)
    work = HERE / "build" / sid
    work.mkdir(parents=True, exist_ok=True)
    (work / "page.html").write_text(page_html(sid, scenes), encoding="utf-8")
    (work / "timeline.json").write_text(json.dumps({"total": total, "scenes": scenes}, indent=1))
    print(f"[longvid] {sid}: {total/60:.1f} min, {len(scenes)} scenes")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto((work / "page.html").as_uri())
        pg.wait_for_timeout(400)
        if opt("--preview"):
            for ts in opt("--preview").split(","):
                pg.evaluate(f"seek({float(ts)})")
                pg.screenshot(path=str(work / f"preview_{float(ts):07.2f}.png"))
            print("previews in", work)
            b.close()
            return
        wav = work / "audio.wav"
        sf.write(wav, audio, SR)
        out = opt("--out", str(work / f"{sid}.mp4"))
        n = int(total * fps)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                               "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
                              stdin=subprocess.PIPE)
        last, last_sig, shots = None, None, 0
        for i in range(n):
            r = pg.evaluate(f"seek({i / fps})")
            if r["anim"] or r["sig"] != last_sig or last is None:
                last = pg.screenshot(type="jpeg", quality=92)
                last_sig = r["sig"]
                shots += 1
            ff.stdin.write(last)
            if i % (fps * 30) == 0:
                print(f"  {i / fps / 60:.1f} min · {shots} screenshots", flush=True)
        ff.stdin.close()
        ff.wait()
        b.close()
    print("[longvid] wrote", out)


if __name__ == "__main__":
    main()
