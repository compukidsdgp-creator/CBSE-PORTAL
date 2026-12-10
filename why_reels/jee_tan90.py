"""JEE WHY? — Why is tan 90° undefined?  (Trigonometric Functions)"""
import math

import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 228
TITLE = "Why is tan 90° UNDEFINED?"
TAGS = "JEE Maths · Trigonometric Functions"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",    "Tan sixty is root three. So why is tan ninety undefined?",
                "tan 45° = 1,  tan 60° = √3 … so why is tan 90° UNDEFINED?", 4.6),
    ("circle",  "On a unit circle, point P is cos theta, sin theta.",
                "Unit circle (r = 1):  P = (cos θ, sin θ)", 4.0),
    ("ratio",   "Tan theta is sin over cos: height over base.",
                "tan θ = sin θ ÷ cos θ  =  height ÷ base", 3.8),
    ("tangent", "Extend the radius to the tangent x equals one. It meets at height tan theta.",
                "Extend OP to the tangent x = 1 → it meets at height tan θ", 4.8),
    ("climb",   "Near ninety, that point shoots up. Tan eighty nine is about fifty seven.",
                "tan 80° ≈ 5.67 · tan 89° ≈ 57.3 · tan 89.9° ≈ 573", 5.0),
    ("ninety",  "At ninety, the ray runs parallel to the tangent, and cos ninety is zero.",
                "At 90°: ray ∥ tangent → they NEVER meet.  cos 90° = 0 → 1 ÷ 0", 5.2),
    ("jump",    "Past ninety, tan is minus fifty seven. Plus infinity on one side, minus on the other.",
                "tan 91° ≈ −57.3 → +∞ on the left, −∞ on the right: no single value", 5.4),
    ("math",    "So tan is undefined wherever cos is zero: odd multiples of ninety degrees.",
                "cos x = 0  →  tan x undefined at x = (2n+1)π/2", 4.8),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is tan 90° UNDEFINED when tan 45° = 1 and tan 60° = √3?

⭕ Unit circle: P = (cos θ, sin θ), so tan θ = sin θ / cos θ = height ÷ base
📏 Extend OP to the tangent line x = 1 → it meets at height exactly tan θ

📈 Near 90° that point shoots up:
tan 80° ≈ 5.67 · tan 89° ≈ 57.3 · tan 89.9° ≈ 573

❌ At 90° the ray is PARALLEL to the tangent — they never meet.
cos 90° = 0 → tan 90° = 1 ÷ 0 → no value
↕️ And tan 91° ≈ −57.3: +∞ from the left, −∞ from the right — not even "∞" works.

📐 JEE use: domain of tan x = ℝ − {(2n + 1)π/2}; same for sec x. tan x has vertical asymptotes there.

Trigonometric Functions — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Trigonometry #TrigonometricFunctions #Maths #JEE2027"""

# ---------------------------------------------------------------- numbers (computed, not typed)
def tand(d):
    return math.tan(math.radians(d))


T80, T89, T899, T91 = tand(80), tand(89), tand(89.9), tand(91)
assert round(T80, 2) == 5.67 and round(T89, 1) == 57.3 and round(T899) == 573 and round(T91, 1) == -57.3
assert abs(tand(45) - 1) < 1e-9 and abs(tand(60) - math.sqrt(3)) < 1e-9

TALL = [0.0, 0.335, 1.0, 0.495]                  # drawing box without step lines
ASP = TALL[3] * 1920 / (TALL[2] * 1080)          # height / width of the TALL box
BOTTOM = -1.3
CIRC, TAN_COL, RAY = CYAN, GOLD, "#e8eefc"


def theta(c):
    """Angle (degrees) shown in the unit-circle scene at this moment."""
    if not c.at("circle"):
        th = 20.0
        th = lerp(th, 45, P.ease_io(c.phase("hook", 0.08, 0.28)))
        th = lerp(th, 60, P.ease_io(c.phase("hook", 0.40, 0.55)))
        return lerp(th, 90, P.ease_io(c.phase("hook", 0.70, 0.90)))
    if not c.at("tangent"):
        return lerp(90, 35, P.ease_io(c.phase("circle", 0.0, 0.45)))
    if not c.at("climb"):
        return lerp(35, 45, P.ease_io(c.phase("tangent", 0.62, 0.88)))
    if not c.at("ninety"):
        th = lerp(45, 80, P.ease_io(c.phase("climb", 0.02, 0.45)))
        return lerp(th, 89, P.ease_io(c.phase("climb", 0.55, 0.92)))
    return lerp(89, 90, P.ease_io(c.phase("ninety", 0.0, 0.35)))


def fmt_tan(th):
    v = tand(th)
    if abs(v) < 10:
        return f"{v:.2f}"
    return f"{v:.1f}" if abs(v) < 100 else f"{v:.0f}"


def eq(th):
    return "=" if abs(th - 45) < 0.05 else "≈"


def fmt_deg(th):
    return f"{th:.0f}°" if abs(th - round(th)) < 0.05 else f"{th:.1f}°"


def gline(dax, xs, ys, col, a, lw=4.5, z=6, ls="-", glow=True):
    if a <= 0.01:
        return
    ln = dax.plot(xs, ys, color=col, lw=lw, alpha=a, zorder=z, ls=ls, solid_capstyle="round")[0]
    if glow:
        P.glow(ln, col, widths=(14, 8), alpha=0.22)
    return ln


def up_arrow(dax, x, y0, y1, col, a, z=11):
    if a <= 0.01:
        return
    ar = FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>,head_length=0.6,head_width=0.4", mutation_scale=28,
                         color=col, lw=4, alpha=a, zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.25)


# ---------------------------------------------------------------- scene A: unit circle + tangent line
def circle_scene(c, A):
    t = c.t
    th = theta(c)
    r = math.radians(th)
    cs, sn = math.cos(r), math.sin(r)
    tv = tand(th) if th < 89.995 else float("inf")
    # camera: follows the meeting point up during "climb", comes back for "ninety", slow drift throughout
    top = 1.95 + 0.1 * P.ease_io(c.phase("hook", 0.0, 1.0)) - 0.1 * P.ease_io(c.phase("ratio", 0.0, 1.0))
    if c.at("climb"):
        top = max(top, min(6.8, (tv if tv < 1e9 else 99) + 0.9))
    back = P.ease_io(c.phase("ninety", 0.0, 0.5))
    top = lerp(top, 2.7, back) if c.at("ninety") else top
    width = (top - BOTTOM) / ASP
    dax = c.area(0.32, (top + BOTTOM) / 2, width, box=TALL)
    k = width / 4.0                                      # object scale so balls stay the same size on screen
    ylo, yhi = BOTTOM, top + 0.5

    # axes
    xr = (0.32 - width / 2, 0.32 + width / 2)
    dax.plot([xr[0] + 0.1 * k, xr[1] - 0.1 * k], [0, 0], color=LTGREY, lw=1.6, alpha=0.45 * A, zorder=3)
    dax.plot([0, 0], [ylo, yhi], color=LTGREY, lw=1.6, alpha=0.45 * A, zorder=3)
    # unit circle (glass disc + glowing rim)
    P.shadow(dax, 0.06, -1.2, 2.2, 0.18, alpha=0.35 * A)
    dax.add_patch(Circle((0, 0), 1.0, facecolor=CIRC, edgecolor="none", alpha=0.07 * A, zorder=3))
    rim = dax.add_patch(Circle((0, 0), 1.0, facecolor="none", edgecolor=CIRC, lw=4.5, alpha=0.9 * A, zorder=4))
    P.glow(rim, CIRC, widths=(16, 8), alpha=0.22)

    # tangent line x = 1
    tg = ease(c.phase("tangent", 0.0, 0.3)) * A if c.at("tangent") else 0.0
    if tg > 0.01:
        gline(dax, [1, 1], [ylo, lerp(ylo, yhi, tg)], GREEN, tg, lw=4)
        if not c.at("climb"):
            P.label(dax, 1.38, -1.05, "x = 1", GREEN, 22, tg)

    # ray from O through P (extended to the tangent once it exists)
    if tg > 0.01:
        if tv < 1e9 and tv < yhi:
            ex, ey = 1.0, tv
        else:
            ex, ey = (yhi / sn) * cs, yhi
        gline(dax, [cs, cs + (ex - cs) * tg], [sn, sn + (ey - sn) * tg], RAY, 0.75 * A, lw=2.5, ls=(0, (6, 4)),
              glow=False, z=5)
    gline(dax, [0, cs], [0, sn], RAY, A, lw=4.5, z=7)

    # angle arc
    ar = 0.32 * min(1.6, k)
    dax.add_patch(Arc((0, 0), 2 * ar, 2 * ar, theta1=0, theta2=th, color=WHITE, lw=2.5, alpha=0.8 * A, zorder=7))
    if th > 12 and k < 1.3:
        mid = math.radians(th / 2)
        P.label(dax, (ar + 0.17 * k) * math.cos(mid), (ar + 0.17 * k) * math.sin(mid), "θ", WHITE, 22, A)

    # base (cos) and height (sin) — from "ratio" on
    rb = ease(c.phase("ratio", 0.05, 0.35)) * A if c.at("ratio") else 0.0
    if rb > 0.01:
        gline(dax, [0, cs * rb], [0, 0], CYAN, rb, lw=7, z=8)
        gline(dax, [cs, cs], [0, sn * ease(c.phase("ratio", 0.2, 0.5))], PINK, rb, lw=7, z=8)
        lab = rb * (1 - ease(c.phase("tangent", 0.0, 0.2)))
        if lab > 0.01:
            P.label(dax, cs / 2, -0.2, "cos θ", CYAN, 22, lab)
            P.label(dax, cs + 0.3, sn / 2 - 0.05, "sin θ", PINK, 22, lab)

    # the point P
    P.sphere(dax, cs, sn, 0.075 * k, PINK if c.at("ratio") else WHITE, alpha=A, zorder=10)
    if c.at("circle") and not c.at("tangent"):
        pa = ease(c.phase("circle", 0.4, 0.65)) * A * (1 - ease(c.phase("ratio", 0.0, 0.15)))
        P.label(dax, cs - 0.05, sn + 0.3, "P (cos θ, sin θ)", WHITE, 22, pa)
        P.label(dax, -0.5, 0.42, "1", WHITE, 22, pa)
    P.sphere(dax, 0, 0, 0.05 * k, WHITE, alpha=A, zorder=10)

    # meeting point T and the gold "tan θ" segment
    if tg > 0.01 and tv < 1e9:
        sa = ease(c.phase("tangent", 0.3, 0.55)) * A
        hy = min(tv, yhi)
        gline(dax, [1, 1], [0, hy * sa], TAN_COL, sa, lw=8, z=9)
        if tv < yhi - 0.05:
            P.sphere(dax, 1.0, tv, 0.085 * k, TAN_COL, alpha=sa, zorder=11)
            for g in range(4):
                dax.add_patch(Circle((1.0, tv), (0.13 + 0.05 * g) * k, color=TAN_COL, alpha=0.06 * sa, lw=0, zorder=10))
        if not c.at("climb"):
            P.label(dax, 1.42, max(0.35, tv / 2), "tan θ", TAN_COL, 24, sa, glow_col=TAN_COL)
        if c.at("climb") and tv > yhi - 0.05:
            up_arrow(dax, 1.0, top - 0.9 * k, top - 0.05 * k, TAN_COL, A)

    # at 90°: the ray is parallel to the tangent line
    if c.at("ninety"):
        na = ease(c.phase("ninety", 0.3, 0.55)) * A
        up_arrow(dax, 0.0, 1.55, 2.25, RAY, na)
        up_arrow(dax, 1.0, 1.55, 2.25, GREEN, na)
        P.label(dax, 0.5, 2.05, "∥", WHITE, 30, na)

    # fixed overlay: live read-out + scene labels (same size whatever the camera does)
    ov = c.area(0.0, 0.0, 6.0, box=TALL)
    if not c.at("circle"):
        ra = ease(c.phase("hook", 0.05, 0.2)) * A
        if th < 89.9:
            P.label(ov, -1.55, 2.25, f"tan {fmt_deg(th)} {eq(th)} {fmt_tan(th)}", GOLD, 30, ra, glow_col=GOLD)
        else:
            P.label(ov, -1.55, 2.25, "tan 90° = ?", PINK, 34, ra * (0.75 + 0.25 * math.sin(t * 8)), glow_col=PINK)
    if c.at("ratio") and not c.at("tangent"):
        P.label(ov, -1.4, 2.25, "tan θ = sin θ ÷ cos θ", WHITE, 26, ease(c.phase("ratio", 0.35, 0.6)) * A)
    if c.at("tangent"):
        ro = ease(c.phase("tangent", 0.55, 0.75)) * A
        if not c.at("ninety"):
            P.label(ov, -1.5, 2.25, f"tan {fmt_deg(th)} {eq(th)} {fmt_tan(th)}", GOLD, 30, ro, glow_col=GOLD)
        else:
            nb = ease(c.phase("ninety", 0.3, 0.5))
            if nb < 0.5:
                P.label(ov, -1.5, 2.25, f"tan {fmt_deg(th)} {eq(th)} {fmt_tan(th)}" if th < 89.995 else "tan 90° = ?", GOLD, 30,
                        A * (1 - 2 * nb), glow_col=GOLD)
            else:
                P.label(ov, -1.5, 2.25, "never meet!", PINK, 32, A * (2 * nb - 1), glow_col=PINK)
                P.label(ov, -1.5, 1.7, "cos 90° = 0", CYAN, 26, A * ease(c.phase("ninety", 0.55, 0.75)), glow_col=CYAN)
                P.label(ov, -1.5, 1.2, "tan 90° = 1 ÷ 0  ✗", PINK, 26, A * ease(c.phase("ninety", 0.7, 0.9)))


# ---------------------------------------------------------------- scene B: graph of y = tan x
def tan_curve(deg_lo, deg_hi, sx, sy, clip):
    d = np.linspace(deg_lo, deg_hi, 700)
    y = sy * np.tan(np.radians(d))
    y[np.abs(y) > clip] = np.nan
    return d / sx, y


def graph_scene(c, G, box, sx, sy, clip, asym, lo, hi, width, cx):
    t = c.t
    h = width * box[3] * 1920 / (box[2] * 1080) / 2
    dax = c.area(cx, 0.0, width, box=box)
    dax.plot([lo / sx, hi / sx], [0, 0], color=LTGREY, lw=1.8, alpha=0.55 * G, zorder=3)
    dax.plot([0, 0], [-h + 0.15, h - 0.15], color=LTGREY, lw=1.8, alpha=0.55 * G, zorder=3)
    draw = ease(c.phase(c.cur["name"], 0.0, 0.35)) if c.cur["name"] in ("jump", "math") else 1.0
    edges = [lo] + [a for a in asym] + [hi]
    for k in range(len(edges) - 1):
        a0 = edges[k] + (0.02 if k > 0 else 0)
        a1 = edges[k + 1] - (0.02 if k < len(edges) - 2 else 0)
        xs, ys = tan_curve(a0, a1, sx, sy, clip)
        n = max(2, int(len(xs) * draw))
        gline(dax, xs[:n], ys[:n], CYAN, G, lw=5)
    for a in asym:
        gline(dax, [a / sx, a / sx], [-h + 0.5, h - 0.5], GOLD, 0.9 * G, lw=3, ls=(0, (6, 5)), z=4)
    return dax, h


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("jump", 0.0, 0.15)))
    J = ease(c.phase("jump", 0.08, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.15)))
    M = ease(c.phase("math", 0.08, 0.3))

    if A > 0.01:
        circle_scene(c, A)

    if J > 0.01:
        sx, sy, clip = 45.0, 0.72, 2.3
        cam = P.ease_io(c.phase("jump", 0.0, 1.0))
        dax, h = graph_scene(c, J, TALL, sx, sy, clip, [90], -40, 220, lerp(6.4, 6.0, cam), 2.0)
        for d, s in ((0, "0°"), (180, "180°")):
            P.label(dax, d / sx + (0.3 if d == 0 else 0), -0.32, s, LTGREY, 20, J)
        P.label(dax, 2.0, h - 0.22, "90°", GOLD, 24, J, glow_col=GOLD)
        # two balls racing towards 90° from both sides
        lim = math.degrees(math.atan(clip / sy)) - 0.6
        pl = P.ease_io(c.phase("jump", 0.12, 0.55))
        dl = lerp(25, lim, pl)
        dr = 180 - dl
        for d, col in ((dl, GREEN), (dr, PINK)):
            P.sphere(dax, d / sx, sy * tand(d), 0.13, col, alpha=J, zorder=10)
        la = ease(c.phase("jump", 0.45, 0.65)) * J
        P.label(dax, 0.95, h - 0.35, "+∞", GREEN, 32, la, glow_col=GREEN)
        P.label(dax, 3.05, -h + 0.35, "−∞", PINK, 32, la, glow_col=PINK)
        P.label(dax, 0.55, 1.55, f"tan 89° ≈ {T89:.1f}", GREEN, 24, ease(c.phase("jump", 0.3, 0.5)) * J)
        P.label(dax, 3.45, -1.55, f"tan 91° ≈ {T91:.1f}".replace("-", "−"), PINK, 24,
                ease(c.phase("jump", 0.35, 0.55)) * J)

    if M > 0.01:
        from why_kit import DRAW_BOX
        sx, sy, clip = 80.0, 0.55, 1.75
        dax, h = graph_scene(c, M, DRAW_BOX, sx, sy, clip, [-90, 90, 270], -150, 330, 6.0, 1.125)
        for k, a in enumerate((-90, 90, 270)):
            pa = ease(c.phase("math", 0.3 + 0.1 * k, 0.45 + 0.1 * k)) * M
            P.label(dax, a / sx + 0.38, -0.3, f"{a}°".replace("-", "−"), GOLD, 22, pa, glow_col=GOLD)
            P.label(dax, a / sx, h - 0.25, "✗", PINK, 28, pa, glow_col=PINK)
        P.label(dax, 2.25, 0.55, "cos x = 0", WHITE, 22, ease(c.phase("math", 0.6, 0.8)) * M)

    c.steps([("tan x = sin x ÷ cos x", 0.0, WHITE),
             ("undefined at x = (2n + 1)π/2", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "tan 90° अपरिभाषित क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":    ("टैन पैंतालीस एक है, टैन साठ रूट तीन है। तो टैन नब्बे अपरिभाषित क्यों?",
                    "tan 45° = 1,  tan 60° = √3 … तो tan 90° अपरिभाषित क्यों?"),
        "circle":  ("इकाई वृत्त पर, थीटा कोण वाला बिंदु होता है कॉस थीटा, साइन थीटा।",
                    "इकाई वृत्त (r = 1):  P = (cos θ, sin θ)"),
        "ratio":   ("टैन थीटा यानी साइन बटा कॉस। ऊँचाई भाग आधार।",
                    "tan θ = sin θ ÷ cos θ  =  ऊँचाई ÷ आधार"),
        "tangent": ("त्रिज्या को स्पर्श रेखा एक्स बराबर एक तक बढ़ाओ। वह टैन थीटा ऊँचाई पर मिलती है।",
                    "OP को स्पर्श रेखा x = 1 तक बढ़ाओ → मिलन बिंदु की ऊँचाई = tan θ"),
        "climb":   ("नब्बे के पास वह बिंदु तेज़ी से ऊपर भागता है। टैन नवासी लगभग सत्तावन है।",
                    "tan 80° ≈ 5.67 · tan 89° ≈ 57.3 · tan 89.9° ≈ 573"),
        "ninety":  ("नब्बे पर किरण स्पर्श रेखा के समांतर हो जाती है, कभी नहीं मिलती। कॉस नब्बे शून्य है।",
                    "90° पर: किरण ∥ स्पर्श रेखा → कभी नहीं मिलतीं।  cos 90° = 0 → 1 ÷ 0"),
        "jump":    ("नब्बे के ठीक बाद टैन माइनस सत्तावन है। एक तरफ़ प्लस अनंत, दूसरी तरफ़ माइनस अनंत।",
                    "tan 91° ≈ −57.3 → बाएँ से +∞, दाएँ से −∞: कोई एक मान नहीं"),
        "math":    ("इसलिए जहाँ कॉस एक्स शून्य हो, वहाँ टैन अपरिभाषित है: नब्बे डिग्री के विषम गुणज।",
                    "x = (2n+1)π/2 पर cos x = 0  →  tan x अपरिभाषित"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — tan 45° = 1, tan 60° = √3… तो tan 90° अपरिभाषित क्यों?

⭕ इकाई वृत्त: P = (cos θ, sin θ), इसलिए tan θ = sin θ / cos θ = ऊँचाई ÷ आधार
📏 OP को स्पर्श रेखा x = 1 तक बढ़ाओ → मिलन बिंदु की ऊँचाई ठीक tan θ

📈 90° के पास वह बिंदु तेज़ी से ऊपर भागता है:
tan 80° ≈ 5.67 · tan 89° ≈ 57.3 · tan 89.9° ≈ 573

❌ 90° पर किरण स्पर्श रेखा के समांतर — दोनों कभी नहीं मिलतीं।
cos 90° = 0 → tan 90° = 1 ÷ 0 → कोई मान नहीं
↕️ और tan 91° ≈ −57.3: बाएँ से +∞, दाएँ से −∞ — "∞" भी नहीं कह सकते।

📐 JEE में: tan x का प्रांत = ℝ − {(2n + 1)π/2}; sec x का भी यही। वहाँ tan x की ऊर्ध्वाधर अनंतस्पर्शी रेखाएँ हैं।

त्रिकोणमितीय फलन — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Trigonometry #Maths #JEE2027""",
}
