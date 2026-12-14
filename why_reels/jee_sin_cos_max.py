"""JEE WHY? — Why can sin θ and cos θ never be greater than 1?  (Trigonometric Functions)"""
import math

import numpy as np
from matplotlib.patches import Arc, Circle, Rectangle
import matplotlib.patheffects as pe
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 229
TITLE = "Why can't sin or cos EXCEED 1?"
TAGS = "JEE Maths · Trigonometric Functions"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",    "Sine and cosine keep changing, yet never go above one. Why can't sin theta be two?",
                "sin θ and cos θ keep changing… but never above 1. Why can't sin θ = 2?", 4.6),
    ("ratio",   "Sin theta is perpendicular over hypotenuse. Cos theta is base over hypotenuse.",
                "sin θ = P / H ,   cos θ = B / H", 4.8),
    ("longest", "The hypotenuse faces the right angle, so it is always the longest side.",
                "H² = P² + B²  →  H is ALWAYS the longest side", 4.8),
    ("tilt",    "Tilt the triangle. P grows, but it can only catch H at ninety degrees.",
                "Tilt it: P grows… but never beats H.  At 90°, P = H → sin 90° = 1", 5.6),
    ("circle",  "Make H one: the unit circle. The point is cos theta, sin theta, always on the circle.",
                "Unit circle (H = 1):  point = (cos θ, sin θ) — it never leaves the circle", 5.6),
    ("helix",   "Spin it forward. Its shadows draw the sine and cosine waves, trapped between minus one and one.",
                "Spin it forward → its shadows ARE the sin and cos waves, trapped in [−1, 1]", 5.8),
    ("math",    "J E E trap: sin x equals two has no solution. The range is minus one to one.",
                "sin x = 2 → NO solution.  Range of sin x and cos x = [−1, 1]", 5.0),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why can sin θ and cos θ NEVER be greater than 1?

📐 Right triangle: sin θ = P/H, cos θ = B/H
🔺 H² = P² + B² → the hypotenuse is ALWAYS the longest side
➗ (smaller) ÷ (bigger) < 1 → e.g. 3-4-5: sin θ = 3/5 = 0.6, cos θ = 4/5 = 0.8

↗️ Tilt the triangle: P grows (sin 85° ≈ 0.996) but only equals H at 90° → sin 90° = 1, the maximum.
⭕ Unit circle: (cos θ, sin θ) always lies on a circle of radius 1 → both stay in [−1, 1] for every angle.
🌀 Spin it forward in 3D: its shadows are the sin and cos waves, trapped between −1 and +1.

📝 JEE use: −1 ≤ sin x ≤ 1, −1 ≤ cos x ≤ 1 → sin x = 2 has NO real solution; range of sin x and cos x = [−1, 1].

Trigonometric Functions — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Trigonometry #TrigonometricFunctions #Maths #JEE2027"""

# ---------------------------------------------------------------- numbers (computed, not typed)
TH0 = math.degrees(math.atan2(3, 4))             # 3-4-5 triangle: θ ≈ 36.87°
SIN0, COS0 = math.sin(math.radians(TH0)), math.cos(math.radians(TH0))
assert abs(SIN0 - 0.6) < 1e-12 and abs(COS0 - 0.8) < 1e-12 and abs(3 ** 2 + 4 ** 2 - 5 ** 2) == 0
TILT_MAX = 85.0
assert round(math.sin(math.radians(TILT_MAX)), 3) == 0.996

TALL = [0.0, 0.335, 1.0, 0.495]                  # drawing box without step lines
SIN_COL, COS_COL, HYP_COL = PINK, CYAN, GOLD


def gline(dax, xs, ys, col, a, lw=4.5, z=6, ls="-", glow=True):
    if a <= 0.01:
        return
    ln = dax.plot(xs, ys, color=col, lw=lw, alpha=min(1, a), zorder=z, ls=ls, solid_capstyle="round")[0]
    if glow:
        P.glow(ln, col, widths=(14, 8), alpha=0.22)
    return ln


def label3d(a3, x, y, z, s, col, size, a):
    if a <= 0.01:
        return
    t = a3.text(x, y, z, s, ha="center", va="center", fontsize=size, color=col, fontweight="bold", alpha=min(1, a),
                zorder=60)
    t.set_path_effects([pe.withStroke(linewidth=7, foreground=P.NAVY), pe.Normal()])


# ---------------------------------------------------------------- scene 0: the hook — waves that never pass ±1
def hook_scene(c, A):
    dax = c.area(0.0, 0.0, 6.0, box=TALL)
    amp, x0, x1 = 1.2, -2.55, 2.55
    pr = P.ease_io(c.phase("hook", 0.05, 0.85))
    xs = np.linspace(x0, x0 + (x1 - x0) * max(0.01, pr), 300)
    th = (xs - x0) / (x1 - x0) * 4 * math.pi
    for s in (1, -1):
        gline(dax, [x0, x1], [s * amp, s * amp], GOLD, 0.8 * A, lw=2.5, ls=(0, (6, 5)), glow=False, z=3)
        P.label(dax, -2.78, s * amp, "+1" if s > 0 else "−1", GOLD, 22, A)
    dax.plot([x0, x1], [0, 0], color=LTGREY, lw=1.5, alpha=0.4 * A, zorder=2)
    gline(dax, xs, amp * np.cos(th), COS_COL, 0.85 * A, lw=4, z=5)
    gline(dax, xs, amp * np.sin(th), SIN_COL, A, lw=5, z=6)
    P.sphere(dax, xs[-1], amp * math.sin(th[-1]), 0.11, SIN_COL, alpha=A, zorder=10)
    P.sphere(dax, xs[-1], amp * math.cos(th[-1]), 0.09, COS_COL, alpha=A, zorder=9)
    P.label(dax, -1.8, -1.75, "sin θ", SIN_COL, 26, A)
    P.label(dax, -0.4, -1.75, "cos θ", COS_COL, 26, A)
    qa = ease(c.phase("hook", 0.5, 0.7)) * A
    gline(dax, [x0, 0.2], [2.25, 2.25], PINK, 0.8 * qa, lw=2.5, ls=(0, (3, 5)), glow=False, z=3)
    P.label(dax, 1.45, 2.25, "sin θ = 2 ?", PINK, 32, qa * (0.8 + 0.2 * math.sin(c.t * 7)), glow_col=PINK)


# ---------------------------------------------------------------- scene 1: the right triangle
def tri_theta(c):
    if not c.at("tilt"):
        return TH0
    th = lerp(TH0, TILT_MAX, P.ease_io(c.phase("tilt", 0.05, 0.55)))
    return lerp(th, 90.0, P.ease_io(c.phase("tilt", 0.66, 0.8)))


def triangle_scene(c, A):
    t = c.t
    # slow camera push-in across the triangle beats
    cam = P.ease_io(c.phase("ratio", 0.0, 1.0)) * 0.15 - P.ease_io(c.phase("tilt", 0.0, 0.4)) * 0.15
    dax = c.area(0.0, 0.0, 6.0 - cam * 2, box=TALL)
    th = tri_theta(c)
    r = math.radians(th)
    L = 4.0
    O = np.array([-1.9, -1.65])
    Bx = L * math.cos(r)
    Ph = L * math.sin(r)
    Ft = O + [Bx, 0]
    Tp = O + [Bx, Ph]
    k = L / 5                                     # world units per triangle unit (H = 5)

    # tilt: the tip runs along a circle of radius H
    if c.at("tilt"):
        ta = ease(c.phase("tilt", 0.02, 0.15)) * A
        aa = np.linspace(0, math.radians(90), 120)
        gline(dax, O[0] + L * np.cos(aa), O[1] + L * np.sin(aa), CYAN, 0.45 * ta, lw=2, ls=(0, (4, 5)), glow=False, z=2)
        P.label(dax, O[0] + L * 0.93 + 0.55, O[1] + L * 0.37 + 0.05, "radius = H", CYAN, 20,
                ta * (1 - ease(c.phase("tilt", 0.45, 0.6))))

    # glass fill + soft shadow
    P.shadow(dax, O[0] + Bx / 2, O[1] - 0.12, max(0.6, Bx * 1.1), 0.22, alpha=0.4 * A)
    dax.fill([O[0], Ft[0], Tp[0]], [O[1], Ft[1], Tp[1]], color=HYP_COL, alpha=0.07 * A, lw=0, zorder=3)
    # sides
    gline(dax, [O[0], Ft[0]], [O[1], Ft[1]], COS_COL, A, lw=7, z=6)
    gline(dax, [Ft[0], Tp[0]], [Ft[1], Tp[1]], SIN_COL, A, lw=7, z=6)
    gline(dax, [O[0], Tp[0]], [O[1], Tp[1]], HYP_COL, A, lw=8, z=7)
    # right-angle mark
    if Bx > 0.4:
        s = 0.22
        dax.plot([Ft[0] - s, Ft[0] - s, Ft[0]], [Ft[1], Ft[1] + s, Ft[1] + s], color=WHITE, lw=2, alpha=0.8 * A, zorder=8)
    # θ arc
    dax.add_patch(Arc(tuple(O), 1.1, 1.1, theta1=0, theta2=th, color=WHITE, lw=2.5, alpha=0.85 * A, zorder=8))
    mid = r / 2
    P.label(dax, O[0] + 0.78 * math.cos(mid), O[1] + 0.78 * math.sin(mid), "θ", WHITE, 24, A * (1 if th < 70 else 0))
    for p in (O, Ft, Tp):
        P.sphere(dax, p[0], p[1], 0.09, WHITE, alpha=A, zorder=10)

    # side labels (numbers only while the triangle is the 3-4-5 one)
    num = 1 - ease(c.phase("tilt", 0.03, 0.12)) if c.at("tilt") else 1.0
    la = ease(c.phase("ratio", 0.1, 0.35)) * A
    nx, ny = -math.sin(r), math.cos(r)
    hl = la * (1 - ease(c.phase("longest", 0.4, 0.5)) * (1 - ease(c.phase("tilt", 0.0, 0.1)))) if c.at("longest") else la
    P.label(dax, O[0] + Bx / 2 + nx * 0.42, O[1] + Ph / 2 + ny * 0.42, "H = 5" if num > 0.5 else "H", HYP_COL, 26, hl,
            glow_col=HYP_COL)
    P.label(dax, Ft[0] + 0.55 + (0.15 if num > 0.5 else 0), Ft[1] + Ph / 2, "P = 3" if num > 0.5 else "P", SIN_COL, 26, la)
    if Bx > 0.6:
        P.label(dax, O[0] + Bx / 2, O[1] - 0.38, "B = 4" if num > 0.5 else "B", COS_COL, 26, la)

    # overlay (fixed)
    ov = c.area(0.0, 0.0, 6.0, box=TALL)
    if c.at("ratio") and not c.at("longest"):
        ra = ease(c.phase("ratio", 0.3, 0.5)) * A
        P.label(ov, 0.35, 2.15, "sin θ = P / H = 3/5 = 0.6", SIN_COL, 28, ra, glow_col=SIN_COL)
        P.label(ov, 0.35, 1.55, "cos θ = B / H = 4/5 = 0.8", COS_COL, 28, ease(c.phase("ratio", 0.55, 0.75)) * A,
                glow_col=COS_COL)

    # longest: lay copies of B and P along the hypotenuse — both fall short
    if c.at("longest") and not c.at("tilt"):
        P.label(ov, 0.35, 2.15, "H² = P² + B²", WHITE, 32, ease(c.phase("longest", 0.0, 0.2)) * A)
        P.label(ov, 0.35, 1.6, "25 = 9 + 16", LTGREY, 24, ease(c.phase("longest", 0.1, 0.3)) * A)
        off = 0.2
        u = np.array([math.cos(r), math.sin(r)])
        nvec = np.array([nx, ny])
        # B copy: rotates about O from the base onto H (below the line)
        pb = P.ease_io(c.phase("longest", 0.2, 0.45))
        ab = ease(c.phase("longest", 0.15, 0.25)) * A
        angb = r * pb
        endb = O + 4 * k * np.array([math.cos(angb), math.sin(angb)]) - nvec * off * pb
        gline(dax, [O[0] - nvec[0] * off * pb, endb[0]], [O[1] - nvec[1] * off * pb, endb[1]], COS_COL, ab, lw=6, z=9)
        # P copy: stands up at O, then rotates down onto H (above the line)
        pp = P.ease_io(c.phase("longest", 0.5, 0.75))
        ap = ease(c.phase("longest", 0.45, 0.55)) * A
        angp = lerp(math.pi / 2, r, pp)
        st = O + nvec * off * pp
        endp = st + 3 * k * np.array([math.cos(angp), math.sin(angp)])
        gline(dax, [st[0], endp[0]], [st[1], endp[1]], SIN_COL, ap, lw=6, z=9)
        ea = ease(c.phase("longest", 0.78, 0.95)) * A
        tip = O + 5 * k * u
        if ea > 0.01:
            for p in (O + 4 * k * u, O + 3 * k * u):
                dax.plot([p[0] - nvec[0] * 0.35, p[0] + nvec[0] * 0.35], [p[1] - nvec[1] * 0.35, p[1] + nvec[1] * 0.35],
                         color=WHITE, lw=2, alpha=ea, zorder=10)
            P.label(ov, -0.6, 1.05, "P < H ,  B < H", GOLD, 30, ea, glow_col=GOLD)

    # tilt read-out
    if c.at("tilt"):
        ro = ease(c.phase("tilt", 0.05, 0.2)) * A
        s = math.sin(r)
        if th < 89.95:
            P.label(ov, 1.55, 2.25, f"θ = {th:.0f}°", WHITE, 26, ro)
            P.label(ov, 1.55, 1.7, f"sin θ = {s:.3f}", SIN_COL, 30, ro, glow_col=SIN_COL)
        else:
            P.label(ov, 1.4, 2.25, "P = H", GOLD, 32, A, glow_col=GOLD)
            P.label(ov, 1.4, 1.65, "sin 90° = 1", SIN_COL, 32, A, glow_col=SIN_COL)
            P.label(ov, 1.4, 1.1, "(the maximum)", LTGREY, 22, A)


# ---------------------------------------------------------------- scene 2: unit circle
def circ_theta(c):
    return 90.0 + 360.0 * P.ease_io(c.phase("circle", 0.12, 0.92))


def circle_scene(c, A):
    dax = c.area(0.0, 0.05, lerp(6.4, 6.0, P.ease_io(c.phase("circle", 0.0, 1.0))), box=TALL)
    R = 1.85
    cy = -0.25
    th = circ_theta(c)
    r = math.radians(th)
    cs, sn = math.cos(r), math.sin(r)
    px, py = R * cs, cy + R * sn
    # axes
    dax.plot([-2.6, 2.6], [cy, cy], color=LTGREY, lw=1.6, alpha=0.45 * A, zorder=3)
    dax.plot([0, 0], [cy - 2.3, cy + 2.3], color=LTGREY, lw=1.6, alpha=0.45 * A, zorder=3)
    # the ±1 box the point can never leave
    ba = ease(c.phase("circle", 0.45, 0.7)) * A
    dax.add_patch(Rectangle((-R, cy - R), 2 * R, 2 * R, facecolor="none", edgecolor=GOLD, lw=2.2, ls=(0, (6, 5)),
                            alpha=0.85 * ba, zorder=3))
    for s in (1, -1):
        P.label(dax, s * R + s * 0.3, cy - 0.3, "1" if s > 0 else "−1", GOLD, 22, max(ba, 0.0))
        P.label(dax, 0.3, cy + s * R + s * 0.22, "1" if s > 0 else "−1", GOLD, 22, max(ba, 0.0))
    P.shadow(dax, 0.05, cy - R - 0.2, 3.2, 0.25, alpha=0.35 * A)
    dax.add_patch(Circle((0, cy), R, facecolor=CYAN, edgecolor="none", alpha=0.07 * A, zorder=3))
    rim = dax.add_patch(Circle((0, cy), R, facecolor="none", edgecolor=CYAN, lw=4.5, alpha=0.9 * A, zorder=4))
    P.glow(rim, CYAN, widths=(16, 8), alpha=0.22)
    # radius, projections
    gline(dax, [0, px], [cy, py], HYP_COL, A, lw=5, z=7)
    gline(dax, [0, px], [cy, cy], COS_COL, A, lw=7, z=8)
    gline(dax, [px, px], [cy, py], SIN_COL, A, lw=7, z=8)
    dax.add_patch(Arc((0, cy), 0.7, 0.7, theta1=0, theta2=th % 360, color=WHITE, lw=2.2, alpha=0.7 * A, zorder=7))
    P.sphere(dax, px, py, 0.12, WHITE, alpha=A, zorder=10)
    P.sphere(dax, 0, cy, 0.06, WHITE, alpha=A, zorder=10)
    la = ease(c.phase("circle", 0.05, 0.25)) * A
    mid = r / 2 if (th % 360) > 40 else math.radians(25)
    P.label(dax, R * 0.55 * math.cos(r) - 0.28 * sn, cy + R * 0.55 * sn + 0.28 * cs, "1", HYP_COL, 24, la)
    # read-out
    ov = c.area(0.0, 0.0, 6.0, box=TALL)
    P.label(ov, 0, 2.3, f"(cos θ, sin θ) = ({cs:+.2f}, {sn:+.2f})".replace("-", "−"), WHITE, 27, la)


# ---------------------------------------------------------------- scene 3: 3D helix and its two shadows
def helix_scene(c, A):
    t = c.t
    hp = c.phase("helix", 0.0, 1.0)
    azim = lerp(-74, -56, P.ease_io(hp))
    elev = lerp(24, 18, P.ease_io(hp))
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.75, box=TALL, zoom=1.12)
    r = 0.95
    X0, X1 = -1.7, 1.7
    WALL, FLOOR = 1.55, -1.3                     # y of the back wall (sin shadow), z of the floor (cos shadow)
    pr = P.ease_io(c.phase("helix", 0.05, 0.9))
    n = 400
    xs_all = np.linspace(X0, X1, n)
    th_all = (xs_all - X0) / (X1 - X0) * 4 * math.pi
    m = max(2, int(n * pr))
    xs, th = xs_all[:m], th_all[:m]
    # wall + floor panels
    yy = np.array([[WALL, WALL], [WALL, WALL]])
    a3.plot_surface(np.array([[X0, X1], [X0, X1]]), yy, np.array([[-r - 0.25, -r - 0.25], [r + 0.25, r + 0.25]]),
                    color=SIN_COL, alpha=0.06 * A, linewidth=0, zorder=1)
    a3.plot_surface(np.array([[X0, X1], [X0, X1]]), np.array([[-r - 0.25, -r - 0.25], [r + 0.25, r + 0.25]]),
                    np.array([[FLOOR, FLOOR], [FLOOR, FLOOR]]), color=COS_COL, alpha=0.06 * A, linewidth=0, zorder=1)
    # ±1 rails on both panels
    for s in (1, -1):
        a3.plot([X0, X1], [WALL, WALL], [s * r, s * r], color=GOLD, lw=2, ls=(0, (5, 4)), alpha=0.85 * A, zorder=2)
        a3.plot([X0, X1], [s * r, s * r], [FLOOR, FLOOR], color=GOLD, lw=2, ls=(0, (5, 4)), alpha=0.85 * A, zorder=2)
    # shadows: sin on the wall, cos on the floor
    ln = a3.plot(xs, np.full(m, WALL), r * np.sin(th), color=SIN_COL, lw=4, alpha=A, zorder=3)[0]
    P.glow(ln, SIN_COL, widths=(12, 6), alpha=0.22)
    ln = a3.plot(xs, r * np.cos(th), np.full(m, FLOOR), color=COS_COL, lw=4, alpha=A, zorder=3)[0]
    P.glow(ln, COS_COL, widths=(12, 6), alpha=0.22)
    # glass cylinder of radius 1
    u, v = np.mgrid[0:2 * np.pi:40j, X0:X1:2j]
    a3.plot_surface(v, r * np.cos(u), r * np.sin(u), color=CYAN, alpha=0.05 * A, linewidth=0, zorder=4)
    for xe in (X0, X1):
        uu = np.linspace(0, 2 * np.pi, 80)
        a3.plot(np.full(80, xe), r * np.cos(uu), r * np.sin(uu), color=CYAN, lw=1.5, alpha=0.5 * A, zorder=4)
    a3.plot([X0, X1], [0, 0], [0, 0], color=LTGREY, lw=1.2, alpha=0.4 * A, zorder=4)
    # the helix itself
    ln = a3.plot(xs, r * np.cos(th), r * np.sin(th), color=HYP_COL, lw=4.5, alpha=A, zorder=6)[0]
    P.glow(ln, HYP_COL, widths=(12, 6), alpha=0.22)
    x, yc, zs = xs[-1], r * math.cos(th[-1]), r * math.sin(th[-1])
    a3.plot([x, x], [yc, WALL], [zs, zs], color=SIN_COL, lw=1.6, ls=(0, (3, 3)), alpha=0.8 * A, zorder=7)
    a3.plot([x, x], [yc, yc], [zs, FLOOR], color=COS_COL, lw=1.6, ls=(0, (3, 3)), alpha=0.8 * A, zorder=7)
    a3.scatter([x], [WALL], [zs], s=110, color=SIN_COL, alpha=A, depthshade=False, zorder=8)
    a3.scatter([x], [yc], [FLOOR], s=110, color=COS_COL, alpha=A, depthshade=False, zorder=8)
    P.ball3d(a3, x, yc, zs, 0.11, WHITE, alpha=A, zorder=9)
    la = ease(c.phase("helix", 0.25, 0.45)) * A
    label3d(a3, X0 + 0.5, WALL, r + 0.35, "sin θ", SIN_COL, 26, la)
    label3d(a3, X0 - 0.1, -r - 0.5, FLOOR, "cos θ", COS_COL, 26, la)
    ba = ease(c.phase("helix", 0.5, 0.7)) * A
    label3d(a3, X0 - 0.3, WALL, r, "+1", GOLD, 22, ba)
    label3d(a3, X0 - 0.3, WALL, -r, "−1", GOLD, 22, ba)
    ov = c.area(0.0, 0.0, 6.0, box=TALL)
    P.label(ov, -0.3, -2.45, "radius 1 → trapped in [−1, 1]", GOLD, 28, ease(c.phase("helix", 0.62, 0.8)) * A, glow_col=GOLD)


# ---------------------------------------------------------------- scene 4: sin x = 2 never happens
def math_scene(c, M):
    from why_kit import DRAW_BOX
    dax = c.area(0.0, 0.0, 6.0, box=DRAW_BOX)
    amp, sx = 0.75, 6.0 / (4 * math.pi)
    xs = np.linspace(-2.8, 2.8, 400)
    pr = ease(c.phase("math", 0.0, 0.35))
    m = max(2, int(len(xs) * pr))
    dax.plot([-2.9, 2.9], [0, 0], color=LTGREY, lw=1.5, alpha=0.45 * M, zorder=2)
    for s in (1, -1):
        gline(dax, [-2.8, 2.8], [s * amp, s * amp], GOLD, 0.6 * M, lw=2, ls=(0, (6, 5)), glow=False, z=3)
        P.label(dax, -2.75, s * amp + 0.22 * s, "+1" if s > 0 else "−1", GOLD, 20, M)
    gline(dax, xs[:m], amp * np.sin(xs[:m] / sx), SIN_COL, M, lw=5, z=5)
    qa = ease(c.phase("math", 0.25, 0.45)) * M
    gline(dax, [-2.8, 2.8], [2 * amp, 2 * amp], PINK, 0.9 * qa, lw=3, ls=(0, (3, 4)), glow=False, z=4)
    P.label(dax, -1.6, 2 * amp + 0.3, "y = 2", PINK, 24, qa)
    P.label(dax, 1.3, 2 * amp + 0.3, "never meets ✗", PINK, 24, ease(c.phase("math", 0.4, 0.6)) * M, glow_col=PINK)


def draw(c):
    H0 = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("ratio", 0.0, 0.15)))
    T = ease(c.phase("ratio", 0.06, 0.25)) * (1 - ease(c.phase("circle", 0.0, 0.12)))
    Cc = ease(c.phase("circle", 0.06, 0.2)) * (1 - ease(c.phase("helix", 0.0, 0.12)))
    Hx = ease(c.phase("helix", 0.06, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.12)))
    M = ease(c.phase("math", 0.06, 0.2))
    if H0 > 0.01:
        hook_scene(c, H0)
    if T > 0.01:
        triangle_scene(c, T)
    if Cc > 0.01:
        circle_scene(c, Cc)
    if Hx > 0.01:
        helix_scene(c, Hx)
    if M > 0.01:
        math_scene(c, M)
    c.steps([("sin x = 2  →  no solution", 0.0, WHITE),
             ("−1 ≤ sin θ, cos θ ≤ 1", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "sin, cos 1 से बड़े क्यों नहीं?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":    ("साइन और कॉस बदलते रहते हैं, पर कभी एक से ऊपर नहीं जाते। साइन थीटा दो क्यों नहीं हो सकता?",
                    "sin θ, cos θ बदलते रहते हैं… पर 1 से ऊपर कभी नहीं। sin θ = 2 क्यों नहीं?"),
        "ratio":   ("साइन थीटा है लंब बटा कर्ण, और कॉस थीटा है आधार बटा कर्ण।",
                    "sin θ = लंब / कर्ण ,  cos θ = आधार / कर्ण"),
        "longest": ("कर्ण समकोण के सामने होता है, इसलिए वह हमेशा सबसे लंबी भुजा है।",
                    "H² = P² + B²  →  कर्ण हमेशा सबसे लंबी भुजा"),
        "tilt":    ("त्रिभुज को झुकाओ। लंब बढ़ता है, पर कर्ण के बराबर सिर्फ़ नब्बे डिग्री पर होता है।",
                    "झुकाओ: लंब बढ़ता है… पर कर्ण से आगे नहीं। 90° पर P = H → sin 90° = 1"),
        "circle":  ("कर्ण को एक कर दो, यही इकाई वृत्त है। बिंदु कॉस थीटा, साइन थीटा हमेशा वृत्त पर रहता है।",
                    "इकाई वृत्त (H = 1):  बिंदु (cos θ, sin θ) वृत्त से बाहर नहीं जाता"),
        "helix":   ("इसे घुमाते हुए आगे बढ़ाओ। इसकी परछाइयाँ साइन और कॉस तरंगें हैं, माइनस एक और एक के बीच क़ैद।",
                    "घुमाकर आगे बढ़ाओ → परछाइयाँ = sin और cos तरंगें, [−1, 1] में क़ैद"),
        "math":    ("जे ई ई में ध्यान दो: साइन एक्स बराबर दो का कोई हल नहीं। परिसर है माइनस एक से एक।",
                    "sin x = 2 → कोई हल नहीं।  sin x, cos x का परिसर = [−1, 1]"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — sin θ और cos θ कभी 1 से बड़े क्यों नहीं हो सकते?

📐 समकोण त्रिभुज: sin θ = लंब/कर्ण, cos θ = आधार/कर्ण
🔺 H² = P² + B² → कर्ण हमेशा सबसे लंबी भुजा
➗ (छोटा) ÷ (बड़ा) < 1 → जैसे 3-4-5: sin θ = 3/5 = 0.6, cos θ = 4/5 = 0.8

↗️ त्रिभुज झुकाओ: लंब बढ़ता है (sin 85° ≈ 0.996), पर कर्ण के बराबर सिर्फ़ 90° पर → sin 90° = 1, अधिकतम मान।
⭕ इकाई वृत्त: (cos θ, sin θ) हमेशा त्रिज्या 1 के वृत्त पर → हर कोण के लिए दोनों [−1, 1] में।
🌀 3D में घुमाकर आगे बढ़ाओ: इसकी परछाइयाँ sin और cos तरंगें हैं, −1 और +1 के बीच क़ैद।

📝 JEE में: −1 ≤ sin x ≤ 1, −1 ≤ cos x ≤ 1 → sin x = 2 का कोई वास्तविक हल नहीं; sin x और cos x का परिसर = [−1, 1]।

त्रिकोणमितीय फलन — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Trigonometry #Maths #JEE2027""",
}
