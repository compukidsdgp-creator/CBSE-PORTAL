"""NEET WHY? — Why are sponges considered the simplest multicellular animals?  (Animal Kingdom · Porifera)

The sponge is a real 3D solid of revolution, ray-cast once in numpy (whole + cut open) and lit per pixel.
"""
import functools
import math

import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, ORANGE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 259
TITLE = "Why are SPONGES the simplest animals?"
TAGS = "NEET Biology · Animal Kingdom"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                 "NEET aspirants — can you answer this?", 2.6),
    ("hook",    "A sponge has many cells, but no mouth, no muscles, no nerves. Why so simple?",
                "MANY cells — but no mouth, no muscles, no nerves. Why so simple?", 4.8),
    ("pores",   "Water enters through tiny pores, the ostia, into a hollow centre, and leaves by the osculum.",
                "Water: ostia (pores) → spongocoel (hollow centre) → osculum (exit)", 5.6),
    ("collar",  "Collar cells line the inside. Their beating flagella drive this water and trap food.",
                "Collar cells (choanocytes): beating flagella drive the water and trap food", 5.0),
    ("digest",  "Food is digested inside single cells. No gut. No digestive organ.",
                "Digestion is INTRACELLULAR — inside single cells. No gut!", 4.4),
    ("loose",   "The cells do share out some jobs, but they stay in loose groups. No true tissues.",
                "Some division of labour — but only LOOSE cell groups, no true tissues", 5.0),
    ("compare", "Hydra reaches the tissue level. Flatworms have organs. Sponges stop at the cellular level.",
                "Hydra → tissue level · Flatworms → organ level · Sponges → CELLULAR level", 5.6),
    ("math",    "Many cells, but no true tissues. That is the cellular level of organisation.",
                "Phylum Porifera = cellular level of organisation", 4.0),
    ("end",     "Follow C B S E Mock for more NEET why videos.",
                "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧽 NEET WHY? — Why are SPONGES the simplest multicellular animals?

A sponge has many cells — but no mouth, no muscles, no nerves.

💧 Water canal system: ostia (pores) → spongocoel → osculum
🌀 Collar cells (choanocytes) line the spongocoel and canals — their flagella drive the water and trap food
🍽️ Digestion is intracellular — inside single cells, no gut
🧩 Some division of labour, but the cells stay as loose aggregates → no true tissues

📊 Levels of organisation:
Sponges (Porifera) → cellular
Hydra (Coelenterata) → tissue
Flatworms (Platyhelminthes) → organ

➡️ Many cells + no true tissues = cellular level of organisation
📝 Remember: Sycon, Spongilla (freshwater), Euspongia (bath sponge) — mostly asymmetrical

Animal Kingdom — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #AnimalKingdom #Porifera #Biology"""

COLLAR, PORE, AMOEB, FOOD = "#ff5fa2", "#ffb347", "#a98bff", "#7CFC6A"

# ------------------------------------------------------------------ the sponge (ray-cast solid of revolution)
HT, FLOOR, ELEV = 3.35, 0.42, math.radians(20)
ROW = 0.27                                   # spacing of the pore rows; every second row has a canal in the cut face
_Z = np.linspace(0, HT, 400)
_RO = np.interp(_Z, [0, .10, .35, .8, 1.4, 1.9, 2.5, 2.95, 3.2, HT], [.50, .56, .66, .88, 1.06, 1.08, .92, .74, .70, .64])
_RO = np.convolve(np.pad(_RO, 20, mode="edge"), np.ones(41) / 41, "valid")
_RI = _RO - np.interp(_Z, [0, 2.4, 3.1, HT], [.34, .34, .22, .10])
CE, SE = math.cos(ELEV), math.sin(ELEV)
U0, U1, V0, V1 = -1.25, 1.25, -0.55, 3.65     # image window in screen units
CANALS = [k * ROW for k in (2, 4, 6, 8, 10)]
SHIFT = -1.60                                # screen y of the sponge's foot


def rad(z, inner=False):
    return np.interp(z, _Z, _RI if inner else _RO)


def scr(x, z, y=0.0):
    """World (x, y, z) of the sponge → drawing coordinates."""
    return x, z * CE + y * SE + SHIFT


@functools.lru_cache(maxsize=2)
def raycast(cut, w=500):
    """First hit of every pixel's ray: part (0 outer, 1 inner, 2 cut face, 3 rim/floor), theta, z, radius, normals."""
    h = int(w * (V1 - V0) / (U1 - U0))
    u, v = np.meshgrid(np.linspace(U0, U1, w), np.linspace(V1, V0, h))

    def parts(s):
        y = v * SE - s * CE
        z = v * CE + s * SE
        r = np.hypot(u, y)
        wall = np.where(z > FLOOR, rad(z, True) - r, -1.0)
        return np.stack([r - rad(z), wall, -y if cut else np.full_like(u, -9.0), np.maximum(-z, z - HT)]), y, z, r

    s = np.full_like(u, 3.4)
    hit = np.zeros_like(u, bool)
    ds = 0.03
    for _ in range(230):
        f = parts(s)[0].max(0)
        hit |= f < 0
        s = np.where(hit, s, s - ds)
    lo, hi = s.copy(), s + ds
    for _ in range(9):
        m = (lo + hi) / 2
        ins = parts(m)[0].max(0) < 0
        lo, hi = np.where(ins, m, lo), np.where(ins, hi, m)
    d, y, z, r = parts(hi)
    part = d.argmax(0)
    part = np.where((part == 1) & (z < FLOOR + 0.02), 3, part)
    sl_o = np.interp(z, _Z, np.gradient(_RO, _Z))
    sl_i = np.interp(z, _Z, np.gradient(_RI, _Z))
    r_ = np.maximum(r, 1e-6)
    n = np.zeros(u.shape + (3,))
    o, i, k, f3 = part == 0, part == 1, part == 2, part == 3
    n[o] = np.stack([u / r_, y / r_, -sl_o], -1)[o]
    n[i] = np.stack([-u / r_, -y / r_, sl_i], -1)[i]
    n[k] = (0, -1, 0)
    n[f3] = (0, 0, 1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    return hit, part, np.arctan2(y, u), z, r, n


def _ss(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


@functools.lru_cache(maxsize=1)
def _noise():
    rng = np.random.default_rng(5)
    g = rng.random((64, 64))
    for ax in (0, 1):
        g = (g + np.roll(g, 1, ax) + np.roll(g, -1, ax)) / 3
    return (g - g.min()) / (g.max() - g.min())


def sponge_img(cut, rot=0.0, tint=(1.0, 0.60, 0.26)):
    """RGBA picture of the sponge, the surface texture turned by `rot` (so the uncut sponge spins)."""
    hit, part, th, z, r, n = raycast(cut)
    th = th + rot
    nr = 16
    j = np.round(z / ROW)
    tt = th * nr / (2 * np.pi) + 0.5 * (j % 2)
    col = np.round(tt)
    # a living sponge is irregular: every pore is nudged and sized a little differently
    h1, h2, h3 = (np.modf(np.abs(np.sin(col % nr * a_ + j * b_)) * 4373.1)[0] for a_, b_ in ((12.9, 78.2), (39.3, 11.1), (7.7, 51.9)))
    dth = (tt - col + 0.22 * (h1 - 0.5)) * 2 * np.pi / nr * r
    dz = z - j * ROW + 0.07 * (h2 - 0.5)
    dist = np.hypot(dth, dz) / (0.72 + 0.50 * h3)
    live = (z > 0.25) & (z < HT - 0.3)
    hole = np.where(live, 1 - _ss(0.045, 0.075, dist), 0)
    lip = np.where(live, np.exp(-((dist - 0.085) / 0.022) ** 2), 0)
    ns = _noise()
    tex = ns[(z * 22).astype(int) % 64, ((th % (2 * np.pi)) * 64 / (2 * np.pi) * 2).astype(int) % 64]
    tex = np.where(part == 2, ns[(z * 40).astype(int) % 64, (r * 40).astype(int) % 64], tex)
    L = np.array([-0.50, -0.62, 0.60])
    L = L / np.linalg.norm(L)
    V = np.array([0, -CE, SE])
    diff = np.clip(n @ L, 0, 1)
    spec = np.clip(n @ ((L + V) / np.linalg.norm(L + V)), 0, 1) ** 28
    rim = np.clip(1 - n @ V, 0, 1) ** 3
    base = np.empty(hit.shape + (3,))
    base[:] = tint
    inner, face = part == 1, part == 2
    base[inner] = (0.86, 0.34, 0.36)
    base[part == 3] = (0.55, 0.22, 0.24)
    base[face] = (1.0, 0.80, 0.56)
    shade = 0.20 + 0.85 * diff
    shade = np.where(inner, (0.30 + 0.45 * diff) * (0.62 + 0.38 * _ss(0.3, HT, z)), shade)
    shade = np.where(face, 0.92, shade)
    shade *= 0.88 + 0.22 * tex
    if cut:                                     # canals running through the wall in the cut plane
        for zc in CANALS:
            q = (z - zc) / 0.075
            tube = face & (np.abs(q) < 1)
            shade = np.where(tube, 0.30 + 0.20 * np.sqrt(np.clip(1 - q * q, 0, 1)), shade)
            base[tube] = (0.35, 0.62, 0.80)
    img = base * shade[..., None]
    surf = ~face & (part != 3)
    img = img * (1 - 0.88 * (surf * hole)[..., None])
    img += (surf * lip * 0.16)[..., None] * base
    img += (spec * np.where(part == 0, 0.35, 0.05))[..., None]
    img += (rim * np.where(part == 0, 0.35, 0.0))[..., None] * np.array([0.3, 0.9, 1.0])
    return np.dstack([np.clip(img, 0, 1), hit.astype(float)])


def put_sponge(dax, a, cut=False, rot=0.0, x=0.0, y=SHIFT, s=1.0, z=5):
    if a <= 0.01:
        return
    dax.imshow(sponge_img(cut, rot), extent=(x + U0 * s, x + U1 * s, y + V0 * s, y + V1 * s), alpha=min(1, a),
               zorder=z, interpolation="bilinear")


# ------------------------------------------------------------------ cells
@functools.lru_cache(maxsize=16)
def _jelly(color, n=200):
    """A translucent, lit blob: clear in the middle, bright at the edge."""
    rgb = np.array(P.to_rgb(color))
    yy, xx = np.mgrid[1:-1:n * 1j, -1:1:n * 1j]
    rr = xx ** 2 + yy ** 2
    zz = np.sqrt(np.clip(1 - rr, 0, 1))
    diff = np.clip(-0.45 * xx + 0.55 * yy + 0.70 * zz, 0, 1)
    img = rgb * (0.45 + 0.65 * diff)[..., None] + (diff ** 45)[..., None] * 0.9
    al = (0.50 + 0.50 * (1 - zz) ** 1.5) * np.clip((1 - rr) * 30, 0, 1) + (diff ** 45) * 0.5 * (rr < 1)
    return np.dstack([np.clip(img, 0, 1), np.clip(al, 0, 1)])


def jelly(dax, x, y, w, h, color, a=1.0, z=6, nucleus=True):
    if a <= 0.01 or w <= 0.01:
        return
    dax.imshow(_jelly(color), extent=(x - w, x + w, y - h, y + h), alpha=min(1, a), zorder=z, interpolation="bilinear")
    if nucleus:
        P.sphere(dax, x, y - 0.1 * h, 0.30 * min(w, h), "#5b3fa8", alpha=a * 0.95, zorder=z + 0.1)


def collar_cell(dax, x, y, s, t, a, ph=0.0, z=8, lw=1.0):
    """Choanocyte: body (centre x, y), a 3D collar of microvilli, a beating flagellum."""
    top = y + 0.50 * s
    ang = np.linspace(0, 2 * np.pi, 19)[:-1]
    for back in (True, False):
        for q in ang:
            if (math.sin(q) > 0) != back:
                continue
            x0, y0 = x + 0.30 * s * math.cos(q), top + 0.06 * s * math.sin(q)
            x1, y1 = x + 0.46 * s * math.cos(q), top + 0.62 * s + 0.10 * s * math.sin(q)
            dax.plot([x0, x1], [y0, y1], color="#ffc2dc", lw=3.2 * lw, alpha=a * (0.35 if back else 0.9),
                     zorder=z - 1 if back else z + 2, solid_capstyle="round")
        if back:
            k = np.linspace(0, 1, 70)
            fx = x + 0.17 * s * k ** 0.6 * np.sin(9.5 * k - 9 * t + ph)
            ln = dax.plot(fx, top - 0.05 * s + 1.75 * s * k, color=GOLD, lw=5.5 * lw, alpha=a, zorder=z + 1,
                          solid_capstyle="round")[0]
            P.glow(ln, GOLD, widths=(14 * lw, 8 * lw), alpha=0.2)
    jelly(dax, x, y, 0.46 * s, 0.60 * s, COLLAR, a, z=z + 0.5)


def arrow(dax, x0, y0, x1, y1, col, a, lw=5, z=13):
    if a <= 0.01:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.35", mutation_scale=24,
                         color=col, lw=lw, alpha=a, zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.22)


# ------------------------------------------------------------------ water through the canal system
@functools.lru_cache(maxsize=1)
def water_paths():
    out = []
    for i, zc in enumerate(CANALS):
        ro, ri = float(rad(zc)), float(rad(zc, True))
        for sgn in (-1, 1):
            c0 = 0.10 + 0.05 * i
            top = HT + 0.95
            pts = [(sgn * (ro + 1.1), zc - 0.12), (sgn * (ro + .4), zc), (sgn * ri, zc), (sgn * (ri * 0.62), zc + 0.06),
                   (sgn * c0 * 1.6, zc + 0.35), (sgn * c0, max(zc + .7, 2.7)), (sgn * c0, max(HT, zc + .8)),
                   (sgn * c0 * 2.4, top)]
            p = np.array(pts, float)
            for _ in range(4):                    # Chaikin smoothing
                a, b = p[:-1], p[1:]
                p = np.vstack([p[:1], np.stack([a * .75 + b * .25, a * .25 + b * .75], 1).reshape(-1, 2), p[-1:]])
            seg = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
            out.append((p, seg))
    return out


def water(dax, t, a, reach=1.0):
    """Glowing drops with tails following the canals; reach 0→1 lets the flow advance for the first time."""
    if a <= 0.01:
        return
    for k, (p, seg) in enumerate(water_paths()):
        for m in range(6):
            s = ((t * 0.95 + m * seg[-1] / 6 + k * 0.37) % seg[-1])
            if s > reach * seg[-1]:
                continue
            q = s - np.linspace(0, 0.30, 7)
            q = q[q > 0]
            if not len(q):
                continue
            X, Y = scr(np.interp(q, seg, p[:, 0]), np.interp(q, seg, p[:, 1]))
            fade = max(0, min(1, s / 0.3, (seg[-1] - s) / 0.35))
            dax.scatter(X, Y, s=np.linspace(75, 8, len(q)), color=CYAN, alpha=a * fade * 0.75, lw=0, zorder=9)
            dax.scatter(X[:1], Y[:1], s=26, color="white", alpha=a * fade, lw=0, zorder=9.1)


def lining(dax, t, a):
    """Little collar cells along both inner walls of the cut sponge."""
    if a <= 0.01:
        return
    for zc in [ROW * k for k in (3, 5, 7, 9)]:
        for d in (-0.085, 0.085):
            for sgn in (-1, 1):
                z = zc + d
                x, y = scr(sgn * (float(rad(z, True)) - 0.03), z)
                k = np.linspace(0, 1, 20)
                dax.plot(x - sgn * 0.30 * k, y + 0.05 * k * np.sin(7 * k - 10 * t + z * 5), color=GOLD, lw=2.2, alpha=a, zorder=8)
                P.sphere(dax, x, y, 0.075, COLLAR, alpha=a, zorder=8.2)


# ------------------------------------------------------------------ icons for the comparison
def hydra(dax, x, y, s, t, a):
    k = np.linspace(0, 1, 40)
    for lw, col in ((26, "#1f7a4d"), (18, "#3ddc97"), (6, "#b8ffe0")):
        dax.plot(x + 0.08 * s * np.sin(2.5 * k + 0.8 * t) * k - (0.03 * s if lw == 6 else 0), y + s * 0.95 * k, color=col,
                 lw=lw * s, alpha=a, zorder=8, solid_capstyle="round")
    tx, ty = x + 0.08 * s * math.sin(2.5 + 0.8 * t), y + s * 0.97
    for i in range(6):
        g = math.radians(25 + 26 * i)
        r = 0.62 * s * k
        wob = 0.10 * s * k * np.sin(5 * k - 2.2 * t + i)
        dax.plot(tx + r * math.cos(g) - wob * math.sin(g), ty + r * math.sin(g) * 0.8 + wob * math.cos(g), color="#3ddc97",
                 lw=5 * s, alpha=a, zorder=7.9, solid_capstyle="round")


def flatworm(dax, x, y, s, t, a):
    k = np.linspace(0, 1, 80)
    # pointed tail, flat body, neck, arrow-shaped head with two side lobes
    half = np.interp(k, [0, .03, .12, .30, .50, .68, .76, .81, .845, .88, .94, .98, 1],
                     [0, .09, .20, .28, .28, .23, .21, .25, .38, .31, .20, .11, 0])
    half = s * np.convolve(np.pad(half, 3, mode="edge"), np.ones(7) / 7, "valid") * np.clip(np.minimum(k, 1 - k) / 0.02, 0, 1) ** 0.5
    cx = x + 0.07 * s * np.sin(5 * k - 2 * t)
    yy = y - 0.06 + 1.6 * s * k
    for f, col in ((1.0, "#7a4a1e"), (0.86, "#b97a3c"), (0.45, "#d99a58")):
        dax.add_patch(Polygon(np.r_[np.c_[cx - half * f, yy], np.c_[cx + half * f, yy][::-1]], closed=True, facecolor=col,
                              edgecolor="none", alpha=a, zorder=8))
    i = 67
    for sg in (-1, 1):
        dax.add_patch(Ellipse((cx[i] + sg * 0.095 * s, yy[i]), 0.10 * s, 0.12 * s, color="white", alpha=a, zorder=8.2))
        dax.add_patch(Ellipse((cx[i] + sg * 0.07 * s, yy[i]), 0.05 * s, 0.07 * s, color="black", alpha=a, zorder=8.3))


def block(dax, x, w, y0, y1, col, a, dp=0.16):
    """A lit 3D step."""
    c0 = np.array(P.to_rgb(col))
    for pts, f in (([(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)], 0.42),
                   ([(x - w, y1), (x + w, y1), (x + w - dp, y1 + dp), (x - w + dp, y1 + dp)], 0.85)):
        dax.add_patch(Polygon(pts, closed=True, facecolor=tuple(np.clip(c0 * f, 0, 1)), edgecolor="none", alpha=a, zorder=4))
    ln = dax.plot([x - w, x + w], [y1, y1], color=col, lw=3, alpha=a, zorder=5)[0]
    P.glow(ln, col, widths=(12, 7), alpha=0.25)


# ------------------------------------------------------------------ the film
def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("collar", 0.12, 0.30)))
    B = ease(c.phase("collar", 0.22, 0.42)) * (1 - ease(c.phase("loose", 0.0, 0.14)))
    L = ease(c.phase("loose", 0.08, 0.24)) * (1 - ease(c.phase("compare", 0.0, 0.14)))
    Cm = ease(c.phase("compare", 0.06, 0.22)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.1, 0.4))

    # ---- scene A: the living sponge → cut open → water flow → dive to the lining
    if A > 0.01:
        dive = P.ease_io(c.phase("collar", 0.0, 0.30))
        slow = 0.10 * ease(c.phase("hook", 0.0, 1.0))
        xw, yw = scr(-float(rad(1.35, True)), 1.35)
        dax = c.area(lerp(0, xw, dive), lerp(0, yw, dive), lerp(6.1 - slow, 1.6, dive))
        op = ease(c.phase("pores", 0.0, 0.16))
        P.shadow(dax, 0.1, SHIFT - 0.1, 2.0, 0.34, alpha=0.8 * A)
        rot = 0.42 * min(t, c.beat("pores")["start"] + 1.0)
        if op < 1:
            put_sponge(dax, A, False, rot, z=4.9)
        put_sponge(dax, A * op, True, 0.0, z=5)
        if not c.at("pores"):
            for k, s in enumerate(("no mouth", "no muscles", "no nerves")):
                ka = A * ease(c.phase("hook", 0.30 + 0.14 * k, 0.42 + 0.14 * k))
                x, y = ((-2.02, 0.95), (2.02, 0.95), (-2.02, -0.65))[k]
                P.label(dax, x, y + 0.24, "✕", PINK, 34, ka)
                P.label(dax, x, y - 0.18, s, WHITE, 27, ka)
            P.label(dax, 2.02, -0.6, "?", GOLD, 62, A * ease(c.phase("hook", 0.75, 0.9)), glow_col=GOLD)
        else:
            lining(dax, t, A * op)
            water(dax, t, A * ease(c.phase("pores", 0.12, 0.25)), ease(c.phase("pores", 0.12, 0.72)))
            la = A * (1 - ease(c.phase("collar", 0.0, 0.10)))
            P.label(dax, -2.12, 0.98, "ostia", CYAN, 30, la * ease(c.phase("pores", 0.18, 0.32)), glow_col=CYAN)
            P.label(dax, -2.12, 0.62, "water in", WHITE, 21, la * ease(c.phase("pores", 0.18, 0.32)))
            P.label(dax, 0, -0.62, "spongo-\ncoel", WHITE, 25, la * ease(c.phase("pores", 0.45, 0.6)))
            P.label(dax, 1.55, 2.02, "osculum", GOLD, 30, la * ease(c.phase("pores", 0.68, 0.82)), glow_col=GOLD)
            P.label(dax, 1.55, 1.68, "water out", WHITE, 21, la * ease(c.phase("pores", 0.68, 0.82)))

    # ---- scene B: collar cells at work, then one cell digests its food
    if B > 0.01:
        zoom = P.ease_io(c.phase("digest", 0.0, 0.35))
        dax = c.area(0.0, lerp(0.0, -0.42, zoom), lerp(6.1, 4.3, zoom))
        yb = -1.72                                      # top of the wall the cells sit on
        xs = np.linspace(-3.2, 3.2, 90)
        top, rim_c, deep = yb + 0.05 * np.sin(3 * xs), np.array(P.to_rgb("#f0b98a")), np.array(P.to_rgb("#4a2415"))
        for q in range(16):                             # the sponge wall, fading into the dark below
            g = q / 15
            dax.fill_between(xs, top - 0.034 * (q + 1), top - 0.034 * q, color=tuple(rim_c * (1 - g) ** 1.3 + deep * (1 - (1 - g) ** 1.3)),
                             alpha=B * (1 - g) ** 0.8, lw=0, zorder=4)
        rng = np.random.default_rng(3)                  # water driven up past the cells
        for _ in range(34):
            x0, sp, p0 = rng.uniform(-2.9, 2.9), rng.uniform(.5, .9), rng.random()
            f = (p0 + sp * t * 0.55) % 1
            y = lerp(-1.1, 2.3, f)
            x = x0 + 0.10 * math.sin(3 * y + x0 * 4)
            dax.plot([x, x], [y - 0.20, y], color=CYAN, lw=3, alpha=B * 0.55 * math.sin(math.pi * f) * (1 - 0.6 * zoom), zorder=5,
                     solid_capstyle="round")
        s = 1.28
        yc = yb + 0.60 * s - 0.08
        for x, ph in ((-2.0, 0.0), (2.0, 2.0), (0.0, 1.0)):
            collar_cell(dax, x, yc, s, t, B * (1 if x == 0 else 1 - 0.85 * zoom), ph, z=8 if x else 10)
        # food: carried to the outside of a collar, stuck there, then slides down into the cell
        dig0 = c.beat("digest")["start"]
        for x, sd, off in ((0.0, -1, 0.0), (0.0, 1, 1.1), (-2.0, 1, 0.5), (2.0, -1, 0.9), (2.0, 1, 1.7), (-2.0, -1, 1.5)):
            if t > dig0 + 0.4:
                continue
            f = ((t - c.beat("collar")["start"] + off) / 2.6) % 1
            cx, cy = x + sd * 0.45 * s, yc + 0.86 * s
            if f < 0.55:
                e = ease(f / 0.55)
                px, py = lerp(x + sd * 0.95, cx, e), lerp(yc + 0.15 * s, cy, e)
            else:
                e = ease((f - 0.55) / 0.45)
                px, py = lerp(cx, x + sd * 0.26 * s, e), lerp(cy, yc + 0.42 * s, e)
            P.sphere(dax, px, py, 0.085, FOOD, alpha=B * min(1, f / 0.1, (1 - f) / 0.12) * (1 - ease((t - dig0) / 0.4)), zorder=14)
        la = B * (1 - ease(c.phase("digest", 0.0, 0.12)))
        P.label(dax, 0, 2.0, "collar cells  (choanocytes)", COLLAR, 29, la, glow_col=COLLAR)
        P.label(dax, 1.02, 0.95, "flagellum", GOLD, 23, la * ease(c.phase("collar", 0.5, 0.65)))
        P.label(dax, -1.02, 0.95, "collar", "#ffc2dc", 23, la * ease(c.phase("collar", 0.6, 0.75)))
        P.label(dax, -1.0, -1.28, "food", FOOD, 23, la * ease(c.phase("collar", 0.7, 0.85)))
        if c.at("digest"):                              # food vacuole inside the middle cell: whole food → crumbs
            va = B * ease(c.phase("digest", 0.08, 0.25))
            vx, vy = 0.17, yc + 0.20
            dax.add_patch(Ellipse((vx, vy), 0.46, 0.46, facecolor="#0d3b2a", edgecolor=FOOD, lw=2.5, alpha=va * 0.92, zorder=15))
            br = ease(c.phase("digest", 0.30, 0.85))
            for q in range(7):
                g = q * 2 * math.pi / 7 + 0.6 * t
                d = 0.145 * br
                P.sphere(dax, vx + d * math.cos(g), vy + d * math.sin(g), lerp(0.115, 0.035, br), FOOD, alpha=va, zorder=16)
            da = B * ease(c.phase("digest", 0.2, 0.4))
            P.label(dax, 1.30, -0.62, "digested\nINSIDE the cell", FOOD, 25, da, glow_col=FOOD)
            arrow(dax, 1.02, -0.86, vx + 0.30, vy + 0.03, FOOD, da, lw=3.5, z=17)
            P.label(dax, -1.32, -0.70, "✕ no gut", PINK, 31, B * ease(c.phase("digest", 0.50, 0.65)), glow_col=PINK)

    # ---- scene C: loose cells vs a true tissue
    if L > 0.01:
        dax = c.area(0.0, 0.0, 6.1)
        dax.plot([0, 0], [-1.9, 1.75], color=LTGREY, lw=2, ls=(0, (4, 4)), alpha=0.5 * L, zorder=4)
        P.label(dax, -1.52, 2.0, "SPONGE", ORANGE, 32, L, glow_col=ORANGE)
        cells = [(-2.35, 1.10, COLLAR), (-1.40, 1.22, AMOEB), (-0.62, 0.72, PORE), (-2.42, 0.12, PORE), (-1.50, 0.28, COLLAR),
                 (-0.68, -0.28, AMOEB), (-2.25, -0.82, AMOEB), (-1.32, -0.75, PORE)]
        for k, (x, y, col) in enumerate(cells):
            g = ease(c.phase("loose", 0.08 + 0.02 * k, 0.22 + 0.02 * k))
            dx, dy = 0.07 * math.sin(1.3 * t + 2.1 * k), 0.07 * math.cos(1.1 * t + 1.7 * k)
            sq = 1 + 0.10 * math.sin(1.9 * t + k)
            jelly(dax, x + dx, y + dy, 0.36 * sq * g, 0.36 / sq * g, col, L, z=6)
        P.label(dax, -1.52, -1.55, "loose cells", WHITE, 27, L * ease(c.phase("loose", 0.40, 0.55)))
        R_ = L * ease(c.phase("loose", 0.52, 0.70))
        P.label(dax, 1.52, 2.0, "TRUE TISSUE", CYAN, 32, R_, glow_col=CYAN)
        pulse = 1 + 0.03 * math.sin(4 * t)
        hr = 0.37
        for j in range(4):
            for i in range(4 if j % 2 == 0 else 3):
                x = 1.52 + (i - (1.5 if j % 2 == 0 else 1.0)) * hr * math.sqrt(3) * pulse
                y = 0.22 + (j - 1.5) * hr * 1.5 * pulse
                g = np.radians(np.arange(6) * 60 + 30)
                for f, col, al in ((0.99, "#0f7fa0", 0.9), (0.82, "#2ad4ff", 0.55)):
                    dax.add_patch(Polygon(np.c_[x + hr * f * np.cos(g), y + hr * f * np.sin(g)], closed=True, facecolor=col,
                                          edgecolor="#bff3ff" if f > .9 else "none", lw=3, alpha=al * R_, zorder=6))
                P.sphere(dax, x, y, 0.11, "#5b3fa8", alpha=R_, zorder=7)
        P.label(dax, 1.52, -1.55, "joined, one shared job", WHITE, 23, R_)
        P.label(dax, -1.52, -1.98, "✕ no true tissue", PINK, 27, L * ease(c.phase("loose", 0.72, 0.86)), glow_col=PINK)

    # ---- scene D: levels of organisation as 3D steps
    if Cm > 0.01:
        dax = c.area(0.0, 0.0, 6.1)
        rows = (("CELLULAR", "Sponge", ORANGE, 0.02), ("TISSUE", "Hydra", GREEN, 0.05), ("ORGAN", "Flatworm", CYAN, 0.35))
        hi = ease(c.phase("compare", 0.66, 0.80))
        y0 = -2.1
        for k, (lev, name, col, at) in enumerate(rows):
            g = ease(c.phase("compare", at, at + 0.20))
            a = Cm * (g * (1 - 0.50 * hi) if k else 1)
            x = -1.95 + 1.95 * k
            y1 = lerp(y0, -1.15 + 0.5 * k, g)
            block(dax, x, 0.93, y0, y1, col, a)
            on = k == 0 and hi > 0.5
            P.label(dax, x, y0 + 0.58, lev, GOLD if on else WHITE, 26, a * g, glow_col=GOLD if on else None)
            P.label(dax, x, y0 + 0.25, "level", LTGREY, 21, a * g)
            yi = y1 + 0.14
            if k == 0:
                for q in range(5):
                    dax.add_patch(Ellipse((x, yi + 0.85), 1.5 + q * .18, 1.9 + q * .2, color=GOLD, lw=0, alpha=0.05 * hi * Cm, zorder=3.5))
                put_sponge(dax, a, False, 0.5 * t, x=x, y=yi + 0.07, s=0.50, z=8)
            elif k == 1:
                hydra(dax, x, yi, 0.95, t, a)
            else:
                flatworm(dax, x, yi, 0.95, t, a)
            P.label(dax, x, yi + (2.02, 1.75, 1.68)[k], name, col, 27, a)

    # ---- scene E: the result
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.1 - 0.15 * ease(c.phase("math", 0, 1)))
        P.shadow(dax, 0.1, SHIFT + 0.12, 1.8, 0.30, alpha=0.8 * D)
        put_sponge(dax, D, False, 0.42 * t, y=SHIFT + 0.22, s=0.90)
        P.label(dax, -2.05, 0.95, "✓", GREEN, 50, D, glow_col=GREEN)
        P.label(dax, -2.05, 0.35, "many\ncells", WHITE, 29, D)
        n2 = D * ease(c.phase("math", 0.25, 0.45))
        P.label(dax, 2.05, 0.95, "✕", PINK, 50, n2, glow_col=PINK)
        P.label(dax, 2.05, 0.35, "no true\ntissues", WHITE, 29, n2)

    c.steps([("many cells, but no true tissues", 0.0, WHITE),
             ("cellular level of organisation", 0.40, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "स्पंज सबसे सरल जंतु क्यों हैं?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("स्पंज में कोशिकाएँ तो बहुत हैं, पर न मुँह, न पेशियाँ, न तंत्रिकाएँ। इतना सरल क्यों?",
                    "स्पंज में कोशिकाएँ बहुत — पर न मुँह, न पेशी, न तंत्रिका। इतना सरल क्यों?"),
        "pores":   ("पानी छोटे छिद्रों, यानी ऑस्टिया से स्पंजगुहा में आता है, और ऑस्कुलम से बाहर निकलता है।",
                    "पानी: ऑस्टिया (छिद्र) → स्पंजगुहा → ऑस्कुलम (निकास)"),
        "collar":  ("अंदर की परत में कॉलर कोशिकाएँ होती हैं। इनके कशाभ पानी चलाते हैं और भोजन पकड़ते हैं।",
                    "कॉलर कोशिकाएँ (कोएनोसाइट): कशाभ पानी चलाते हैं, भोजन पकड़ते हैं"),
        "digest":  ("भोजन कोशिका के अंदर ही पचता है। न आहार नाल, न कोई पाचन अंग।",
                    "पाचन अंतःकोशिकीय — कोशिका के अंदर ही। आहार नाल नहीं!"),
        "loose":   ("कोशिकाएँ कुछ काम बाँटती तो हैं, पर ढीले समूहों में ही रहती हैं। सच्चे ऊतक नहीं बनते।",
                    "थोड़ा श्रम विभाजन — पर कोशिकाओं के ढीले समूह, सच्चे ऊतक नहीं"),
        "compare": ("हाइड्रा ऊतक स्तर तक पहुँचता है, चपटे कृमि अंग स्तर तक। स्पंज कोशिकीय स्तर पर ही रुक जाते हैं।",
                    "हाइड्रा → ऊतक स्तर · चपटे कृमि → अंग स्तर · स्पंज → कोशिकीय स्तर"),
        "math":    ("कोशिकाएँ बहुत, पर सच्चे ऊतक नहीं। यही है कोशिकीय स्तर का संगठन।",
                    "संघ पोरीफेरा = कोशिकीय स्तर का संगठन"),
        "end":     ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧽 NEET WHY? (हिंदी) — स्पंज सबसे सरल बहुकोशिकीय जंतु क्यों हैं?

स्पंज में कोशिकाएँ बहुत हैं — पर न मुँह, न पेशियाँ, न तंत्रिकाएँ।

💧 नाल तंत्र: ऑस्टिया (छिद्र) → स्पंजगुहा → ऑस्कुलम
🌀 कॉलर कोशिकाएँ (कोएनोसाइट) स्पंजगुहा और नालों को आस्तरित करती हैं — इनके कशाभ पानी चलाते हैं और भोजन पकड़ते हैं
🍽️ पाचन अंतःकोशिकीय — कोशिका के अंदर ही, आहार नाल नहीं
🧩 थोड़ा श्रम विभाजन, पर कोशिकाएँ ढीले समूहों में → सच्चे ऊतक नहीं

📊 संगठन के स्तर:
स्पंज (पोरीफेरा) → कोशिकीय
हाइड्रा (सीलेंट्रेटा) → ऊतक
चपटे कृमि (प्लेटीहेल्मिंथीज) → अंग

➡️ बहुत कोशिकाएँ + सच्चे ऊतक नहीं = कोशिकीय स्तर का संगठन
📝 याद रखें: साइकॉन, स्पंजिला (मीठे पानी का), यूस्पंजिया (स्नान स्पंज) — अधिकतर असममित

प्राणि जगत — NEET जीव विज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #AnimalKingdom #Porifera #Biology""",
}
