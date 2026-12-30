"""JEE WHY? — Why do parallel lines have equal slopes?  (Straight Lines)"""
import math

import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY, DRAW_BOX
import premium as P

EXAM = "JEE"
COMP_ID = 233
TITLE = "Why do PARALLEL lines have equal slopes?"
TAGS = "JEE Maths · Straight Lines"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",   "Parallel lines never meet. Why must their slopes be exactly equal?",
               "Parallel lines never meet… so why must their SLOPES be exactly equal?", 4.6),
    ("slope",  "Slope is rise over run. Run two, rise one point five.",
               "Slope m = rise ÷ run = 1.5 ÷ 2 = 0.75", 4.6),
    ("angle",  "And rise over run is tan theta, the angle with the x axis.",
               "m = tan θ,  θ = angle with the +x-axis (here θ ≈ 36.9°)", 4.8),
    ("cut",    "The x axis cuts both lines. Corresponding angles are equal.",
               "x-axis = transversal → corresponding angles equal: θ₁ = θ₂", 4.4),
    ("equal",  "Equal angles, equal tangents. So m one equals m two.",
               "θ₁ = θ₂  →  tan θ₁ = tan θ₂  →  m₁ = m₂ = 0.75", 4.0),
    ("slide",  "Slide one line onto the other: same run, same rise.",
               "Slide L₁ onto L₂: same run 2 → same rise 1.5", 4.4),
    ("tilt",   "Tilt one line slightly, and they meet, near x equals nine point seven.",
               "Make m₂ = 1 ≠ 0.75 → the lines MEET at (9.73, 8.4)", 5.6),
    ("math",   "So non vertical lines are parallel exactly when m one equals m two.",
               "Non-vertical lines:  L₁ ∥ L₂  ⇔  m₁ = m₂", 4.6),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
END_Y = 0.228                                 # under the step lines, clear of the picture
CAPTION = """🎯 JEE WHY? — Why do PARALLEL lines always have EQUAL slopes?

📈 Slope m = rise ÷ run. Run 2, rise 1.5 → m = 0.75
📐 Rise ÷ run = tan θ, where θ is the angle with the +x-axis (here θ ≈ 36.9°)

✂️ The x-axis is a transversal to both lines → corresponding angles are equal: θ₁ = θ₂
✅ Equal angles → equal tangents → m₁ = m₂
↔️ Slide one line onto the other: same run, same rise — slope is the line's direction.

❌ Change one slope even slightly (m₂ = 1) and the lines MEET — here at (9.73, 8.4).

📐 JEE use: non-vertical L₁ ∥ L₂ ⇔ m₁ = m₂ (perpendicular: m₁m₂ = −1).
Distance between y = mx + c₁ and y = mx + c₂ is |c₁ − c₂| / √(1 + m²).
⚠️ Two vertical lines are parallel too — their slopes are undefined, not equal numbers.

Straight Lines — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #StraightLines #CoordinateGeometry #Maths #JEE2027"""

# ---------------------------------------------------------------- numbers (computed, not typed)
M, C1, C2 = 0.75, 1.1, -1.0                  # L1: y = 0.75x + 1.1   L2: y = 0.75x − 1
X1, X2 = -C1 / M, -C2 / M                    # where each line cuts the x-axis
TH = math.degrees(math.atan(M))
RUN = 2.0
RISE = M * RUN
M2T = 1.0                                     # the tilted slope
MX = (C1 + M2T * X2) / (M2T - M)              # meeting point of L1 and the tilted L2
MY = M * MX + C1
assert abs(RISE - 1.5) < 1e-12 and round(TH, 1) == 36.9
assert round(MX, 2) == 9.73 and abs(MY - 8.4) < 1e-9 and abs(M2T * (MX - X2) - MY) < 1e-9

TALL = [0.0, 0.335, 1.0, 0.495]               # drawing box above the read-out card
L1C, L2C, ANG = CYAN, PINK, GOLD


def box_now(c):
    f = P.ease_io(c.phase("math", 0.0, 0.3))
    return [lerp(a, b, f) for a, b in zip(TALL, DRAW_BOX)], f


def slope2(c):
    m = lerp(M, M2T, P.ease_io(c.phase("tilt", 0.05, 0.35)))
    return lerp(m, M, P.ease_io(c.phase("math", 0.0, 0.3)))


def camera(c):
    """(cx, cy, width): a slow drift, a big pull-back to find the meeting point, then home."""
    cx, cy, w = 0.35, 0.55, 7.2
    d = P.ease_io(c.phase("slope", 0.0, 1.0)) * 0.4 + P.ease_io(c.phase("slide", 0.0, 1.0)) * 0.2
    cx, w = cx + 0.1 * d, w - d
    z = P.ease_io(c.phase("tilt", 0.3, 0.7))
    cx, cy, w = lerp(cx, 4.5, z), lerp(cy, 3.4, z), lerp(w, 17.0, z)
    h = P.ease_io(c.phase("math", 0.0, 0.3))
    return lerp(cx, 0.35, h), lerp(cy, 0.6, h), lerp(w, 7.0, h)


def gline(dax, xs, ys, col, a, lw=4.5, z=6, ls="-", glow=True):
    if a <= 0.01:
        return
    ln = dax.plot(xs, ys, color=col, lw=lw, alpha=min(1, a), zorder=z, ls=ls, solid_capstyle="round")[0]
    if glow:
        P.glow(ln, col, widths=(16, 9), alpha=0.22)
    return ln


def triangle(dax, x0, y0, a, k, labels=True, z=8):
    """Rise/run triangle starting at (x0, y0) on a line of slope M."""
    if a <= 0.01:
        return
    dax.add_patch(Polygon([(x0, y0), (x0 + RUN, y0), (x0 + RUN, y0 + RISE)], closed=True, facecolor=GOLD,
                          edgecolor="none", alpha=0.13 * a, zorder=z - 1))
    gline(dax, [x0, x0 + RUN], [y0, y0], WHITE, a, lw=5, z=z)
    gline(dax, [x0 + RUN, x0 + RUN], [y0, y0 + RISE], GOLD, a, lw=6, z=z)
    if labels:
        P.label(dax, x0 + RUN / 2, y0 - 0.3 * k, "run 2", WHITE, 22, a)
        P.label(dax, x0 + RUN + 0.62 * k, y0 + RISE / 2, "rise\n1.5", GOLD, 22, a)


def angle_mark(dax, x, a, k, name, col=ANG):
    if a <= 0.01:
        return
    r = 0.62 * k
    arc = dax.add_patch(Arc((x, 0), 2 * r, 2 * r, theta1=0, theta2=TH * ease(min(1, a * 1.2)), color=col, lw=4,
                            alpha=a, zorder=9))
    P.glow(arc, col, widths=(12, 6), alpha=0.25)
    mid = math.radians(TH / 2)
    P.label(dax, x + (r + 0.32 * k) * math.cos(mid), (r + 0.32 * k) * math.sin(mid), name, col, 24, a, glow_col=col)


def readout(c, s, a, col=GOLD, size=34):
    if a <= 0.01:
        return
    P.card(c, 0.5, 0.268, 0.88, 0.072, color=col, alpha=a)
    c.text(0.5, 0.268, s, size=size, color=col, alpha=a)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2))
    if A <= 0.01:
        return
    box, bf = box_now(c)
    cx, cy, w = camera(c)
    dax = c.area(cx, cy, w, box=box)
    k = w / 7.0                                         # keeps marks the same size on screen while zooming
    hh = w * box[3] * 1920 / (box[2] * 1080) / 2
    xl, xr, yb, yt = cx - w / 2, cx + w / 2, cy - hh, cy + hh

    # grid + axes
    step = 1 if w < 10 else 2
    for gx in np.arange(math.ceil(xl / step) * step, xr, step):
        dax.plot([gx, gx], [yb, yt], color="#8fb3ff", lw=1, alpha=0.07 * A, zorder=2)
    for gy in np.arange(math.ceil(yb / step) * step, yt, step):
        dax.plot([xl, xr], [gy, gy], color="#8fb3ff", lw=1, alpha=0.07 * A, zorder=2)
    xa = dax.plot([xl, xr], [0, 0], color=LTGREY, lw=2, alpha=0.55 * A, zorder=3)[0]
    dax.plot([0, 0], [yb, yt], color=LTGREY, lw=2, alpha=0.55 * A, zorder=3)
    P.sphere(dax, 0, 0, 0.06 * k, WHITE, alpha=A, zorder=10)
    if not c.at("tilt") or c.at("math"):
        P.label(dax, xr - 0.25 * k, -0.3 * k, "x", LTGREY, 22, A * 0.9)
        P.label(dax, 0.25 * k, yt - 0.3 * k, "y", LTGREY, 22, A * 0.9)

    # the x-axis lights up as the transversal
    cut = ease(c.phase("cut", 0.0, 0.3)) * (1 - ease(c.phase("slide", 0.0, 0.25)))
    if cut > 0.01:
        gline(dax, [xl, xr], [0, 0], GOLD, cut * 0.9, lw=4, z=4)
        P.label(dax, xl + 1.55 * k, -0.42 * k, "transversal", GOLD, 21, cut)

    # the two lines (draw in from the left during the hook)
    grow = P.ease_io(c.phase("hook", 0.0, 0.45))
    m2 = slope2(c)
    xe = lerp(xl, xr, grow)
    xs = np.array([xl, xe])
    gline(dax, xs, M * xs + C1, L1C, A, lw=5.5, z=6)
    gline(dax, xs, m2 * (xs - X2), L2C, A, lw=5.5, z=6)
    if grow > 0.95 and (not c.at("tilt") or c.at("math")):
        la = A * (1 - ease(c.phase("tilt", 0.0, 0.2))) if not c.at("math") else ease(c.phase("math", 0.3, 0.5))
        P.label(dax, 0.7, M * 0.7 + C1 + 0.75, "L₁", L1C, 26, la, glow_col=L1C)
        P.label(dax, 3.3, M * 3.3 + C2 - 0.45, "L₂", L2C, 26, la, glow_col=L2C)

    # hook: two balls race along the lines side by side, never closer, never apart
    if not c.at("slope"):
        ra = ease(c.phase("hook", 0.35, 0.55)) * (1 - ease(c.phase("hook", 0.9, 1.0)))
        u = lerp(-2.6, 2.6, P.ease_io(c.phase("hook", 0.35, 0.95)))
        for (x0, y0, col) in ((u, M * u + C1, L1C), (u + 1.5, M * (u + 1.5) + C2, L2C)):
            P.shadow(dax, x0, y0 - 0.12, 0.32, 0.08, alpha=0.5 * ra)
            P.sphere(dax, x0, y0, 0.14, col, alpha=ra, zorder=11)
        P.label(dax, -1.6, 2.7, "never meet", WHITE, 26, ra)

    # slope: rise / run triangle on L1
    tA = ease(c.phase("slope", 0.1, 0.4)) * (1 - ease(c.phase("angle", 0.6, 0.9)))
    tx0 = 0.3
    triangle(dax, tx0, M * tx0 + C1, tA, k)

    # angle with the x-axis at L1 (θ₁), then at L2 (θ₂)
    a1 = ease(c.phase("angle", 0.15, 0.45)) * (1 - ease(c.phase("slide", 0.0, 0.15)))
    a2 = ease(c.phase("cut", 0.35, 0.65)) * (1 - ease(c.phase("slide", 0.0, 0.15)))
    angle_mark(dax, X1, a1, k, "θ" if not c.at("cut") else "θ₁")
    angle_mark(dax, X2, a2, k, "θ₂")
    for x0, a in ((X1, a1), (X2, a2)):
        P.sphere(dax, x0, 0, 0.09, GOLD, alpha=a, zorder=11)

    # slide: the triangle on L1 glides down onto L2 and fits exactly
    if c.at("slide") and not c.at("math"):
        s = P.ease_io(c.phase("slide", 0.15, 0.65))
        sa = ease(c.phase("slide", 0.0, 0.15)) * (1 - ease(c.phase("tilt", 0.0, 0.15)))
        sx0 = 0.3
        y_top = M * sx0 + C1
        y_bot = M * sx0 + C2
        triangle(dax, sx0, y_top, sa * 0.35, k, labels=False, z=7)
        triangle(dax, sx0, lerp(y_top, y_bot, s), sa, k, labels=s > 0.98, z=8)
        if s > 0.02:
            ar = FancyArrowPatch((sx0 + RUN + 0.4, y_top + RISE), (sx0 + RUN + 0.4, lerp(y_top, y_bot, s) + RISE),
                                 arrowstyle="-|>,head_length=0.5,head_width=0.3", mutation_scale=24,
                                 color=WHITE, lw=3, alpha=sa * (1 - ease(c.phase("slide", 0.7, 0.9))), zorder=9)
            dax.add_patch(ar)

    # tilt: L2 turns to m = 1, the camera pulls back and finds where they meet
    if c.at("tilt") and not c.at("math"):
        ma = ease(c.phase("tilt", 0.55, 0.75))
        if ma > 0.01:
            for g in range(5):
                dax.add_patch(Circle((MX, MY), (0.35 + 0.18 * g) * k, color=GOLD, alpha=0.07 * ma, lw=0, zorder=10))
            P.sphere(dax, MX, MY, 0.24 * k, GOLD, alpha=ma, zorder=12)
            P.label(dax, MX - 2.4 * k, MY + 0.75 * k, f"meet at ({MX:.2f}, {MY:.1f})", GOLD, 26, ma, glow_col=GOLD)
        P.sphere(dax, X2, 0, 0.12 * k, PINK, alpha=ease(c.phase("tilt", 0.0, 0.1)) * (1 - ma), zorder=11)

    # math: final picture with the two equations
    if c.at("math"):
        ea = ease(c.phase("math", 0.35, 0.6))
        P.label(dax, -1.45, 2.55, "y = 0.75x + 1.1", L1C, 24, ea, glow_col=L1C)
        P.label(dax, 2.35, -1.45, "y = 0.75x − 1", L2C, 24, ea, glow_col=L2C)

    # read-out card under the picture (fades away when the step lines take over)
    out = 1 - bf
    cur = c.cur["name"]
    if cur == "hook":
        readout(c, "same slope… why?", ease(c.phase("hook", 0.5, 0.7)) * out, WHITE)
    elif cur == "slope":
        readout(c, "m = rise ÷ run = 1.5 ÷ 2 = 0.75", ease(c.phase("slope", 0.4, 0.6)) * out)
    elif cur == "angle":
        readout(c, f"m = tan θ = tan {TH:.1f}° = {M:.2f}", ease(c.phase("angle", 0.4, 0.6)) * out)
    elif cur == "cut":
        readout(c, "corresponding angles:  θ₁ = θ₂", ease(c.phase("cut", 0.5, 0.7)) * out)
    elif cur == "equal":
        readout(c, "tan θ₁ = tan θ₂  →  m₁ = m₂ = 0.75", ease(c.phase("equal", 0.1, 0.3)) * out, GREEN)
    elif cur == "slide":
        readout(c, "same run → same rise → same slope", ease(c.phase("slide", 0.6, 0.8)) * out)
    elif cur == "tilt":
        readout(c, f"m₂ = {m2:.2f} ≠ 0.75  →  they meet!" if m2 > M + 0.01 else "tilt L₂ a little…",
                ease(c.phase("tilt", 0.0, 0.15)) * out, PINK)

    c.steps([("same direction  →  θ₁ = θ₂", 0.0, WHITE),
             ("L₁ ∥ L₂  ⇔  m₁ = m₂", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "समांतर रेखाओं की ढाल समान क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":   ("दो समांतर रेखाएँ कभी नहीं मिलतीं। पर उनकी ढाल बिल्कुल बराबर ही क्यों होती है?",
                   "समांतर रेखाएँ कभी नहीं मिलतीं… तो उनकी ढाल बिल्कुल बराबर क्यों?"),
        "slope":  ("ढाल यानी ऊँचाई में बदलाव बटा आधार में बदलाव। आधार दो, ऊँचाई डेढ़।",
                   "ढाल m = ऊँचाई ÷ आधार = 1.5 ÷ 2 = 0.75"),
        "angle":  ("यही अनुपात टैन थीटा है, जहाँ थीटा रेखा का एक्स अक्ष से बना कोण है।",
                   "m = tan θ,  θ = धन x-अक्ष से कोण (यहाँ θ ≈ 36.9°)"),
        "cut":    ("एक्स अक्ष दोनों रेखाओं को काटता है, इसलिए संगत कोण बराबर होते हैं।",
                   "x-अक्ष = तिर्यक रेखा → संगत कोण बराबर: θ₁ = θ₂"),
        "equal":  ("कोण बराबर तो टैन भी बराबर। यानी एम वन बराबर एम टू।",
                   "θ₁ = θ₂  →  tan θ₁ = tan θ₂  →  m₁ = m₂ = 0.75"),
        "slide":  ("एक रेखा को खिसकाकर दूसरी पर रखो। उतने ही आधार पर उतनी ही ऊँचाई।",
                   "L₁ को L₂ पर खिसकाओ: वही आधार 2 → वही ऊँचाई 1.5"),
        "tilt":   ("अब एक रेखा को ज़रा सा झुका दो। रेखाएँ मिल जाती हैं, यहाँ एक्स लगभग पौने दस पर।",
                   "m₂ = 1 ≠ 0.75 → रेखाएँ (9.73, 8.4) पर मिलती हैं"),
        "math":   ("इसलिए दो अऊर्ध्वाधर रेखाएँ तभी समांतर हैं जब एम वन बराबर एम टू हो।",
                   "अऊर्ध्वाधर रेखाएँ:  L₁ ∥ L₂  ⇔  m₁ = m₂"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — समांतर रेखाओं की ढाल हमेशा बराबर क्यों होती है?

📈 ढाल m = ऊँचाई में बदलाव ÷ आधार में बदलाव। आधार 2, ऊँचाई 1.5 → m = 0.75
📐 यही अनुपात tan θ है, जहाँ θ धन x-अक्ष से बना कोण है (यहाँ θ ≈ 36.9°)

✂️ x-अक्ष दोनों रेखाओं की तिर्यक रेखा है → संगत कोण बराबर: θ₁ = θ₂
✅ कोण बराबर → tan बराबर → m₁ = m₂
↔️ एक रेखा को खिसकाकर दूसरी पर रखो: वही आधार, वही ऊँचाई — ढाल रेखा की दिशा है।

❌ एक ढाल ज़रा भी बदलो (m₂ = 1) तो रेखाएँ मिल जाती हैं — यहाँ (9.73, 8.4) पर।

📐 JEE में: अऊर्ध्वाधर L₁ ∥ L₂ ⇔ m₁ = m₂ (लंब: m₁m₂ = −1)।
y = mx + c₁ और y = mx + c₂ के बीच की दूरी = |c₁ − c₂| / √(1 + m²)
⚠️ दो ऊर्ध्वाधर रेखाएँ भी समांतर हैं — उनकी ढाल अपरिभाषित है।

सरल रेखाएँ — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #StraightLines #Maths #JEE2027""",
}
