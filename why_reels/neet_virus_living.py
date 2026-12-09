"""NEET WHY? — Why are viruses not considered truly living?  (Biological Classification · Viruses)"""
import math

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, FancyBboxPatch, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 257
TITLE = "Why are viruses NOT truly living?"
TAGS = "NEET Biology · Biological Classification"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                  "NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Viruses cause flu and COVID. Yet NCERT says they are not truly living. Why?",
                 "Viruses cause flu and COVID… yet they're NOT truly living. Why?", 4.4),
    ("cell",     "A virus is not a cell. It is just DNA or RNA inside a protein coat.",
                 "NOT a cell — just DNA or RNA inside a protein coat (capsid)", 4.8),
    ("inert",    "Outside a host it is inert. No metabolism, no growth. Stanley even crystallised them.",
                 "Outside a host: NO metabolism, no growth. Stanley crystallised them!", 5.0),
    ("infect",   "Inside a host, it injects its DNA and hijacks the host's ribosomes and energy.",
                 "Inside a host: it injects its DNA → hijacks the host's ribosomes & ATP", 4.8),
    ("copy",     "The host is forced to build many new viruses, until it bursts open.",
                 "The host builds MANY new viruses… then BURSTS (lysis)", 4.4),
    ("border",   "They sit on the border of life: inert outside a cell, life-like inside. Obligate parasites.",
                 "Inert OUTSIDE a cell · life-like INSIDE → obligate parasites", 5.2),
    ("math",     "No cell, no metabolism of its own. So, not truly living.",
                 "No cell + no own metabolism = not truly living", 3.4),
    ("end",      "Follow C B S E Mock for more NEET why videos.",
                 "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why are viruses NOT considered truly living?

🦠 Viruses cause flu, dengue, COVID… yet NCERT keeps them out of the five kingdoms.

1️⃣ No CELL — just nucleic acid (DNA or RNA, never both) inside a protein coat (capsid)
2️⃣ Outside a host: no metabolism, no growth — inert. W.M. Stanley (1935) crystallised them!
3️⃣ Inside a host: injects its genes → hijacks the host's ribosomes & ATP
4️⃣ The host builds many new viruses → bursts (lysis)

➡️ Inert outside a cell, life-like inside → OBLIGATE PARASITES on the border of life

Biological Classification (Viruses) — NEET Biology (Class 11 NCERT). 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #Viruses #BiologicalClassification #Biology"""

CAPSID, TAILC, DNA_C, HOST, RIBO = "#a98bff", "#c9d3e6", "#ffd23f", "#3ddc97", "#ff9f43"
PHI = (1 + 5 ** 0.5) / 2


# ---------------------------------------------------------------- 3D bacteriophage geometry
def _icosa():
    v = []
    for a in (-1, 1):
        for b in (-1, 1):
            v += [(0, a, b * PHI), (a, b * PHI, 0), (b * PHI, 0, a)]
    v = np.array(v, float)
    # turn a vertex to +z (5-fold axis vertical, like the prolate T4 head)
    top = v[np.argmax(v[:, 2] + 0.01 * v[:, 1])]
    top = top / np.linalg.norm(top)
    z = np.array([0, 0, 1.0])
    ax = np.cross(top, z); s = np.linalg.norm(ax); cth = top @ z
    if s > 1e-9:
        ax /= s
        K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
        Rm = np.eye(3) + math.sin(math.atan2(s, cth)) * K + (1 - cth) * K @ K
        v = v @ Rm.T
    v /= np.linalg.norm(v[0])
    faces = [(i, j, k) for i in range(12) for j in range(i + 1, 12) for k in range(j + 1, 12)
             if all(abs(np.linalg.norm(v[p] - v[q]) - 2 / np.linalg.norm([0, 1, PHI])) < 1e-6
                    for p, q in ((i, j), (j, k), (i, k)))]
    return v, faces


ICO_V, ICO_F = _icosa()
HEAD_C, HEAD_R, HEAD_S = 0.62, 0.50, 1.28          # head centre (z), radius, prolate stretch
TAIL_TOP, TAIL_BOT, TAIL_R = 0.02, -0.78, 0.11
BASE_Z = -0.84


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def shade(col, n, L, amb=0.30):
    k = amb + (1 - amb) * max(0.0, float(n @ L))
    return tuple(np.clip(np.array(to_rgb(col)) * k + 0.25 * max(0.0, float(n @ L)) ** 12, 0, 1))


def phage3d(c, a, azim, elev=12, head_alpha=1.0, dna=0.0, grey=0.0, lim=1.05, box=None, zoom=1.0):
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=lim, box=box, zoom=zoom)
    vv = view_vec(elev, azim)
    L = vv + np.array([0, 0, 0.8]) + 0.5 * np.cross(np.array([0, 0, 1.0]), vv)
    L /= np.linalg.norm(L)
    cap = tuple(np.array(to_rgb(CAPSID)) * (1 - grey) + np.array(to_rgb("#8a93a6")) * grey)
    items = []
    # tail fibres (6), bent at the knee
    for k in range(6):
        th = math.radians(30 + 60 * k)
        u = np.array([math.cos(th), math.sin(th), 0])
        pts = np.array([u * 0.20 + [0, 0, BASE_Z], u * 0.62 + [0, 0, BASE_Z + 0.16], u * 0.82 + [0, 0, BASE_Z - 0.42]])
        d = float(pts[1] @ vv)
        items.append((d, lambda pts=pts, d=d: a3.plot(pts[:, 0], pts[:, 1], pts[:, 2], color="#9fb3d1", lw=4,
                                                      alpha=a, solid_capstyle="round", zorder=10 + d * 4)))
    # baseplate + sheath (tube), drawn at the centre depth
    def tail():
        th = np.linspace(0, 2 * np.pi, 7)
        a3.plot(0.24 * np.cos(th), 0.24 * np.sin(th), np.full(7, BASE_Z), color="#e6ecf7", lw=5, alpha=a, zorder=10)
        u, zz = np.meshgrid(np.linspace(0, 2 * np.pi, 24), np.linspace(TAIL_BOT, TAIL_TOP, 8))
        X, Y = TAIL_R * np.cos(u), TAIL_R * np.sin(u)
        nrm = np.stack([np.cos(u), np.sin(u), np.zeros_like(u)], -1)
        lit = np.clip(nrm @ L, 0, 1)
        base = np.array(to_rgb(TAILC))
        fc = np.clip(base * (0.3 + 0.7 * lit[..., None]), 0, 1)
        fc = np.concatenate([fc, np.full(fc.shape[:2] + (1,), a)], -1)
        a3.plot_surface(X, Y, zz, facecolors=fc[:-1, :-1], linewidth=0, shade=False, zorder=10.5)
        for zr in np.linspace(TAIL_BOT + 0.08, TAIL_TOP - 0.08, 6):      # sheath rings
            a3.plot(TAIL_R * 1.08 * np.cos(np.linspace(0, 2 * np.pi, 30)),
                    TAIL_R * 1.08 * np.sin(np.linspace(0, 2 * np.pi, 30)), np.full(30, zr),
                    color="#7d8aa3", lw=1.6, alpha=a * 0.9, zorder=10.6)
    items.append((0.0, tail))
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    # DNA coiled inside the head
    if dna > 0.01:
        s = np.linspace(0, 1, 500)
        rr = 0.30 * np.sin(np.pi * np.clip(s * 1.02, 0, 1)) + 0.03
        ang = s * 2 * np.pi * 9
        zz = HEAD_C + (s - 0.5) * HEAD_R * HEAD_S * 1.35
        ln = a3.plot(rr * np.cos(ang), rr * np.sin(ang), zz, color=DNA_C, lw=3, alpha=a * dna, zorder=11)[0]
        P.glow(ln, DNA_C, widths=(10, 5), alpha=0.25)
    # capsid: shaded icosahedron, transparent when we look inside
    V = ICO_V * HEAD_R * np.array([1, 1, HEAD_S]) + [0, 0, HEAD_C]
    polys, cols = [], []
    for f in ICO_F:
        tri = V[list(f)]
        n = np.cross(tri[1] - tri[0], tri[2] - tri[0]); n /= np.linalg.norm(n)
        if n @ (tri.mean(0) - [0, 0, HEAD_C]) < 0:
            n = -n
        if head_alpha > 0.95 and n @ vv < 0:
            continue
        polys.append(tri)
        cols.append(shade(cap, n, L) + (a * head_alpha * (1.0 if n @ vv >= 0 else 0.35),))
    pc = Poly3DCollection(polys, facecolors=cols, edgecolors=(1, 1, 1, 0.55 * a), linewidths=1.2, zorder=12)
    a3.add_collection3d(pc)
    # collar
    th = np.linspace(0, 2 * np.pi, 40)
    a3.plot(0.17 * np.cos(th), 0.17 * np.sin(th), np.full(40, TAIL_TOP + 0.02), color="#e6ecf7", lw=4, alpha=a, zorder=12.5)
    return a3


# ---------------------------------------------------------------- 2.5D helpers
def phage2d(dax, x, y, s, a, full=True, ang=0.0, z=9, col=CAPSID):
    """Flat lit phage, (x, y) = foot of the tail fibres; ang tilts it (radians)."""
    if a <= 0.01:
        return
    ca, sa = math.cos(ang), math.sin(ang)

    def T(px, py):
        return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    # legs
    for sx in (-1, 1):
        for f in (0.55, 0.95):
            p0, p1, p2 = T(sx * 0.10, 0.20), T(sx * 0.32 * f, 0.30), T(sx * 0.40 * f, 0.0)
            dax.plot([p0[0], p1[0], p2[0]], [p0[1], p1[1], p2[1]], color="#9fb3d1", lw=2.6 * s, alpha=a, zorder=z,
                     solid_capstyle="round")
    dax.add_patch(Polygon([T(-0.15, 0.17), T(0.15, 0.17), T(0.15, 0.23), T(-0.15, 0.23)], closed=True,
                          color="#e6ecf7", alpha=a, zorder=z + 0.1))
    dax.add_patch(Polygon([T(-0.07, 0.23), T(0.07, 0.23), T(0.07, 0.72), T(-0.07, 0.72)], closed=True,
                          facecolor=TAILC, edgecolor="#7d8aa3", lw=1.2, alpha=a, zorder=z + 0.1))
    for yy in np.linspace(0.30, 0.66, 5):
        p, q = T(-0.075, yy), T(0.075, yy)
        dax.plot([p[0], q[0]], [p[1], q[1]], color="#7d8aa3", lw=1.2 * s, alpha=a, zorder=z + 0.2)
    hx = [(-0.30, 0.86), (0.0, 0.76), (0.30, 0.86), (0.30, 1.30), (0.0, 1.42), (-0.30, 1.30)]
    dax.add_patch(Polygon([T(*p) for p in hx], closed=True, facecolor=col, edgecolor="white", lw=1.4,
                          alpha=a, zorder=z + 0.3))
    dax.add_patch(Polygon([T(-0.30, 0.86), T(0.0, 0.76), T(0.0, 1.42), T(-0.30, 1.30)], closed=True,
                          color="white", alpha=a * 0.22, lw=0, zorder=z + 0.35))
    if full:
        yy = np.linspace(0.86, 1.30, 40)
        pts = [T(0.17 * math.sin(k * 1.7), v) for k, v in enumerate(yy)]
        dax.plot([p[0] for p in pts], [p[1] for p in pts], color=DNA_C, lw=1.8 * s, alpha=a, zorder=z + 0.4)


def mini_head(dax, x, y, r, a, col=CAPSID, z=8):
    """Tiny lit hexagonal capsid (a virus particle seen end-on)."""
    if a <= 0.01:
        return
    th = np.radians(np.arange(6) * 60 + 30)
    dax.add_patch(Polygon(np.c_[x + r * np.cos(th), y + r * np.sin(th)], closed=True, facecolor=col,
                          edgecolor="white", lw=1.0, alpha=a, zorder=z))
    dax.add_patch(Polygon([(x, y), (x + r * np.cos(th[2]), y + r * np.sin(th[2])),
                           (x + r * np.cos(th[3]), y + r * np.sin(th[3])), (x + r * np.cos(th[4]), y + r * np.sin(th[4]))],
                          closed=True, color="white", alpha=a * 0.25, lw=0, zorder=z + 0.1))


def host_cell(dax, cx, cy, w, h, a, swell=1.0, z=4):
    w, h = w * swell, h * (1 + (swell - 1) * 1.4)
    P.shadow(dax, cx + 0.1, cy - h / 2 - 0.12, w * 0.9, 0.25, alpha=0.5 * a)
    for k in range(6):                    # soft glow
        dax.add_patch(FancyBboxPatch((cx - w / 2 - k * 0.04, cy - h / 2 - k * 0.04), w + k * 0.08, h + k * 0.08,
                                     boxstyle=f"round,pad=0,rounding_size={h / 2 + k * 0.04}", facecolor=HOST,
                                     edgecolor="none", alpha=a * 0.025, zorder=z))
    for k, f in enumerate(np.linspace(1.0, 0.55, 6)):      # radial-ish fill: darker rim, lighter core
        dax.add_patch(FancyBboxPatch((cx - w * f / 2, cy - h * f / 2 + (1 - f) * 0.15), w * f, h * f,
                                     boxstyle=f"round,pad=0,rounding_size={h * f / 2}",
                                     facecolor=tuple(np.array(to_rgb("#0f3a2c")) * (1 - k / 7) + np.array(to_rgb(HOST)) * k / 14),
                                     edgecolor=HOST if k == 0 else "none", lw=3, alpha=a * (0.95 if k == 0 else 0.35),
                                     zorder=z + 0.1 + k * 0.01))
    dax.add_patch(FancyBboxPatch((cx - w * 0.33, cy + h * 0.30), w * 0.5, h * 0.08,
                                 boxstyle=f"round,pad=0,rounding_size={h * 0.04}", facecolor="white",
                                 edgecolor="none", alpha=a * 0.12, zorder=z + 0.3))


BIG = [0.0, 0.315, 1.0, 0.515]       # taller drawing area for scenes 1–4 (the step lines only appear in "math")
CW, CH, CY = 5.0, 2.6, -0.95         # host bacterium (scene 3)


def _inside(n, w, h, margin, seed):
    """n random points inside a capsule (w × h), kept `margin` away from the wall."""
    rng, out = np.random.default_rng(seed), []
    while len(out) < n:
        x, y = rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2)
        r = h / 2 - margin
        dx = max(0.0, abs(x) - (w / 2 - h / 2))
        if dx * dx + y * y < r * r and not (abs(x) < 0.45 and y > 0.35):   # keep the injection path clear
            out.append((x, y))
    return np.array(out)


RIBOS = _inside(30, CW, CH, 0.25, 4)
NEWV = _inside(22, CW, CH, 0.35, 9)
BURST = np.linspace(0, 2 * np.pi, 22, endpoint=False) + np.random.default_rng(2).uniform(-0.12, 0.12, 22)


def crystal_sites(R=1.55, r=0.215):
    """Hexagonally packed virus particles filling a hexagon-shaped crystal."""
    out = []
    for j in range(-9, 10):
        for i in range(-9, 10):
            x, y = (i + 0.5 * (j % 2)) * math.sqrt(3) * r, j * 1.5 * r
            # flat-topped big hexagon: |y| ≤ √3/2 R and √3|x| + |y| ≤ √3 R
            if abs(y) <= math.sqrt(3) / 2 * R - 0.05 and math.sqrt(3) * abs(x) + abs(y) <= math.sqrt(3) * R - 0.05:
                out.append((x, y))
    return out


SITES = crystal_sites()


def draw(c):
    t = c.t
    S1 = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("inert", 0.0, 0.15)))
    S2 = ease(c.phase("inert", 0.05, 0.25)) * (1 - ease(c.phase("infect", 0.0, 0.15)))
    S3 = ease(c.phase("infect", 0.05, 0.22)) * (1 - ease(c.phase("border", 0.0, 0.15)))
    S4 = ease(c.phase("border", 0.05, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    S5 = ease(c.phase("math", 0.1, 0.35))

    # ---- scene 1: a real 3D bacteriophage — capsid + nucleic acid, no cell
    if S1 > 0.01:
        look = ease(c.phase("cell", 0.2, 0.55))
        azim = -60 + 28 * (t - c.beat("hook")["start"])
        zm = lerp(1.35, 1.55, P.ease_io(c.phase("hook", 0.0, 1.0))) + 0.03 * P.ease_io(c.phase("cell", 0, 1))
        phage3d(c, S1, azim, elev=14 + 4 * math.sin(t * 0.5), head_alpha=1 - 0.62 * look, dna=look, lim=1.4, box=BIG, zoom=zm)
        dax = c.area(0.0, 0.0, 6.0, box=BIG)
        if not c.at("cell"):
            P.label(dax, 0, 2.5, "a bacteriophage (virus)", CAPSID, 28, S1 * ease(c.phase("hook", 0.25, 0.5)),
                    glow_col=CAPSID)
        else:
            la = S1 * ease(c.phase("cell", 0.25, 0.5))
            P.label(dax, -2.05, 1.75, "protein coat\n(capsid)", CAPSID, 25, la, glow_col=CAPSID)
            P.label(dax, 2.05, 1.75, "DNA or RNA", DNA_C, 25, la, glow_col=DNA_C)
            P.label(dax, -2.05, -1.55, "tail fibres", "#b9c8e0", 23, la)
            na = S1 * ease(c.phase("cell", 0.5, 0.75))
            P.label(dax, 2.05, 0.3, "NO CELL ✗", PINK, 30, na, glow_col=PINK)
            P.label(dax, 2.05, -0.35, "no membrane\nno cytoplasm", LTGREY, 21, na)

    # ---- scene 2: outside a host — inert, crystallises
    if S2 > 0.01:
        dax = c.area(0.0, 0.0, 6.0, box=BIG)
        P.card(c, 0.5, 0.777, 0.86, 0.072, color=PINK, alpha=S2)
        pr = ease(c.phase("inert", 0.1, 0.45))
        mx = np.linspace(-2.35, lerp(-2.35, 0.55, pr), 120)
        ln = dax.plot(mx, np.full_like(mx, 2.2), color=PINK, lw=3.5, alpha=S2, zorder=9)[0]
        P.glow(ln, PINK, widths=(12, 6), alpha=0.25)
        P.label(dax, 1.65, 2.2, "metabolism: 0", PINK, 24, S2 * pr)
        ca = S2 * ease(c.phase("inert", 0.4, 0.75))
        cy0 = -0.45
        for (x, y) in SITES:
            d = math.hypot(x, y)
            a = S2 * ease(c.phase("inert", 0.4 + 0.08 * d, 0.55 + 0.08 * d))     # grows out from the centre
            mini_head(dax, x, cy0 + y, 0.2, a, col="#8a93a6", z=8)
        gl = S2 * ease(c.phase("inert", 0.8, 0.92))
        if gl > 0.02:                                       # a glint sweeping over the crystal faces
            sx = lerp(-1.4, 1.4, (t * 0.35) % 1.0)
            g = dax.plot([sx - 0.25, sx + 0.25], [cy0 - 0.5, cy0 + 0.5], color="white", lw=6, alpha=gl * 0.35, zorder=9,
                         solid_capstyle="round")[0]
            P.glow(g, "white", widths=(16, 8), alpha=0.3 * gl)
        P.label(dax, 0, 1.5, "inert — no growth", WHITE, 26, S2 * ease(c.phase("inert", 0.25, 0.45)))
        P.label(dax, 0, -2.4, "virus crystals  (W.M. Stanley, 1935)", LTGREY, 23, ca)

    # ---- scene 3: inside a host — inject, hijack, copy, burst
    if S3 > 0.01:
        dax = c.area(0.0, 0.0, 6.0, box=BIG)
        cx, cy, w, h = 0.0, CY, CW, CH
        inj = ease(c.phase("infect", 0.12, 0.5))
        hij = ease(c.phase("infect", 0.5, 0.8))
        mk = c.phase("copy", 0.0, 0.6)
        burst = ease(c.phase("copy", 0.6, 0.9))
        swell = 1 + 0.05 * ease(mk)
        ca = S3 * (1 - burst)
        if ca > 0.01:
            host_cell(dax, cx, cy, w, h, ca, swell)
            th = np.linspace(0, 2 * np.pi, 120)          # the host's own circular DNA
            dax.plot(cx - 1.35 + 0.42 * np.cos(th) + 0.07 * np.sin(7 * th), cy - 0.1 + 0.26 * np.sin(th), color="#b7c4d9",
                     lw=2.2, alpha=ca * 0.7 * (1 - hij * 0.5), zorder=6)
            for (rx, ry) in RIBOS:
                col = RIBO if hij > 0.5 else "#d9e2f2"
                dax.add_patch(Circle((cx + rx * swell, cy + ry), 0.055 + 0.02 * hij, color=col,
                                     alpha=ca * (0.7 + 0.3 * hij), zorder=6.5))
                if hij > 0.01:
                    dax.add_patch(Circle((cx + rx * swell, cy + ry), 0.13, color=RIBO, alpha=ca * 0.12 * hij, zorder=6.4))
        top = cy + h / 2 * (1 + (swell - 1) * 1.4)
        landed = P.spring(c.phase("infect", 0.0, 0.2))
        py = lerp(top + 0.7, top - 0.03, landed)
        phage2d(dax, 0.0, py, 1.3, ca * (1 - ease(c.phase("copy", 0.1, 0.45))), full=inj < 0.3)   # empty shell fades
        da = ca * (1 - ease(c.phase("copy", 0.0, 0.3)))
        if inj > 0.01 and da > 0.01:                     # its genes go in
            ys = np.linspace(top - 0.02, top - 0.02 - 1.2 * inj, 60)
            xs = 0.13 * np.sin((ys - top) * 16 + t * 6) * np.clip((top - ys) * 3, 0, 1)
            ln = dax.plot(xs, ys, color=DNA_C, lw=4, alpha=da, zorder=8)[0]
            P.glow(ln, DNA_C, widths=(12, 6), alpha=0.3)
        if c.at("infect") and not c.at("copy"):
            P.label(dax, 1.85, 2.3, "its DNA in", DNA_C, 25, S3 * ease(c.phase("infect", 0.25, 0.45)), glow_col=DNA_C)
            P.label(dax, -1.85, 2.3, "host cell", HOST, 25, S3 * ease(c.phase("infect", 0.1, 0.3)))
            P.label(dax, 0, -2.6, "host ribosomes + ATP → hijacked", RIBO, 24, S3 * hij)
        if c.at("copy"):
            for i, (vx, vy) in enumerate(NEWV):
                ap = ease((mk - i / len(NEWV) * 0.8) * 6)
                if ap <= 0.01:
                    continue
                if burst > 0:
                    d = 1.7 * burst
                    x, y = cx + vx * 0.6 + d * math.cos(BURST[i]), cy + 0.5 + vy * 0.6 + d * math.sin(BURST[i])
                    phage2d(dax, x, y, 0.5, S3 * (1 - 0.5 * burst), ang=BURST[i] - math.pi / 2, z=9)
                else:
                    mini_head(dax, cx + vx * swell, cy + vy, 0.15 * back(ap), S3 * ap, z=7)
            if burst < 0.05:
                P.label(dax, 0, -2.6, "host builds new viruses", GOLD, 26, S3 * ease(mk * 5), glow_col=GOLD)
            else:
                P.label(dax, 0, -2.6, "lysis — the host bursts!", PINK, 28, S3 * burst, glow_col=PINK)
                for k in range(12):                       # membrane fragments
                    an = k * 2 * np.pi / 12 + 0.25
                    d = 1.6 * burst
                    x0 = cx + (w / 2 - 0.2) * math.cos(an) + d * math.cos(an)
                    y0 = cy + (h / 2) * math.sin(an) + d * 0.7 * math.sin(an)
                    dax.plot([x0 - 0.22 * math.sin(an), x0 + 0.22 * math.sin(an)],
                             [y0 + 0.14 * math.cos(an), y0 - 0.14 * math.cos(an)],
                             color=HOST, lw=3.5, alpha=S3 * (1 - burst) * 1.5 if burst < 0.66 else 0, zorder=6)

    # ---- scene 4: the border of life
    if S4 > 0.01:
        dax = c.area(0.0, 0.0, 6.0, box=BIG)
        la = S4 * ease(c.phase("border", 0.1, 0.35))
        ra = S4 * ease(c.phase("border", 0.3, 0.55))
        ln = dax.plot([0, 0], [-1.9, 1.95], color=GOLD, lw=3, alpha=S4, zorder=8)[0]
        P.glow(ln, GOLD, widths=(18, 10, 5), alpha=0.25)
        P.label(dax, 0, 2.45, "the border of life", GOLD, 28, S4, glow_col=GOLD)
        for (x, y) in [(-2.15, 0.62), (-1.5, 0.62), (-0.85, 0.62), (-1.82, 0.05), (-1.17, 0.05),
                       (-2.15, -0.52), (-1.5, -0.52), (-0.85, -0.52)]:
            mini_head(dax, x, y, 0.29, la, col="#8a93a6")
        P.label(dax, -1.5, 1.5, "OUTSIDE a cell", LTGREY, 24, la)
        P.label(dax, -1.5, -1.35, "inert ✗", PINK, 30, la, glow_col=PINK)
        P.label(dax, -1.5, -1.9, "like a chemical", LTGREY, 21, la)
        host_cell(dax, 1.5, 0.05, 2.3, 1.75, ra)
        for i in range(10):
            an = i * 2 * np.pi / 10 + 0.4 * t
            rr = 0.36 + 0.26 * (i % 2)
            mini_head(dax, 1.5 + rr * 1.45 * math.cos(an), 0.05 + rr * math.sin(an), 0.13,
                      ra * ease(c.phase("border", 0.35 + 0.03 * i, 0.5 + 0.03 * i)), col=CAPSID, z=7)
        P.label(dax, 1.5, 1.5, "INSIDE a host", HOST, 24, ra)
        P.label(dax, 1.5, -1.35, "multiplies ✓", HOST, 30, ra, glow_col=HOST)
        P.label(dax, 0, -2.55, "obligate parasite", GOLD, 30, S4 * ease(c.phase("border", 0.65, 0.85)), glow_col=GOLD)

    # ---- scene 5: the verdict checklist
    if S5 > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.card(c, 0.5, 0.632, 0.86, 0.36, color=CAPSID, alpha=S5)
        rows = (("made of cells?", "✗", PINK), ("own metabolism?", "✗", PINK), ("grows?", "✗", PINK),
                ("has DNA or RNA?", "✓", HOST), ("multiplies?", "only in a host", GOLD))
        for i, (q, ans, col) in enumerate(rows):
            ra = S5 * ease(c.phase("math", 0.12 + 0.1 * i, 0.3 + 0.1 * i))
            y = 1.55 - i * 0.72
            P.label(dax, -2.35, y, q, WHITE, 26, ra, ha="left")
            P.label(dax, 2.35, y, ans, col, 34 if len(ans) == 1 else 24, ra, ha="right", glow_col=col)

    c.steps([("no cell + no metabolism of its own", 0.0, WHITE),
             ("not truly living", 0.35, GOLD)], ys=(0.352, 0.292))


def back(x):
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2



HINDI = {
    "title": "विषाणु सच में सजीव क्यों नहीं?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("विषाणु फ़्लू और कोविड फैलाते हैं, फिर भी सच में सजीव नहीं माने जाते। क्यों?",
                     "विषाणु फ़्लू, कोविड फैलाते हैं… फिर भी सच में सजीव नहीं। क्यों?"),
        "cell":     ("विषाणु कोशिका नहीं है। यह बस प्रोटीन आवरण के अंदर डी एन ए या आर एन ए है।",
                     "कोशिका नहीं — बस प्रोटीन आवरण (कैप्सिड) में DNA या RNA"),
        "inert":    ("परपोषी के बाहर यह कुछ नहीं करता। न उपापचय, न वृद्धि। स्टेनली ने इन्हें क्रिस्टल बना दिया।",
                     "परपोषी के बाहर: उपापचय नहीं, वृद्धि नहीं। स्टेनली (1935) ने क्रिस्टल बनाए!"),
        "infect":   ("परपोषी कोशिका में यह अपना डी एन ए डालकर उसके राइबोसोम और ऊर्जा पर कब्ज़ा कर लेता है।",
                     "परपोषी के अंदर: अपना DNA डालता है → राइबोसोम और ATP पर कब्ज़ा"),
        "copy":     ("परपोषी को मजबूरन ढेरों नए विषाणु बनाने पड़ते हैं, फिर वह फट जाती है।",
                     "परपोषी ढेरों नए विषाणु बनाती है… फिर फट जाती है (लयन)"),
        "border":   ("इसलिए विषाणु जीवन की सीमा पर हैं। कोशिका के बाहर निष्क्रिय, अंदर सजीव जैसे। ये अविकल्पी परजीवी हैं।",
                     "कोशिका के बाहर निष्क्रिय · अंदर सजीव जैसे → अविकल्पी परजीवी"),
        "math":     ("न कोशिका, न अपना उपापचय। इसलिए सच में सजीव नहीं।",
                     "कोशिका नहीं + अपना उपापचय नहीं = सच में सजीव नहीं"),
        "end":      ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — विषाणु (वायरस) को सच में सजीव क्यों नहीं माना जाता?

🦠 विषाणु फ़्लू, डेंगू, कोविड फैलाते हैं… फिर भी NCERT इन्हें पाँच जगत में नहीं रखती।

1️⃣ कोशिका नहीं — बस न्यूक्लिक अम्ल (DNA या RNA, दोनों कभी नहीं) और प्रोटीन आवरण (कैप्सिड)
2️⃣ परपोषी के बाहर: उपापचय नहीं, वृद्धि नहीं — निष्क्रिय। डब्ल्यू. एम. स्टेनली (1935) ने इन्हें क्रिस्टल बनाया!
3️⃣ परपोषी के अंदर: अपने जीन डालता है → राइबोसोम और ATP पर कब्ज़ा
4️⃣ परपोषी ढेरों नए विषाणु बनाती है → फट जाती है (लयन)

➡️ कोशिका के बाहर निष्क्रिय, अंदर सजीव जैसे → अविकल्पी परजीवी, जीवन की सीमा पर

जीव जगत का वर्गीकरण (विषाणु) — NEET जीवविज्ञान (कक्षा 11 NCERT)। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #Viruses #Biology""",
}
