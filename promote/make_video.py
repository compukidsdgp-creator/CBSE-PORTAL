"""Records a vertical demo video of FuturePath (no voice) for Reels, Shorts and WhatsApp Status.
Needs the site served locally:  python3 -m http.server 8765  (from the repo root), then
python3 promote/make_video.py  → promote/careers/assets/futurepath-demo.mp4"""
import asyncio, pathlib, subprocess, shutil, tempfile
from playwright.async_api import async_playwright

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / "promo-posters/futurepath/futurepath-demo.mp4"
BASE = "http://localhost:8765/futurepath/"
OVERLAY = """
(() => { const s = document.createElement('style'); s.textContent = `
 #vcap{position:fixed;left:0;right:0;top:0;z-index:99;background:#14213d;color:#fff;font:700 17px Poppins,system-ui;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 4px 14px rgba(0,0,0,.25)}
 #vcap b{color:#f0a202} #vcap span{font:600 13px system-ui;color:#cfd8ea}
 body{padding-top:48px!important} .toast,.fab,[class*=whatsapp],[class*=share-fab],.wach,.share-fab-wrap{display:none!important}
 #vend{position:fixed;inset:0;z-index:100;background:#14213d;color:#fff;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:30px;font-family:Poppins,system-ui}
 #vend h2{font-size:30px;line-height:1.15;margin:0 0 14px} #vend p{color:#cfd8ea;font:500 17px system-ui;margin:0 0 22px} #vend b{background:#f0a202;color:#14213d;border-radius:99px;padding:12px 22px;font-size:19px}`;
 document.head.appendChild(s);
 const d = document.createElement('div'); d.id = 'vcap'; d.innerHTML = '<div><b>FuturePath</b> by CBSEMock</div><span>Free · Class 9–12</span>'; document.body.appendChild(d);
 const e = document.createElement('div'); e.id = 'vend'; e.innerHTML = '<h2>Find the stream, course and college that fit you</h2><p>Free · 10 minutes · no login · PDF report</p><b>cbsemock.org.in/futurepath</b>'; document.body.appendChild(e);
})()"""

async def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 540, "height": 960}, device_scale_factor=2)
        pg = await ctx.new_page()
        cdp = await ctx.new_cdp_session(pg); frames = []
        async def on_frame(ev):
            n = len(frames); f = tmp / f"f{n:05d}.jpg"; f.write_bytes(__import__("base64").b64decode(ev["data"]))
            frames.append((f, ev["metadata"]["timestamp"]))
            try: await cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})
            except Exception: pass
        cdp.on("Page.screencastFrame", lambda ev: asyncio.ensure_future(on_frame(ev)))
        await pg.goto(BASE); await pg.wait_for_timeout(600); await pg.evaluate(OVERLAY)
        await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 88, "maxWidth": 1080, "maxHeight": 1920, "everyNthFrame": 1})
        await pg.wait_for_timeout(2600)
        await pg.click("[data-start=student]"); await pg.wait_for_timeout(500)
        await pg.fill("#nm", "Riya"); await pg.click("[data-name=cls] [data-v='10']"); await pg.wait_for_timeout(500)
        await pg.click("[data-act=next]"); await pg.wait_for_timeout(500)
        vals = [5, 4, 5, 5, 4, 5, 3, 2, 2, 3, 4, 3, 3, 2, 3, 4, 4, 3, 4, 3]
        for i, v in enumerate(vals):
            await pg.wait_for_selector(f"[data-act-i='{i}']")
            await pg.wait_for_timeout(330 if i < 3 else 170)
            await pg.click(f"[data-act-i='{i}'] [data-v='{v}']")
        await pg.wait_for_selector("[data-subj]"); await pg.wait_for_timeout(500)
        for s, t in [("maths", 1), ("cs", 1), ("physics", 1), ("bio", 2)]:
            for _ in range(t): await pg.click(f"[data-subj={s}]"); await pg.wait_for_timeout(140)
        await pg.click("[data-act=next]"); await pg.wait_for_timeout(500)
        await pg.click("[data-name=values] [data-v=creativity]"); await pg.click("[data-name=values] [data-v=impact]"); await pg.wait_for_timeout(400)
        await pg.click("[data-act=next]"); await pg.wait_for_timeout(500)
        await pg.type("#cty", "Kolkata", delay=60); await pg.wait_for_timeout(300); await pg.click("#cty-l li >> nth=0")
        await pg.click("[data-name=zones] [data-v=any]"); await pg.wait_for_timeout(400)
        await pg.click("[data-act=next]")
        await pg.wait_for_timeout(6800)                                   # career analyser + dashboard appears
        await pg.mouse.wheel(0, 520); await pg.wait_for_timeout(1300); await pg.mouse.wheel(0, 520); await pg.wait_for_timeout(1300)
        await pg.evaluate("scrollTo({top: 0, behavior: 'smooth'})"); await pg.wait_for_timeout(700)
        await pg.click(".tabs [data-tab=colleges]"); await pg.wait_for_timeout(600)
        await pg.click("[data-colsearch]"); await pg.wait_for_timeout(10500)  # college analyser
        await pg.mouse.wheel(0, 700); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.getElementById('vend').style.display='flex'"); await pg.wait_for_timeout(2600)
        await cdp.send("Page.stopScreencast"); await pg.wait_for_timeout(300)
        await ctx.close(); await b.close()
    lst = tmp / "list.txt"; lines = []
    for (f, t), (_, t2) in zip(frames, frames[1:] + [(None, frames[-1][1] + .5)]):
        lines += [f"file '{f}'", f"duration {max(.02, t2 - t):.3f}"]
    lines.append(f"file '{frames[-1][0]}'"); lst.write_text("\n".join(lines))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x14213d,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-movflags", "+faststart", "-an", str(OUT) + ".v.mp4"], check=True)
    # a silent stereo track: some Instagram and Facebook video uploads fail on files with no audio stream
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(OUT) + ".v.mp4", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(OUT)], check=True)
    pathlib.Path(str(OUT) + ".v.mp4").unlink()
    shutil.rmtree(tmp, ignore_errors=True)
    print("video", OUT, OUT.stat().st_size // 1024, "KB")

asyncio.run(main())
