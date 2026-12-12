"""NEET WHY? — Why do bryophytes need water for fertilisation?  (Plant Kingdom)"""
import math

import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 258
TITLE = "Why do bryophytes need WATER to fertilise?"
TAGS = "NEET Biology · Plant Kingdom"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                 "NEET aspirants — can you answer this?", 2.6),
    ("hook",    "Mosses live on land, yet they cannot fertilise without water. Why?",
                "Mosses live on LAND… yet can't fertilise without WATER. Why?", 4.2),
    ("organs",  "A moss has an antheridium for male gametes, and a flask shaped archegonium with one egg.",
                "♂ Antheridium → male gametes   ·   ♀ Archegonium (flask) → 1 egg", 5.0),
    ("swim",    "Its male gametes, called antherozoids, have two flagella. They must swim.",
                "Antherozoids are BIFLAGELLATE → they must SWIM to the egg", 5.0),
    ("rain",    "Rain or dew leaves a thin water film. They swim through it to the archegonium.",
                "A film of RAIN / DEW = their path to the archegonium", 5.4),
    ("fuse",    "One swims down the neck and fuses with the egg, forming a diploid zygote.",
                "Antherozoid (n) + egg (n) → zygote (2n)", 5.0),
    ("compare", "Ferns need water too. In seed plants, a pollen tube carries the male gametes instead.",
                "Ferns need water too · Seed plants: POLLEN TUBE, no water", 5.6),
    ("math",    "No water, no fertilisation. So bryophytes are called amphibians of the plant kingdom.",
                "No water → no fertilisation → 'AMPHIBIANS of the plant kingdom'", 5.4),
    ("end",     "Follow C B S E Mock for more NEET why videos.",
                "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🌿 NEET WHY? — Why do bryophytes (mosses, liverworts) need WATER for fertilisation?

1️⃣ Antheridium (♂) makes BIFLAGELLATE antherozoids · Archegonium (♀, flask-shaped) holds a single egg
2️⃣ Antherozoids can't be carried by wind — they must SWIM
3️⃣ They are released into water (rain / dew film) and swim to the archegonium
4️⃣ One antherozoid enters the neck and fuses with the egg → zygote (2n)

➡️ No water → no fertilisation → bryophytes = "amphibians of the plant kingdom"

🌱 Pteridophytes also need water · Gymnosperms & angiosperms: a pollen tube carries the male gametes — no water needed

Plant Kingdom — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #PlantKingdom #Bryophytes #Biology"""

MOSS, MOSS_D, SOIL = "#4cc96b", "#1f6b3a", "#5a3d2b"
WATER = "#2a8cff"
SPERM = "#ffd23f"
EGG = "#ff8fb8"
GROUND = -1.75
AX, RX = -1.8, 1.8                       # antheridium / archegonium x
NECK_TOP, VENTER_Y = 1.0, -0.95
N_SPERM = 9


def bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
            (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])


# ---------------------------------------------------------------- pieces
def moss_shoot(dax, x, h, a, t, tip=None, sway=0.0):
    """Leafy moss gametophyte shoot: a stem with small spirally set leaves."""
    top = GROUND + h
    bend = 0.06 * math.sin(t * 1.3 + x * 2) + sway
    dax.plot([x, x + bend], [GROUND, top], color=MOSS_D, lw=4, alpha=a, zorder=5, solid_capstyle="round")
    n = 9
    for k in range(n):
        f = (k + 0.5) / n
        yy = GROUND + f * h
        xx = x + bend * f
        side = 1 if k % 2 else -1
        size = 0.42 * (1 - 0.45 * f)
        e = Ellipse((xx + side * size * 0.38, yy + 0.05), size, 0.14, angle=side * 35,
                    facecolor=MOSS if k % 3 else "#6fe08a", edgecolor=MOSS_D, lw=1, alpha=a, zorder=6 + f)
        dax.add_patch(e)
    if tip:
        col = SPERM if tip == "m" else EGG
        P.sphere(dax, x + bend, top + 0.12, 0.16, col, alpha=a, zorder=8)
        dax.add_patch(Circle((x + bend, top + 0.12), 0.32, color=col, alpha=0.14 * a, lw=0, zorder=7))


def antherozoid(dax, x, y, ang, a, t, s=1.0, z=12):
    """Small 2D antherozoid: coiled gold body + two waving flagella trailing behind."""
    if a <= 0.01:
        return
    ca, sa = math.cos(ang), math.sin(ang)
    for side in (-1, 1):
        u = np.linspace(0, 1, 22)
        bx = -u * 0.55 * s
        by = side * 0.06 * s + 0.07 * s * np.sin(u * 9 - t * 14 + side) * u
        xs, ys = x + bx * ca - by * sa, y + bx * sa + by * ca
        dax.plot(xs, ys, color="#fff3b0", lw=1.6, alpha=0.9 * a, zorder=z)
    P.sphere(dax, x, y, 0.085 * s, SPERM, alpha=a, zorder=z + 1)


def archegonium(dax, a, egg_col=EGG, glow=0.0):
    x = RX
    dax.add_patch(Rectangle((x - 0.08, GROUND), 0.16, 0.35, color=MOSS_D, alpha=a, zorder=4))
    neck = Polygon([(x - 0.24, VENTER_Y + 0.38), (x - 0.15, NECK_TOP - 0.05), (x - 0.27, NECK_TOP + 0.08),
                    (x - 0.08, NECK_TOP + 0.02), (x, NECK_TOP - 0.02), (x + 0.08, NECK_TOP + 0.02),
                    (x + 0.27, NECK_TOP + 0.08), (x + 0.15, NECK_TOP - 0.05), (x + 0.24, VENTER_Y + 0.38)],
                   closed=True, facecolor="#1b5e34", edgecolor="#8ff0a8", lw=2.5, alpha=a, zorder=5)
    dax.add_patch(neck)
    v = Ellipse((x, VENTER_Y), 1.0, 1.05, facecolor="#1b5e34", edgecolor="#8ff0a8", lw=2.5, alpha=a, zorder=5)
    dax.add_patch(v)
    P.glow(v, "#8ff0a8", widths=(12, 6), alpha=0.15 * a)
    dax.plot([x, x], [VENTER_Y + 0.32, NECK_TOP - 0.02], color="#0b2a18", lw=5, alpha=a, zorder=5.5)
    if glow > 0:
        for k in range(5):
            dax.add_patch(Circle((x, VENTER_Y), 0.3 + 0.09 * k, color=GOLD, alpha=0.08 * glow * a, lw=0, zorder=5.6))
    P.sphere(dax, x, VENTER_Y, 0.28, egg_col, alpha=a, zorder=6)


def antheridium(dax, a, burst=0.0, fill=1.0):
    x = AX
    dax.add_patch(Rectangle((x - 0.08, GROUND), 0.16, 0.4, color=MOSS_D, alpha=a, zorder=4))
    sac = Ellipse((x, -0.45), 1.0, 2.05, facecolor="#1b5e34", edgecolor="#ffcf6b", lw=2.5, alpha=a, zorder=5)
    dax.add_patch(sac)
    P.glow(sac, SPERM, widths=(12, 6), alpha=0.15 * a)
    rng = np.random.default_rng(4)
    pts = []
    for yy in np.arange(-1.25, 0.4, 0.2):
        half = 0.42 * math.sqrt(max(0, 1 - ((yy + 0.45) / 1.0) ** 2))
        for xx in np.arange(-half + 0.08, half - 0.04, 0.19):
            pts.append((x + xx + rng.normal(0, 0.015), yy))
    pts = np.array(pts)
    keep = int(len(pts) * fill)
    if keep > 0:
        dax.scatter(pts[:keep, 0], pts[:keep, 1], s=55, color=SPERM, alpha=0.85 * a, linewidths=0, zorder=6)
    if burst > 0:
        for k in range(7):
            th = math.pi / 2 + (k - 3) * 0.32
            r0, r1 = 0.2, 0.2 + 0.35 * burst
            dax.plot([x + r0 * math.cos(th), x + r1 * math.cos(th)], [0.55 + r0 * math.sin(th), 0.55 + r1 * math.sin(th)],
                     color=GOLD, lw=3, alpha=a * (1 - burst * 0.6), zorder=6)


def water_film(dax, level, a, t):
    if a <= 0.01 or level <= GROUND + 0.01:
        return
    xs = np.linspace(-3.2, 3.2, 200)
    top = level + 0.05 * np.sin(xs * 3 + t * 2.5)
    dax.fill_between(xs, GROUND, top, color=WATER, alpha=0.22 * a, lw=0, zorder=3)
    dax.fill_between(xs, GROUND, top, color=WATER, alpha=0.10 * a, lw=0, zorder=9)
    ln = dax.plot(xs, top, color="#8fd3ff", lw=3, alpha=0.8 * a, zorder=9)[0]
    P.glow(ln, CYAN, widths=(14, 8), alpha=0.2 * a)


def ground(dax, a):
    dax.add_patch(FancyBboxPatch((-3.3, GROUND - 0.7), 6.6, 0.7, boxstyle="round,pad=0,rounding_size=0.1",
                                 facecolor="#163d26", edgecolor="#3ddc97", lw=2, alpha=0.9 * a, zorder=4))


def drop(dax, x, y, s, col, a, z=8):
    dax.add_patch(Circle((x, y), 0.32 * s, color=col, alpha=a, lw=0, zorder=z))
    dax.add_patch(Polygon([(x - 0.29 * s, y + 0.12 * s), (x, y + 0.75 * s), (x + 0.29 * s, y + 0.12 * s)],
                          closed=True, color=col, alpha=a, lw=0, zorder=z))
    dax.add_patch(Ellipse((x - 0.1 * s, y + 0.05 * s), 0.1 * s, 0.2 * s, color="white", alpha=0.5 * a, lw=0, zorder=z + 0.1))


def sperm3d(c, a, t):
    """Real 3D close-up of one antherozoid: a coiled body with two long flagella, slowly turning."""
    a3 = P.axes3d(c, elev=18 + 6 * math.sin(t * 0.5), azim=-70 + 22 * (t - c.beat("swim")["start"]), lim=1.25, zoom=1.7)
    u = np.linspace(0, 1, 160)
    x = lerp(-0.35, 0.95, u)
    r = 0.16 * (1 - 0.35 * u)
    th = u * 2.6 * 2 * math.pi
    body = a3.plot(x, r * np.cos(th), r * np.sin(th), color=SPERM, lw=10, alpha=a, solid_capstyle="round", zorder=10)[0]
    P.glow(body, SPERM, widths=(18, 10), alpha=0.25 * a)
    for side in (-1, 1):
        v = np.linspace(0, 1, 120)
        fx = -0.35 - v * 1.55
        fy = side * (0.08 + 0.35 * v)
        fz = 0.22 * v * np.sin(v * 10 - t * 9 + side)
        ln = a3.plot(fx, fy, fz, color="#fff3b0", lw=4, alpha=a, solid_capstyle="round", zorder=11)[0]
        P.glow(ln, CYAN, widths=(12, 6), alpha=0.25 * a)


# ---------------------------------------------------------------- frame
def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("organs", 0.0, 0.15)))
    B = (ease(c.phase("organs", 0.05, 0.22)) * (1 - ease(c.phase("swim", 0.0, 0.12)))
         + ease(c.phase("rain", 0.0, 0.12)) * (1 - ease(c.phase("compare", 0.0, 0.15))))
    S = ease(c.phase("swim", 0.05, 0.2)) * (1 - ease(c.phase("rain", 0.0, 0.12)))
    Cm = ease(c.phase("compare", 0.08, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.1, 0.35))

    # ---- scene A: mosses on land, no water around
    if A > 0.01:
        w = lerp(6.4, 5.6, P.ease_io(c.phase("hook", 0.0, 1.0)))
        dax = c.area(0.0, 0.2, w)
        ground(dax, A)
        for x, h, tip in ((-2.2, 2.0, None), (-1.3, 2.6, "m"), (-0.45, 2.2, None), (0.5, 2.7, None),
                          (1.35, 2.5, "f"), (2.2, 1.9, None)):
            P.shadow(dax, x + 0.08, GROUND - 0.05, 0.7, 0.12, alpha=0.5 * A)
            moss_shoot(dax, x, h, A, t, tip if c.phase("hook", 0.5, 0.7) > 0 else None)
        ha = ease(c.phase("hook", 0.15, 0.4)) * A
        P.label(dax, -1.9, 1.75, "on LAND", GREEN, 30, ha, glow_col=GREEN)
        wa = ease(c.phase("hook", 0.4, 0.65)) * A
        drop(dax, 2.0, 1.15, 0.9, WATER, wa * 0.85)
        P.label(dax, 2.0, 1.55, "?", WHITE, 34, wa)
        ta = ease(c.phase("hook", 0.6, 0.85)) * A
        P.label(dax, -1.3, 1.45, "♂", SPERM, 30, ta, glow_col=SPERM)
        P.label(dax, 1.35, 1.35, "♀", EGG, 30, ta, glow_col=EGG)

    # ---- scene B: magnified sex organs; rain film; antherozoids swim; fertilisation
    if B > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        ground(dax, B)
        rain = c.phase("rain", 0.0, 1.0) if c.at("rain") else 0.0
        level = lerp(GROUND, 1.62, P.ease_io(c.phase("rain", 0.12, 0.45))) if c.at("rain") else GROUND
        if c.at("compare"):
            level = 1.62
        water_film(dax, level, B, t)
        if c.at("rain") and rain < 0.5:          # falling rain streaks
            rng = np.random.default_rng(int(t * 8))
            for _ in range(14):
                x0, y0 = rng.uniform(-3, 3), rng.uniform(level + 0.1, 2.2)
                dax.plot([x0, x0 - 0.05], [y0, y0 - 0.3], color="#8fd3ff", lw=2, alpha=0.7 * B * (1 - rain * 2), zorder=9)
        burst = ease(c.phase("rain", 0.42, 0.55)) if c.at("rain") else 0.0
        out_frac = c.phase("rain", 0.45, 0.95)
        antheridium(dax, B, burst=burst, fill=1 - 0.5 * out_frac)
        fz = ease(c.phase("fuse", 0.25, 0.75)) if c.at("fuse") else 0.0
        zy = ease(c.phase("fuse", 0.7, 0.9)) if c.at("fuse") else 0.0
        archegonium(dax, B, egg_col=(EGG if zy < 0.5 else GOLD), glow=zy)
        # antherozoids swimming to the neck
        if c.at("rain") and out_frac > 0:
            p0, p2 = (AX, 0.62), (RX, NECK_TOP + 0.12)
            for k in range(N_SPERM):
                d = 0.07 * k
                u = max(0.0, min(1.0, (out_frac - d) / 0.55))
                if out_frac <= d:
                    continue
                p1 = (0.0, 1.35 - 0.12 * (k % 4))
                if k == 0 and c.at("fuse"):      # the winner: down the neck to the egg
                    if fz >= 1.0 and zy > 0.3:
                        continue
                    x, y = RX + 0.0, lerp(NECK_TOP + 0.12, VENTER_Y + 0.25, fz)
                    antherozoid(dax, x, y, -math.pi / 2 + 0.25 * math.sin(t * 9), B, t, s=1.5, z=14)
                    continue
                x, y = bez(p0, p1, p2, P.ease_io(u))
                if u >= 1.0:                     # crowd around the neck mouth
                    ang0 = k * 0.7 + t * 1.5
                    x, y = RX - 0.2 + 0.75 * math.cos(ang0) * (0.55 + 0.05 * k), NECK_TOP + 0.1 + 0.1 * math.sin(ang0 * 1.3)
                xb, yb = bez(p0, p1, p2, P.ease_io(max(0, u - 0.03)))
                ang = math.atan2(y - yb, x - xb) if u < 1.0 else math.sin(t * 3 + k)
                y += 0.04 * math.sin(t * 11 + k)
                antherozoid(dax, x, y, ang, B, t)
        # labels
        if c.at("organs") and not c.at("swim"):
            la = ease(c.phase("organs", 0.15, 0.35)) * B
            lb = ease(c.phase("organs", 0.45, 0.65)) * B
            P.label(dax, AX, 1.25, "♂ antheridium", SPERM, 28, la, glow_col=SPERM)
            P.label(dax, AX, -2.08, "male gametes", WHITE, 22, la)
            P.label(dax, RX, 1.6, "♀ archegonium", EGG, 28, lb, glow_col=EGG)
            P.label(dax, RX + 0.88, VENTER_Y + 0.05, "egg", EGG, 24, lb)
            P.label(dax, RX, -2.08, "flask-shaped", WHITE, 22, lb)
            P.label(dax, 0, 2.05, "magnified", LTGREY, 20, la * 0.8)
        if c.at("rain") and not c.at("fuse"):
            ra = ease(c.phase("rain", 0.15, 0.35)) * B
            P.label(dax, 0, -2.08, "film of rain / dew", "#8fd3ff", 26, ra, glow_col=CYAN)
            P.label(dax, 0, 2.0, "they SWIM →", SPERM, 28, ease(c.phase("rain", 0.55, 0.75)) * B, glow_col=SPERM)
        if c.at("fuse") and not c.at("compare"):
            P.label(dax, RX - 1.25, -0.2, "neck", "#8ff0a8", 22, ease(c.phase("fuse", 0.05, 0.25)) * B)
            P.label(dax, -0.8, 2.0, "n  +  n", WHITE, 30, ease(c.phase("fuse", 0.2, 0.45)) * B)
            P.label(dax, RX - 0.2, -2.08, "zygote (2n)", GOLD, 30, zy * B, glow_col=GOLD)

    # ---- scene S: 3D close-up of an antherozoid
    if S > 0.01:
        sperm3d(c, S, t)
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.95, "antherozoid", SPERM, 32, S * ease(c.phase("swim", 0.08, 0.3)), glow_col=SPERM)
        P.label(dax, 0, -1.4, "2 flagella", CYAN, 28, S * ease(c.phase("swim", 0.25, 0.45)), glow_col=CYAN)
        P.label(dax, 0, -2.05, "no wings · no wind → must SWIM", WHITE, 26, S * ease(c.phase("swim", 0.55, 0.75)))

    # ---- scene C: who needs water?
    if Cm > 0.01:
        dax = c.area(0.0, 0.0, 6.4)
        cards = (("Bryophytes", "mosses", True), ("Pteridophytes", "ferns", True), ("Seed plants", "pollen tube", False))
        for k, (name, sub, wet) in enumerate(cards):
            x = -2.1 + 2.1 * k
            ca = ease(c.phase("compare", 0.1 + 0.22 * k, 0.28 + 0.22 * k)) * Cm
            if ca <= 0.01:
                continue
            col = CYAN if wet else GOLD
            P.shadow(dax, x + 0.05, -2.0, 1.7, 0.2, alpha=0.5 * ca)
            box = FancyBboxPatch((x - 0.98, -1.85), 1.96, 3.75, boxstyle="round,pad=0,rounding_size=0.15",
                                 facecolor="#0e1a33", edgecolor=col, lw=2.5, alpha=0.88 * ca, zorder=5)
            dax.add_patch(box)
            P.label(dax, x, 1.45, name, WHITE, 25, ca)
            P.label(dax, x, 1.0, sub, LTGREY, 22, ca)
            if wet:
                drop(dax, x, -0.35, 1.25, WATER, ca * 0.9)
                antherozoid(dax, x + 0.1, -0.25, 0.3, ca, t, s=1.3, z=10)
                P.label(dax, x, -1.4, "needs water", CYAN, 24, ca)
            else:
                P.sphere(dax, x, 0.25, 0.3, GOLD, alpha=ca, zorder=8)
                yy = np.linspace(0.0, -0.95, 30)
                tube = dax.plot(x + 0.08 * np.sin(yy * 6), yy, color=GOLD, lw=6, alpha=ca, zorder=7,
                                solid_capstyle="round")[0]
                P.glow(tube, GOLD, widths=(14, 8), alpha=0.22 * ca)
                P.label(dax, x, -1.4, "no water", GOLD, 24, ca, glow_col=GOLD)

    # ---- scene D: the rule
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        drop(dax, -1.9, 0.75, 1.0, WATER, D * 0.5)
        dax.plot([-2.35, -1.45], [0.55, 1.55], color=PINK, lw=7, alpha=D, zorder=9, solid_capstyle="round")
        P.label(dax, 0.65, 1.15, "no water", PINK, 40, D, glow_col=PINK)
        P.label(dax, 0, 0.1, "no swimming → no fertilisation", WHITE, 28, ease(c.phase("math", 0.25, 0.45)))
        P.label(dax, 0, -1.2, "'amphibians of the\nplant kingdom'", GREEN, 34, ease(c.phase("math", 0.5, 0.7)),
                glow_col=GREEN)

    c.steps([("swimming male gametes", 0.0, WHITE),
             ("no water → no fertilisation", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "मॉस को निषेचन के लिए पानी क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("मॉस ज़मीन पर उगते हैं, फिर भी पानी के बिना निषेचन नहीं कर पाते। क्यों?",
                    "मॉस ज़मीन पर रहते हैं… फिर भी पानी के बिना निषेचन नहीं। क्यों?"),
        "organs":  ("मॉस में पुंधानी नर युग्मक बनाती है, और फ्लास्क जैसी स्त्रीधानी में एक अंड होता है।",
                    "♂ पुंधानी → नर युग्मक  ·  ♀ स्त्रीधानी (फ्लास्क) → 1 अंड"),
        "swim":    ("इसके नर युग्मक, यानी पुमणु, में दो कशाभ होते हैं। इन्हें तैरना पड़ता है।",
                    "पुमणु द्विकशाभिक हैं → अंड तक तैरना ज़रूरी"),
        "rain":    ("बारिश या ओस से पानी की पतली परत बनती है। पुमणु उसमें तैरकर स्त्रीधानी तक पहुँचते हैं।",
                    "बारिश / ओस की पानी की परत = स्त्रीधानी तक तैरने का रास्ता"),
        "fuse":    ("एक पुमणु ग्रीवा से नीचे जाकर अंड से मिलता है, और द्विगुणित युग्मनज बनता है।",
                    "पुमणु (n) + अंड (n) → युग्मनज (2n)"),
        "compare": ("फ़र्न को भी पानी चाहिए। बीज वाले पौधों में पराग नलिका नर युग्मकों को पहुँचाती है।",
                    "फ़र्न को भी पानी चाहिए · बीजीय पौधे: पराग नलिका, पानी नहीं"),
        "math":    ("पानी नहीं, तो निषेचन नहीं। इसीलिए ब्रायोफाइटा पादप जगत के उभयचर कहलाते हैं।",
                    "पानी नहीं → निषेचन नहीं → 'पादप जगत के उभयचर'"),
        "end":     ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🌿 NEET WHY? (हिंदी) — ब्रायोफाइटा (मॉस) को निषेचन के लिए पानी क्यों चाहिए?

1️⃣ पुंधानी (♂) द्विकशाभिक पुमणु बनाती है · स्त्रीधानी (♀, फ्लास्क जैसी) में एक अंड होता है
2️⃣ पुमणु को हवा नहीं ले जा सकती — उन्हें तैरना पड़ता है
3️⃣ वे पानी (बारिश / ओस की परत) में छोड़े जाते हैं और तैरकर स्त्रीधानी तक पहुँचते हैं
4️⃣ एक पुमणु ग्रीवा से होकर अंड से संलयन करता है → युग्मनज (2n)

➡️ पानी नहीं → निषेचन नहीं → ब्रायोफाइटा = "पादप जगत के उभयचर"

🌱 टेरिडोफाइटा को भी पानी चाहिए · अनावृतबीजी व आवृतबीजी: पराग नलिका नर युग्मक पहुँचाती है — पानी की ज़रूरत नहीं

वनस्पति जगत — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #PlantKingdom #Biology""",
}
