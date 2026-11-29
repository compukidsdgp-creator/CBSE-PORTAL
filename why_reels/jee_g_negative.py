"""JEE WHY? — Why is g taken negative when we choose upward as positive?  (Kinematics · sign convention)"""
import math

import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Ellipse
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 133
G_ACC = 9.8                      # m/s²
U0 = 19.6                        # launch speed, m/s (chosen so the numbers come out clean)
T_TOP = U0 / G_ACC               # 2.0 s
H_MAX = U0 ** 2 / (2 * G_ACC)    # 19.6 m
T_LAND = 2 * T_TOP               # 4.0 s

TITLE = "Why is g NEGATIVE when UP is positive?"
TAGS = "JEE Physics · Kinematics"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",  "Throw a ball up. Why is its acceleration written as minus nine point eight?",
              "Ball thrown UP… so why do we write a = −9.8 m/s²?", 4.4),
    ("axis",  "First, choose a positive direction. Here, up is positive.",
              "Step 1: CHOOSE a positive direction. Here: UP = +", 3.6),
    ("gdown", "Gravity always pulls down, against our positive axis. So g gets a minus sign.",
              "g always points DOWN → opposite to + axis → a = −g = −9.8 m/s²", 4.8),
    ("rise",  "Going up, velocity is positive, but it drops by nine point eight every second.",
              "Going up: v is (+) but drops by 9.8 m/s every second", 5.2),
    ("fall",  "At the top, velocity is zero, yet acceleration stays minus g. Then velocity turns negative.",
              "Top: v = 0 but a = −9.8 still!  Coming down: v is (−) and growing", 5.6),
    ("flip",  "Call down positive instead: g becomes plus nine point eight. Same motion, different sign.",
              "Choose DOWN = + → a = +9.8, u = −19.6. Same motion — only the sign changes", 6.0),
    ("math",  "With up positive, v equals u minus g t. The graph's slope is minus g.",
              "v = u − gt → slope of v–t graph = −g;  v = 0 at t = u/g = 2 s", 5.4),
    ("end",   "Follow C B S E Mock for more J E E why videos.",
              "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is g taken NEGATIVE for a ball thrown upward?

📏 Step 1: choose a positive direction. Take UP = +.
⬇️ Gravity always points DOWN → opposite to +  → a = −g = −9.8 m/s²

🟢 Going up: v is positive but drops by 9.8 m/s every second
🔝 At the top: v = 0, but a is STILL −9.8 m/s² (not zero!)
🔻 Coming down: v is negative and growing — same a = −g throughout

🔄 Choose DOWN = + instead → a = +9.8, u = −19.6. Same motion, only signs change.

📐 v = u − gt → slope of the v–t graph = −g
u = 19.6 m/s → top at t = u/g = 2 s, H = u²/2g = 19.6 m

Kinematics (motion in a straight line) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Kinematics #SignConvention #Physics #JEE2027"""

BALL = "#ff9f43"
GROUND_Y, TOP_Y = -2.2, 1.85          # scene y of the launch point and of H_MAX
SC = (TOP_Y - GROUND_Y) / H_MAX        # scene units per metre
SCENE_BOX = [0.0, 0.255, 1.0, 0.575]    # taller than the default: the step lines only appear in "math"
BX = -0.25                              # the ball's vertical line
AX_X = -2.25                           # the coordinate axis
V_SC = 1.35 / U0                       # arrow length per m/s
A_LEN = 0.95                           # the constant acceleration arrow


def y_of(tau):
    return U0 * tau - 0.5 * G_ACC * tau ** 2


def v_of(tau):
    return U0 - G_ACC * tau


def arrow(dax, x0, y0, x1, y1, col, a, lw=5, z=11, ms=26):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.04:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.38", mutation_scale=ms,
                         color=col, lw=lw, alpha=min(1, a), zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.25)


def ground(dax, a):
    dax.add_patch(Ellipse((BX, GROUND_Y - 0.28), 3.4, 0.42, facecolor="#1b2d52", edgecolor="#4da3ff", lw=1.5,
                          alpha=0.75 * a, zorder=3))
    dax.add_patch(Ellipse((BX, GROUND_Y - 0.26), 2.6, 0.26, facecolor="#24406f", edgecolor="none",
                          alpha=0.55 * a, zorder=3.1))


def ball(dax, tau, a, ghosts=True, upto=None):
    """The ball at flight time tau with a soft shadow; strobe ghosts every 0.5 s already travelled."""
    h = y_of(tau)
    y = GROUND_Y + h * SC
    if ghosts:
        for k in np.arange(0.5, min(tau, upto if upto else tau) - 0.05, 0.5):
            gy = GROUND_Y + y_of(k) * SC
            P.sphere(dax, BX, gy, 0.2, "#ffc58a", alpha=0.28 * a, zorder=5)
    s = 1 - 0.55 * h / H_MAX
    P.shadow(dax, BX, GROUND_Y - 0.26, 0.75 * s, 0.14 * s, alpha=0.8 * a, zorder=3.2)
    P.sphere(dax, BX, y, 0.27, BALL, alpha=a, zorder=8)
    return y


def axis(dax, a, flip=0.0):
    """The +y axis: points up, and swings round to point down as flip goes 0 → 1."""
    if a <= 0.01:
        return
    ang = math.pi / 2 + math.pi * ease(flip)              # direction of '+'
    L = (TOP_Y - GROUND_Y) / 2
    cy = (GROUND_Y + TOP_Y) / 2
    dx, dy = math.cos(ang) * L, math.sin(ang) * L
    ln = dax.plot([AX_X - dx, AX_X], [cy - dy, cy], color=WHITE, lw=3, alpha=0.8 * a, zorder=6)[0]
    arrow(dax, AX_X, cy, AX_X + dx, cy + dy, WHITE, a, lw=3.5, ms=28)
    col = CYAN if flip < 0.5 else GOLD
    P.label(dax, AX_X + 0.42, cy + dy * 1.05, "+", col, 34, a, glow_col=col)
    P.label(dax, AX_X + 0.42, cy - dy * 0.95, "−", LTGREY, 30, a * 0.85)
    la = a * min(1.0, abs(flip - 0.5) * 4)                # label fades out while the axis swings
    P.label(dax, AX_X, cy - dy - 0.32 * (1 if dy > 0 else -1), "UP = +" if flip < 0.5 else "DOWN = +", col, 22, la)
    return ln


def readout(dax, x, y, s, col, a, size=24):
    P.label(dax, x, y, s, col, size, a, ha="left", glow_col=col)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.12, 0.4))

    # slow camera: a gentle push-in that follows the ball a little
    zoom = lerp(5.95, 5.6, ease(c.phase("axis", 0.0, 1.0))) if not c.at("flip") else lerp(5.6, 5.8, ease(c.phase("flip", 0, 1)))

    if A > 0.01:
        # flight time tau for each beat
        if c.at("flip"):
            tau = T_LAND * c.phase("flip", 0.15, 0.95)
        elif c.at("fall"):
            tau = T_TOP + (T_LAND - T_TOP) * ease(c.phase("fall", 0.45, 0.97)) if c.phase("fall") > 0.45 else T_TOP
        elif c.at("rise"):
            tau = T_TOP * c.phase("rise", 0.05, 0.85)
        elif c.at("axis"):
            tau = 0.0
        else:
            tau = T_LAND * 0.5 * ease(c.phase("hook", 0.15, 0.75))   # hook: up to the top

        bx_y = GROUND_Y + y_of(tau) * SC
        cy = 0.1 * bx_y
        dax = c.area(0.05, cy, zoom, box=SCENE_BOX)
        ground(dax, A)

        flip = ease(c.phase("flip", 0.0, 0.18)) if c.at("flip") else 0.0
        axa = ease(c.phase("axis", 0.1, 0.4)) * A if c.at("axis") else 0.0
        axis(dax, axa, flip)

        y = ball(dax, tau, A, ghosts=c.at("rise"))
        sgn = -1 if flip > 0.5 else 1                     # sign of the chosen + direction (up = +1)

        # hook: the puzzle
        if c.at("hook") and not c.at("axis"):
            arrow(dax, BX + 0.45, y - 0.1, BX + 0.45, y + 0.75 * max(0.15, v_of(tau) / U0), GREEN,
                  A * ease(c.phase("hook", 0.1, 0.3)))
            P.label(dax, 1.55, 1.0, "moving UP…", GREEN, 30, A * ease(c.phase("hook", 0.15, 0.35)))
            P.label(dax, 1.55, 0.2, "a = −9.8 ?", GOLD, 40, A * ease(c.phase("hook", 0.4, 0.65)), glow_col=GOLD)

        # gravity arrow: always down, constant
        ga = ease(c.phase("gdown", 0.1, 0.35)) * A if c.at("gdown") else 0.0
        if ga > 0:
            arrow(dax, BX - 0.45, y + 0.2, BX - 0.45, y + 0.2 - A_LEN, PINK, ga)
            P.label(dax, BX - 0.9, y - 0.25, "g", PINK, 32, ga, glow_col=PINK)
        if c.at("gdown") and not c.at("rise"):
            P.label(dax, 1.45, 0.9, "g ↓   but   + ↑", WHITE, 30, ease(c.phase("gdown", 0.3, 0.55)) * A)
            P.label(dax, 1.45, 0.1, "a = −9.8 m/s²", PINK, 34, ease(c.phase("gdown", 0.5, 0.75)) * A, glow_col=PINK)

        # velocity arrow + live readouts
        if c.at("rise"):
            v = v_of(tau)
            vs = v * sgn
            vcol = GREEN if vs > 0.05 else (GOLD if abs(vs) <= 0.05 else CYAN)
            arrow(dax, BX + 0.45, y, BX + 0.45, y + v * V_SC, vcol, A)
            P.label(dax, BX + 0.8, y + v * V_SC * 0.5, "v", vcol, 30, A * (1 if abs(v) > 2 else 0))
            asgn = -G_ACC * sgn
            vtxt = "v = 0" if abs(vs) < 0.05 else f"v = {vs:+.1f} m/s"
            readout(dax, 0.95, 1.6, f"t = {tau:.1f} s", LTGREY, A, 24)
            readout(dax, 0.95, 1.0, vtxt, vcol, A, 28)
            readout(dax, 0.95, 0.4, f"a = {asgn:+.1f} m/s²", PINK if sgn > 0 else GOLD, A, 28)
            if c.at("fall") and not c.at("flip"):
                top = ease(c.phase("fall", 0.0, 0.15)) * (1 - ease(c.phase("fall", 0.45, 0.6)))
                P.label(dax, BX, TOP_Y + 0.62, "top: v = 0, a ≠ 0 !", GOLD, 28, top * A, glow_col=GOLD)
            if c.at("flip"):
                P.label(dax, 1.7, -0.3, f"u = {U0 * sgn:+.1f} m/s", GREEN if sgn > 0 else CYAN, 28,
                        ease(c.phase("flip", 0.1, 0.3)) * A, ha="center")
                P.label(dax, 1.7, -1.0, "same motion!", WHITE, 30, ease(c.phase("flip", 0.4, 0.6)) * A)

    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        # v–t graph: t from 0 to 4 s → x from -2.0 to 2.2 ; v from -19.6..19.6 → y from -1.55..1.55
        X0, XW, YH = -2.0, 4.2, 1.5
        tx = lambda tt: X0 + XW * tt / T_LAND
        vy = lambda vv: YH * vv / U0
        arrow(dax, X0, 0, X0 + XW + 0.35, 0, WHITE, D * 0.8, lw=2.5, ms=20)
        arrow(dax, X0, -YH - 0.15, X0, YH + 0.35, WHITE, D * 0.8, lw=2.5, ms=20)
        P.label(dax, X0 + XW + 0.3, -0.3, "t (s)", LTGREY, 20, D)
        P.label(dax, X0 + 0.45, YH + 0.3, "v", LTGREY, 22, D)
        for k in range(1, 5):
            dax.plot([tx(k)] * 2, [-0.07, 0.07], color=WHITE, lw=2, alpha=0.7 * D)
            P.label(dax, tx(k), -0.3, f"{k}", LTGREY, 20, D * (0 if k == 2 else 1))
        P.label(dax, X0 - 0.35, vy(U0), f"+{U0:.1f}", GREEN, 20, D)
        P.label(dax, X0 - 0.35, vy(-U0), f"−{U0:.1f}", CYAN, 20, D)
        pr = ease(c.phase("math", 0.15, 0.6))
        tt = np.linspace(0, T_LAND * pr, 60)
        if pr > 0.01:
            ln = dax.plot(tx(tt), vy(v_of(tt)), color=GOLD, lw=5, alpha=D, solid_capstyle="round", zorder=8)[0]
            P.glow(ln, GOLD, widths=(16, 8), alpha=0.25)
            P.sphere(dax, tx(tt[-1]), vy(v_of(tt[-1])), 0.11, BALL, alpha=D, zorder=9)
        if pr > 0.5:
            P.sphere(dax, tx(T_TOP), 0, 0.1, GOLD, alpha=D, zorder=9)
            P.label(dax, tx(T_TOP) + 0.15, 0.45, "top: v = 0 at t = 2 s", GOLD, 21, D * ease(c.phase("math", 0.35, 0.5)),
                    ha="left")
        P.label(dax, 0.9, 1.25, "slope = −9.8 = −g", PINK, 25, D * ease(c.phase("math", 0.5, 0.7)), glow_col=PINK)

    c.steps([("UP = +  →  a = −g = −9.8 m/s²", 0.0, WHITE),
             ("v = u − gt  →  t(top) = u/g = 2 s", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "ऊपर धनात्मक, तो g ऋणात्मक क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":  ("गेंद को सीधा ऊपर फेंको। फिर उसका त्वरण माइनस नौ दशमलव आठ क्यों लिखते हैं?",
                  "गेंद ऊपर जा रही है… फिर a = −9.8 m/s² क्यों?"),
        "axis":  ("पहले हम एक दिशा को धनात्मक चुनते हैं। यहाँ ऊपर की दिशा धनात्मक है।",
                  "पहला कदम: एक दिशा धनात्मक चुनें। यहाँ: ऊपर = +"),
        "gdown": ("गुरुत्व हमेशा नीचे खींचता है, धनात्मक दिशा के उलटा। इसलिए जी के आगे माइनस लगता है।",
                  "g हमेशा नीचे → + दिशा के उलटा → a = −g = −9.8 m/s²"),
        "rise":  ("ऊपर जाते समय वेग धनात्मक है, पर हर सेकंड नौ दशमलव आठ घटता है।",
                  "ऊपर जाते समय: v (+) है, पर हर सेकंड 9.8 m/s घटता है"),
        "fall":  ("सबसे ऊपर वेग शून्य है, फिर भी त्वरण माइनस जी ही है। फिर वेग ऋणात्मक हो जाता है।",
                  "शिखर पर: v = 0, पर a = −9.8 ही!  नीचे आते समय: v (−)"),
        "flip":  ("अगर नीचे की दिशा को धनात्मक मानें, तो जी प्लस नौ दशमलव आठ। गति वही, चिह्न आपकी पसंद।",
                  "नीचे = + चुनें → a = +9.8, u = −19.6. गति वही, सिर्फ़ चिह्न बदला"),
        "math":  ("ऊपर धनात्मक लेकर, वी बराबर यू माइनस जी टी। इस ग्राफ़ का ढाल माइनस जी है।",
                  "v = u − gt → v–t ग्राफ़ का ढाल = −g;  t = u/g = 2 s पर v = 0"),
        "end":   ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — ऊपर फेंकी गेंद के लिए g ऋणात्मक क्यों लेते हैं?

📏 पहला कदम: एक दिशा धनात्मक चुनें। ऊपर = + लें।
⬇️ गुरुत्व हमेशा नीचे की ओर → + दिशा के उलटा → a = −g = −9.8 m/s²

🟢 ऊपर जाते समय: v धनात्मक, पर हर सेकंड 9.8 m/s घटता है
🔝 शिखर पर: v = 0, पर a अब भी −9.8 m/s² (शून्य नहीं!)
🔻 नीचे आते समय: v ऋणात्मक और बढ़ता हुआ — a = −g पूरे समय

🔄 नीचे = + चुनें → a = +9.8, u = −19.6. गति वही, सिर्फ़ चिह्न बदलते हैं।

📐 v = u − gt → v–t ग्राफ़ का ढाल = −g
u = 19.6 m/s → शिखर t = u/g = 2 s पर, H = u²/2g = 19.6 m

शुद्धगतिकी (सरल रेखा में गति) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Kinematics #Physics #JEE2027""",
}
