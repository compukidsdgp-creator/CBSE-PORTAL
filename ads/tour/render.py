#!/usr/bin/env python3
"""Render the portal tour video, frame-exact, from ads/tour/stage.html.

    python3 ads/tour/render.py <en|hi> [--stills 1.5,8,20]     (repo root; serves itself on port 8766)

Beat lengths come from the voice clips in ads/tour/voice/<lang>/<beat>.opus (made on GitHub by
"Ad / tour voice clips" with folder ads/tour); until a clip exists its length is estimated.
Output: ads/tour/out/tour-<lang>.mp4 (1920x1080, 30 fps, H.264 + AAC) and a poster JPEG.
Page screenshots live in ads/tour/shots/ (d_<page>.jpg at 1440 px, m_<page>.jpg phone at 390 px x2)."""
import json, subprocess, sys, os, threading, http.server, functools, shutil, tempfile
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
AD = ROOT / "ads" / "tour"
OUT = AD / "out"
FPS, W, H = 30, 1920, 1080
TEMPO = {"en": 1.04, "hi": 1.12}
GAP = {"intro": 1.3, "outro": 2.6}
PORT = 8766 + (sys.argv[1] == "hi" if len(sys.argv) > 1 else 0)


def clip(lang, b, tmp):
    src = AD / "voice" / lang / f"{b['k']}.opus"
    if not src.exists():
        return None, max(3.5, len(b[lang].split()) / 2.6)
    f = Path(tmp) / f"{lang}-{b['k']}.wav"
    cut = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af",
                    f"{cut},areverse,{cut},areverse,atempo={TEMPO[lang]},loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", str(f)], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))
    return f, d


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    h.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def whoosh(n_sr, dur=0.9, seed=3):
    r = np.random.default_rng(seed)
    t = np.arange(int(dur * n_sr)) / n_sr
    x = r.standard_normal(t.size)
    # band-limited noise swept upward, soft envelope
    from numpy.fft import rfft, irfft
    X = rfft(x); f = np.fft.rfftfreq(x.size, 1 / n_sr)
    X *= np.exp(-((f - 900) / 700) ** 2) + 0.35 * np.exp(-((f - 2600) / 1400) ** 2)
    y = irfft(X, x.size)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    y = y / (np.abs(y).max() + 1e-9) * env * 0.22
    return y


def main():
    lang = sys.argv[1]
    stills = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
    S = json.loads((AD / "script.json").read_text(encoding="utf-8"))
    tmp = tempfile.mkdtemp(prefix="tour-")
    beats, clips = [], []
    for b in S["beats"]:
        f, d = clip(lang, b, tmp)
        lead = 0.55 if b["k"] != "intro" else 1.1
        beats.append({"k": b["k"], "d": round(lead + d + GAP.get(b["k"], 0.55), 3)})
        clips.append((f, lead))
    OUT.mkdir(parents=True, exist_ok=True)
    srv = serve()
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(f"http://127.0.0.1:{PORT}/ads/tour/stage.html")
        total = pg.evaluate("([l, b]) => TOUR.setup(l, b)", [lang, beats])
        print(f"[tour] {lang}: {len(beats)} beats, {total:.1f} s", flush=True)
        if stills:
            for t in stills:
                pg.evaluate(f"TOUR.at({t})")
                pg.screenshot(path=str(OUT / f"still-{lang}-{t:06.2f}.jpg"), type="jpeg", quality=90)
            br.close(); srv.shutdown(); print("[tour] stills written"); return
        if os.environ.get("TOUR_TEST_SECONDS"):
            total = float(os.environ["TOUR_TEST_SECONDS"])
        n = int(round(total * FPS))
        video = OUT / f".tour-{lang}-video.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), str(video)], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"TOUR.at({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
            if i % 300 == 0:
                print(f"[tour] frame {i}/{n}", flush=True)
        ff.stdin.close(); assert ff.wait() == 0
        pg.evaluate(f"TOUR.at({beats[0]['d'] * 0.75})")
        pg.screenshot(path=str(OUT / f"tour-{lang}-poster.jpg"), type="jpeg", quality=88)
        br.close()
    srv.shutdown()
    # sound: voice clips at their beats, original background music, a soft whoosh at every section change
    sr = 48000
    mix = np.zeros((int((total + 1) * sr), 2))
    import soundfile as sf
    t0 = 0.0
    for b, (f, lead) in zip(beats, clips):
        if f:
            a, _ = sf.read(f, always_2d=True)
            s = int((t0 + lead) * sr); mix[s:s + len(a)] += a[: len(mix) - s]
        if b["k"] not in ("intro",):
            w = whoosh(sr); s = max(0, int((t0 - 0.45) * sr)); mix[s:s + len(w)] += np.c_[w, w][: len(mix) - s]
        t0 += b["d"]
    voice = Path(tmp) / "voice.wav"; sf.write(voice, mix[: int(total * sr)], sr)
    final = OUT / f"tour-{lang}-master.mp4"; part = OUT / f".tour-{lang}.mp4"
    bgm = ROOT / "longvid" / "assets" / "bgm_loop.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(voice), "-stream_loop", "-1", "-i", str(bgm),
                    "-filter_complex", f"[2:a]volume=0.16,afade=t=in:d=1.5,afade=t=out:st={total - 2.5:.2f}:d=2.5[m];"
                    f"[1:a]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=400[d];[v2][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.3f}", "-movflags", "+faststart", str(part)], check=True)
    part.rename(final); video.unlink()
    shutil.rmtree(tmp, ignore_errors=True)
    # web copies served by the site: /tour/tour-<lang>.mp4 (1080p) and /tour/tour-<lang>-720.mp4 (phones), plus the poster
    web = ROOT / "tour"; web.mkdir(exist_ok=True)
    for name, extra in ((f"tour-{lang}.mp4", ["-crf", "25", "-maxrate", "2400k", "-bufsize", "4800k", "-c:a", "copy"]),
                        (f"tour-{lang}-720.mp4", ["-vf", "scale=1280:720:flags=lanczos", "-crf", "26", "-maxrate", "1300k", "-bufsize", "2600k", "-c:a", "aac", "-b:a", "96k"])):
        tmpf = web / f".{name}"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(final), "-c:v", "libx264", "-preset", "slow", *extra, "-movflags", "+faststart", "-f", "mp4", str(tmpf)], check=True)
        tmpf.rename(web / name)
    shutil.copy(OUT / f"tour-{lang}-poster.jpg", web / f"tour-{lang}.jpg")
    print("[tour] wrote", final, "and the web copies in tour/")


if __name__ == "__main__":
    main()
