"""Promotional images for the Career Guide (FuturePath) and Virtual Labs campaigns, shown in Admin → Promote.
python3 promote/make_assets.py   → promote/careers/assets/*  and  promote/labs/assets/*
Poster (A4 PNG + PDF with QR code), story 1080x1920, square 1080x1080, QR code. Re-run after changing the text."""
import asyncio, base64, io, pathlib
import qrcode
from playwright.async_api import async_playwright

R = pathlib.Path(__file__).resolve().parent.parent
LOGO = "data:image/png;base64," + base64.b64encode((R / "android-chrome-512x512.png").read_bytes()).decode()
FONT = "data:font/ttf;base64," + base64.b64encode((R / "assets/fonts/Poppins-Bold.ttf").read_bytes()).decode()
import json
def india_map(w, h, accent):
    C = json.loads((R / "futurepath/data/cities.json").read_text())["cities"]
    I = json.loads((R / "futurepath/data/serve/index.json").read_text())
    k = min(w / (30 * .92), h / 31.6)
    X = lambda lon: (lon - 68) * k * .92 + (w - 30 * .92 * k) / 2
    Y = lambda lat: (37.6 - lat) * k
    d = "".join(f'<circle cx="{X(c[3]):.0f}" cy="{Y(c[2]):.0f}" r="{max(1.4, k / 14):.1f}" fill="#33477a"/>' for c in C[::2])
    g = "".join(f'<circle cx="{X(r[3]):.0f}" cy="{Y(r[2]):.0f}" r="{max(4, k / 4):.1f}" fill="{accent}"/>' for r in I["r"])
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid meet">{d}{g}</svg>'


def qr(url, dark="#14213d"):
    q = qrcode.QRCode(border=1, box_size=12, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(url); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color=dark, back_color="white").save(b, format="PNG"); return b.getvalue()

CAMPAIGNS = {
 "careers": {"prefix": "futurepath", "url": "https://cbsemock.org.in/futurepath/", "accent": "#f0a202",
   "kicker": "Free career guidance for Class 9 to 12",
   "title": "Which stream, course or career fits you?",
   "points": [("10-minute guided check", "Interests, favourite subjects and plans. A version for parents too."),
              ("Streams, careers and exams", "36 career families, the courses and entrance exams that lead there, and why each appears."),
              ("Colleges near you", "Checked on official websites, with NIRF ranks and published placements."),
              ("PDF report and 12-month plan", "Download it and talk it through at home.")],
   "foot": "Free · no login · works on any phone", "cta": "Scan to start FuturePath", "short": "cbsemock.org.in/futurepath"},
 "labs": {"prefix": "virtual-labs", "url": "https://cbsemock.org.in/virtual-labs/", "accent": "#5fc4c6",
   "kicker": "Free virtual labs for CBSE practicals",
   "title": "Practise every practical before the exam",
   "points": [("Physics, Chemistry, Biology, Maths", "Plus Computer Science and AI, built around the NCERT practicals."),
              ("Take your own readings", "Set up the apparatus, record readings and draw the graphs yourself."),
              ("Check my readings", "Explains any mistake, then shows the result, % error and viva questions."),
              ("Printable practical record", "Ready for the practical file.")],
   "foot": "Free · no login · phone, tablet or classroom projector", "cta": "Scan to open the labs", "short": "cbsemock.org.in/virtual-labs"},
}

def visual(c, kind, W, H):
    if kind == "square": return ""
    if kind == "portrait":
        return f'<div class="vis">{india_map(W - 160, 300, c["accent"])}</div>' if c["prefix"] == "futurepath" else ""
    if c["prefix"] == "futurepath":
        mh = 600
        return f'<div class="vis">{india_map(W - 180, mh, c["accent"])}<p class="cap"><i></i>Colleges checked on their official websites</p></div>'
    subs = [("Physics", "#5fc4c6"), ("Chemistry", "#f0a202"), ("Biology", "#7bd389"), ("Mathematics", "#a3b8ff"), ("Computer Science", "#ff9f8a"), ("AI and ML", "#e0a6ff")]
    return '<div class="vis"><div class="tiles">' + "".join(f'<span style="--c:{col}">{s}</span>' for s, col in subs) + '</div></div>'

def page(c, kind, qr_b64):
    W, H = {"poster": (1240, 1754), "story": (1080, 1920), "square": (1080, 1080), "portrait": (1080, 1350)}[kind]
    big = kind not in ("square", "portrait")
    pts = c["points"] if big else c["points"][:3]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url({FONT})}}
*{{box-sizing:border-box;margin:0}}
body{{width:{W}px;height:{H}px;font-family:system-ui,'Segoe UI',Roboto,sans-serif;background:#14213d;color:#fff;overflow:hidden;position:relative}}
.path{{position:absolute;inset:0;opacity:.9}}
.wrap{{position:relative;padding:{90 if big else 64}px {84 if big else 64}px;height:100%;display:flex;flex-direction:column}}
.brand{{display:flex;align-items:center;gap:16px;font:600 {30 if big else 26}px P,sans-serif}}
.brand img{{width:{64 if big else 54}px;height:{64 if big else 54}px;border-radius:14px;background:#fff}}
.kick{{margin-top:{70 if big else 40}px;display:inline-block;align-self:flex-start;background:{c['accent']};color:#14213d;font-weight:800;font-size:{30 if big else 26}px;padding:10px 22px;border-radius:99px}}
h1{{font:700 {86 if kind == 'poster' else 84 if kind == 'story' else 72}px/1.04 P,sans-serif;margin-top:28px;letter-spacing:-1.5px;max-width:{W - 160}px}}
ul{{list-style:none;padding:0;margin-top:{44 if big else 34}px;display:grid;gap:{22 if big else 20}px}}
li{{display:grid;grid-template-columns:{58 if big else 46}px 1fr;gap:20px;align-items:start}}
li i{{width:{58 if big else 46}px;height:{58 if big else 46}px;border-radius:50%;background:rgba(255,255,255,.1);border:3px solid {c['accent']};display:grid;place-items:center;font:700 {28 if big else 22}px P,sans-serif;color:{c['accent']};font-style:normal}}
li b{{display:block;font:600 {34 if big else 32}px/1.2 P,sans-serif}}
li span{{display:block;color:#cfd8ea;font-size:{26 if big else 24}px;line-height:1.32;margin-top:4px}}
.vis{{flex:1 1 0;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:26px 0}}
.vis svg{{flex:1 1 0;min-height:0;height:100%;width:auto;max-width:100%}}
.cap{{color:#cfd8ea;font-size:26px;display:flex;align-items:center;gap:12px;margin-top:10px}}.cap i{{width:18px;height:18px;border-radius:50%;background:{c['accent']}}}
.tiles{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;width:100%}}
.tiles span{{border:3px solid var(--c);color:var(--c);border-radius:20px;padding:22px 18px;font:700 30px/1.15 P,sans-serif;text-align:center;background:rgba(255,255,255,.04)}}
.bottom{{margin-top:auto;display:flex;align-items:center;gap:{40 if big else 30}px;background:#fff;color:#14213d;border-radius:28px;padding:{30 if big else 22}px {36 if big else 26}px}}
.bottom img{{width:{260 if kind == 'poster' else 230 if kind == 'story' else 170}px;height:auto}}
.bottom b{{display:block;font:700 {44 if big else 34}px/1.15 P,sans-serif}}
.bottom .u{{display:block;font:700 {34 if big else 28}px P,sans-serif;color:#0f8b8d;margin-top:10px}}
.bottom small{{display:block;font-size:{26 if big else 22}px;color:#5c6b80;margin-top:10px}}
</style></head><body>
<svg class="path" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><path d="M{W*0.5} {H*0.055} C {W*0.7} {H*0.075}, {W*0.78} {H*0.035}, {W*0.93} {H*0.035}" stroke="{c['accent']}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>
<circle cx="{W*0.93}" cy="{H*0.035}" r="14" fill="{c['accent']}"/></svg>
<div class="wrap"><div class="brand"><img src="{LOGO}" alt="">CBSEMock</div>
<span class="kick">{c['kicker']}</span><h1>{c['title']}</h1>
<ul>{''.join(f"<li><i>{n + 1}</i><div><b>{a}</b><span>{b}</span></div></li>" for n, (a, b) in enumerate(pts))}</ul>
{visual(c, kind, W, H)}<div class="bottom"><img src="data:image/png;base64,{qr_b64}" alt=""><div><b>{c['cta']}</b><span class="u">{c['short']}</span><small>{c['foot']}</small></div></div></div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for key, c in CAMPAIGNS.items():
            out = R / "promo-posters" / ("futurepath" if key == "careers" else "labs"); out.mkdir(parents=True, exist_ok=True)
            for kind, ref in [("poster", "qrposter"), ("story", "qrstory"), ("square", "qrsquare")] + ([("portrait", "qrportrait")] if key == "careers" else []):
                q = base64.b64encode(qr(f"{c['url']}?ref={ref}" if key == "careers" else f"{c['url']}?ref={ref}lab")).decode()
                html = page(c, kind, q)
                W, H = {"poster": (1240, 1754), "story": (1080, 1920), "square": (1080, 1080), "portrait": (1080, 1350)}[kind]
                pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2 if kind == "poster" else 1)
                await pg.set_content(html); await pg.wait_for_timeout(300)
                name = f"{c['prefix']}-{'poster-a4' if kind == 'poster' else kind}"
                await pg.screenshot(path=str(out / f"{name}.png"), type="png")
                if kind == "poster":
                    await pg.pdf(path=str(out / f"{name}.pdf"), width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
                await pg.close()
            (out / f"{c['prefix']}-qr.png").write_bytes(qr(f"{c['url']}?ref=qr" + ("" if key == "careers" else "lab")))
        await b.close()

asyncio.run(main())
print("assets written")
