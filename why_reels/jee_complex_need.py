"""JEE WHY? — Why do we need complex numbers if they are not 'real'?  (Complex Numbers and Quadratic Equations)"""
import math

import numpy as np
import matplotlib.patheffects as pe
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 230
TITLE = "Why do we need IMAGINARY numbers?"
TAGS = "JEE Maths · Complex Numbers"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",    "X squared plus one equals zero has no real root. So why invent imaginary numbers?",
                "x² + 1 = 0 has NO real root. So why invent 'imaginary' numbers?", 4.6),
    ("grow",    "No answer? We have grown the numbers before: negatives, fractions, root two.",
                "No answer? Grow the numbers:  x + 5 = 3 → −2 ·  2x = 1 → ½ ·  x² = 2 → √2", 5.6),
    ("turn",    "No real number squares to minus one. But times minus one is a half turn.",
                "No real number squares to −1.  But × (−1) = a HALF TURN (180°)", 4.6),
    ("quarter", "Let i be a quarter turn. Two of them: i squared is minus one.",
                "× i = a QUARTER TURN (90°).  Two of them:  i × i = −1", 4.8),
    ("plane",   "The line becomes a plane: a plus i b. The Argand plane.",
                "The line becomes a PLANE:  z = a + ib  (Argand plane)", 4.4),
    ("surface", "Plot the size of z squared plus one above it. On the real line: our parabola.",
                "Height = |z² + 1|.  On the real line it is x² + 1 — never 0", 5.0),
    ("roots",   "But it touches zero at plus i and minus i, off the real line.",
                "It touches 0 at z = +i and z = −i — the roots were OFF the line!", 4.8),
    ("math",    "Not fake, just bigger. Now every quadratic has two roots.",
                "Not fake — just BIGGER. Every quadratic now has 2 roots.", 3.8),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🌀 JEE WHY? — Why do we need complex numbers if they are not "real"?

x² + 1 = 0 has NO real root — the parabola y = x² + 1 never touches 0.

📈 It has happened before: x + 5 = 3 → negatives · 2x = 1 → fractions · x² = 2 → √2
Every time, the number system GREW: ℕ → ℤ → ℚ → ℝ → ℂ

🔄 × (−1) = half turn (180°) · × i = quarter turn (90°)
Two quarter turns = half turn → i² = −1

🗺️ The number line becomes the Argand plane: z = a + ib
⛰️ Plot |z² + 1| over the plane: on the real line it is x² + 1 (never 0)… but it touches 0 at z = ± i!

✅ Not fake — just bigger. With ℂ, every quadratic has 2 roots.

Complex Numbers & Quadratic Equations — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #ComplexNumbers #Iota #Maths #JEE2027"""

LIM = 1.9           # half-width of the 3D plane
SZ = 0.42           # vertical scale of the |z² + 1| surface
SURF_CMAP = LinearSegmentedColormap.from_list("cx", [GOLD, PINK, PURPLE, "#2a4dff"])


def lab3(a3, x, y, z, s, col, size, a, glow=False, zorder=30):
    if a <= 0.01:
        return
    t = a3.text(x, y, z, s, ha="center", va="center", fontsize=size, color=col, fontweight="bold",
                alpha=min(1, a), zorder=zorder)
    fx = [pe.withStroke(linewidth=7, foreground=P.NAVY)]
    if glow:
        fx = [pe.Stroke(linewidth=14, foreground=col, alpha=0.2 * a)] + fx
    t.set_path_effects(fx + [pe.Normal()])


def line3(a3, xs, ys, zs, col, lw, a, z, glow=True, ls="-"):
    if a <= 0.01:
        return
    ln = a3.plot(xs, ys, zs, color=col, lw=lw, alpha=min(1, a), zorder=z, ls=ls, solid_capstyle="round")[0]
    if glow:
        P.glow(ln, col, widths=(14, 7), alpha=0.22 * a)


def vec3(a3, phi, z0, col, a, z=20):
    """Unit vector from 0 at angle phi in the plane z = z0, with a 3D arrow head."""
    if a <= 0.01:
        return
    ex, ey = math.cos(phi), math.sin(phi)
    line3(a3, [0, 0.84 * ex], [0, 0.84 * ey], [z0, z0], col, 6, a, z)
    nx, ny = -ey, ex
    tip = (ex, ey)
    b1 = (0.80 * ex + 0.09 * nx, 0.80 * ey + 0.09 * ny)
    b2 = (0.80 * ex - 0.09 * nx, 0.80 * ey - 0.09 * ny)
    a3.plot_trisurf([tip[0], b1[0], b2[0]], [tip[1], b1[1], b2[1]], [z0, z0, z0], color=col, alpha=min(1, a),
                    zorder=z + 1, linewidth=0, shade=False)
    P.ball3d(a3, ex, ey, z0, 0.07, col, alpha=a, zorder=z + 2, n=14)


def surface_half(a3, z0, g, a, th0, th1, zorder):
    r = np.linspace(0, 1.7, 35)                    # contains r = 1 exactly
    th = np.linspace(th0, th1, 37)                 # each half contains ±90° exactly
    Rr, Th = np.meshgrid(r, th)
    X, Y = Rr * np.cos(Th), Rr * np.sin(Th)
    F = np.abs((X + 1j * Y) ** 2 + 1)
    cols = SURF_CMAP(np.clip(F / 3.9, 0, 1))
    cols[..., 3] = a * 0.82
    a3.plot_surface(X, Y, z0 + g * SZ * F, facecolors=cols, shade=False, linewidth=0.25, edgecolor=(1, 1, 1, 0.10 * a),
                    antialiased=True, zorder=zorder, rstride=1, cstride=1)


def number_line_scene(c, a):
    dax = c.area(0.0, 0.1, 7.8)
    p = c.phase("grow", 0.0, 1.0)
    dax.plot([-3.5, 3.5], [0, 0], color=LTGREY, lw=3, alpha=a * 0.6, zorder=3)
    stages = [  # (start, points, colour, set, equation)
        (0.08, [1, 2, 3], WHITE, "ℕ", "count:  1, 2, 3 …"),
        (0.32, [-1, -2, -3], PINK, "ℤ", "x + 5 = 3   →   x = −2"),
        (0.52, [0.5, -0.5, 1.5, -1.5, 2.5, -2.5], CYAN, "ℚ", "2x = 1   →   x = ½"),
        (0.72, [math.sqrt(2), -math.sqrt(2), math.pi], GREEN, "ℝ", "x² = 2   →   x = ± √2"),
    ]
    cur = max([i for i, s in enumerate(stages) if p >= s[0]] or [0])
    for i, (s0, pts, col, st, eq) in enumerate(stages):
        sa = ease((p - s0) / 0.1) * a
        if sa <= 0.01:
            continue
        for x in pts:
            P.sphere(dax, x, 0, 0.13, col, alpha=sa, zorder=6)
        # set chain  ℕ → ℤ → ℚ → ℝ
        xs = -2.4 + 1.6 * i
        P.label(dax, xs, -1.25, st, col, 40, sa, glow_col=col)
        if i:
            P.label(dax, xs - 0.8, -1.25, "→", LTGREY, 28, sa)
        ea = sa * (1 if i == cur else 0)
        if ea > 0.01:
            P.label(dax, 0, 1.45, eq, col, 32, ea, glow_col=col)
    # continuous real line once ℝ arrives
    ra = ease((p - 0.80) / 0.12) * a
    if ra > 0.01:
        ln = dax.plot([-3.5, 3.5], [0, 0], color=GREEN, lw=5, alpha=ra, zorder=5)[0]
        P.glow(ln, GREEN, widths=(18, 9), alpha=0.25 * ra)
    for x in (-3, -2, -1, 0, 1, 2, 3):
        dax.plot([x, x], [-0.1, 0.1], color=LTGREY, lw=2, alpha=a * 0.7, zorder=4)
        P.label(dax, x, -0.45, f"{x}".replace("-", "−"), LTGREY, 20, a * 0.9)
    return dax


def parabola_scene(c, a):
    dax = c.area(0.0, 1.0, 6.4)
    xs = np.linspace(-1.5, 1.5, 200)
    dax.plot([-2.8, 2.8], [0, 0], color=LTGREY, lw=2.5, alpha=a * 0.8, zorder=3)
    dax.plot([0, 0], [-0.6, 3.3], color=LTGREY, lw=2.5, alpha=a * 0.8, zorder=3)
    for x in (-2, -1, 1, 2):
        dax.plot([x, x], [-0.08, 0.08], color=LTGREY, lw=2, alpha=a * 0.8, zorder=3)
        P.label(dax, x, -0.38, f"{x}".replace("-", "−"), LTGREY, 20, a)
    dr = ease(c.phase("hook", 0.05, 0.45))
    n = max(2, int(len(xs) * dr))
    ln = dax.plot(xs[:n], xs[:n] ** 2 + 1, color=GOLD, lw=6, alpha=a, zorder=6, solid_capstyle="round")[0]
    P.glow(ln, GOLD, widths=(20, 10, 5), alpha=0.25 * a)
    P.label(dax, 1.95, 2.55, "y = x² + 1", GOLD, 30, a * ease(c.phase("hook", 0.3, 0.5)), glow_col=GOLD)
    ga = a * ease(c.phase("hook", 0.5, 0.7))
    if ga > 0.01:
        ar = FancyArrowPatch((0, 0.05), (0, 0.95), arrowstyle="<|-|>,head_length=0.5,head_width=0.3",
                             mutation_scale=22, color=PINK, lw=4, alpha=ga, zorder=8)
        dax.add_patch(ar)
        P.glow(ar, PINK, widths=(12, 6), alpha=0.25)
        P.label(dax, -1.75, 0.55, "never\ntouches 0", PINK, 26, ga, glow_col=PINK)
        P.label(dax, 0, -1.05, "x² + 1 = 0  →  x = ?", WHITE, 32, a * ease(c.phase("hook", 0.65, 0.85)))


def draw(c):
    t = c.t
    Hk = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("grow", 0.0, 0.12)))
    Gr = ease(c.phase("grow", 0.06, 0.18)) * (1 - ease(c.phase("turn", 0.0, 0.14)))
    T = ease(c.phase("turn", 0.06, 0.24))
    if Hk > 0.01:
        parabola_scene(c, Hk)
    if Gr > 0.01:
        number_line_scene(c, Gr)
    if T > 0.01:
        sf = ease(c.phase("surface", 0.0, 0.6)) if c.at("surface") else 0.0
        z0 = -0.95 * sf
        t0 = c.beat("turn")["start"]
        azim = -76 + 0.85 * (t - t0)
        elev = lerp(30, 36, ease(c.phase("plane", 0.0, 1.0))) if c.at("plane") else 30
        a3 = P.axes3d(c, elev=elev, azim=azim, lim=LIM, zoom=lerp(1.72, 1.55, sf))
        # grid of the plane (from the 'plane' beat)
        ga = T * ease(c.phase("plane", 0.0, 0.4)) if c.at("plane") else 0.0
        if ga > 0.01:
            for v in np.arange(-1.5, 1.51, 0.5):
                a3.plot([v, v], [-LIM, LIM], [z0, z0], color=CYAN, lw=1, alpha=0.28 * ga, zorder=1)
                a3.plot([-LIM, LIM], [v, v], [z0, z0], color=CYAN, lw=1, alpha=0.28 * ga, zorder=1)
        # real axis + imaginary axis
        line3(a3, [-LIM, LIM], [0, 0], [z0, z0], WHITE, 3.5, T * 0.9, 2)
        ia = T * ease(c.phase("quarter", 0.0, 0.25)) if c.at("quarter") else 0.0
        line3(a3, [0, 0], [-LIM, LIM], [z0, z0], CYAN, 3.5, ia * 0.9, 2)
        if sf < 0.3:
            ta = T * (1 - sf / 0.3)
            for x, s in ((1, "1"), (-1, "−1")):
                lab3(a3, x, -0.28, z0 + 0.02, s, WHITE, 24, ta)
            lab3(a3, 0.0, -0.28, z0 + 0.02, "0", LTGREY, 20, ta)
            lab3(a3, 1.55, -0.32, z0, "real", WHITE, 20, ta * 0.85)
            lab3(a3, 0.32, 1.0, z0 + 0.02, "i", CYAN, 30, ia * (1 - sf / 0.3), glow=True)
            lab3(a3, 0.38, -1.0, z0 + 0.02, "−i", CYAN, 24, ia * (1 - sf / 0.3) * 0.85)
        # rotating unit vector: half turn, then two quarter turns
        dax = c.area(0.0, 0.0, 6.0)
        if not c.at("quarter"):
            pr = ease(c.phase("turn", 0.35, 0.8))
            phi = math.pi * pr
            arc = np.linspace(0, phi, 40)
            line3(a3, 1.0 * np.cos(arc), 1.0 * np.sin(arc), np.full_like(arc, z0), PINK, 3, T * 0.8, 3, ls=(0, (3, 2)))
            vec3(a3, phi, z0, GOLD, T)
            P.label(dax, 0, 1.75, "× (−1)  =  half turn", PINK, 32, T * ease(c.phase("turn", 0.3, 0.5)), glow_col=PINK)
        elif not c.at("plane"):
            q1 = ease(c.phase("quarter", 0.28, 0.52))
            q2 = ease(c.phase("quarter", 0.6, 0.84))
            phi = math.pi / 2 * (q1 + q2)
            arc1 = np.linspace(0, math.pi / 2 * q1, 30)
            arc2 = np.linspace(math.pi / 2, math.pi / 2 * (1 + q2), 30)
            line3(a3, 1.06 * np.cos(arc1), 1.06 * np.sin(arc1), np.full_like(arc1, z0), CYAN, 3, T * 0.9, 3)
            if q2 > 0.01:
                line3(a3, 1.06 * np.cos(arc2), 1.06 * np.sin(arc2), np.full_like(arc2, z0), GOLD, 3, T * 0.9, 3)
            vec3(a3, phi, z0, GOLD, T)
            P.label(dax, -1.9, 1.75, "× i", CYAN, 34, T * ease(c.phase("quarter", 0.28, 0.4)), glow_col=CYAN)
            P.label(dax, 0, 1.75, "× i", GOLD, 34, T * ease(c.phase("quarter", 0.6, 0.7)), glow_col=GOLD)
            P.label(dax, 1.95, 1.75, "i² = −1", GOLD, 36, T * ease(c.phase("quarter", 0.82, 0.95)), glow_col=GOLD)
        elif not c.at("surface"):
            pa = ease(c.phase("plane", 0.3, 0.55)) * T
            a_, b_ = 1.3, 1.0
            line3(a3, [a_, a_], [0, b_], [z0, z0], WHITE, 2, pa * 0.8, 3, glow=False, ls=(0, (3, 3)))
            line3(a3, [0, a_], [b_, b_], [z0, z0], WHITE, 2, pa * 0.8, 3, glow=False, ls=(0, (3, 3)))
            line3(a3, [0, a_], [0, b_], [z0, z0], GOLD, 5, pa, 4)
            if pa > 0.01:
                P.ball3d(a3, a_, b_, z0, 0.1, GOLD, alpha=pa, zorder=8, n=16)
            lab3(a3, a_ - 0.2, b_ + 0.45, z0 + 0.05, "a + ib", GOLD, 30, pa, glow=True)
            lab3(a3, a_, -0.3, z0, "a", WHITE, 24, pa)
            lab3(a3, -0.3, b_, z0, "b", CYAN, 24, pa)
            P.label(dax, 0, 1.8, "Argand plane", CYAN, 32, T * ease(c.phase("plane", 0.15, 0.35)), glow_col=CYAN)
        # the |z² + 1| landscape
        if sf > 0.01:
            surface_half(a3, z0, sf, T, 0.0, math.pi, zorder=3)
            xs = np.linspace(-1.7, 1.7, 120)
            line3(a3, xs, np.zeros_like(xs), z0 + sf * SZ * (xs ** 2 + 1), PINK, 5, T * sf, 4)
            surface_half(a3, z0, sf, T * 0.95, math.pi, 2 * math.pi, zorder=5)
            sa = T * ease(c.phase("surface", 0.55, 0.8)) * (1 - ease(c.phase("roots", 0.0, 0.2)))
            lab3(a3, 1.55, -0.2, z0 + SZ * 3.5 + 0.25, "x² + 1", PINK, 28, sa, glow=True, zorder=40)
            P.label(dax, 0, 1.8, "height = |z² + 1|", WHITE, 30, T * ease(c.phase("surface", 0.25, 0.45)) *
                    (1 - ease(c.phase("roots", 0.0, 0.2))))
        if c.at("roots"):
            ra = T * ease(c.phase("roots", 0.1, 0.4))
            pulse = 0.5 + 0.5 * math.sin(t * 6)
            for y, s in ((1.0, "+i"), (-1.0, "−i")):
                a3.plot([0, 0], [y, y], [z0, z0 + 1.3], color=GOLD, lw=3, alpha=ra * 0.7, zorder=40)
                a3.scatter([0], [y], [z0], s=900 * (1 + 0.3 * pulse), color=GOLD, alpha=ra * 0.25, zorder=41,
                           depthshade=False, linewidths=0)
                P.ball3d(a3, 0, y, z0 + 0.03, 0.1, GOLD, alpha=ra, zorder=42, n=16)
                lab3(a3, 0, y, z0 + 1.5, s, GOLD, 34, ra, glow=True, zorder=43)
            P.label(dax, 0, 1.85, "|z² + 1| = 0  at  z = ± i", GOLD, 30, ra * (1 - ease(c.phase("math", 0.0, 0.2))),
                    glow_col=GOLD)
        if c.at("math"):
            P.label(dax, 0, 1.85, "not fake — just BIGGER", GREEN, 34, ease(c.phase("math", 0.1, 0.35)), glow_col=GREEN)
            P.label(dax, 0, -1.75, "ℕ → ℤ → ℚ → ℝ → ℂ", WHITE, 30, ease(c.phase("math", 0.3, 0.55)) * (1 - ease(c.phase("end", 0.0, 0.15))))
    c.steps([("i² = −1   (two quarter turns)", 0.0, WHITE),
             ("x² + 1 = 0  →  x = ± i", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "काल्पनिक संख्याएँ क्यों चाहिए?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":    ("एक्स स्क्वेयर्ड प्लस एक बराबर शून्य का कोई वास्तविक मूल नहीं। तो काल्पनिक संख्याएँ क्यों चाहिए?",
                    "x² + 1 = 0 का कोई वास्तविक मूल नहीं। तो काल्पनिक संख्याएँ क्यों?"),
        "grow":    ("हल नहीं मिला? पहले भी संख्याएँ बढ़ाई गईं: ऋण संख्याएँ, भिन्न, रूट दो।",
                    "हल नहीं? संख्याएँ बढ़ाओ:  x + 5 = 3 → −2 ·  2x = 1 → ½ ·  x² = 2 → √2"),
        "turn":    ("किसी वास्तविक संख्या का वर्ग माइनस एक नहीं। पर माइनस एक से गुणा यानी आधा चक्कर।",
                    "किसी वास्तविक संख्या का वर्ग −1 नहीं।  पर × (−1) = आधा चक्कर (180°)"),
        "quarter": ("आई को चौथाई चक्कर मानो। दो बार घुमाओ, तो आई स्क्वेयर्ड बराबर माइनस एक।",
                    "× i = चौथाई चक्कर (90°)।  दो बार:  i × i = −1"),
        "plane":   ("रेखा अब तल बन जाती है: ए प्लस आई बी। यही आर्गंड तल है।",
                    "रेखा अब तल बनी:  z = a + ib  (आर्गंड तल)"),
        "surface": ("तल के ऊपर ज़ेड स्क्वेयर्ड प्लस एक का मापांक बनाओ। वास्तविक रेखा पर यही हमारा परवलय है।",
                    "ऊँचाई = |z² + 1|।  वास्तविक रेखा पर यह x² + 1 है — कभी 0 नहीं"),
        "roots":   ("पर प्लस आई और माइनस आई पर यह शून्य छूता है, रेखा से बाहर।",
                    "z = +i और z = −i पर यह 0 छूता है — मूल रेखा से बाहर थे!"),
        "math":    ("नकली नहीं, बस बड़ी। अब हर द्विघात समीकरण के दो मूल हैं।",
                    "नकली नहीं — बस बड़ी। अब हर द्विघात समीकरण के 2 मूल।"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🌀 JEE WHY? (हिंदी) — जो "वास्तविक" नहीं, ऐसी सम्मिश्र संख्याएँ हमें क्यों चाहिए?

x² + 1 = 0 का कोई वास्तविक मूल नहीं — परवलय y = x² + 1 कभी 0 को नहीं छूता।

📈 ऐसा पहले भी हुआ है: x + 5 = 3 → ऋण संख्याएँ · 2x = 1 → भिन्न · x² = 2 → √2
हर बार संख्या प्रणाली बड़ी हुई: ℕ → ℤ → ℚ → ℝ → ℂ

🔄 × (−1) = आधा चक्कर (180°) · × i = चौथाई चक्कर (90°)
दो चौथाई चक्कर = आधा चक्कर → i² = −1

🗺️ संख्या रेखा बन जाती है आर्गंड तल: z = a + ib
⛰️ तल पर |z² + 1| की ऊँचाई: वास्तविक रेखा पर x² + 1 (कभी 0 नहीं)… पर z = ± i पर 0!

✅ नकली नहीं — बस बड़ी। ℂ में हर द्विघात समीकरण के 2 मूल हैं।

सम्मिश्र संख्याएँ और द्विघात समीकरण — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #ComplexNumbers #Maths #JEE2027""",
}
