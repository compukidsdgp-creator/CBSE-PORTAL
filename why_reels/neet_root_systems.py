"""NEET WHY? — Why is the root system different in monocots and dicots?  (Morphology of Flowering Plants)"""
import functools
import math

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Polygon
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 260
TITLE = "Why do monocots have FIBROUS roots?"
TAGS = "NEET Biology · Morphology of Flowering Plants"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                 "NEET aspirants — can you answer this?", 2.6),
    ("hook",    "Mustard grows one deep main root. Wheat grows a tuft of similar roots. Why the difference?",
                "Mustard: one deep MAIN root.  Wheat: a tuft of similar roots.  Why?", 4.6),
    ("radicle", "Both begin with the radicle, the embryo's root that comes out first from the seed.",
                "Germination: the RADICLE (embryonic root) emerges first", 4.4),
    ("dicot",   "In dicots, the radicle becomes the primary root and branches again and again. A tap root.",
                "Dicot: radicle → PRIMARY root → secondary, tertiary roots = TAP root", 5.6),
    ("monocot", "In monocots, the primary root is short lived. It soon withers away.",
                "Monocot: the primary root is SHORT-LIVED — it withers early", 4.2),
    ("fibrous", "Instead, many similar roots arise from the base of the stem. A fibrous root system.",
                "Many similar roots arise from the STEM BASE = FIBROUS root system", 5.4),
    ("thick",   "Dicot roots also thicken by secondary growth from cambium. Monocot roots have no cambium.",
                "Dicot root: cambium → secondary growth.  Monocot root: no cambium", 5.4),
    ("math",    "Radicle stays, tap root. Radicle dies early, fibrous roots.",
                "Radicle persists → TAP · Radicle short-lived → FIBROUS", 3.8),
    ("end",     "Follow C B S E Mock for more NEET why videos.",
                "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why do dicots have a TAP root but monocots a FIBROUS root system?

🌱 Both start from the RADICLE — the embryonic root that emerges first on germination

1️⃣ Dicot (mustard): the radicle elongates into the PRIMARY root → secondary, tertiary roots = TAP root system
2️⃣ Monocot (wheat): the primary root is SHORT-LIVED → replaced by many roots from the BASE OF THE STEM = FIBROUS root system
🔬 Dicot roots thicken by secondary growth (vascular cambium) · monocot roots have no cambium → no secondary growth

➡️ Radicle persists → tap root · Radicle short-lived → fibrous roots

Morphology of Flowering Plants — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #Morphology #RootSystem #Biology"""

ROOT_C, TIP_C, DEAD_C = "#f1dfb8", "#ffd23f", "#8a6a48"
LEAF, LEAF_D, SOIL = "#4cc96b", "#2f9e55", "#8b6b4a"
Z0 = 0.0                                  # soil surface (3D units)


# ---------------------------------------------------------------- root geometry (fixed seed → same every frame)
def _path(p0, d, length, rng, n=22, wig=0.10, grav=0.0):
    p, d = np.array(p0, float), np.array(d, float) / np.linalg.norm(d)
    pts, step = [p.copy()], length / (n - 1)
    for _ in range(n - 1):
        d = d + rng.normal(0, wig, 3) + np.array([0, 0, -grav])
        d /= np.linalg.norm(d)
        p = p + d * step
        pts.append(p.copy())
    return np.array(pts)


def _norm(roots):
    end = max(r["b"] + r["d"] for r in roots)
    for r in roots:
        r["b"] /= end; r["d"] /= end
    return roots


@functools.lru_cache(maxsize=1)
def tap_system():
    rng = np.random.default_rng(4)
    roots = []
    main = _path((0, 0, Z0), (0, 0, -1), 1.62, rng, n=30, wig=0.025)
    roots.append({"pts": main, "b": 0.0, "d": 0.55, "w0": 9.0, "w1": 3.0, "kind": "primary"})
    for k in range(9):
        s = 0.07 + 0.085 * k
        i = int(s * (len(main) - 1))
        az = math.radians(k * 137.5 + 20)
        d0 = (math.cos(az), math.sin(az), -0.35)
        L = 0.78 * (1 - 0.55 * s)
        sec = _path(main[i], d0, L, rng, n=16, wig=0.07, grav=0.035)
        b = 0.55 * s + 0.06
        roots.append({"pts": sec, "b": b, "d": 0.30, "w0": 4.2, "w1": 1.8, "kind": "secondary"})
        for f in (0.45, 0.75):
            j = int(f * (len(sec) - 1))
            side = np.cross(sec[j + 1] - sec[j], (0, 0, 1))
            side = side / (np.linalg.norm(side) + 1e-9) * (1 if (k + int(f * 4)) % 2 else -1)
            ter = _path(sec[j], side + np.array([0, 0, -0.4]), 0.2 * (1 - 0.4 * s), rng, n=8, wig=0.12)
            roots.append({"pts": ter, "b": b + 0.30 * f + 0.04, "d": 0.16, "w0": 2.0, "w1": 1.0, "kind": "tertiary"})
    return _norm(roots)


@functools.lru_cache(maxsize=1)
def fibrous_system():
    rng = np.random.default_rng(9)
    roots = []
    for k in range(15):
        az = math.radians(k * 137.5)
        th = math.radians(18 + 52 * ((k * 0.618) % 1))        # angle from the vertical
        d0 = (math.sin(th) * math.cos(az), math.sin(th) * math.sin(az), -math.cos(th))
        L = 1.15 + 0.3 * ((k * 0.383) % 1)
        base = (0.05 * math.cos(az), 0.05 * math.sin(az), Z0 - 0.03 - 0.03 * (k % 3))
        r = _path(base, d0, L, rng, n=22, wig=0.06, grav=0.02)
        b = 0.04 * k
        roots.append({"pts": r, "b": b, "d": 0.55, "w0": 4.0, "w1": 2.2, "kind": "fibrous"})
        for f in (0.35, 0.6, 0.82):
            j = int(f * (len(r) - 1))
            side = np.cross(r[j + 1] - r[j], (0, 0, 1))
            side = side / (np.linalg.norm(side) + 1e-9) * (1 if (k + int(f * 5)) % 2 else -1)
            fine = _path(r[j], side + np.array([0, 0, -0.5]), 0.12, rng, n=6, wig=0.15)
            roots.append({"pts": fine, "b": b + 0.55 * f, "d": 0.12, "w0": 1.4, "w1": 0.8, "kind": "fine"})
    return _norm(roots)


@functools.lru_cache(maxsize=1)
def mono_primary():
    rng = np.random.default_rng(2)
    return _path((0, 0, Z0), (0, 0, -1), 0.85, rng, n=16, wig=0.03)


def grow(pts, p):
    """First fraction p of a polyline (with an interpolated tip)."""
    if p <= 0:
        return None
    if p >= 1:
        return pts
    x = p * (len(pts) - 1)
    k = int(x)
    tip = pts[k] + (pts[k + 1] - pts[k]) * (x - k)
    return np.vstack([pts[:k + 1], tip])


def draw_root(a3, pts, w0, w1, col, a, z=20, tip=False, scale=1.0):
    if pts is None or len(pts) < 2 or a <= 0.01:
        return
    seg = np.stack([pts[:-1], pts[1:]], axis=1)
    n = len(seg)
    lw = np.linspace(w0, w1, max(n, 2))[:n] * scale
    lc = Line3DCollection(seg, linewidths=lw, colors=col, alpha=a, zorder=z, capstyle="round")
    a3.add_collection3d(lc)
    if tip:
        a3.scatter(*pts[-1], s=50 * scale, color=TIP_C, alpha=a, depthshade=False, zorder=z + 1)


def draw_system(a3, roots, g, a, scale=1.0, glow_kinds=()):
    for r in roots:
        p = (g - r["b"]) / r["d"]
        pts = grow(r["pts"], min(1.0, p))
        draw_root(a3, pts, r["w0"], r["w1"], GOLD if r["kind"] in glow_kinds else ROOT_C, a,
                  z=20, tip=(0 < p < 1 and r["kind"] in ("primary", "secondary", "fibrous")), scale=scale)


def soil(a3, a, half=1.35):
    if a <= 0.01:
        return
    xs = np.array([[-half, half], [-half, half]])
    ys = np.array([[-half, -half], [half, half]])
    a3.plot_surface(xs, ys, np.full_like(xs, Z0), color=SOIL, alpha=0.30 * a, linewidth=0, shade=False, zorder=2)
    th = np.linspace(0, 2 * np.pi, 5)
    sq = np.array([[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]])
    a3.plot(sq[:, 0], sq[:, 1], np.full(5, Z0), color="#c9a27a", lw=1.5, alpha=0.6 * a, zorder=3)
    # a faint soil column under the surface
    for zz in np.linspace(Z0 - 0.4, Z0 - 1.6, 4):
        a3.plot(sq[:, 0], sq[:, 1], np.full(5, zz), color=SOIL, lw=1, alpha=0.12 * a, zorder=3)


def dicot_shoot(a3, a, h=0.42, scale=1.0):
    if a <= 0.01:
        return
    a3.plot([0, 0], [0, 0], [Z0, Z0 + h], color=LEAF_D, lw=6 * scale, alpha=a, zorder=30, solid_capstyle="round")
    for s in (-1, 1):
        t = np.linspace(0, np.pi, 16)
        lx = s * (0.05 + 0.42 * (1 - np.cos(t)) / 2)
        ly = 0.13 * np.sin(t)
        lz = Z0 + h + 0.10 * np.sin(t / 2) * 1.2 * (lx * s)
        verts = [list(zip(lx, ly, lz)) + list(zip(lx[::-1], -ly[::-1], lz[::-1]))]
        a3.add_collection3d(Poly3DCollection(verts, facecolor=LEAF, edgecolor="#9ff0b5", linewidths=1, alpha=a,
                                             zorder=31))


def mono_shoot(a3, a, scale=1.0):
    if a <= 0.01:
        return
    for k, az in enumerate((20, 110, 200, 290, 160)):
        az = math.radians(az)
        t = np.linspace(0, 1, 14)
        r = 0.32 * t ** 1.6 * (0.8 + 0.2 * k % 2)
        x, y, z = r * np.cos(az), r * np.sin(az), Z0 + 0.62 * t * (1 - 0.25 * t)
        a3.plot(x, y, z, color=LEAF if k % 2 else "#6fdc8a", lw=4.5 * scale, alpha=a, zorder=30, solid_capstyle="round")


def plant(c, box, kind, g, a, azim, lim, zoom=1.0, prim=None, scale=1.0, glow_kinds=(), half=1.35):
    a3 = P.axes3d(c, elev=9, azim=azim, lim=lim, box=box, zoom=zoom)
    soil(a3, a, half)
    if kind == "tap":
        draw_system(a3, tap_system(), g, a, scale, glow_kinds)
        dicot_shoot(a3, a * ease(min(1, g * 3)), scale=scale)
    else:
        if prim is not None:      # (grow progress, wither 0..1)
            pg, wt = prim
            pts = grow(mono_primary(), pg)
            col = tuple(np.array(to_rgb(ROOT_C)) * (1 - wt) + np.array(to_rgb(DEAD_C)) * wt)
            draw_root(a3, pts, 8.0 * (1 - 0.35 * wt), 3.0, col, a * (1 - 0.45 * wt), z=21, tip=0 < pg < 1, scale=scale)
        draw_system(a3, fibrous_system(), g, a, scale, glow_kinds)
        mono_shoot(a3, a * (1 if prim is None else ease(min(1, prim[0] * 2))), scale=scale)
    return a3


LEFT, RIGHT = [0.0, 0.405, 0.5, 0.425], [0.5, 0.405, 0.5, 0.425]


def pair(c, a, g, t, labels_a, tags=None):
    sway = 18 * math.sin(t * 0.35)
    plant(c, LEFT, "tap", g, a, -60 + sway + 10 * t, lim=1.05, scale=0.8, zoom=1.9, half=0.62)
    plant(c, RIGHT, "fib", g, a, -60 + sway + 10 * t, lim=1.05, scale=0.8, zoom=1.9, half=0.62)
    dax = c.area(0.0, 0.0, 6.0)
    P.label(dax, -1.5, 2.0, "Mustard", WHITE, 28, a * labels_a)
    if not tags:
        P.label(dax, -1.5, 1.62, "dicot", LTGREY, 21, a * labels_a)
    P.label(dax, 1.5, 2.0, "Wheat", WHITE, 28, a * labels_a)
    if not tags:
        P.label(dax, 1.5, 1.62, "monocot", LTGREY, 21, a * labels_a)
    if tags:
        (ta, tl, tr) = tags
        P.label(dax, -1.5, 1.55, tl, GOLD, 30, a * ta, glow_col=GOLD)
        P.label(dax, 1.5, 1.55, tr, GOLD, 30, a * ta, glow_col=GOLD)
    dax.plot([0, 0], [-1.9, 1.3], color=LTGREY, lw=1.2, alpha=0.35 * a, ls=(0, (4, 4)))
    return dax


def seed_scene(c, a, t):
    dax = c.area(0.0, 0.0, 6.0)
    g = ease(c.phase("radicle", 0.12, 0.8))
    sx, sy = 0.0, 0.75
    P.shadow(dax, sx + 0.1, sy - 0.95, 2.2, 0.3, alpha=0.4 * a)
    # radicle: a tapering cream root growing down from the micropyle end, root cap glowing
    L = 2.1 * g
    if L > 0.02:
        ys = np.linspace(sy - 0.45, sy - 0.45 - L, 30)
        wob = 0.06 * np.sin(np.linspace(0, 3, 30) + 0.4) * (ys - ys[0])
        w = np.linspace(0.20, 0.07, 30)
        xs = sx + 0.15 + wob
        poly = np.vstack([np.c_[xs - w, ys], np.c_[xs[::-1] + w[::-1], ys[::-1]]])
        dax.add_patch(Polygon(poly, closed=True, facecolor=ROOT_C, edgecolor="#fff4d6", lw=1.5, alpha=a, zorder=5))
        cap = Circle((xs[-1], ys[-1] - 0.02), 0.09, color=TIP_C, alpha=a, zorder=6)
        dax.add_patch(cap); P.glow(cap, TIP_C, widths=(14, 8), alpha=0.3)
        # root hairs near the tip zone
        for k in range(6):
            yy = ys[-1] + 0.35 + 0.12 * k
            if yy < ys[0] - 0.1:
                for s in (-1, 1):
                    dax.plot([xs[-1] + s * 0.1, xs[-1] + s * 0.28], [yy, yy - 0.04], color=ROOT_C, lw=1.2,
                             alpha=a * 0.8, zorder=4)
    # plumule (tiny shoot) peeking up
    pl = ease(c.phase("radicle", 0.45, 0.95)) * 0.45
    if pl > 0.02:
        dax.plot([sx - 0.1, sx - 0.15], [sy + 0.55, sy + 0.55 + pl], color=LEAF, lw=5, alpha=a, zorder=5,
                 solid_capstyle="round")
    # the seed (lit 3D) with a crack where the radicle emerges
    P.sphere(dax, sx, sy, 0.62, "#c89a55", alpha=a, zorder=7)
    dax.plot([sx + 0.05, sx + 0.2, sx + 0.12], [sy - 0.6, sy - 0.35, sy - 0.15], color="#5a3d1e", lw=2,
             alpha=a * min(1, g * 4), zorder=8)
    P.label(dax, -1.65, sy + 0.05, "seed", "#e8c58a", 26, a)
    ra = ease(c.phase("radicle", 0.35, 0.6)) * a
    P.label(dax, 1.45, sy - 1.35, "RADICLE", GOLD, 34, ra, glow_col=GOLD)
    P.label(dax, 1.45, sy - 1.8, "embryonic root", WHITE, 22, ra)
    P.label(dax, -1.25, sy + 0.95, "plumule", LEAF, 21, a * ease(c.phase("radicle", 0.6, 0.85)))


def section(dax, x, y, r, n_xy, cambium, a, pith, k=1.3):
    """Simplified root cross-section: cortex, endodermis ring, xylem (pink) alternating with phloem (green)."""
    P.shadow(dax, x + 0.05, y - r - 0.12, 2 * r, 0.22, alpha=0.4 * a)
    dax.add_patch(Circle((x, y), r, facecolor="#3a5a2e", edgecolor="#cfe9b8", lw=2.5, alpha=a * 0.9, zorder=4))
    dax.add_patch(Circle((x, y), r * 0.97, facecolor="#5f8f45", edgecolor="none", alpha=a * 0.55, zorder=4))
    rs = (0.48 if n_xy > 4 else 0.42) * k
    dax.add_patch(Circle((x, y), rs, facecolor="#1f3550", edgecolor="#9fd3ff", lw=2, alpha=a, zorder=5))
    if pith:
        dax.add_patch(Circle((x, y), rs * 0.45, facecolor="#e9e2c9", edgecolor="none", alpha=a * 0.85, zorder=6))
    for i in range(n_xy):
        th = 2 * math.pi * i / n_xy + math.pi / 2
        th2 = th + math.pi / n_xy
        if n_xy <= 4:   # dicot: xylem arms meet at the centre (star)
            dax.plot([x, x + rs * 0.88 * math.cos(th)], [y, y + rs * 0.88 * math.sin(th)], color=PINK, lw=12,
                     alpha=a, zorder=7, solid_capstyle="round")
        else:
            dax.add_patch(Circle((x + rs * 0.72 * math.cos(th), y + rs * 0.72 * math.sin(th)), 0.075 * k, color=PINK,
                                 alpha=a, zorder=7))
        dax.add_patch(Circle((x + rs * 0.66 * math.cos(th2), y + rs * 0.66 * math.sin(th2)), (0.06 if n_xy > 4 else 0.08) * k,
                             color=GREEN, alpha=a, zorder=7))
    if cambium > 0.01:
        th = np.linspace(0, 2 * np.pi, 120)
        wav = 1 - 0.18 * (1 - cambium) * np.cos(4 * (th - math.pi / 2))
        rr = rs * 0.80 * wav
        ln = dax.plot(x + rr * np.cos(th), y + rr * np.sin(th), color=GOLD, lw=3.5, alpha=a * min(1, cambium * 3),
                      zorder=8)[0]
        P.glow(ln, GOLD, widths=(12, 6), alpha=0.3)


def thick_scene(c, a, t):
    dax = c.area(0.0, 0.0, 6.0)
    g = ease(c.phase("thick", 0.25, 0.85))
    section(dax, -1.45, 0.25, 1.0 + 0.3 * g, 4, max(0.02, ease(c.phase("thick", 0.1, 0.4))), a, False, k=1.3 * (1.0 + 0.3 * g))
    section(dax, 1.45, 0.25, 1.0, 8, 0.0, a, True)
    P.label(dax, -1.45, 2.0, "Dicot root", WHITE, 27, a)
    P.label(dax, 1.45, 2.0, "Monocot root", WHITE, 27, a)
    la = ease(c.phase("thick", 0.2, 0.45)) * a
    P.label(dax, -1.45, -1.6, "cambium ✓", GOLD, 30, la, glow_col=GOLD)
    P.label(dax, -1.45, -2.02, "thickens", GOLD, 24, la * ease(c.phase("thick", 0.4, 0.6)))
    lb = ease(c.phase("thick", 0.5, 0.75)) * a
    P.label(dax, 1.45, -1.62, "no cambium ✗", PINK, 30, lb)
    P.label(dax, 1.45, -2.02, "stays thin", PINK, 24, lb)
    P.label(dax, 0.0, 1.7, "xylem", PINK, 22, a * 0.95)
    P.label(dax, 0.0, 1.35, "phloem", GREEN, 22, a * 0.95)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("radicle", 0.0, 0.15)))
    R = ease(c.phase("radicle", 0.05, 0.22)) * (1 - ease(c.phase("dicot", 0.0, 0.12)))
    D = ease(c.phase("dicot", 0.05, 0.2)) * (1 - ease(c.phase("monocot", 0.0, 0.12)))
    M = ease(c.phase("monocot", 0.05, 0.2)) * (1 - ease(c.phase("thick", 0.0, 0.12)))
    T = ease(c.phase("thick", 0.05, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.15)))
    E = ease(c.phase("math", 0.05, 0.25))

    if A > 0.01:
        g = ease(c.phase("hook", 0.05, 0.75))
        dax = pair(c, A, g, t, ease(c.phase("hook", 0.15, 0.4)))
        P.label(dax, 0, 1.85, "?", GOLD, 48, A * ease(c.phase("hook", 0.7, 0.9)), glow_col=GOLD)

    if R > 0.01:
        seed_scene(c, R, t)

    if D > 0.01:
        g = ease(c.phase("dicot", 0.08, 0.92))
        bt = c.beat("dicot")["start"]
        az = -70 + 9 * (t - bt) + 6 * math.sin(t * 0.5)
        plant(c, None, "tap", g, D, az, lim=1.45, zoom=lerp(1.72, 1.82, c.phase("dicot")),
              glow_kinds=("primary",) if c.phase("dicot", 0.1, 0.4) < 1 else ())
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, -2.05, 0.55, "primary\nroot", GOLD, 26, D * ease(c.phase("dicot", 0.1, 0.3)), glow_col=GOLD)
        P.label(dax, 2.05, 0.15, "secondary", ROOT_C, 24, D * ease(c.phase("dicot", 0.35, 0.55)))
        P.label(dax, 2.05, -0.35, "tertiary", ROOT_C, 21, D * ease(c.phase("dicot", 0.55, 0.75)))
        sw = ease(c.phase("dicot", 0.72, 0.85))
        P.label(dax, 0, 2.0, "TAP ROOT system", GOLD, 34, D * sw, glow_col=GOLD)
        P.label(dax, 0, 2.0, "Dicot · mustard", WHITE, 26, D * ease(c.phase("dicot", 0.0, 0.2)) * (1 - sw))

    if M > 0.01:
        pg = ease(c.phase("monocot", 0.05, 0.45))
        wt = ease(c.phase("monocot", 0.55, 0.95))
        g = ease(c.phase("fibrous", 0.05, 0.85))
        bt = c.beat("monocot")["start"]
        az = -70 + 9 * (t - bt) + 6 * math.sin(t * 0.5)
        plant(c, None, "fib", g, M, az, lim=1.45, zoom=lerp(1.72, 1.82, c.phase("fibrous")), prim=(pg, wt))
        dax = c.area(0.0, 0.0, 6.0)
        sw = ease(c.phase("fibrous", 0.7, 0.85))
        P.label(dax, 0, 2.0, "Monocot · wheat", WHITE, 26, M * ease(c.phase("monocot", 0.0, 0.2)) * (1 - sw))
        if not c.at("fibrous"):
            P.label(dax, -1.95, -0.2, "primary\nroot", ROOT_C, 26, M * ease(c.phase("monocot", 0.15, 0.35)))
            P.label(dax, 1.95, -0.2, "short-lived", PINK, 27, M * ease(c.phase("monocot", 0.55, 0.75)), glow_col=PINK)
        else:
            fa = ease(c.phase("fibrous", 0.1, 0.3)) * M
            P.label(dax, 2.05, 1.2, "from the\nstem base", GOLD, 25, fa, glow_col=GOLD)
            P.label(dax, -2.05, 1.2, "all similar", ROOT_C, 24, ease(c.phase("fibrous", 0.4, 0.6)) * M)
            P.label(dax, 0, 2.0, "FIBROUS ROOT system", GOLD, 34, sw * M, glow_col=GOLD)

    if T > 0.01:
        thick_scene(c, T, t)

    if E > 0.01:
        pair(c, E, 1.0, t, 1.0, tags=(ease(c.phase("math", 0.2, 0.5)), "TAP root", "FIBROUS roots"))

    c.steps([("radicle persists → TAP root", 0.0, WHITE),
             ("radicle short-lived → FIBROUS", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "एकबीजपत्री में झकड़ा जड़ क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("सरसों में एक गहरी मुख्य जड़ होती है, गेहूँ में एक जैसी जड़ों का गुच्छा। ऐसा क्यों?",
                    "सरसों: एक गहरी मुख्य जड़।  गेहूँ: एक जैसी जड़ों का गुच्छा। क्यों?"),
        "radicle": ("दोनों की शुरुआत मूलांकुर से होती है, भ्रूण की जड़, जो बीज से सबसे पहले निकलती है।",
                    "अंकुरण: सबसे पहले मूलांकुर (भ्रूणीय जड़) निकलता है"),
        "dicot":   ("द्विबीजपत्री में मूलांकुर बढ़कर प्राथमिक जड़ बनता है, जिसमें बार बार शाखाएँ निकलती हैं। यही मूसला जड़ है।",
                    "द्विबीजपत्री: मूलांकुर → प्राथमिक जड़ → द्वितीयक, तृतीयक जड़ें = मूसला जड़"),
        "monocot": ("एकबीजपत्री में प्राथमिक जड़ अल्पायु होती है। वह जल्दी ही सूख जाती है।",
                    "एकबीजपत्री: प्राथमिक जड़ अल्पायु — जल्दी सूख जाती है"),
        "fibrous": ("उसकी जगह तने के आधार से बहुत सारी एक जैसी जड़ें निकलती हैं। यही रेशेदार जड़ तंत्र है।",
                    "तने के आधार से कई एक जैसी जड़ें = रेशेदार (झकड़ा) जड़ तंत्र"),
        "thick":   ("द्विबीजपत्री जड़ एधा से द्वितीयक वृद्धि करके मोटी होती है। एकबीजपत्री जड़ में एधा नहीं होता।",
                    "द्विबीजपत्री जड़: एधा → द्वितीयक वृद्धि।  एकबीजपत्री जड़: एधा नहीं"),
        "math":    ("मूलांकुर बना रहे तो मूसला जड़। जल्दी नष्ट हो जाए तो रेशेदार जड़ें।",
                    "मूलांकुर बना रहे → मूसला · अल्पायु → रेशेदार"),
        "end":     ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — द्विबीजपत्री में मूसला जड़ और एकबीजपत्री में रेशेदार जड़ें क्यों?

🌱 दोनों की शुरुआत मूलांकुर से — भ्रूण की जड़, जो अंकुरण में सबसे पहले निकलती है

1️⃣ द्विबीजपत्री (सरसों): मूलांकुर बढ़कर प्राथमिक जड़ → द्वितीयक, तृतीयक जड़ें = मूसला जड़ तंत्र
2️⃣ एकबीजपत्री (गेहूँ): प्राथमिक जड़ अल्पायु → तने के आधार से कई जड़ें = रेशेदार (झकड़ा) जड़ तंत्र
🔬 द्विबीजपत्री जड़ एधा (कैम्बियम) से द्वितीयक वृद्धि करती है · एकबीजपत्री जड़ में एधा नहीं → द्वितीयक वृद्धि नहीं

➡️ मूलांकुर बना रहे → मूसला जड़ · मूलांकुर अल्पायु → रेशेदार जड़ें

पुष्पी पादपों की आकारिकी — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #Morphology #Biology""",
}
