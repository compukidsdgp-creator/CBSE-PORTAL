"""JEE WHY? — Why do astronauts feel weightless in orbit even though gravity is still acting?  (Gravitation)"""
import functools
import math

import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 146
TITLE = "Why WEIGHTLESS if gravity still acts?"
TAGS = "JEE Physics · Gravitation"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                 "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",  "Astronauts float in the space station, yet gravity there is still ninety percent of Earth's. So why?",
              "Astronauts FLOAT… but gravity at the ISS is still ~89% of Earth's. So why weightless?", 5.6),
    ("calc",  "At four hundred kilometres, g is still about eight point seven metres per second squared.",
              "At 400 km:  g = 9.81 × (6371 / 6771)² ≈ 8.7 m/s²", 5.4),
    ("scale", "What you feel as weight is the floor pushing up. A scale reads that push.",
              "What you FEEL is the floor's push (normal force N). A scale reads N, not gravity.", 4.6),
    ("lift",  "Cut a lift's cable. You and the floor fall together. No push, so the scale reads zero.",
              "Free-falling lift: you and the floor fall TOGETHER → N = 0 → scale reads 0", 5.2),
    ("orbit", "The station is falling too, but it moves sideways so fast that it keeps missing the Earth.",
              "The ISS is FALLING too — but at 7.7 km/s sideways it keeps MISSING the Earth.", 6.2),
    ("free",  "Astronaut and station fall together. Nothing pushes. That's weightlessness.",
              "Same acceleration for both → nothing pushes → apparent weight = 0", 4.6),
    ("math",  "Apparent weight is m into g minus a. In free fall, a equals g. Zero.",
              "N = m(g − a).  Free fall: a = g  →  N = 0", 4.4),
    ("end",   "Follow C B S E Mock for more J E E why videos.",
              "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🚀 JEE WHY? — Why are astronauts WEIGHTLESS when gravity still acts on them?

At 400 km: g = 9.81 × (6371/6771)² ≈ 8.7 m/s² — still ~89% of Earth's!

⚖️ What you feel as "weight" is the floor's push — the normal force N.
A scale reads N, not gravity.

🛗 Free-falling lift: you + floor fall together → N = 0 → scale reads 0
🛰️ The ISS is in free fall too — moving sideways at ~7.7 km/s, it keeps missing Earth.

📐 N = m(g − a). Free fall: a = g → N = 0 → apparent weightlessness.

Gravitation — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Gravitation #Weightlessness #Physics #JEE2027"""

EARTH, ATMO = "#2f7bd8", "#7cc4ff"


@functools.lru_cache(maxsize=1)
def cannon_paths():
    """Newton's cannon: launch horizontally from r0 at fractions of circular speed (GM = 1, Earth radius = 1)."""
    r0, out = 1.45, []
    for f in (0.55, 0.72, 0.86, 1.0):
        x, y, vx, vy = 0.0, r0, f / math.sqrt(r0), 0.0
        xs, ys, dt, ang = [x], [y], 0.004, 0.0
        for _ in range(6000):
            r3 = (x * x + y * y) ** 1.5
            vx -= x / r3 * dt; vy -= y / r3 * dt
            x += vx * dt; y += vy * dt
            xs.append(x); ys.append(y)
            if x * x + y * y < 1.0:
                break
            ang = math.atan2(xs[-1], ys[-1])
            if f == 1.0 and len(xs) > 50 and abs(x) < 0.02 and y > 0:
                break
        out.append((np.array(xs), np.array(ys), f))
    return out


def iss(dax, x, y, s, a, z=9):
    dax.add_patch(Rectangle((x - 0.13 * s, y - 0.05 * s), 0.26 * s, 0.10 * s, color="#d9e2f2", alpha=a, zorder=z))
    for sx in (-1, 1):
        dax.add_patch(Rectangle((x + sx * 0.16 * s - (0.24 * s if sx < 0 else 0), y - 0.09 * s), 0.24 * s, 0.18 * s,
                                facecolor="#c9a227", edgecolor="#ffe27a", lw=1, alpha=a, zorder=z))
        dax.plot([x + sx * 0.13 * s, x + sx * 0.16 * s], [y, y], color="#d9e2f2", lw=2, alpha=a, zorder=z)


def person(dax, x, y, s, a, tilt=0.0, z=9):
    dax.add_patch(FancyBboxPatch((x - 0.16 * s, y - 0.42 * s), 0.32 * s, 0.6 * s,
                                 boxstyle=f"round,pad=0,rounding_size={0.12 * s}", facecolor="#f2f5fb",
                                 edgecolor="#9fb3d1", lw=2, alpha=a, zorder=z))
    dax.add_patch(Circle((x + tilt * 0.1, y + 0.36 * s), 0.17 * s, facecolor="#f2f5fb", edgecolor="#9fb3d1", lw=2,
                         alpha=a, zorder=z))
    dax.add_patch(Circle((x + tilt * 0.1, y + 0.36 * s), 0.11 * s, facecolor="#1d3557", alpha=a, zorder=z + 0.1))


def arrow(dax, x0, y0, x1, y1, col, a, lw=5, z=11):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.03:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.35", mutation_scale=24,
                         color=col, lw=lw, alpha=a, zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.25)


def draw(c):
    dax = c.area(0.0, 0.0, 5.8)
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.25)) * (1 - ease(c.phase("scale", 0.0, 0.2)))
    B = ease(c.phase("scale", 0.1, 0.3)) * (1 - ease(c.phase("orbit", 0.0, 0.18)))
    Cc = ease(c.phase("orbit", 0.08, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.25)))
    D = ease(c.phase("math", 0.1, 0.4))

    # ---- scene A: Earth + ISS orbit, g at the surface vs at 400 km
    if A > 0.01:
        R, Ro, E0 = 1.3, 1.78, -0.4
        P.shadow(dax, 0.15, E0 - R * 1.05, 2.6, 0.35, alpha=0.4 * A)
        for k in range(5):
            dax.add_patch(Circle((0, E0), R + 0.05 + k * 0.05, color=ATMO, alpha=A * 0.05, lw=0, zorder=4))
        P.sphere(dax, 0, E0, R, EARTH, alpha=A, zorder=5)
        th = np.linspace(0, 2 * np.pi, 200)
        orb = dax.plot(Ro * np.cos(th), E0 + Ro * np.sin(th), color=LTGREY, lw=1.5, ls=(0, (4, 4)), alpha=0.5 * A, zorder=6)[0]
        he = c.beat("hook")["end"]
        ang = 0.95 + 0.35 * (he - min(t, he))   # orbits during the hook, parks top-right for the g labels
        ix, iy = Ro * math.cos(ang), E0 + Ro * math.sin(ang)
        iss(dax, ix, iy, 1.2, A)
        if c.at("hook") and not c.at("calc"):
            person(dax, 2.0, 1.45, 0.9, A * ease(c.phase("hook", 0.3, 0.6)), tilt=math.sin(t * 2))
            P.label(dax, 2.0, 0.5, "floating!", GOLD, 22, A * ease(c.phase("hook", 0.4, 0.7)))
        ca = ease(c.phase("calc", 0.0, 0.3)) * A
        if ca > 0:
            arrow(dax, 0, E0 + R + 0.05, 0, E0 + R - 0.75, PINK, ca)
            P.label(dax, -0.5, E0 + R + 0.25, "9.8", PINK, 26, ca)
            arrow(dax, ix, iy, ix - 0.65 * math.cos(ang), iy - 0.65 * math.sin(ang), PINK, ca)
            P.label(dax, ix + 0.2, iy + 0.42, "8.7  (89%)", GOLD, 27,
                    ease(c.phase("calc", 0.35, 0.6)) * A, glow_col=GOLD)
            P.label(dax, 2.15, -1.85, "400 km\n(not to scale)", LTGREY, 17, ca)

    # ---- scene B: scale in a lift — normal force, then cable cut
    if B > 0.01:
        cut = ease(c.phase("lift", 0.15, 0.35))
        fall = c.phase("lift", 0.35, 1.0)
        dy = -0.35 * (fall * 6 % 1.0) * cut if fall > 0 else 0
        y0 = 0.15 + dy
        # cable
        if cut < 0.5:
            dax.plot([0, 0], [y0 + 1.55, 2.6], color=LTGREY, lw=3, alpha=B * (1 - cut * 2), zorder=6)
        else:
            dax.plot([0, 0], [2.0, 2.6], color=LTGREY, lw=3, alpha=B, zorder=6)
            P.label(dax, 0.9, 1.95, "cable cut!", PINK, 20, B * cut)
        dax.add_patch(FancyBboxPatch((-1.25, y0 - 1.55), 2.5, 3.1, boxstyle="round,pad=0,rounding_size=0.12",
                                     facecolor="#132447", edgecolor=CYAN, lw=2.5, alpha=B * 0.9, zorder=5))
        P.glow(dax.patches[-1], CYAN, widths=(12, 6), alpha=0.2)
        # scale
        dax.add_patch(FancyBboxPatch((-0.55, y0 - 1.5), 1.1, 0.28, boxstyle="round,pad=0,rounding_size=0.06",
                                     facecolor="#2b3a55", edgecolor="#9fb3d1", lw=2, alpha=B, zorder=7))
        lift_f = 1 - cut
        reading = f"{60 * lift_f:.0f} kg" if cut < 0.98 else "0 kg"
        P.label(dax, 0, y0 - 1.36, reading, GREEN if cut < 0.5 else GOLD, 16, B, zorder=13)
        person(dax, 0, y0 - 0.73 + 0.25 * cut * (0.5 + 0.5 * math.sin(t * 3)), 1.05, B, tilt=0.3 * cut * math.sin(t * 2))
        arrow(dax, 0.75, y0 - 0.2, 0.75, y0 - 1.15, PINK, B)
        P.label(dax, 0.75, y0 - 0.02, "mg", PINK, 24, B)
        nlen = 0.95 * lift_f
        arrow(dax, -0.75, y0 - 1.2, -0.75, y0 - 1.2 + nlen, GREEN, B * min(1, nlen * 3))
        P.label(dax, -0.75, y0 - 0.02, "N" if cut < 0.95 else "N = 0", GREEN if cut < 0.95 else GOLD, 24, B)

    # ---- scene C: Newton's cannon → orbit is endless falling
    if Cc > 0.01:
        R, cy = 1.05, -0.55
        for k in range(5):
            dax.add_patch(Circle((0, cy), R + 0.05 + k * 0.05, color=ATMO, alpha=Cc * 0.05, lw=0, zorder=4))
        P.sphere(dax, 0, cy, R, EARTH, alpha=Cc, zorder=5)
        dax.plot([-0.15, 0, 0.15], [cy + R - 0.02, cy + R * 1.45, cy + R - 0.02], color="#8d6e63", lw=3, alpha=Cc, zorder=6)
        cols = [PINK, "#ff9f43", GOLD, CYAN]
        for i, (xs, ys, f) in enumerate(cannon_paths()):
            pr = ease(c.phase("orbit", 0.12 + 0.17 * i, 0.30 + 0.17 * i))
            if pr <= 0:
                continue
            n = max(2, int(len(xs) * pr))
            ln = dax.plot(xs[:n] * R, cy + ys[:n] * R, color=cols[i], lw=4 if i == 3 else 3, alpha=Cc * (0.95 if i == 3 else 0.85),
                          zorder=7)[0]
            if i == 3:
                P.glow(ln, CYAN, widths=(12, 6), alpha=0.25)
        fr = ease(c.phase("free", 0.0, 0.3))
        if fr > 0:
            ang = math.pi / 2 - 0.5 * (t - c.beat("free")["start"])
            r = 1.45 * R
            ix, iy = r * math.cos(ang), cy + r * math.sin(ang)
            iss(dax, ix, iy, 0.9, Cc * fr)
            arrow(dax, ix, iy, ix + 0.9 * math.sin(ang), iy - 0.9 * math.cos(ang), CYAN, Cc * fr)
            arrow(dax, ix, iy, ix - 0.7 * math.cos(ang), iy - 0.7 * math.sin(ang), PINK, Cc * fr)
            P.label(dax, 1.85, 1.75, "falling around\nthe Earth", GOLD, 25, Cc * ease(c.phase("free", 0.3, 0.6)), glow_col=GOLD)
            P.label(dax, -1.95, 1.75, "a = g′\nfor both", CYAN, 25, Cc * ease(c.phase("free", 0.45, 0.75)))
        if c.at("orbit") and not c.at("free"):
            P.label(dax, 0, 1.95, "faster → farther → never lands", WHITE, 24, Cc * ease(c.phase("orbit", 0.5, 0.8)))

    # ---- scene D: the result
    if D > 0.01:
        person(dax, 0, 0.6 + 0.12 * math.sin(t * 2.2), 1.6, D, tilt=math.sin(t * 1.5))
        P.label(dax, 0, -1.25, "no push  =  no felt weight", GOLD, 30, D, glow_col=GOLD)

    c.steps([("N = m(g − a)", 0.0, WHITE),
             ("free fall: a = g  →  N = 0", 0.35, GOLD)], ys=(0.352, 0.292))

HINDI = {
    "title": "गुरुत्व है, फिर भी भारहीन क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":  ("अंतरिक्ष स्टेशन में यात्री तैरते हैं, जबकि वहाँ गुरुत्व पृथ्वी का लगभग नब्बे प्रतिशत है। क्यों?",
                  "यात्री तैरते हैं… पर ISS पर गुरुत्व अब भी ~89% है। क्यों?"),
        "calc":  ("चार सौ किलोमीटर की ऊँचाई पर जी लगभग आठ दशमलव सात मीटर प्रति सेकंड स्क्वेयर्ड है।",
                  "400 km पर:  g = 9.81 × (6371 / 6771)² ≈ 8.7 m/s²"),
        "scale": ("जिसे हम भार महसूस करते हैं, वह फ़र्श का ऊपर की ओर धक्का है। तराज़ू वही पढ़ता है।",
                  "हम फ़र्श का धक्का (अभिलंब बल N) महसूस करते हैं। तराज़ू N पढ़ता है।"),
        "lift":  ("लिफ़्ट की रस्सी कट जाए तो आप और फ़र्श साथ गिरते हैं। धक्का शून्य, तराज़ू भी शून्य।",
                  "मुक्त रूप से गिरती लिफ़्ट: आप और फ़र्श साथ गिरते हैं → N = 0"),
        "orbit": ("स्टेशन भी गिर रहा है, पर बगल की ओर इतनी तेज़ी से चलता है कि पृथ्वी से चूकता रहता है।",
                  "ISS भी गिर रहा है — 7.7 km/s की चाल से वह पृथ्वी से चूकता रहता है"),
        "free":  ("यात्री और स्टेशन साथ-साथ गिरते हैं। कोई किसी को नहीं धकेलता। यही भारहीनता है।",
                  "दोनों का त्वरण समान → कोई धक्का नहीं → आभासी भार = 0"),
        "math":  ("आभासी भार है एम गुणा जी माइनस ए। मुक्त पतन में ए बराबर जी, यानी भार शून्य।",
                  "N = m(g − a);  मुक्त पतन: a = g → N = 0"),
        "end":   ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🚀 JEE WHY? (हिंदी) — गुरुत्व मौजूद है, फिर भी अंतरिक्ष यात्री भारहीन क्यों?

400 km पर: g = 9.81 × (6371/6771)² ≈ 8.7 m/s² — पृथ्वी का ~89%!

⚖️ जिसे हम "भार" महसूस करते हैं, वह फ़र्श का धक्का है — अभिलंब बल N। तराज़ू N पढ़ता है।
🛗 मुक्त रूप से गिरती लिफ़्ट: आप और फ़र्श साथ गिरते हैं → N = 0
🛰️ ISS भी मुक्त पतन में है — ~7.7 km/s की चाल से पृथ्वी से चूकता रहता है।

📐 N = m(g − a); मुक्त पतन में a = g → N = 0 → आभासी भारहीनता

गुरुत्वाकर्षण — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Gravitation #Physics #JEE2027""",
}
