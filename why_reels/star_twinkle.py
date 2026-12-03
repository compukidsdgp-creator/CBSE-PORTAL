"""WHY? — Why do stars twinkle but planets do not?  (Class 10 Science · Human Eye & the Colourful World)

NCERT (atmospheric refraction): starlight bends continuously in air of gradually changing refractive index; the
air keeps moving, so the path and the apparent position keep changing. A star is so far away that it is a point
source, so the light entering the eye flickers (twinkling). A planet is much closer and is an extended source — a
collection of many point sources whose variations average out, so it does not twinkle.
"""
import math
import numpy as np
from matplotlib.patches import Circle, Rectangle, Polygon
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY, GREY

TITLE = "Why do stars TWINKLE but planets don't?"
TAGS = "Class 10 Science"
PLAN_RANK = 7
BEATS = [
    ("hook",    "Stars twinkle, planets don't. Why? The answer is in the air.",
                "Stars TWINKLE, planets don't. Why? The answer is in the air.", 3.4),
    ("layers",  "Starlight crosses layers of air with different refractive index.",
                "Starlight crosses air layers of different refractive index.", 3.4),
    ("bend",    "It bends at every layer: atmospheric refraction. The star appears slightly higher.",
                "It bends at every layer: ATMOSPHERIC REFRACTION. The star appears slightly higher.", 4.2),
    ("shift",   "The air keeps moving, so the path and the apparent position keep shifting.",
                "The air keeps MOVING → the path and the apparent position keep shifting.", 4.0),
    ("point",   "A star is so far away, it's a point source. Its light flickers. Twinkling!",
                "A star is so far away, it's a POINT source → the light reaching the eye FLICKERS = twinkling.", 4.2),
    ("planet",  "A planet is much closer: a tiny disc of many point sources.",
                "A planet is much CLOSER → a tiny disc = EXTENDED source: many point sources.", 3.8),
    ("average", "Each point flickers, but together they average out. Steady light.",
                "Each point flickers, but together they AVERAGE OUT → steady light.", 3.8),
    ("math",    "Star: point source, twinkles. Planet: extended source, steady.",
                "Star = point source → twinkles. Planet = extended source → steady.", 3.8),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """✨ WHY? — Why do stars TWINKLE but planets don't?

Starlight bends at every layer of air (refractive index keeps changing) → ATMOSPHERIC REFRACTION 🌫️
The air keeps moving → the path and the star's apparent position keep shifting.
⭐ A star is so far away it's a POINT source → the light reaching our eye flickers → twinkling!
🪐 A planet is much closer → a tiny disc = EXTENDED source (many point sources) → their flickers average out → steady light.

Class 10 Science — Human Eye & the Colourful World (atmospheric refraction). A favourite 2-mark board question! 📘

💾 Save it · 📤 Share with your science group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #AtmosphericRefraction #Physics #Class10Science #BoardExam2027 #CBSE #ScienceFacts"""

END_Y = 0.228

# ── the atmosphere: layers whose refractive index rises towards the ground (bending exaggerated for the picture) ──
Y_TOP, Y_EYE, Y_SKY = 0.75, -1.55, 1.6          # top of the air, the eye, height of the star/planet
BOUNDS = np.linspace(-1.3, Y_TOP, 6)            # 5 layers above the bottom air pocket the eye sits in
N_BASE = [1.75, 1.60, 1.45, 1.32, 1.20, 1.10]    # index of the eye's pocket, then layers upwards; space = 1.00
PHI0 = math.radians(22)                          # direction the light finally arrives at the eye (from vertical)

rng = np.random.default_rng(23)
FREQ = rng.uniform(1.6, 4.2, (61, 4))            # smooth "turbulence" signals: 1 for the star + 60 planet points
PHASE = rng.uniform(0, 2 * math.pi, (61, 4))
NPTS = 60


def flick(k, t):
    """Smooth pseudo-random flicker in about [-1, 1] for source k at time t."""
    return float(np.sum(np.sin(2 * math.pi * FREQ[k] * t + PHASE[k]))) / 2.4


def trace(side, wob=0.0):
    """Path of light from the eye up through the layers (Snell's law, n·sinφ = constant), then straight to the sky.
    side = -1 (left, star) or +1 (right, planet). wob perturbs each layer's index (moving air)."""
    k = N_BASE[0] * math.sin(PHI0)
    x, y = 0.0, Y_EYE
    pts = [(x, y)]
    edges = list(BOUNDS) + [Y_SKY]
    for i, top in enumerate(edges):
        n = (N_BASE[i] + wob * math.sin(1.7 * i + 0.9)) if i < len(N_BASE) else 1.0
        phi = math.asin(min(0.999, k / n))
        x += side * (top - y) * math.tan(phi)
        y = top
        pts.append((x, y))
    return pts


STAR = trace(-1)[-1]                             # where the star really is (computed, not hand-placed)
PLANET = trace(+1)[-1]


def apparent(pts):
    """Where the eye thinks the source is: the last ray direction extended back, at the same distance."""
    (x0, y0), (x1, y1) = pts[0], pts[1]
    d = math.hypot(pts[-1][0] - x0, pts[-1][1] - y0)
    ux, uy = x1 - x0, y1 - y0
    L = math.hypot(ux, uy)
    return x0 + ux / L * d, y0 + uy / L * d


def star_icon(dax, x, y, b, a, col=WHITE):
    """A twinkling star: brightness b (≈0.4–1.6) sets size and glow."""
    b = max(0.25, b)
    dax.add_patch(Circle((x, y), 0.20 * b, color=col, alpha=a * 0.18, zorder=6, lw=0))
    s = 0.30 * b
    dax.plot([x - s, x + s], [y, y], color=col, lw=2.6, alpha=a, zorder=7, solid_capstyle="round")
    dax.plot([x, x], [y - s, y + s], color=col, lw=2.6, alpha=a, zorder=7, solid_capstyle="round")
    dax.add_patch(Circle((x, y), 0.07 + 0.03 * b, color=col, alpha=a, zorder=8, lw=0))


def planet_icon(dax, x, y, r, a, dots=0.0):
    dax.add_patch(Circle((x, y), r * 1.6, color=GOLD, alpha=a * 0.12, zorder=5, lw=0))
    dax.add_patch(Circle((x, y), r, facecolor="#e8a54b", edgecolor=GOLD, lw=2.5, alpha=a, zorder=7))
    if dots > 0:
        for p in PLANET_PTS:
            dax.add_patch(Circle((x + p[0] * r, y + p[1] * r), 0.035, color=WHITE, alpha=a * dots, zorder=8, lw=0))


_g = np.random.default_rng(5)
PLANET_PTS = []
while len(PLANET_PTS) < NPTS:                    # 60 points spread over the disc
    p = _g.uniform(-0.85, 0.85, 2)
    if p @ p < 0.72:
        PLANET_PTS.append(p)
PLANET_PTS = np.array(PLANET_PTS)


def meter(dax, x0, y, frac, label, col, a):
    """Horizontal bar: light entering the eye (1.0 = average)."""
    w = 2.3
    dax.add_patch(Rectangle((x0, y - 0.12), w, 0.24, facecolor="#0b1530", edgecolor=LTGREY, lw=1.5, alpha=a, zorder=8))
    dax.add_patch(Rectangle((x0, y - 0.12), w * max(0, min(1, frac / 1.8)), 0.24, facecolor=col, edgecolor="none",
                            alpha=a, zorder=9))
    dax.plot([x0 + w / 1.8, x0 + w / 1.8], [y - 0.17, y + 0.17], color=WHITE, lw=1.5, alpha=a * 0.7, zorder=10)
    outline(dax.text(x0 + w / 2, y + 0.33, label, ha="center", va="center", fontsize=19, fontweight="bold",
                     color=col, alpha=a, zorder=10), w=5)


def draw(c):
    dax = c.area(0.0, 0.0, 6.6)
    t = c.t
    ha = ease(c.phase("hook", 0.05, 0.4))

    # star brightness: one point source → the full flicker; planet: average of 60 points → flicker mostly cancels
    b_star = 1.0 + 0.55 * flick(0, t)
    b_pl = 1.0 + 0.55 * float(np.mean([flick(k, t) for k in range(1, NPTS + 1)]))

    # sky, ground, eye
    dax.add_patch(Rectangle((-4, -3.0), 8, 3.0 + Y_EYE - 0.15, facecolor="#163525", edgecolor="none",
                            alpha=ha, zorder=2))
    dax.add_patch(Circle((0, Y_EYE + 0.12), 0.16, facecolor=WHITE, edgecolor="none", alpha=ha, zorder=9))
    dax.add_patch(Circle((0, Y_EYE + 0.14), 0.07, facecolor="#0b1530", edgecolor="none", alpha=ha, zorder=10))
    eye_lab = ha * (1 - ease(c.phase("point", 0.0, 0.2)))
    outline(dax.text(0, Y_EYE - 0.3, "you", ha="center", va="center", fontsize=19, fontweight="bold",
                     color=LTGREY, alpha=eye_lab, zorder=10))

    # air layers
    la = ease(c.phase("layers", 0.05, 0.45))
    dim = 1 - 0.55 * ease(c.phase("point", 0.0, 0.3))
    if la > 0:
        for i in range(len(BOUNDS) - 1):
            wav = 0.0
            dax.add_patch(Rectangle((-4, BOUNDS[i]), 8, BOUNDS[i + 1] - BOUNDS[i], facecolor=CYAN, edgecolor="none",
                                    alpha=la * dim * (0.05 + 0.045 * (4 - i)), zorder=3))
            xs = np.linspace(-4, 4, 120)
            mv = ease(c.phase("shift", 0.0, 0.3))
            dax.plot(xs, BOUNDS[i + 1] + 0.05 * mv * np.sin(2.2 * xs + 3 * t + i), color=CYAN, lw=1.2,
                     alpha=la * dim * 0.45, zorder=3)
        lab = la * (1 - ease(c.phase("point", 0.0, 0.2)))
        outline(dax.text(3.2, BOUNDS[-1] - 0.25, "rarer air", ha="right", fontsize=19, fontweight="bold",
                         color=CYAN, alpha=lab, zorder=10))
        outline(dax.text(3.2, BOUNDS[0] + 0.25, "denser air", ha="right", fontsize=19, fontweight="bold",
                         color=CYAN, alpha=lab, zorder=10))
        outline(dax.text(3.2, 0.5 * (BOUNDS[0] + BOUNDS[-1]), "n changes\nlayer by layer", ha="right", va="center",
                         fontsize=19, fontweight="bold", color=WHITE, alpha=lab * ease(c.phase("layers", 0.4, 0.8)),
                         zorder=10))

    # the star's light: bends at every layer; the eye sees it along the last direction (apparent position)
    wob = 0.0
    if c.at("shift"):
        wob = 0.05 * flick(0, t * 0.9) * ease(c.phase("shift", 0.0, 0.25))
    path = trace(-1, wob)
    ra = ease(c.phase("layers", 0.35, 0.95))
    ray_a = ra * (1 - ease(c.phase("planet", 0.0, 0.3)))
    if ray_a > 0:
        xs, ys = zip(*path)
        # draw from the star downwards, growing during "layers"
        n_show = len(path) * min(1.0, ra)
        rev = list(zip(xs, ys))[::-1]
        k = int(n_show)
        seg = rev[:max(1, k)]
        if k < len(rev):
            f = n_show - k
            seg = seg + [(lerp(rev[k - 1][0], rev[k][0], f), lerp(rev[k - 1][1], rev[k][1], f))] if k >= 1 else seg
        sx, sy = zip(*seg)
        dax.plot(sx, sy, color=GOLD, lw=3.6, alpha=ray_a, zorder=6, solid_joinstyle="round")
        if ra >= 1:
            dax.annotate("", xy=(path[0][0] - 0.02, path[0][1] + 0.2), xytext=path[1], zorder=7,
                         arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=3, alpha=ray_a, mutation_scale=24))
    ap = ease(c.phase("bend", 0.45, 0.85)) * (1 - ease(c.phase("point", 0.0, 0.15)))
    if ap > 0:
        gx, gy = apparent(path)
        dax.plot([path[0][0], gx], [path[0][1], gy], color=WHITE, lw=2, ls=(0, (5, 5)), alpha=ap * 0.8, zorder=5)
        star_icon(dax, gx, gy, b_star * 0.8, ap * 0.55, col=PINK)
        outline(dax.text(gx + 0.35, gy + 0.05, "seen here", ha="left", va="center", fontsize=19, fontweight="bold",
                         color=PINK, alpha=ap, zorder=10))
        outline(dax.text(STAR[0] - 0.2, STAR[1] - 0.6, "really\nhere", ha="center", va="center", fontsize=19,
                         fontweight="bold", color=WHITE, alpha=ap * (1 - ease(c.phase("point", 0.0, 0.2))), zorder=10))
    ba = ease(c.phase("bend", 0.1, 0.4)) * (1 - ease(c.phase("shift", 0.0, 0.15)))
    if ba > 0:
        outline(dax.text(-3.2, 0.5 * (BOUNDS[0] + BOUNDS[-1]), "bends at\nevery layer", ha="left", va="center",
                         fontsize=19, fontweight="bold", color=GOLD, alpha=ba, zorder=10))
    sa = ease(c.phase("shift", 0.15, 0.35)) * (1 - ease(c.phase("point", 0.0, 0.2)))
    if sa > 0:
        outline(dax.text(-3.2, 0.5 * (BOUNDS[0] + BOUNDS[-1]), "air moves →\npath wobbles", ha="left", va="center",
                         fontsize=19, fontweight="bold", color=WHITE, alpha=sa, zorder=10))

    # star and planet in the sky (star always twinkles, planet always steady)
    star_icon(dax, STAR[0], STAR[1], b_star, ha)
    grow = ease(c.phase("planet", 0.1, 0.5))
    pr = lerp(0.20, 0.45, grow)
    planet_icon(dax, PLANET[0] - 0.3 * grow, PLANET[1] - 0.1 * grow, pr, ha, dots=ease(c.phase("planet", 0.4, 0.75)))
    nl = ha * (1 - ease(c.phase("layers", 0.0, 0.2))) + ease(c.phase("point", 0.1, 0.4))
    nl = min(1, nl) * (1 - ease(c.phase("math", 0.0, 0.2)))
    outline(dax.text(STAR[0] + 0.5, STAR[1], "star", ha="left", va="center", fontsize=22, fontweight="bold",
                     color=WHITE, alpha=nl, zorder=10))
    outline(dax.text(PLANET[0] - 0.4 - 0.6 * grow, PLANET[1] - 0.1 * grow, "planet", ha="right", va="center",
                     fontsize=22, fontweight="bold", color=GOLD, alpha=nl, zorder=10))

    # point source: one thin beam, flickering
    pa = ease(c.phase("point", 0.1, 0.4))
    if pa > 0:
        p2 = trace(-1, 0.05 * flick(0, t * 0.9))
        xs, ys = zip(*p2)
        dax.plot(xs, ys, color=WHITE, lw=1.2 + 2.6 * max(0, b_star - 0.4), alpha=pa * min(1, 0.25 + 0.6 * b_star),
                 zorder=6)
        meter(dax, -3.2, -2.05, b_star, "star light into eye", WHITE, pa)
    # extended source: many beams, each flickering, total steady
    qa = ease(c.phase("planet", 0.45, 0.8))
    if qa > 0:
        cx0, cy0 = PLANET[0] - 0.3 * grow, PLANET[1] - 0.1 * grow
        for j, p in enumerate(PLANET_PTS[::4]):
            bj = 1.0 + 0.55 * flick(1 + 4 * j, t)
            dax.plot([cx0 + p[0] * pr, 0.08], [cy0 + p[1] * pr, Y_EYE + 0.2], color=GOLD,
                     lw=0.6 + 1.6 * max(0, bj - 0.4), alpha=qa * 0.55 * min(1, 0.2 + 0.5 * bj), zorder=6)
    va = ease(c.phase("average", 0.1, 0.4))
    if va > 0:
        meter(dax, 0.9, -2.05, b_pl, "planet light into eye", GOLD, va)
        outline(dax.text(0.7, 0.35, "flickers\ncancel out", ha="right", va="center",
                         fontsize=19, fontweight="bold", color=GOLD, alpha=va * (1 - ease(c.phase("math", 0.0, 0.2))),
                         zorder=10))

    c.steps([("star = point source → twinkles", 0.05, WHITE),
             ("planet = extended source → steady", 0.4, GOLD)], ys=(0.352, 0.290))
    na = ease(c.phase("bend", 0.5, 0.8)) * (1 - ease(c.phase("point", 0.0, 0.2)))
    if na > 0:
        c.text(0.5, 0.365, "(bending exaggerated to show it)", size=18, color=LTGREY, alpha=na, weight="normal")


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "तारे टिमटिमाते, ग्रह क्यों नहीं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("तारे टिमटिमाते हैं, पर ग्रह एकसमान चमकते हैं। क्यों? जवाब हमारे ऊपर की वायु में छिपा है।",
                    "तारे टिमटिमाते हैं, ग्रह एकसमान चमकते हैं। क्यों? जवाब वायु में है।"),
        "layers":  ("तारे का प्रकाश वायु की कई परतों से गुज़रता है, हर परत का अपवर्तनांक थोड़ा अलग होता है।",
                    "तारे का प्रकाश वायु की परतों से गुज़रता है, हर परत का अपवर्तनांक अलग।"),
        "bend":    ("इसलिए हर परत पर प्रकाश थोड़ा मुड़ता है। यही वायुमंडलीय अपवर्तन है। तारा थोड़ा ऊपर दिखता है।",
                    "हर परत पर प्रकाश मुड़ता है: वायुमंडलीय अपवर्तन। तारा थोड़ा ऊपर दिखता है।"),
        "shift":   ("पर वायु लगातार हिलती रहती है, इसलिए मुड़ना बदलता रहता है, और तारे की आभासी स्थिति भी।",
                    "वायु हिलती रहती है → मुड़ना बदलता है → आभासी स्थिति बदलती रहती है।"),
        "point":   ("तारा बहुत दूर है, बस एक बिंदु स्रोत। आँख तक आता प्रकाश घटता बढ़ता है, यही टिमटिमाना है।",
                    "तारा बहुत दूर → बिंदु स्रोत → आँख तक प्रकाश घटता-बढ़ता है = टिमटिमाना।"),
        "planet":  ("ग्रह कहीं ज़्यादा पास है। एक छोटी डिस्क जैसा दिखता है, यानी बहुत से बिंदु स्रोतों का समूह।",
                    "ग्रह बहुत पास → छोटी डिस्क = विस्तारित स्रोत: कई बिंदु स्रोत।"),
        "average": ("हर बिंदु टिमटिमाता है, पर ये बदलाव औसत होकर मिट जाते हैं। कुल प्रकाश स्थिर रहता है।",
                    "हर बिंदु टिमटिमाता है, पर बदलाव औसत होकर मिट जाते हैं → कुल प्रकाश स्थिर।"),
        "math":    ("तारा बिंदु स्रोत है, इसलिए टिमटिमाता है। ग्रह विस्तारित स्रोत है, इसलिए एकसमान चमकता है।",
                    "तारा = बिंदु स्रोत → टिमटिमाता। ग्रह = विस्तारित स्रोत → स्थिर।"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """✨ WHY? (हिंदी) — तारे टिमटिमाते हैं, पर ग्रह क्यों नहीं?

तारे का प्रकाश वायु की हर परत पर मुड़ता है (अपवर्तनांक बदलता रहता है) → वायुमंडलीय अपवर्तन 🌫️
वायु हिलती रहती है → प्रकाश का पथ और तारे की आभासी स्थिति बदलती रहती है।
⭐ तारा बहुत दूर है, इसलिए बिंदु स्रोत है → आँख तक आने वाला प्रकाश घटता-बढ़ता है → टिमटिमाना!
🪐 ग्रह बहुत पास है → छोटी डिस्क = विस्तारित स्रोत (कई बिंदु स्रोत) → बदलाव औसत होकर मिट जाते हैं → स्थिर प्रकाश।

कक्षा 10 विज्ञान — मानव नेत्र तथा रंगबिरंगा संसार (वायुमंडलीय अपवर्तन)। बोर्ड परीक्षा का पसंदीदा 2 अंक का प्रश्न! 📘

💾 सेव करें · 📤 अपने साइंस ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #AtmosphericRefraction #Physics #Class10Science #BoardExam2027 #CBSE""",
}
