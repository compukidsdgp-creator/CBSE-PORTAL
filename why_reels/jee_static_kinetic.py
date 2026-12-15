"""JEE WHY? — Why does a horse pull harder to start a loaded sledge than to keep it moving?  (Laws of Motion: friction)"""
import math

import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, PathPatch, Polygon
from matplotlib.path import Path as MPath
from matplotlib.colors import LinearSegmentedColormap
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 136
TITLE = "Why is a heavy load HARDEST to start?"
TAGS = "JEE Physics · Laws of Motion"

# the worked example — everything on screen comes from these four numbers
M, GRAV, MU_S, MU_K = 100, 10, 0.5, 0.3
N = M * GRAV                        # 1000 N on level ground
FS_MAX, FK = MU_S * N, MU_K * N     # 500 N, 300 N
ACC = (FS_MAX - FK) / M             # 2 m/s² if the pull stays at 500 N
assert (N, round(FS_MAX), round(FK), round(ACC, 6)) == (1000, 500, 300, 2)

BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",  "A horse strains to start this heavy sledge. Once it slides, the pull gets easier. Why?",
              "The horse STRAINS to start the sledge. Once it slides, it's easier. Why?", 5.2),
    ("rest",  "Pull gently. Static friction pushes back exactly as hard, so nothing moves.",
              "Gentle pull: static friction = pull → the sledge stays at rest", 4.6),
    ("limit", "But static friction has a limit: mu s times N. Here, five hundred newtons.",
              "But static friction has a LIMIT:  μₛN = 0.5 × 1000 = 500 N", 5.0),
    ("micro", "Zoom in. At rest, many tiny high points press together and grip.",
              "Zoom in: at rest, many tiny contact points press together and GRIP", 4.4),
    ("slide", "Once sliding, they can't grip as well. Kinetic friction is only three hundred newtons.",
              "Sliding: weaker grip → kinetic friction  μₖN = 0.3 × 1000 = 300 N", 5.6),
    ("graph", "So friction climbs with the pull, reaches its peak, then drops and stays nearly constant.",
              "Friction climbs with the pull → peaks → DROPS → stays nearly constant", 5.4),
    ("math",  "Mu s is greater than mu k. So starting needs more force.",
              "μₛ > μₖ  →  starting needs more force than keeping it moving", 4.2),
    ("end",   "Follow C B S E Mock for more J E E why videos.",
              "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
END_Y = 0.238                              # under the answer box, clear of the ground
CAPTION = """🐴 JEE WHY? — Why does a horse pull HARDER to start a heavy sledge than to keep it moving?

Example: 100 kg sledge, level ground, horizontal pull, g = 10 m/s² → N = 1000 N, μₛ = 0.5, μₖ = 0.3

1️⃣ At rest: static friction = your pull (it self-adjusts, so nothing moves)
2️⃣ Its limit: fₛ(max) = μₛN = 0.5 × 1000 = 500 N → the pull needed to start
3️⃣ Sliding: fₖ = μₖN = 0.3 × 1000 = 300 N → enough for steady speed

🔬 At rest, the tiny contact points grip well. While sliding, they grip less → μₖ < μₛ

⚠️ JEE trap: static friction is NOT always μₛN. Pull with 200 N → friction is just 200 N!
⚡ Keep pulling with 500 N after it slides → a = (500 − 300)/100 = 2 m/s²

🛞 A cart on wheels starts hard for a similar reason: friction at its axles. On the road, wheels meet only small rolling friction.

Laws of Motion (Friction) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Friction #LawsOfMotion #Physics #JEE2027"""

GY = -0.95                                 # ground level in the scene
COAT = LinearSegmentedColormap.from_list("coat", ["#4a2411", "#8a4a22", "#c9803f", "#eeb070"])
COAT_LEG = LinearSegmentedColormap.from_list("coatl", ["#4a2411", "#7c421e", "#a9652f", "#a9652f"])
COAT_FAR = LinearSegmentedColormap.from_list("coatf", ["#24110a", "#4a2614", "#6b3a1e"])
WOOD = LinearSegmentedColormap.from_list("wood", ["#4b2c14", "#8c5a2b", "#d79a56", "#a56c37"])
STRIDE, DUTY = 1.05, 0.62


# ---------------------------------------------------------------- drawing helpers
def spline(pts, n=14):
    """Closed Catmull–Rom curve through pts."""
    p = np.asarray(pts, float)
    out = []
    for i in range(len(p)):
        a, b, d, e = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u ** 2 + (3 * b - a - 3 * d + e) * u ** 3))
    return np.array(out)


def shaded(dax, pts, cmap, a, z, edge=None, lw=1.5):
    """Polygon filled with a vertical light-to-dark gradient (lit from above)."""
    pts = np.asarray(pts)
    x0, y0 = pts.min(0); x1, y1 = pts.max(0)
    pp = PathPatch(MPath(np.vstack([pts, pts[:1]])), facecolor="none", edgecolor=edge or "none", lw=lw, alpha=a, zorder=z + 0.01)
    dax.add_patch(pp)
    im = dax.imshow(np.linspace(1, 0, 64)[:, None], extent=(x0, x1, y0, y1), cmap=cmap, alpha=a, zorder=z,
                    interpolation="bilinear", aspect="auto", vmin=0, vmax=1)
    im.set_clip_path(pp)


def limb(dax, p, q, w0, w1, cmap, a, z):
    p, q = np.array(p), np.array(q)
    d = (q - p) / max(1e-6, np.linalg.norm(q - p)); n = np.array([-d[1], d[0]])
    th = np.linspace(0, math.pi, 9)
    cap1 = [q + w1 * (math.cos(k) * n + math.sin(k) * d) for k in th]
    cap0 = [p - w0 * (math.cos(k) * n + math.sin(k) * d) for k in th]
    shaded(dax, np.array(cap1 + cap0), cmap, a, z)


def knee(hip, foot, l1, l2, side):
    """Two-link leg: where the joint goes so that the hoof stays exactly on `foot`."""
    d = np.array(foot) - np.array(hip); r = min(np.linalg.norm(d), l1 + l2 - 1e-3)
    d = d / np.linalg.norm(d)
    k = (l1 ** 2 - l2 ** 2 + r ** 2) / (2 * r)
    h = math.sqrt(max(0, l1 ** 2 - k ** 2))
    return np.array(hip) + k * d + side * h * np.array([-d[1], d[0]])


def horse(dax, x, strain, dist, walk, a, t, z=8):
    """Draught horse facing right; hooves are planted on the moving ground (dist = ground travelled)."""
    if a <= 0.01:
        return
    tilt = math.radians(-5.5 * strain)
    ct, st = math.cos(tilt), math.sin(tilt)
    bob = 0.02 * math.sin(dist / STRIDE * 4 * math.pi) * walk + 0.012 * strain * math.sin(t * 17)

    def body(p):
        px, py = p[0], p[1] - 1.0
        return np.array([x + px * ct - py * st + 0.10 * strain, GY + 1.0 + px * st + py * ct + bob - 0.05 * strain])

    # legs: (hip, phase, rest offset, joint side, far?)
    legs = [((0.58, 0.98), 0.25, 0.02, 1, True), ((-0.62, 1.0), 0.0, -0.02, -1, True),
            ((0.50, 0.96), 0.75, 0.02, 1, False), ((-0.66, 1.0), 0.5, -0.02, -1, False)]
    for k, (hip, ph, off, side, far) in enumerate(legs):
        u = (dist / STRIDE + ph) % 1.0
        half = DUTY * STRIDE / 2
        if u < DUTY:
            fx, fy = half - 2 * half * u / DUTY, 0.0
        else:
            s = (u - DUTY) / (1 - DUTY)
            fx, fy = -half + 2 * half * ease(s), 0.20 * math.sin(math.pi * s)
        stand = (-0.14 if far else 0.10) - 0.22 * strain
        fx, fy = lerp(stand, fx, walk), fy * walk
        h = body(hip)
        f = np.array([x + hip[0] + off + fx, GY + 0.09 + fy])
        j = knee(h, f, 0.50, 0.50, side)
        cm, zz = (COAT_FAR, z - 1) if far else (COAT_LEG, z + (0.2 if side > 0 else 0.1))
        limb(dax, j, f, 0.072, 0.052, cm, a, zz)
        limb(dax, h, j, 0.17 if side < 0 else 0.13, 0.078, cm, a, zz + 0.02)
        dax.add_patch(Polygon([f + (-0.075, 0.045), f + (0.06, 0.045), f + (0.105, -0.09), f + (-0.09, -0.09)], closed=True,
                              facecolor="#15100d" if far else "#2a1d16", edgecolor="none", alpha=a, zorder=zz + 0.03))
    # tail
    sw = 0.05 * math.sin(t * 2.6)
    tail = spline([body(p) for p in ((-0.80, 1.24), (-0.98, 1.10), (-1.10 + sw, 0.72), (-1.06 + sw, 0.40), (-0.94 + sw, 0.62),
                                     (-0.84, 1.0))])
    dax.add_patch(Polygon(tail, closed=True, facecolor="#24130b", edgecolor="none", alpha=a, zorder=z - 0.5))
    # body + neck + head
    nod = -0.16 * strain + 0.03 * walk * math.sin(dist / STRIDE * 2 * math.pi)
    out = [(-0.86, 1.04), (-0.78, 1.28), (-0.52, 1.39), (-0.10, 1.28), (0.28, 1.36), (0.50, 1.54 + nod * 0.3),
           (0.74, 1.84 + nod * 0.8), (0.94, 2.02 + nod), (1.10, 1.97 + nod), (1.28, 1.72 + nod), (1.42, 1.50 + nod),
           (1.39, 1.39 + nod), (1.25, 1.38 + nod), (1.12, 1.54 + nod), (0.98, 1.60 + nod), (0.90, 1.42 + nod * 0.6),
           (0.82, 1.14), (0.68, 0.86), (0.25, 0.74), (-0.25, 0.78), (-0.55, 0.86), (-0.78, 0.84)]
    shaded(dax, spline([body(p) for p in out]), COAT, a, z)
    ear = [body(p) for p in ((0.90, 1.97 + nod), (0.95, 2.20 + nod), (1.04, 1.98 + nod))]
    dax.add_patch(Polygon(ear, closed=True, facecolor="#b06b35", edgecolor="#4a2411", lw=1, alpha=a, zorder=z + 0.1))
    mane = spline([body(p) for p in ((1.03, 2.04 + nod), (0.86, 2.06 + nod), (0.64, 1.86 + nod * 0.8), (0.42, 1.60 + nod * 0.4),
                                     (0.26, 1.40), (0.44, 1.36), (0.62, 1.58 + nod * 0.5), (0.80, 1.78 + nod * 0.8),
                                     (0.95, 1.93 + nod))])
    dax.add_patch(Polygon(mane, closed=True, facecolor="#24130b", edgecolor="none", alpha=a, zorder=z + 0.15))
    e = body((1.115, 1.80 + nod))
    dax.add_patch(Circle(e, 0.032, facecolor="#120a06", edgecolor="none", alpha=a, zorder=z + 0.3))
    dax.add_patch(Circle(e + (0.01, 0.012), 0.010, facecolor="white", edgecolor="none", alpha=a, zorder=z + 0.31))
    nn = body((1.35, 1.49 + nod))
    dax.add_patch(Ellipse(nn, 0.04, 0.028, angle=40, facecolor="#1c0f08", edgecolor="none", alpha=a, zorder=z + 0.3))
    # collar + trace
    col = np.array([body(p) for p in ((0.36, 1.43), (0.52, 1.26), (0.66, 1.08), (0.74, 0.93))])
    dax.plot(col[:, 0], col[:, 1], color="#3b0d12", lw=12, alpha=a, zorder=z + 0.35, solid_capstyle="round")
    dax.plot(col[:, 0], col[:, 1], color="#c0392b", lw=7, alpha=a, zorder=z + 0.36, solid_capstyle="round")
    return body((0.64, 1.10))


def ground(dax, dist, a):
    u = np.linspace(0, 1, 64)[:, None]                    # lit surface → fades into the background
    top, deep = np.array([0.42, 0.29, 0.23]), np.array([0.10, 0.09, 0.14])
    img = np.dstack([top[k] * (1 - u) + deep[k] * u for k in range(3)] + [np.clip(1.25 * (1 - u), 0, 1)])
    dax.imshow(img, extent=(-4, 4, GY - 1.12, GY), aspect="auto", alpha=0.95 * a, zorder=2, interpolation="bilinear")
    ln = dax.plot([-4, 4], [GY, GY], color="#d8a878", lw=3, alpha=a, zorder=3)[0]
    P.glow(ln, "#d8a878", widths=(14, 8), alpha=0.18)
    rng = np.random.default_rng(5)
    px, py, pr = rng.random(46) * 9, rng.random(46), rng.random(46)
    for x, y, r in zip(px, py, pr):                       # pebbles: the proof that the ground is moving
        xx = (x - dist) % 9 - 4.5
        if abs(xx) < 3.3:
            dax.add_patch(Ellipse((xx, GY - 0.06 - 0.30 * y), 0.05 + 0.08 * r, 0.03 + 0.03 * r, color="#c79a72",
                                  alpha=a * (0.65 - 0.3 * y), lw=0, zorder=3))
    for k, x in enumerate(np.arange(0, 9, 1.5)):          # distant posts move slower (parallax)
        xx = (x - dist * 0.45) % 9 - 4.5
        if abs(xx) < 3.3:
            dax.plot([xx, xx], [GY, GY + 0.36], color="#6d86ad", lw=5, alpha=0.30 * a, zorder=1.5, solid_capstyle="round")
    for yy in (0.14, 0.28):
        dax.plot([-4, 4], [GY + yy, GY + yy], color="#6d86ad", lw=2.5, alpha=0.24 * a, zorder=1.5)


def sledge(dax, x, a, dist, moving, t):
    """Wooden sledge with three long logs; returns the rope hook on its front post."""
    P.shadow(dax, x, GY - 0.04, 2.0, 0.14, alpha=0.8 * a, zorder=4)
    th = np.linspace(-math.pi / 2, 0.5, 14)
    rx = np.r_[[x - 1.02], x + 0.80 + 0.30 * np.cos(th)]
    ry = np.r_[[GY + 0.05], GY + 0.35 + 0.30 * np.sin(th)]
    dax.plot(rx, ry, color="#3a2210", lw=13, alpha=a, zorder=6, solid_capstyle="round")
    dax.plot(rx, ry + 0.012, color="#c58a4c", lw=7, alpha=a, zorder=6.1, solid_capstyle="round")
    for sx in (-0.72, 0.0, 0.62):
        dax.plot([x + sx] * 2, [GY + 0.08, GY + 0.30], color="#7a4a22", lw=9, alpha=a, zorder=5.9)
    for (lx, ly, hw) in ((-0.10, 0.45, 0.92), (-0.02, 0.73, 0.86), (-0.08, 1.01, 0.80)):
        cx, cy, r = x + lx, GY + ly, 0.145
        body = np.array([(cx - hw, cy - r), (cx + hw, cy - r), (cx + hw, cy + r), (cx - hw, cy + r)])
        shaded(dax, body, WOOD, a, 6.5)
        dax.add_patch(Ellipse((cx - hw, cy), 0.13, 2 * r, color="#4b2c14", alpha=a, lw=0, zorder=6.45))
        for f, col in ((1.0, "#6b4120"), (0.86, "#e2b177"), (0.55, "#b57f45"), (0.40, "#e2b177"), (0.14, "#8c5a2b")):
            dax.add_patch(Ellipse((cx + hw, cy), 0.15 * f, 2 * r * f, color=col, alpha=a, lw=0, zorder=6.7))
    for w, col in ((15, "#3a2210"), (9, "#c58a4c")):      # front post: keeps the rope horizontal, so N = mg
        dax.plot([x + 1.0] * 2, [GY + 0.10, GY + 1.12], color=col, lw=w, alpha=a, zorder=6.9, solid_capstyle="round")
    for sx in (-0.62, 0.38):
        dax.plot([x + sx] * 2, [GY + 0.30, GY + 1.16], color="#e8e0cf", lw=5, alpha=a, zorder=6.8)
    if moving > 0.02:                                     # dust behind the runner
        for k in range(9):
            u = (t * 0.9 + k / 9) % 1.0
            dax.add_patch(Circle((x - 1.0 - 0.75 * u, GY + 0.08 + 0.28 * u * (0.4 + (k % 3) / 3)), 0.05 + 0.13 * u,
                                 color="#d8b48f", alpha=0.26 * a * moving * (1 - u), lw=0, zorder=6))
    return np.array([x + 1.0, GY + 1.04])


def arrow(dax, x0, y0, x1, y1, col, a, lw=8, z=14):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.12:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.38", mutation_scale=32,
                         color=col, lw=lw, alpha=a, zorder=z, shrinkA=0, shrinkB=0)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(20, 13), alpha=0.25)


# ---------------------------------------------------------------- the microscopic contact
MX = np.linspace(-3.6, 3.6, 721)


def rough(x):
    return 0.17 * np.sin(2.3 * x + 0.4) + 0.12 * np.sin(5.1 * x + 1.3) + 0.06 * np.sin(11.0 * x)


def gap0(x):
    return 0.17 * (1 - np.cos(2 * math.pi * (x - 0.2) / 0.78)) / 2 * (1.0 + 0.5 * np.sin(1.7 * x))


def micro(dax, slip, a, t):
    """Magnified cross-section. At rest the faces match at many points; slide the top and it rides on only a few."""
    lo = rough(MX)
    top = rough(MX - slip) + gap0(MX - slip)
    seen = np.abs(MX) < 2.3
    top = top + np.max((lo - top)[seen])
    y0 = -0.25
    for k in range(9, -1, -1):                             # extruded depth layers → a 2.5D block
        ox, oy, d = 0.045 * k, 0.030 * k, 1 - 0.065 * k
        base, up = np.array([0.55, 0.37, 0.28]), np.array([0.80, 0.54, 0.28])
        dax.fill_between(MX + ox, -3, y0 + lo + oy, color=tuple(base * d), alpha=a, lw=0, zorder=4 - k * 0.1)
        dax.fill_between(MX + ox, y0 + top + oy, 1.45 + oy, color=tuple(up * d), alpha=a, lw=0, zorder=4.05 - k * 0.1)
    dax.plot(MX, y0 + lo, color="#f0c9a4", lw=3, alpha=a, zorder=5)
    dax.plot(MX, y0 + top, color="#ffe0a8", lw=3, alpha=a, zorder=5)
    for y1, y2, flip in ((-3.0, y0 - 0.45, False), (y0 + 0.55, 1.45, True)):      # soft shading away from the contact
        g = np.linspace(0, 1, 48)[:, None] if not flip else np.linspace(1, 0, 48)[:, None]
        dax.imshow(np.dstack([g * 0, g * 0, g * 0, 0.5 * g]), extent=(-3.6, 3.6, y1, y2), aspect="auto", alpha=a, zorder=4.5,
                   interpolation="bilinear")
    close = top - lo < 0.014
    n, i = 0, 0
    while i < len(MX):
        if close[i]:
            j = i
            while j + 1 < len(MX) and close[j + 1]:
                j += 1
            m = (i + j) // 2
            if abs(MX[m]) < 2.8:
                n += 1
                pulse = 1 + 0.12 * math.sin(t * 6 + m)
                for rr, al in ((0.24, 0.16), (0.17, 0.28), (0.10, 0.9)):
                    dax.add_patch(Circle((MX[m], y0 + lo[m]), rr * pulse, color=GOLD, alpha=al * a, lw=0, zorder=7))
            i = j
        i += 1
    return n


# ---------------------------------------------------------------- live force bars (under the drawing)
def bars(c, pull, fric, a, moving, show_lim):
    if a <= 0.01:
        return
    d = c.area(0, 0, 6.0, box=[0.0, 0.212, 1.0, 0.185])
    x0, full = -1.15, 3.35                                   # 0 … 600 N
    for y, name, val, col in ((0.42, "pull", pull, GREEN), (-0.44, "friction", fric, PINK)):
        d.add_patch(FancyBboxPatch((x0, y - 0.19), full, 0.38, boxstyle="round,pad=0,rounding_size=0.16",
                                   facecolor="#0e1a33", edgecolor="#4b5f86", lw=1.8, alpha=0.9 * a, zorder=3))
        w = full * val / 600
        if w > 0.06:
            b = FancyBboxPatch((x0, y - 0.19), w, 0.38, boxstyle=f"round,pad=0,rounding_size={min(0.16, w / 2)}",
                               facecolor=col, edgecolor="none", alpha=a, zorder=4)
            d.add_patch(b)
            d.add_patch(FancyBboxPatch((x0 + 0.08, y + 0.08), max(0.01, w - 0.16), 0.045,
                                       boxstyle="round,pad=0,rounding_size=0.02", facecolor="white", edgecolor="none",
                                       alpha=0.35 * a if w > 0.3 else 0, zorder=5))
        P.label(d, x0 - 0.15, y, name, col, 27, a, ha="right")
        P.label(d, x0 + 0.18, y - 0.01, f"{val:.0f} N", WHITE, 24, a, ha="left")
    if show_lim > 0.01:
        lx = x0 + full * FS_MAX / 600
        d.plot([lx, lx], [-0.74, 0.70], color=GOLD, lw=3.5, ls=(0, (3, 2)), alpha=a * show_lim, zorder=8)


# ---------------------------------------------------------------- timeline
def travelled(c):
    """Ground distance covered and the 0–1 'is moving' factor."""
    t = c.t
    if t < c.beat("rest")["start"]:
        b = c.beat("hook"); t0 = b["start"] + 0.50 * (b["end"] - b["start"])
    elif t < c.beat("slide")["start"]:
        return 0.0, 0.0
    else:
        b = c.beat("slide"); t0 = b["start"] + 0.36 * (b["end"] - b["start"])
    u = max(0.0, t - t0)
    v, ramp = 1.15, 0.8
    return (v * u * u / (2 * ramp) if u < ramp else v * (u - ramp / 2)), min(1.0, u / ramp)


def draw(c):
    t = c.t
    hook_in = ease(c.phase("hook", 0.0, 0.18))
    dip = 1 - ease(c.phase("hook", 0.94, 1.0)) if not c.at("rest") else ease(c.phase("rest", 0.0, 0.14))
    S1 = hook_in * dip * (1 - ease(c.phase("micro", 0.0, 0.16)))
    Mi = ease(c.phase("micro", 0.06, 0.24)) * (1 - ease(c.phase("slide", 0.36, 0.46)))
    S2 = ease(c.phase("slide", 0.40, 0.52)) * (1 - ease(c.phase("graph", 0.0, 0.14)))
    Gr = ease(c.phase("graph", 0.06, 0.22)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.1, 0.35))
    S = max(S1, S2, D)
    dist, mv = travelled(c)

    # forces (N): rest → grow together to the limit → slide: both settle at μkN (steady speed)
    if c.at("slide"):
        pull = fric = lerp(FS_MAX, FK, ease(c.phase("slide", 0.0, 0.16)))
        pull = lerp(FS_MAX, FK, ease(c.phase("slide", 0.40, 0.68)))
    elif c.at("limit"):
        pull = fric = lerp(350, FS_MAX, ease(c.phase("limit", 0.1, 0.6)))
    else:
        pull = fric = 350 * ease(c.phase("rest", 0.15, 0.9))

    if S > 0.01:
        cam = 5.85 - 0.15 * ease(c.phase("limit", 0.0, 0.8)) * (1 - ease(c.phase("slide", 0.2, 0.4)))
        dax = c.area(0.0, 0.0, cam)
        if not c.at("rest"):
            strain = 1 - mv
        elif not c.at("slide"):
            strain = pull / FS_MAX
        else:
            strain = (1 - mv) * 0.9
        ground(dax, dist, S)
        quiver = 0.008 * math.sin(t * 40) if (c.at("limit") and not c.at("slide") and pull > 480) else 0
        hook = sledge(dax, -1.66 + quiver, S, dist, mv, t)
        col = horse(dax, 1.16, strain, dist, mv, S, t)
        dax.plot([hook[0], col[0]], [hook[1], col[1]], color="#2b1a0e", lw=9, alpha=S, zorder=8.6)
        dax.plot([hook[0], col[0]], [hook[1], col[1]], color="#f0d9a8", lw=4.5, alpha=S, zorder=8.61)

        if not c.at("rest"):
            P.label(dax, -1.5, 1.45, "start…", PINK, 40, S * ease(c.phase("hook", 0.15, 0.3)) * max(0, 1 - 2.2 * mv), glow_col=PINK)
            P.label(dax, -1.35, 1.45, "easier!", GREEN, 40, S * max(0, 2 * mv - 1), glow_col=GREEN)
        elif not D:
            k = 1.15 / FS_MAX
            fa = S
            arrow(dax, hook[0], hook[1], hook[0] + pull * k, hook[1], GREEN, fa * min(1, pull / 60))
            arrow(dax, -1.4, GY - 0.50, -1.4 - fric * k, GY - 0.50, PINK, fa * min(1, fric / 60))
            fl = fa * min(1, pull / 60)
            P.label(dax, -1.2, GY - 0.50, "friction" + ("  fₖ" if c.at("slide") else "  fₛ"), PINK, 30, fl, ha="left",
                    glow_col=PINK)
            P.label(dax, -0.22, hook[1] + 0.36, "pull", GREEN, 30, fl, glow_col=GREEN)
            if not c.at("limit"):
                P.label(dax, -1.45, 1.45, "pull = friction", WHITE, 32, S * ease(c.phase("rest", 0.35, 0.55)))
            elif not c.at("slide"):
                P.label(dax, -1.2, 1.62, "max  fₛ = μₛN", GOLD, 36, S * ease(c.phase("limit", 0.25, 0.45)), glow_col=GOLD)
                P.label(dax, -1.2, 1.12, "= 500 N", GOLD, 36, S * ease(c.phase("limit", 0.5, 0.68)), glow_col=GOLD)
            else:
                P.label(dax, -1.2, 1.62, "fₖ = μₖN", CYAN, 36, S, glow_col=CYAN)
                P.label(dax, -1.2, 1.12, "= 300 N", CYAN, 36, S, glow_col=CYAN)
        if D > 0.01:
            P.label(dax, -1.35, 1.66, f"start: {FS_MAX:.0f} N", PINK, 34, D, glow_col=PINK)
            P.label(dax, -1.35, 1.12, f"keep going: {FK:.0f} N", GREEN, 34, ease(c.phase("math", 0.3, 0.5)), glow_col=GREEN)

    if Mi > 0.01:
        sl = max(0.0, t - c.beat("slide")["start"]) if c.at("slide") else 0.0
        dax = c.area(0.0, 0.0, 5.6 - 0.5 * ease(c.phase("micro", 0.0, 1.0)))
        micro(dax, 0.8 * sl, Mi, t)
        P.label(dax, 0, 1.12, "sledge", WHITE, 32, Mi)
        P.label(dax, 0, -1.35, "ground", WHITE, 32, Mi)
        if not c.at("slide"):
            P.label(dax, 0, -0.85, "at rest: many grip points", GOLD, 29, Mi * ease(c.phase("micro", 0.4, 0.6)), glow_col=GOLD)
        else:
            P.label(dax, 0, -0.85, "sliding: weaker grip", CYAN, 29, Mi * ease(c.phase("slide", 0.02, 0.12)), glow_col=CYAN)
            arrow(dax, 1.0, 1.12, 2.0, 1.12, GREEN, Mi)

    ba = ease(c.phase("rest", 0.0, 0.2)) * (1 - ease(c.phase("graph", 0.0, 0.12)))
    bars(c, pull, fric, ba, mv, ease(c.phase("limit", 0.2, 0.45)))

    if Gr > 0.01:
        graph(c, Gr)

    c.steps([("μₛN  >  μₖN", 0.2, WHITE),
             ("500 N  >  300 N", 0.42, GOLD)], ys=(0.368, 0.308))


def graph(c, a):
    d = c.area(0.0, 0.0, 6.0, box=[0.0, 0.215, 1.0, 0.615])
    ox, oy, sx, sy = -2.15, -2.35, 4.5 / 900, 4.3 / 600      # N → drawing units
    X, Y = (lambda v: ox + v * sx), (lambda v: oy + v * sy)
    xk = FS_MAX + 45
    d.fill_between([X(0), X(FS_MAX)], Y(0), Y(590), color=PINK, alpha=0.08 * a, lw=0, zorder=2)
    d.fill_between([X(FS_MAX), X(900)], Y(0), Y(590), color=CYAN, alpha=0.08 * a, lw=0, zorder=2)
    for x1, y1 in ((X(925), oy), (ox, Y(615))):
        arrow(d, ox, oy, x1, y1, "#dfe8f7", a, lw=4, z=5)
    P.label(d, 0.1, oy - 0.36, "pull →", GREEN, 28, a)
    P.label(d, ox - 0.1, Y(615) + 0.24, "friction", PINK, 28, a)
    P.label(d, X(250), Y(0) + 0.32, "at rest", PINK, 28, a)
    P.label(d, X(715), Y(0) + 0.32, "sliding", CYAN, 28, a)
    pr = ease(c.phase("graph", 0.12, 0.86))
    fx = np.r_[np.linspace(0, FS_MAX, 90), np.linspace(FS_MAX, xk, 20), np.linspace(xk, 880, 70)]
    fy = np.r_[np.linspace(0, FS_MAX, 90), lerp(FS_MAX, FK, np.array([ease(u) for u in np.linspace(0, 1, 20)])),
               np.full(70, FK)]
    n = max(2, int(len(fx) * pr))
    for v, col, at in ((FS_MAX, GOLD, 0.45), (FK, CYAN, 0.62)):
        g = a * ease(c.phase("graph", at, at + 0.12))
        d.plot([X(0), X(FS_MAX if v == FS_MAX else xk)], [Y(v)] * 2, color=col, lw=2.5, ls=(0, (4, 3)), alpha=0.7 * g, zorder=6)
        P.label(d, ox - 0.1, Y(v), f"{v:.0f}", col, 25, g, ha="right")
    ln = d.plot(X(fx[:n]), Y(fy[:n]), color=WHITE, lw=7, alpha=a, zorder=8, solid_capstyle="round")[0]
    P.glow(ln, "#4da3ff", widths=(24, 15), alpha=0.4)
    P.sphere(d, X(fx[n - 1]), Y(fy[n - 1]), 0.15, GOLD, alpha=a, zorder=10)
    P.label(d, X(150), Y(330), "f = pull", WHITE, 28, a * ease(c.phase("graph", 0.28, 0.4)))
    P.label(d, X(FS_MAX) + 0.28, Y(FS_MAX) + 0.2, "peak  μₛN", GOLD, 31, a * ease(c.phase("graph", 0.45, 0.57)), ha="left", glow_col=GOLD)
    P.label(d, X(720), Y(FK) + 0.4, "μₖN", CYAN, 31, a * ease(c.phase("graph", 0.64, 0.76)), glow_col=CYAN)


HINDI = {
    "title": "भारी बोझ को खिसकाना कठिन क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":  ("भारी स्लेज को खिसकाने में घोड़ा पूरा ज़ोर लगाता है। एक बार चल पड़े, तो आसान। क्यों?",
                  "स्लेज को खिसकाने में पूरा ज़ोर… चलते ही आसान। क्यों?"),
        "rest":  ("धीरे से खींचो, तो स्थैतिक घर्षण उतना ही बल उल्टी दिशा में लगाता है। स्लेज नहीं हिलती।",
                  "हल्का खिंचाव: स्थैतिक घर्षण = खिंचाव → स्लेज स्थिर"),
        "limit": ("पर स्थैतिक घर्षण की एक सीमा है, म्यू एस गुणा एन। यहाँ पाँच सौ न्यूटन।",
                  "स्थैतिक घर्षण की सीमा:  μₛN = 0.5 × 1000 = 500 N"),
        "micro": ("पास से देखो। विराम में सतहों के बहुत से नन्हे उभार आपस में दबकर पकड़ बना लेते हैं।",
                  "विराम में: बहुत से नन्हे संपर्क बिंदु → मज़बूत पकड़"),
        "slide": ("खिसकते समय पकड़ कमज़ोर हो जाती है। गतिज घर्षण सिर्फ़ तीन सौ न्यूटन है।",
                  "खिसकते समय गतिज घर्षण:  μₖN = 0.3 × 1000 = 300 N"),
        "graph": ("यानी घर्षण खिंचाव के साथ बढ़ता है, अधिकतम होता है, फिर घटकर लगभग स्थिर रहता है।",
                  "घर्षण बढ़ता है → अधिकतम → घटता है → लगभग स्थिर"),
        "math":  ("म्यू एस, म्यू के से बड़ा है। इसलिए चलाना शुरू करने में ज़्यादा बल लगता है।",
                  "μₛ > μₖ  →  शुरू करने में ज़्यादा बल"),
        "end":   ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🐴 JEE WHY? (हिंदी) — भारी स्लेज को चलाना कठिन, पर चलाए रखना आसान क्यों?

उदाहरण: स्लेज का द्रव्यमान 100 kg, समतल ज़मीन, क्षैतिज खिंचाव, g = 10 m/s² → N = 1000 N, μₛ = 0.5, μₖ = 0.3

1️⃣ विराम में: स्थैतिक घर्षण = खिंचाव (खुद को उतना ही बना लेता है, इसलिए स्लेज स्थिर)
2️⃣ इसकी सीमा (सीमांत घर्षण): μₛN = 0.5 × 1000 = 500 N → चलाने के लिए ज़रूरी बल
3️⃣ खिसकते समय: गतिज घर्षण μₖN = 0.3 × 1000 = 300 N → एकसमान चाल के लिए काफ़ी

🔬 विराम में नन्हे संपर्क बिंदु अच्छी पकड़ बनाते हैं; खिसकते समय पकड़ कमज़ोर → μₖ < μₛ

⚠️ JEE ट्रैप: स्थैतिक घर्षण हमेशा μₛN नहीं होता। 200 N से खींचो → घर्षण भी सिर्फ़ 200 N!
⚡ खिसकने के बाद भी 500 N से खींचते रहो → a = (500 − 300)/100 = 2 m/s²

गति के नियम (घर्षण) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Friction #LawsOfMotion #Physics #JEE2027""",
}
