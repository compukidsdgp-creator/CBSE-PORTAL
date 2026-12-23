#!/usr/bin/env python3
"""Vertical Shorts cut from a long video (plan, 21 Dec 2026: "each long video adds one or two Shorts cut from it,
which link back to the full video").

    python3 longvid/shorts.py <spec id>          needs build/<id>/<id>.mp4 + timeline.json (render.py)

Makes the two 1080 × 1920 Shorts the spec's "shorts" block describes (written with every video — GUIDE.md, "Shorts"):
each opens with its own spoken HOOK (a voiced line + a full-screen hook card, ~4–6 s) and then plays one whole
scene of the long video from line "from" (the mistakes scene from line 1, skipping "now three mistakes…"):
  build/<id>/short_mistakes.mp4   hook + the "3 common mistakes" scene
  build/<id>/short_question.mp4   hook + one question scene (the student pauses and tries it)
and build/<id>/shorts.json (titles, leads). Layout after the hook: the 16:9 video scaled to the full width in the
middle; above it the chapter and the hook line, below it where to find the full video. No exam year.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H, VH, VY = 1080, 1920, 608, 640            # video band: 1080 × 608 at y = 640

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url('%(f)s/poppins-latin-900-normal.woff2')}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:radial-gradient(900px 700px at 20%% 0%%,#16345c 0%%,#0c1d33 62%%);
  font-family:Inter,sans-serif;color:#f4f1e8;position:relative;overflow:hidden}
.top{position:absolute;left:70px;right:70px;top:150px}
.pill{display:inline-block;font:700 34px Poppins,Inter;color:#14213a;background:#f2b544;border-radius:14px;padding:8px 22px}
.ch{margin-top:34px;font:700 58px/1.12 Poppins,Inter;color:#f4f1e8}
.hook{margin-top:22px;font:900 74px/1.06 P,Poppins;text-wrap:balance;color:#f2b544}
.band{position:absolute;left:0;top:%(vy)dpx;width:1080px;height:%(vh)dpx;background:#000;box-shadow:0 0 0 6px rgba(242,181,68,.55)}
.bot{position:absolute;left:70px;right:70px;top:%(by)dpx;text-align:center}
.full{font:700 46px/1.25 Poppins,Inter}
.full b{color:#f2b544}
.srch{margin-top:30px;display:inline-block;font:600 38px Inter;color:#9fb0c8;border:3px solid rgba(159,176,200,.5);border-radius:60px;padding:14px 34px}
.mark{position:absolute;bottom:120px;width:100%%;text-align:center;font:800 44px Poppins,Inter;letter-spacing:.5px}
.mark span{color:#f2b544}
</style></head><body>
<div class="top"><div class="pill">%(pill)s</div><div class="ch">%(chapter)s</div><div class="hook">%(hook)s</div></div>
<div class="band"></div>
<div class="bot"><div class="full">Full video on the channel<br><b>5 important questions + 3 mistakes</b></div>
<div class="srch">🔍 %(search)s</div></div>
<div class="mark">cbse<span>mock</span>.org.in</div>
</body></html>"""


CARD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url('%(f)s/poppins-latin-900-normal.woff2')}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:radial-gradient(1000px 900px at 50%% 35%%,#1d4374 0%%,#0c1d33 70%%);
  font-family:Inter,sans-serif;color:#f4f1e8;display:flex;flex-direction:column;justify-content:center;align-items:center;
  text-align:center;padding:0 80px}
.pill{font:700 38px Poppins,Inter;color:#14213a;background:#f2b544;border-radius:16px;padding:10px 26px}
.big{margin-top:60px;font:900 112px/1.04 P,Poppins;text-wrap:balance;color:#fff;text-shadow:0 8px 40px rgba(0,0,0,.45)}
.big em{font-style:normal;color:#f2b544}
.ch{margin-top:56px;font:700 50px Poppins,Inter;color:#9fb0c8}
.mark{position:absolute;bottom:120px;font:800 44px Poppins,Inter}.mark span{color:#f2b544}
</style></head><body><div class="pill">%(pill)s</div><div class="big">%(big)s</div><div class="ch">%(chapter)s</div>
<div class="mark">cbse<span>mock</span>.org.in</div></body></html>"""


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def slot_of(sid):
    p = jload(HERE / "plan.json")
    return next((s for s in p["slots"] + p.get("pool", []) if s.get("spec") == sid), {})


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def shot(html_text, out):
    html = HERE / "build" / "_short_frame.html"
    html.write_text(html_text, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(html.as_uri())
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out))
        b.close()


def frame(out, pill, chapter, hook, search):
    shot(PAGE % {"f": (HERE / "assets" / "fonts").as_uri(), "vy": VY, "vh": VH, "by": VY + VH + 110,
                 "pill": esc(pill), "chapter": esc(chapter), "hook": esc(hook), "search": esc(search)}, out)


def card(out, pill, chapter, big):
    words = esc(big).split(" ")
    big = " ".join(words[:-2] + ["<em>" + " ".join(words[-2:]) + "</em>"]) if len(words) > 3 else esc(big)
    shot(CARD % {"f": (HERE / "assets" / "fonts").as_uri(), "pill": esc(pill), "chapter": esc(chapter), "big": big}, out)


def hook_part(card_png, comp_png, wav, out, card_s=2.2):
    """The voiced hook (slightly quickened) over a quiet music bed: ~2 s on the hook card with a push-in, then the
    clip's opening frame in the Shorts layout, so the question / mistake is on screen while the hook ends."""
    import soundfile as sf
    a, sr = sf.read(str(wav))
    d = len(a) / sr / 1.07 + 0.4
    c = min(card_s, d)
    cf = int(c * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{c:.2f}", "-i", str(card_png),
                    "-loop", "1", "-framerate", "30", "-t", f"{max(d - c, 0.05):.2f}", "-i", str(comp_png),
                    "-stream_loop", "-1", "-i", str(HERE / "assets" / "bgm_loop.mp3"), "-i", str(wav),
                    "-filter_complex",
                    f"[0:v]scale=2160:3840,zoompan=z='1+0.04*on/{cf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,setsar=1[v0];"
                    f"[1:v]scale={W}:{H},setsar=1,fps=30[v1];[v0][v1]concat=n=2:v=1:a=0,format=yuv420p[v];"
                    f"[2:a]volume=0.12,atrim=0:{d:.2f}[m];[3:a]atempo=1.07,adelay=120|120,apad[s];"
                    f"[m][s]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={d - 0.2:.2f}:d=0.2,aresample=48000[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(out)], check=True)


def cut(src, bg, a, z, out):
    d = z - a
    vf = (f"[1:v]scale={W}:{VH}:flags=lanczos,setsar=1[v];[0:v][v]overlay=0:{VY}:shortest=1,"
          f"fade=t=in:st=0:d=0.25,fade=t=out:st={d - 0.35:.2f}:d=0.35,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", str(bg),
                    "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(src), "-filter_complex", vf, "-map", "[o]", "-map", "1:a",
                    "-af", f"afade=t=in:st=0:d=0.2,afade=t=out:st={d - 0.4:.2f}:d=0.4", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-t", f"{d:.3f}", str(out)],
                   check=True)


def make(sid):
    b = HERE / "build" / sid
    spec, t, slot = jload(HERE / "specs" / f"{sid}.json"), jload(b / "timeline.json"), slot_of(sid)
    st = t.get("sting") or {}
    shift = lambda x: x + st["dur"] if st and x >= st["at"] else x
    sc = {s["id"]: s for s in t["scenes"]}
    labels = {s["id"]: s.get("label") or "" for s in spec["scenes"]}
    chapter = re.split(r"\s+Class\s+\d+", spec["seo"]["title"])[0].strip()
    cls, subj = slot.get("cls", ""), (slot.get("subject") or "").split(" (")[0]
    pill = f"Class {cls} {subj} · CBSE Board".strip()
    search = f"CBSEMock {chapter}"
    if not spec.get("shorts"):
        sys.exit(f"[shorts] {sid}: no 'shorts' block in the spec yet (hooks are written with the video — GUIDE.md)")
    sys.path.insert(0, str(HERE))
    import clips as C
    out = []
    for sh in spec["shorts"]:
        kind, scene = sh["kind"], sh["scene"]
        s = sc[scene]
        steps = s.get("steps") or [s["start"]]
        a, z = shift(steps[min(sh.get("from", 0), len(steps) - 1)] - 0.15), shift(s["end"])
        if z - a > 150:
            sys.exit(f"[shorts] {sid}/{kind}: scene is {z - a:.0f} s — pick a shorter one")
        key = C.key(*C.line(sh["say"][0], spec.get("voice", "rohit")))
        wav = next((p for p in ((HERE / "voice" / sid / f"{key}{e}") for e in (".wav", ".opus")) if p.exists()), None)
        if not wav:
            sys.exit(f"[shorts] {sid}/{kind}: hook clip {key} not voiced yet — run tools/longvid_make_voice.py {sid}")
        c_png, f_png = b / f"short_{kind}_card.png", b / f"short_{kind}_frame.png"
        card(c_png, pill, chapter, sh["screen"])
        frame(f_png, pill, chapter, sh["screen"], search)
        p1, p2, mp4 = b / f"_h_{kind}.mp4", b / f"_c_{kind}.mp4", b / f"short_{kind}.mp4"
        still, comp = b / f"_s_{kind}.png", b / f"short_{kind}_open.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a + 1.2:.2f}", "-i", str(b / f"{sid}.mp4"), "-frames:v", "1",
                        "-vf", f"scale={W}:{VH}:flags=lanczos", str(still)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f_png), "-i", str(still), "-filter_complex",
                        f"[0:v][1:v]overlay=0:{VY}", "-frames:v", "1", str(comp)], check=True)
        hook_part(c_png, comp, wav, p1)
        cut(b / f"{sid}.mp4", f_png, a, z, p2)
        lst = b / f"_l_{kind}.txt"
        lst.write_text(f"file '{p1.name}'\nfile '{p2.name}'\n")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                        "-movflags", "+faststart", str(mp4)], check=True, cwd=b)
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                                    capture_output=True, text=True).stdout)
        what = re.sub(r"^Q\d\s*", "", labels.get(scene, "")).strip()
        tags = [x.lstrip("#") for x in spec["seo"].get("hashtags", [])]
        out.append({"kind": kind, "file": mp4.name, "seconds": round(secs, 1), "title": sh["title"][:100],
                    "lead": (f"{what}. " if what else "") + f"From the full video on {chapter} (Class {cls} {subj}): "
                            "5 important questions solved step by step + 3 common mistakes.",
                    "hashtags": ["#shorts"] + spec["seo"].get("hashtags", []),
                    "tags": [f"{chapter.lower()} class {cls}", f"{chapter.lower()} important questions", "cbse board",
                             f"class {cls} {subj.lower()}"] + tags})
        print(f"[shorts] {sid}: {mp4.name} {secs:.1f} s — {sh['title']}")
    (b / "shorts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    make(sys.argv[1])
