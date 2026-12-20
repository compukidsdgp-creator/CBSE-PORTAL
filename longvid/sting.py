#!/usr/bin/env python3
"""CBSEMock branded intro sting (4.6 s): longvid/sting.html + a synthesised sound (no third-party music) →
longvid/assets/sting.mp4. render.py inserts it after the opening hook scene (--sting)."""
import subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR, FPS = 44100, 30


def sound(D):
    t = np.arange(int(D * SR)) / SR
    rng = np.random.default_rng(7)
    a = np.zeros_like(t)
    # whoosh: band-limited noise swelling 0 → 1.3 s
    n = rng.standard_normal(len(t))
    k = np.exp(-np.linspace(-3, 3, 801) ** 2)
    n = np.convolve(n, k / k.sum(), mode="same")
    env = np.clip(t / 1.1, 0, 1) ** 2 * np.clip((1.45 - t) / 0.35, 0, 1)
    a += 0.9 * n * env
    # tick: soft click when the right answer lights up (1.4 s)
    c = (t >= 1.40) & (t < 1.46)
    a[c] += 0.35 * np.sin(2 * np.pi * 1800 * (t[c] - 1.40)) * np.exp(-(t[c] - 1.40) * 90)
    # chord: warm major chord as the wordmark lands (1.85 s), long decay
    for f, g in [(261.63, 1), (329.63, .8), (392.0, .7), (523.25, .45), (659.25, .25)]:
        m = t >= 1.85
        tt = t[m] - 1.85
        a[m] += 0.16 * g * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 1.1) * np.clip(tt / 0.02, 0, 1)
    a *= np.clip((D - t) / 0.45, 0, 1)
    return (a / np.abs(a).max() * 0.6).astype(np.float32)


def main():
    out = HERE / "assets" / "sting.mp4"
    out.parent.mkdir(exist_ok=True)
    wav = HERE / "build" / "sting.wav"
    wav.parent.mkdir(exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto((HERE / "sting.html").as_uri())
        pg.wait_for_timeout(300)
        D = pg.evaluate("window.__D")
        sf.write(wav, sound(D), SR)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                               "-r", "25", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", str(out)], stdin=subprocess.PIPE)
        for i in range(int(D * FPS)):
            pg.evaluate(f"seek({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
        ff.stdin.close()
        ff.wait()
        b.close()
    print("[sting]", out)


if __name__ == "__main__":
    main()
