"""JEE WHY? — Why is the equation of a circle written as x² + y² + 2gx + 2fy + c = 0?  (Conic Sections · Circle)"""
import math

import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 234
TITLE = "Why 2g and 2f in a CIRCLE's equation?"
TAGS = "JEE Maths · Circles"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",   "A circle is every point r away from its centre. So why this form?",
               "Circle = every point at distance r from its centre. So why x² + y² + 2gx + 2fy + c = 0?", 4.6),
    ("dist",   "Centre h, k. The distance formula gives this.",
               "Centre C(h, k), point P(x, y):  (x − h)² + (y − k)² = r²", 3.8),
    ("expand", "Expand it. Call minus h g, minus k f, and the constant c.",
               "Expand → x² + y² − 2hx − 2ky + (h² + k² − r²) = 0.  Rename: g = −h, f = −k, c = the constant", 5.0),
    ("square", "Why two g? Two strips of g x hug x squared. Add g squared: a perfect square.",
               "x² + 2gx = x² + gx + gx.  Add g² → (x + g)²  — the ‘2’ makes TWO equal strips", 6.0),
    ("centre", "So the centre is minus g, minus f. Radius: root of g squared plus f squared minus c.",
               "(x + g)² + (y + f)² = g² + f² − c  →  centre (−g, −f),  r = √(g² + f² − c)", 6.6),
    ("bowl",   "Try minus four x, minus two y, minus four. Centre two, one. Radius three.",
               "x² + y² − 4x − 2y − 4 = 0:  g = −2, f = −1, c = −4 → centre (2, 1), r = √(4 + 1 + 4) = 3", 5.8),
    ("math",   "Equal x squared and y squared coefficients, no x y term: that's a circle.",
               "Circle test: coefficient of x² = coefficient of y², no xy term (and g² + f² − c > 0)", 5.4),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is a circle written as x² + y² + 2gx + 2fy + c = 0?

📍 Start with the definition: every point is at distance r from the centre C(h, k)
📐 Distance formula → (x − h)² + (y − k)² = r²

🔓 Expand → x² + y² − 2hx − 2ky + (h² + k² − r²) = 0
✏️ Rename: g = −h, f = −k, c = h² + k² − r² → x² + y² + 2gx + 2fy + c = 0

🟦 Why the "2"? x² + 2gx = x² + gx + gx — two equal strips. Add g² and it is a perfect square (x + g)².
✅ So (x + g)² + (y + f)² = g² + f² − c → centre (−g, −f), radius √(g² + f² − c)

🧮 Example: x² + y² − 4x − 2y − 4 = 0 → g = −2, f = −1, c = −4 → centre (2, 1), r = √(4 + 1 + 4) = 3

📝 JEE use: a second-degree equation is a circle only if coeff. of x² = coeff. of y² and there is no xy term.
g² + f² − c > 0 → real circle · = 0 → point circle · < 0 → no real circle.

Circles (Conic Sections) — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Circles #CoordinateGeometry #Maths #JEE2027"""

# the example circle used for the picture: centre (2, 1), radius 3  →  x² + y² − 4x − 2y − 4 = 0
H0, K0, R0 = 2.0, 1.0, 3.0
G0, F0 = -H0, -K0
C0 = H0 ** 2 + K0 ** 2 - R0 ** 2                      # −4
assert abs(math.sqrt(G0 ** 2 + F0 ** 2 - C0) - R0) < 1e-12
PARK = math.radians(40)                               # where P parks for the distance triangle
TILE_X, TILE_G = 2.4, 0.9                             # completing-the-square tiles (3D)
SQ_COL, STRIP_COL, CORNER_COL = "#2f7bd8", PINK, GOLD


def arrow(dax, x0, y0, x1, y1, col, a, lw=4.5, z=11):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.05:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.35", mutation_scale=24,
                         color=col, lw=lw, alpha=a, zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.22)


def eq(c, s, y, a, col=WHITE, size=40):
    """Equation read-out under the picture."""
    if a > 0.01:
        c.text(0.5, y, s, size=size, color=col, alpha=a, max_w=0.92)


def plane(dax, a):
    """Faint grid + axes."""
    for gx in range(-2, 7):
        dax.plot([gx, gx], [-2.6, 4.6], color="#4da3ff", lw=0.8, alpha=0.10 * a, zorder=2)
    for gy in range(-2, 5):
        dax.plot([-2.7, 6.7], [gy, gy], color="#4da3ff", lw=0.8, alpha=0.10 * a, zorder=2)
    for (x0, y0, x1, y1) in ((-2.7, 0, 6.8, 0), (0, -2.6, 0, 4.7)):
        dax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=3,
                     arrowprops=dict(arrowstyle="-|>", color=LTGREY, lw=2, alpha=0.75 * a))
    P.label(dax, 6.55, -0.35, "x", LTGREY, 22, a * 0.9)
    P.label(dax, -0.35, 4.5, "y", LTGREY, 22, a * 0.9)
    P.label(dax, -0.3, -0.35, "O", LTGREY, 20, a * 0.9)


def ring(dax, a, frac=1.0, lw=5, col=CYAN):
    if a <= 0.01 or frac <= 0:
        return
    th = np.linspace(0, 2 * math.pi * frac, max(3, int(240 * frac)))
    ln = dax.plot(H0 + R0 * np.cos(th), K0 + R0 * np.sin(th), color=col, lw=lw, alpha=a, zorder=6,
                  solid_capstyle="round")[0]
    P.glow(ln, col, widths=(18, 10, 5), alpha=0.22)


def centre_ball(dax, a):
    P.shadow(dax, H0 + 0.05, K0 - 0.2, 0.5, 0.12, alpha=0.5 * a, zorder=6)
    for k in range(4):
        dax.add_patch(Circle((H0, K0), 0.2 + 0.08 * k, color=GOLD, alpha=a * 0.06, lw=0, zorder=7))
    P.sphere(dax, H0, K0, 0.17, GOLD, alpha=a, zorder=9)


def tiles3d(c, a, t):
    """Completing the square as real 3D slabs: x², then 2gx split into two strips, then the g² corner."""
    p1 = P.ease_io(c.phase("square", 0.00, 0.16))
    p2 = P.ease_io(c.phase("square", 0.12, 0.30))
    p3 = P.ease_io(c.phase("square", 0.32, 0.56))
    p4 = P.spring(c.phase("square", 0.62, 0.82))
    p5 = ease(c.phase("square", 0.80, 0.95))
    x, g, hz = TILE_X, TILE_G, 0.16
    off = lerp(-(x + 0.45 + 2 * g) / 2, -(x + g) / 2, p3)
    a3 = P.axes3d(c, elev=lerp(62, 46, c.phase("square", 0, 1)), azim=-62 + 10 * c.phase("square", 0, 1),
                  lim=2.4, zoom=lerp(1.2, 1.6, p3))

    def slab(x0, y0, dx, dy, col, al, z0=0.0, zo=5):
        if al > 0.01 and dx > 0.01 and dy > 0.01:
            a3.bar3d(off + x0, off + y0, z0, dx, dy, hz, color=col, shade=True, alpha=al, zorder=zo,
                     edgecolor=(1, 1, 1, 0.35 * al), linewidth=0.8)

    def tag(x0, y0, z0, s, col, al, size=26):
        if al > 0.01:
            tx = a3.text(off + x0, off + y0, z0, s, ha="center", va="center", fontsize=size, fontweight="bold",
                         color=col, alpha=min(1, al), zorder=60)
            import matplotlib.patheffects as pe
            tx.set_path_effects([pe.withStroke(linewidth=7, foreground=P.NAVY), pe.Normal()])

    # floor glow
    th = np.linspace(0, 2 * math.pi, 60)
    a3.plot(1.9 * np.cos(th), 1.9 * np.sin(th), np.zeros_like(th), color="#4da3ff", lw=1, alpha=0.15 * a, zorder=1)
    slab(0, 0, x, x, SQ_COL, a * p1, zo=5)
    # 2gx: one slab of width 2g beside the square, then it splits into two g-strips that hug x²
    if p3 <= 0:
        slab(x + 0.45, 0, 2 * g * p2 + 1e-3, x, STRIP_COL, a * p2, zo=6)
        tag(x + 0.45 + g, x / 2, hz + 0.05, "2gx", WHITE, a * p2, 24)
    else:
        sx = lerp(x + 0.45, x, p3)                                  # strip 1 slides in to the right edge
        slab(sx, 0, g, x, STRIP_COL, a, zo=6)
        bx, by = lerp(x + 0.45 + g, 0, p3), lerp(0, x, p3)           # strip 2 turns to lie along the top edge
        bw, bh = lerp(g, x, p3), lerp(x, g, p3)
        slab(bx, by, bw, bh, STRIP_COL, a, zo=7)
        tag(sx + g / 2, x / 2, hz + 0.05, "gx", WHITE, a * p3, 24)
        tag(bx + bw / 2, by + bh / 2, hz + 0.05, "gx", WHITE, a * p3, 24)
    tag(x / 2, x / 2, hz + 0.05, "x²", WHITE, a * p1, 32)
    # the missing corner g² drops in
    if p4 > 0:
        slab(x, x, g, g, CORNER_COL, a * min(1, p4 * 3), z0=lerp(1.6, 0.0, min(1.0, p4)), zo=8)
        tag(x + g / 2, x + g / 2, lerp(1.6, 0.0, min(1.0, p4)) + hz + 0.12, "g²", GOLD, a * min(1, p4 * 3), 26)
    # side lengths
    tag(x / 2, -0.38, 0, "x", LTGREY, a * p1 * (1 - p5), 24)
    tag(-0.38, x / 2, 0, "x", LTGREY, a * p1 * (1 - p5), 24)
    tag(x + g / 2, -0.38, 0, "g", PINK, a * p3 * (1 - p5), 24)
    if p5 > 0:                                                      # finished square: side x + g
        e = x + g
        for (xs, ys) in (([0, e, e, 0, 0], [0, 0, e, e, 0]),):
            ln = a3.plot(off + np.array(xs), off + np.array(ys), np.full(5, hz + 0.01), color=GOLD, lw=4,
                         alpha=a * p5, zorder=50)[0]
            P.glow(ln, GOLD, widths=(14, 8), alpha=0.25)
        tag(e / 2, -0.42, 0, "x + g", GOLD, a * p5, 26)
        tag(-0.55, e / 2, 0, "x + g", GOLD, a * p5, 26)


def bowl3d(c, a, t):
    """z = x² + y² − 4x − 2y − 4 = (x − 2)² + (y − 1)² − 9 : a bowl whose z = 0 slice is the circle."""
    S = 2.6                                             # vertical squash for display only
    b = c.beat("bowl")
    u = (t - b["start"]) / max(1e-6, b["end"] - b["start"])
    a3 = P.axes3d(c, elev=lerp(30, 20, min(1, u)), azim=-70 + 18 * u, lim=3.7, zoom=1.5)
    rho, th = np.mgrid[0:3.35:22j, 0:2 * math.pi:48j]
    X, Y = rho * np.cos(th), rho * np.sin(th)
    Zt = ((X + H0) ** 2 + (Y + K0) ** 2 - 4 * (X + H0) - 2 * (Y + K0) + C0) / S   # evaluate the real polynomial
    grow = P.ease_io(c.phase("bowl", 0.0, 0.35))
    from matplotlib.colors import LightSource
    a3.plot_surface(X, Y, Zt * grow, color="#2ad4ff", shade=True, lightsource=LightSource(azdeg=315, altdeg=45),
                    alpha=0.55 * a, linewidth=0, antialiased=True, zorder=1)
    a3.plot_wireframe(X, Y, Zt * grow, rstride=3, cstride=4, color="white", lw=0.5, alpha=0.18 * a, zorder=2)
    # the floor z = 0
    fl = np.linspace(-3.8, 3.8, 2)
    FX, FY = np.meshgrid(fl, fl)
    a3.plot_surface(FX, FY, np.zeros_like(FX), color="#4da3ff", alpha=0.13 * a, linewidth=0, shade=False, zorder=3)
    # the cut = our circle
    ca = ease(c.phase("bowl", 0.30, 0.55)) * a
    tt = np.linspace(0, 2 * math.pi, 120)
    if ca > 0.01:
        ln = a3.plot(R0 * np.cos(tt), R0 * np.sin(tt), np.zeros_like(tt), color=GOLD, lw=5, alpha=ca, zorder=10)[0]
        P.glow(ln, GOLD, widths=(16, 8), alpha=0.3)
        a3.plot([0, R0 * math.cos(-0.5)], [0, R0 * math.sin(-0.5)], [0, 0], color=WHITE, lw=3, alpha=ca, zorder=11)
        a3.scatter([0], [0], [0], s=140, color=GOLD, alpha=ca, depthshade=False, zorder=12)
    import matplotlib.patheffects as pe

    def tag(x, y, z, s, col, al, size=24):
        if al > 0.01:
            tx = a3.text(x, y, z, s, ha="center", va="center", fontsize=size, fontweight="bold", color=col,
                         alpha=min(1, al), zorder=60)
            tx.set_path_effects([pe.withStroke(linewidth=7, foreground=P.NAVY), pe.Normal()])
    tag(0, 0, 0.6, "(2, 1)", GOLD, ca, 28)
    tag(R0 * math.cos(-0.5) * 0.75, R0 * math.sin(-0.5) * 0.75 - 0.35, 0.5, "r = 3", WHITE, ca, 28)
    va = ease(c.phase("bowl", 0.55, 0.8)) * a
    tag(0, 0, -9 / S - 0.45, "lowest point −9 = −r²", LTGREY, va, 22)
    dax = c.area(0.0, 0.0, 6.0)
    P.label(dax, 0, 1.95, "z = x² + y² − 4x − 2y − 4", WHITE, 30, a * ease(c.phase("bowl", 0.05, 0.3)))
    P.label(dax, 0, 1.45, "cut at z = 0  →  the circle", GOLD, 26, ca, glow_col=GOLD)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("square", 0.0, 0.12)))
    Sq = ease(c.phase("square", 0.04, 0.2)) * (1 - ease(c.phase("centre", 0.0, 0.12)))
    D = ease(c.phase("centre", 0.04, 0.2)) * (1 - ease(c.phase("bowl", 0.0, 0.12)))
    Bw = ease(c.phase("bowl", 0.04, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.15)))
    F = ease(c.phase("math", 0.08, 0.35))

    # slow camera over the coordinate plane
    t0 = c.beat("hook")["start"]
    cam = P.ease_io((t - t0) / 30.0)
    wid, cx = lerp(10.6, 9.9, cam), lerp(2.15, 1.95, cam)

    # ---- scene A: the definition — distance r from the centre (hook, dist, expand)
    if A > 0.01:
        dax = c.area(cx, 1.0, wid)
        dim = 1 - 0.88 * ease(c.phase("expand", 0.0, 0.2))
        a = A * dim
        plane(dax, a)
        tr = P.ease_io(c.phase("hook", 0.12, 0.85))
        ring(dax, a, tr)
        centre_ball(dax, a)
        ang = 2 * math.pi * tr + PARK * P.ease_io(c.phase("dist", 0.0, 0.3))
        px, py = H0 + R0 * math.cos(ang), K0 + R0 * math.sin(ang)
        if tr > 0.02:
            rl = dax.plot([H0, px], [K0, py], color=WHITE, lw=3.5, alpha=a, zorder=8)[0]
            P.glow(rl, WHITE, widths=(10, 5), alpha=0.18)
            P.sphere(dax, px, py, 0.16, PINK, alpha=a, zorder=10)
            mx, my = (H0 + px) / 2, (K0 + py) / 2
            nx, ny = -math.sin(ang), math.cos(ang)
            P.label(dax, mx + 0.38 * nx, my + 0.38 * ny, "r", WHITE, 30, a)
        if c.at("hook") and not c.at("dist"):
            P.label(dax, H0, K0 - 0.6, "centre", GOLD, 24, a * ease(c.phase("hook", 0.1, 0.3)))
        lg = ease(c.phase("dist", 0.25, 0.55)) * a
        if lg > 0.01:
            dax.plot([H0, px], [K0, K0], color=PINK, lw=4, ls=(0, (5, 3)), alpha=lg, zorder=7)
            dax.plot([px, px], [K0, py], color=CYAN, lw=4, ls=(0, (5, 3)), alpha=lg, zorder=7)
            s = 0.25
            dax.plot([px - s, px - s, px], [K0, K0 + s, K0 + s], color=LTGREY, lw=2, alpha=lg, zorder=7)
            P.label(dax, (H0 + px) / 2, K0 - 0.42, "x − h", PINK, 26, lg)
            P.label(dax, px + 0.95, (K0 + py) / 2, "y − k", CYAN, 26, lg)
            P.label(dax, H0 - 0.55, K0 - 0.6, "C(h, k)", GOLD, 24, lg)
            P.label(dax, px + 0.7, py + 0.5, "P(x, y)", PINK, 24, lg)
        # expand: rename the pieces
        if c.at("expand"):
            dax2 = c.area(0.0, 0.0, 6.0)
            for k, (s, col) in enumerate((("g = −h", PINK), ("f = −k", CYAN), ("c = h² + k² − r²", GREEN))):
                ra = ease(c.phase("expand", 0.30 + 0.14 * k, 0.45 + 0.14 * k)) * A
                P.label(dax2, 0, 1.25 - 1.0 * k, s, col, 40 - 2 * k, ra, glow_col=col)

    # ---- scene B: completing the square in real 3D
    if Sq > 0.01:
        tiles3d(c, Sq, t)

    # ---- scene C: centre (−g, −f) and radius √(g² + f² − c)
    if D > 0.01:
        dax = c.area(cx, 1.0, wid)
        plane(dax, D)
        ring(dax, D, 1.0)
        m1 = ease(c.phase("centre", 0.15, 0.35)) * D
        m2 = ease(c.phase("centre", 0.32, 0.52)) * D
        arrow(dax, 0, 0, H0 * min(1, m1 * 1.2), 0, PINK, m1)
        P.label(dax, H0 / 2, -0.45, "−g", PINK, 28, m1)
        arrow(dax, H0, 0, H0, K0 * min(1, m2 * 1.2), CYAN, m2)
        P.label(dax, H0 + 0.5, K0 / 2, "−f", CYAN, 28, m2)
        centre_ball(dax, D * max(m2, 0.3))
        P.label(dax, H0, K0 + 0.6, "(−g, −f)", GOLD, 28, m2, glow_col=GOLD)
        ra = ease(c.phase("centre", 0.55, 0.8)) * D
        ang = math.radians(140)
        qx, qy = H0 + R0 * math.cos(ang), K0 + R0 * math.sin(ang)
        if ra > 0.01:
            rl = dax.plot([H0, lerp(H0, qx, ra)], [K0, lerp(K0, qy, ra)], color=GREEN, lw=4, alpha=ra, zorder=8)[0]
            P.glow(rl, GREEN, widths=(12, 6), alpha=0.22)
            P.label(dax, 1.45, 2.75, "r = √(g² + f² − c)", GREEN, 28, ra, glow_col=GREEN)

    # ---- scene D: a real example as a 3D bowl
    if Bw > 0.01:
        bowl3d(c, Bw, t)

    # ---- scene E: the result
    if F > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        th = np.linspace(0, 2 * math.pi, 200)
        rr = 1.25 + 0.03 * math.sin(t * 2)
        ln = dax.plot(rr * np.cos(th), 0.35 + rr * np.sin(th), color=CYAN, lw=6, alpha=F * 0.9, zorder=5)[0]
        P.glow(ln, CYAN, widths=(18, 10), alpha=0.2)
        P.sphere(dax, 0, 0.35, 0.15, GOLD, alpha=F, zorder=7)
        P.label(dax, 0, 2.0, "x² + y² + 2gx + 2fy + c = 0", GOLD, 36, F, glow_col=GOLD)
        P.label(dax, 0, -1.3, "same x², y² coefficient  ·  no xy", WHITE, 26, ease(c.phase("math", 0.3, 0.6)))

    # ---- equation read-outs under the picture
    e_h = ease(c.phase("hook", 0.15, 0.35)) * (1 - ease(c.phase("dist", 0.0, 0.15)))
    eq(c, "x² + y² + 2gx + 2fy + c = 0  ?", 0.352, e_h, GOLD, 42)
    e_d = ease(c.phase("dist", 0.5, 0.7)) * (1 - ease(c.phase("square", 0.0, 0.12)))
    eq(c, "(x − h)² + (y − k)² = r²", 0.352, e_d * (1 - 0.5 * ease(c.phase("expand", 0.0, 0.2))), WHITE, 42)
    e_e = ease(c.phase("expand", 0.1, 0.3)) * (1 - ease(c.phase("square", 0.0, 0.12)))
    eq(c, "x² + y² − 2hx − 2ky + (h² + k² − r²) = 0", 0.300, e_e, WHITE, 36)
    e_g = ease(c.phase("expand", 0.75, 0.9)) * (1 - ease(c.phase("square", 0.0, 0.12)))
    eq(c, "x² + y² + 2gx + 2fy + c = 0", 0.248, e_g, GOLD, 40)
    e_s = ease(c.phase("square", 0.3, 0.45)) * (1 - ease(c.phase("centre", 0.0, 0.12)))
    eq(c, "x² + 2gx = x² + gx + gx", 0.352, e_s, WHITE, 40)
    eq(c, "x² + 2gx + g² = (x + g)²", 0.292, ease(c.phase("square", 0.8, 0.92)) * (1 - ease(c.phase("centre", 0.0, 0.12))),
       GOLD, 42)
    e_c = ease(c.phase("centre", 0.05, 0.2)) * (1 - ease(c.phase("bowl", 0.0, 0.12)))
    eq(c, "(x + g)² + (y + f)² = g² + f² − c", 0.352, e_c, WHITE, 40)
    eq(c, "centre (−g, −f),  r = √(g² + f² − c)", 0.292,
       ease(c.phase("centre", 0.6, 0.75)) * (1 - ease(c.phase("bowl", 0.0, 0.12))), GOLD, 38)
    e_b = ease(c.phase("bowl", 0.1, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.15)))
    eq(c, "g = −2,  f = −1,  c = −4", 0.352, e_b, WHITE, 40)
    eq(c, "centre (2, 1),  r = √(4 + 1 + 4) = 3", 0.292,
       ease(c.phase("bowl", 0.5, 0.65)) * (1 - ease(c.phase("math", 0.0, 0.15))), GOLD, 38)
    c.steps([("centre (−g, −f)", 0.15, WHITE),
             ("r = √(g² + f² − c)", 0.45, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "वृत्त समीकरण में 2g, 2f क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":   ("वृत्त यानी केंद्र से आर दूरी पर सारे बिंदु। फिर समीकरण ऐसा क्यों?",
                   "वृत्त = केंद्र से दूरी r पर सारे बिंदु। फिर x² + y² + 2gx + 2fy + c = 0 क्यों?"),
        "dist":   ("केंद्र एच, के लो। दूरी सूत्र से यही समीकरण मिलता है।",
                   "केंद्र C(h, k):  (x − h)² + (y − k)² = r²"),
        "expand": ("इसे खोलो, फिर नाम दो: जी बराबर माइनस एच, एफ बराबर माइनस के, अचर सी।",
                   "खोलने पर नाम दो:  g = −h,  f = −k,  c = h² + k² − r²"),
        "square": ("दो जी क्यों? एक्स स्क्वेयर्ड के दो तरफ़ जी एक्स की दो पट्टियाँ। जी स्क्वेयर्ड जोड़ो, पूरा वर्ग।",
                   "x² + gx + gx + g² = (x + g)²  — ‘2’ से दो बराबर पट्टियाँ"),
        "centre": ("तो केंद्र माइनस जी, माइनस एफ। त्रिज्या, रूट जी स्क्वेयर्ड प्लस एफ स्क्वेयर्ड माइनस सी।",
                   "केंद्र (−g, −f),  त्रिज्या r = √(g² + f² − c)"),
        "bowl":   ("उदाहरण: माइनस चार एक्स, माइनस दो वाई, माइनस चार। केंद्र दो, एक। त्रिज्या तीन।",
                   "x² + y² − 4x − 2y − 4 = 0 → केंद्र (2, 1), r = 3"),
        "math":   ("एक्स स्क्वेयर्ड और वाई स्क्वेयर्ड के गुणांक बराबर, और एक्स वाई पद नहीं, तो वृत्त।",
                   "x², y² के गुणांक बराबर, xy पद नहीं → वृत्त"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — वृत्त का समीकरण x² + y² + 2gx + 2fy + c = 0 ही क्यों लिखते हैं?

📍 परिभाषा: वृत्त का हर बिंदु केंद्र C(h, k) से दूरी r पर है
📐 दूरी सूत्र → (x − h)² + (y − k)² = r²

🔓 खोलने पर → x² + y² − 2hx − 2ky + (h² + k² − r²) = 0
✏️ नाम दो: g = −h, f = −k, c = h² + k² − r² → x² + y² + 2gx + 2fy + c = 0

🟦 "2" क्यों? x² + 2gx = x² + gx + gx — दो बराबर पट्टियाँ। g² जोड़ो तो पूरा वर्ग (x + g)²।
✅ (x + g)² + (y + f)² = g² + f² − c → केंद्र (−g, −f), त्रिज्या √(g² + f² − c)

🧮 उदाहरण: x² + y² − 4x − 2y − 4 = 0 → केंद्र (2, 1), r = √(4 + 1 + 4) = 3

📝 JEE के लिए: x² और y² के गुणांक बराबर हों और xy पद न हो, तभी वृत्त।

वृत्त (शंकु परिच्छेद) — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Circles #Maths #JEE2027""",
}
