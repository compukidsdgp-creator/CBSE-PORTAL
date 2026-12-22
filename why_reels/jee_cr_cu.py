"""JEE WHY? — Why don't chromium and copper follow the Aufbau order?  (Atomic Structure · extra stability)"""
import math

import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 192
TITLE = "Why do Cr & Cu BREAK the Aufbau order?"
TAGS = "JEE Chemistry · Atomic Structure"
N_D4, N_D5 = math.comb(4, 2), math.comb(5, 2)          # exchange pairs among parallel spins: 6 and 10
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Aufbau predicts chromium as three d four. But it is actually three d five. Why?",
                 "Aufbau: Cr = [Ar] 3d⁴ 4s².  Real: [Ar] 3d⁵ 4s¹.  Why?", 5.0),
    ("close",    "Three d and four s are very close in energy, so shifting is easy.",
                 "3d and 4s are VERY close in energy → moving one e⁻ costs little", 4.2),
    ("hop",      "One four s electron moves up. Now every d orbital has one electron.",
                 "One 4s e⁻ moves to 3d → 3d⁵: every d orbital singly filled (HALF-filled)", 4.8),
    ("exchange", "Parallel spin electrons can swap places, releasing exchange energy.",
                 "Same-spin e⁻ can SWAP places → energy released = EXCHANGE ENERGY", 4.6),
    ("count",    "Four give six exchanges. Five give ten. More exchange, more stability.",
                 f"Exchange pairs:  d⁴ → ⁴C₂ = {N_D4}   ·   d⁵ → ⁵C₂ = {N_D5}   → more stable", 5.6),
    ("symm",     "Half filled d is also perfectly symmetrical, so even more stable.",
                 "Half-filled d⁵ → e⁻ evenly spread → SYMMETRICAL → lower energy", 4.8),
    ("copper",   "Copper too: three d nine becomes three d ten. Fully filled.",
                 "Cu: [Ar] 3d⁹ 4s² ✗  →  [Ar] 3d¹⁰ 4s¹ ✓  (fully filled d)", 4.6),
    ("math",     "Half filled and fully filled subshells are extra stable.",
                 "Half-filled d⁵ and fully filled d¹⁰ = EXTRA stable", 3.4),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = f"""⚛️ JEE WHY? — Why don't chromium and copper follow the Aufbau order?

📋 Aufbau predicts: Cr = [Ar] 3d⁴ 4s² · Cu = [Ar] 3d⁹ 4s²
✅ Actual: Cr = [Ar] 3d⁵ 4s¹ · Cu = [Ar] 3d¹⁰ 4s¹

⚖️ 3d and 4s are very close in energy → shifting one electron costs little
🔄 Same-spin electrons in a subshell can exchange places → exchange energy is released
🔢 Exchange pairs: d⁴ → ⁴C₂ = {N_D4} · d⁵ → ⁵C₂ = {N_D5} → more exchanges, more stability
🌐 Half-filled and fully filled subshells are also perfectly symmetrical

➡️ Half-filled (d⁵) and fully filled (d¹⁰) subshells are extra stable.

Atomic Structure — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #AtomicStructure #ElectronicConfiguration #Chemistry #JEE2027"""

D_COL, S_COL, E_COL = "#a98bff", "#2ad4ff", "#ffd23f"
BW, BH = 0.72, 0.82                 # orbital box width / height (drawing units)
X0 = -1.95                          # left edge of the five 3d boxes
Y3D, Y4S = 0.50, -0.80              # row heights (3d above 4s, schematic)
X4S = X0 + 2.5 * BW                 # 4s box centre (under the middle 3d box)
SO = 0.16                           # slot offset of ↑ / ↓ inside a box
ORB_COLS = (CYAN, PINK, GREEN, ORANGE, PURPLE)


def bx(k):
    return X0 + (k + 0.5) * BW


# ---------------------------------------------------------------- 2D pieces
def obox(dax, x, y, a, col, hl=0.0, w=BW, h=BH):
    if a <= 0.01:
        return
    p = FancyBboxPatch((x - w / 2 + 0.03, y - h / 2), w - 0.06, h, boxstyle="round,pad=0,rounding_size=0.07",
                       facecolor="#0f1d3d", edgecolor=GOLD if hl > 0.5 else col, lw=2.6, alpha=a * 0.95, zorder=6)
    dax.add_patch(p)
    P.glow(p, GOLD if hl > 0.01 else col, widths=(16, 9, 4), alpha=0.10 + 0.22 * hl)
    dax.add_patch(FancyBboxPatch((x - w / 2 + 0.09, y + h / 2 - 0.09), w - 0.18, 0.025,
                                 boxstyle="round,pad=0,rounding_size=0.01", facecolor="white", edgecolor="none",
                                 alpha=0.18 * a, zorder=6.1))


def electron(dax, x, y, d, a, s=1.0, col=E_COL, z=9):
    """An electron: lit ball + spin arrow; d = +1 (↑) … −1 (↓), passes through 0 while the spin flips."""
    if a <= 0.01:
        return
    L = 0.27 * s
    if abs(d) > 0.12:
        ar = FancyArrowPatch((x, y - L * d), (x, y + L * d), arrowstyle="-|>,head_length=0.55,head_width=0.32",
                             mutation_scale=22 * s, color=col, lw=4 * s, alpha=a, zorder=z, shrinkA=0, shrinkB=0)
        dax.add_patch(ar)
        P.glow(ar, col, widths=(12, 6), alpha=0.22)
    P.sphere(dax, x, y, 0.075 * s, "#fff1b8", alpha=a, zorder=z + 0.5)


def hop_path(f, x0, y0, x1, y1):
    """Quadratic Bézier from (x0, y0) to (x1, y1) bulging to the right."""
    cx, cy = max(x0, x1) + 0.9, (y0 + y1) / 2 - 0.2
    u = 1 - f
    return u * u * x0 + 2 * u * f * cx + f * f * x1, u * u * y0 + 2 * u * f * cy + f * f * y1


def arc(dax, xa, xb, ytop, h, a, col, lw=3.5, prog=1.0):
    if a <= 0.01 or prog <= 0.01:
        return
    th = np.linspace(math.pi, math.pi - math.pi * prog, 40)
    xm, r = (xa + xb) / 2, (xb - xa) / 2
    ln = dax.plot(xm + r * np.cos(th), ytop + h * np.sin(th), color=col, lw=lw, alpha=a, zorder=7,
                  solid_capstyle="round")[0]
    P.glow(ln, col, widths=(10, 5), alpha=0.2)


def config(dax, c, a, ups, downs, s_e, mover, f, flip, hl, d_appear=None, s_alpha=1.0, lab_a=1.0):
    """Five 3d boxes + one 4s box. ups/downs: electrons already in 3d; s_e: electrons left in 4s (besides the mover);
    mover: (box, slot) the hopping 4s electron lands in; f: hop progress 0→1; flip: whether its spin flips ↓→↑."""
    for k in range(5):
        obox(dax, bx(k), Y3D, a, D_COL, hl)
    obox(dax, X4S, Y4S, a * s_alpha, S_COL)
    P.label(dax, X0 + 5 * BW + 0.38, Y3D, "3d", D_COL, 30, a * lab_a, glow_col=D_COL)
    P.label(dax, X4S + BW / 2 + 0.38, Y4S, "4s", S_COL, 30, a * s_alpha * lab_a, glow_col=S_COL)
    for k in range(5):
        da = a * (d_appear[k] if d_appear else 1.0)
        if k < ups:
            electron(dax, bx(k) - SO, Y3D, 1, da)
        if k < downs:
            electron(dax, bx(k) + SO, Y3D, -1, da)
    if s_e:
        electron(dax, X4S - SO, Y4S, 1, a * s_alpha * (d_appear[5] if d_appear else 1.0))
    # the 4s electron that may hop (starts ↓ in the right slot of 4s)
    box, slot = mover
    x, y = hop_path(f, X4S + SO, Y4S, bx(box) + slot * SO, Y3D)
    spin = math.cos(math.pi * f) * -1 if flip else -1.0
    ma = a * (d_appear[6] if d_appear else 1.0) * (s_alpha if f <= 0 else 1.0)
    if 0.02 < f < 0.98:
        for k in range(1, 7):                    # comet trail
            xt, yt = hop_path(max(0.0, f - 0.035 * k), X4S + SO, Y4S, bx(box) + slot * SO, Y3D)
            dax.add_patch(Ellipse((xt, yt), 0.16 * (1 - k / 8), 0.16 * (1 - k / 8), color=E_COL,
                                  alpha=a * 0.35 * (1 - k / 7), lw=0, zorder=8))
    electron(dax, x, y, spin, ma, s=1.0 + 0.25 * math.sin(math.pi * f))


# ---------------------------------------------------------------- 3D d orbitals
def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def lobe(a3, ctr, d, length, width, color, alpha, z, n=16):
    d = d / np.linalg.norm(d)
    tmp = np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1.0, 0, 0])
    e1 = np.cross(d, tmp); e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    u, v = np.mgrid[0:2 * np.pi:n * 1j, 0:np.pi:(n // 2 + 2) * 1j]
    X = (length * np.cos(v))[..., None] * d + (width * np.sin(v) * np.cos(u))[..., None] * e1 + \
        (width * np.sin(v) * np.sin(u))[..., None] * e2
    a3.plot_surface(ctr[0] + X[..., 0], ctr[1] + X[..., 1], ctr[2] + X[..., 2], color=color, alpha=alpha,
                    linewidth=0, shade=True, zorder=z)


def torus(a3, ctr, R, r, color, alpha, z):
    u, v = np.mgrid[0:2 * np.pi:28j, 0:2 * np.pi:10j]
    a3.plot_surface(ctr[0] + (R + r * np.cos(v)) * np.cos(u), ctr[1] + (R + r * np.cos(v)) * np.sin(u),
                    ctr[2] + r * np.sin(v), color=color, alpha=alpha, linewidth=0, shade=True, zorder=z)


S2 = 1 / math.sqrt(2)
D_ORBS = [  # (name, lobe directions)
    ("xy", [(S2, S2, 0), (-S2, -S2, 0), (S2, -S2, 0), (-S2, S2, 0)]),
    ("yz", [(0, S2, S2), (0, -S2, -S2), (0, S2, -S2), (0, -S2, S2)]),
    ("xz", [(S2, 0, S2), (-S2, 0, -S2), (S2, 0, -S2), (-S2, 0, S2)]),
    ("x²−y²", [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]),
    ("z²", [(0, 0, 1), (0, 0, -1)]),
]


def d_orbitals3d(c, a, m, glow_s, azim):
    """Five d orbitals, each with one electron, spread in a row (m = 0) → merged at the nucleus (m = 1)."""
    elev = 16
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.55, zoom=2.0)
    vv = view_vec(elev, azim)
    right = np.array([-math.sin(math.radians(azim)), math.cos(math.radians(azim)), 0.0])
    sc = lerp(0.23, 0.70, m)
    items = []
    for k, (name, dirs) in enumerate(D_ORBS):
        pos = right * (k - 2) * 0.50 * (1 - m) + np.array([0, 0, 0.08]) * (1 - m)
        col = ORB_COLS[k]
        la = a * lerp(0.78, 0.42, m)
        for d in dirs:
            d = np.array(d, float)
            ln = (0.62 if name == "z²" else 0.5) * sc
            wd = (0.19 if name == "z²" else 0.22) * sc
            ctr = pos + d * ln
            items.append((ctr @ vv, lambda ctr=ctr, d=d, ln=ln, wd=wd, col=col, la=la:
                          lobe(a3, ctr, d, ln, wd, col, la, 20 + ctr @ vv * 5)))
        if name == "z²":
            items.append((pos @ vv, lambda pos=pos, col=col, la=la: torus(a3, pos, 0.33 * sc, 0.09 * sc, col, la,
                                                                           20 + pos @ vv * 5)))
        ep = pos + np.array(dirs[0], float) * sc * 0.75
        ea = a * (1 - ease(m * 1.4))
        if ea > 0.01:
            items.append((ep @ vv + 0.05, lambda ep=ep, ea=ea: P.ball3d(a3, *ep, 0.06, E_COL, alpha=ea, n=12,
                                                                        zorder=21 + ep @ vv * 5)))
    items.append((0.0, lambda: P.ball3d(a3, 0, 0, 0 if m > 0.5 else 0.08 * (1 - m), 0.07 + 0.05 * m, "#ff6b6b",
                                        alpha=a * ease(m * 2), zorder=20)))
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    if glow_s > 0.01:
        u, v = np.mgrid[0:2 * np.pi:36j, 0:np.pi:18j]
        rr = 0.70 * 1.02
        a3.plot_surface(rr * np.cos(u) * np.sin(v), rr * np.sin(u) * np.sin(v), rr * np.cos(v), color=E_COL,
                        alpha=0.16 * glow_s * a, linewidth=0, shade=True, zorder=60)
    return a3


# ---------------------------------------------------------------- frame
def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("symm", 0.0, 0.15)))
    S = ease(c.phase("symm", 0.05, 0.25)) * (1 - ease(c.phase("copper", 0.0, 0.15)))
    Cu = ease(c.phase("copper", 0.05, 0.22)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.1, 0.4))

    # ---- scene A: chromium — Aufbau guess, the hop, exchange pairs
    if A > 0.01:
        hs, xs = c.beat("hook")["start"], c.beat("exchange")["start"]
        drift = max(0.0, min(1.0, (t - hs) / (xs - hs)))
        z = P.ease_io(c.phase("exchange", 0.0, 0.35))
        dax = c.area(-0.15, lerp(-0.05, 0.62, z), lerp(5.6 - 0.25 * drift, 4.6, z))
        # Aufbau filling: 4s first, then four ↑ in 3d
        app = [ease(c.phase("hook", 0.12 + 0.07 * k, 0.2 + 0.07 * k)) for k in range(4)] + [0.0]
        app += [ease(c.phase("hook", 0.02, 0.08)), ease(c.phase("hook", 0.06, 0.12))]
        f = ease(c.phase("hop", 0.08, 0.55)) if c.at("hop") else 0.0
        hl = ease(c.phase("hop", 0.6, 0.8)) if c.at("hop") and not c.at("exchange") else 0.0
        counting = c.at("count")
        ghost5 = 1.0
        if counting:
            ghost5 = 0.25 + 0.75 * ease(c.phase("count", 0.45, 0.55))
        # exchange: electrons in boxes 0 and 1 swap places (twice)
        sw = 0.0
        if c.at("exchange") and not counting:
            u = c.phase("exchange", 0.3, 0.95) * 2
            sw = 0.5 - 0.5 * math.cos(math.pi * u)
        if sw > 0.001:
            app[0] = app[1] = 0.0
        if f >= 0.999:
            # the hopped electron sits in box 4; draw it as a normal 3d electron so it can be ghosted while counting
            config(dax, c, A, 4, 0, 1, (4, -1), 1.0, True, hl, d_appear=app[:4] + [0, app[5], 0.0],
                   s_alpha=1 - z, lab_a=1 - z)
            electron(dax, bx(4) - SO, Y3D, 1, A * ghost5)
        else:
            config(dax, c, A, 4, 0, 1, (4, -1), f, True, hl, d_appear=app, s_alpha=1 - z, lab_a=1 - z)
        if sw > 0.001:
            xa, xb = bx(0) - SO, bx(1) - SO
            electron(dax, lerp(xa, xb, sw), Y3D + 0.55 * math.sin(math.pi * sw), 1, A)
            electron(dax, lerp(xb, xa, sw), Y3D - 0.55 * math.sin(math.pi * sw), 1, A)
            burst = math.sin(math.pi * sw) ** 2
            for k in range(5):
                dax.add_patch(Ellipse(((xa + xb) / 2, Y3D), 0.25 + 0.22 * k * burst, 0.25 + 0.22 * k * burst,
                                      color=GREEN, alpha=A * 0.09 * burst, lw=0, zorder=5))
        # energy axis (close beat)
        ea = A * ease(c.phase("close", 0.05, 0.3)) * (1 - z)
        if ea > 0.01:
            dax.annotate("", xy=(-2.55, 1.35), xytext=(-2.55, -1.45),
                         arrowprops=dict(arrowstyle="-|>,head_length=0.8,head_width=0.4", color=LTGREY, lw=3,
                                         alpha=ea), zorder=5)
            P.label(dax, -2.55, 1.62, "Energy", LTGREY, 21, ea)
            for y in (Y3D, Y4S):
                dax.plot([-2.5, X0 if y == Y3D else X4S - BW / 2], [y, y], color=LTGREY, lw=1.6, ls=(0, (4, 4)),
                         alpha=ea * 0.7, zorder=4)
            ga = A * ease(c.phase("close", 0.3, 0.55)) * (1 - z)
            dax.annotate("", xy=(-2.15, Y3D - 0.04), xytext=(-2.15, Y4S + 0.04),
                         arrowprops=dict(arrowstyle="<|-|>,head_length=0.5,head_width=0.3", color=GOLD, lw=3,
                                         alpha=ga), zorder=7)
        # labels
        if c.at("hook") and not c.at("close"):
            P.label(dax, 0.0, 1.62, "Aufbau:  Cr = [Ar] 3d⁴ 4s²", WHITE, 30,
                    A * ease(c.phase("hook", 0.08, 0.25)) * (1 - ease(c.phase("hook", 0.55, 0.62))))
            ra = A * ease(c.phase("hook", 0.62, 0.75))
            P.label(dax, 0.0, 1.62, "Real:  Cr = [Ar] 3d⁵ 4s¹", PINK, 32, ra, glow_col=PINK)
            P.label(dax, bx(4), Y3D, "?", PINK, 44 + 4 * math.sin(t * 6), ra)
            P.label(dax, 0.15, -1.8, "Z = 24", LTGREY, 24, A * ease(c.phase("hook", 0.1, 0.3)))
        if c.at("close") and not c.at("hop"):
            P.label(dax, bx(4), Y3D, "?", PINK, 40, A * (1 - ease(c.phase("close", 0.0, 0.2))))
            P.label(dax, 0.15, 1.62, "Cr (Z = 24)", WHITE, 30, A)
            P.label(dax, 0.25, -1.8, "3d ≈ 4s :  very close in energy", GOLD, 28,
                    A * ease(c.phase("close", 0.45, 0.7)), glow_col=GOLD)
        if c.at("hop") and not c.at("exchange"):
            P.label(dax, 0.15, 1.62, "Cr = [Ar] 3d⁵ 4s¹", GOLD, 32, A * ease(c.phase("hop", 0.5, 0.7)), glow_col=GOLD)
            P.label(dax, 0.25, -1.8, "half-filled: 1 e⁻ in each d orbital", GOLD, 27,
                    A * ease(c.phase("hop", 0.65, 0.85)), glow_col=GOLD)
            P.label(dax, -1.05, -0.35, "1 e⁻ moves up", E_COL, 22,
                    A * ease(c.phase("hop", 0.05, 0.2)) * (1 - ease(c.phase("hop", 0.6, 0.7))))
        if c.at("exchange") and not counting:
            xa = ease(c.phase("exchange", 0.15, 0.35)) * A
            P.label(dax, -0.15, 2.0, "same spin → can SWAP places", WHITE, 28, xa)
            P.label(dax, -0.15, -0.55, "energy released =", GREEN, 28, ease(c.phase("exchange", 0.45, 0.65)) * A)
            P.label(dax, -0.15, -0.98, "EXCHANGE ENERGY", GREEN, 34, ease(c.phase("exchange", 0.5, 0.7)) * A,
                    glow_col=GREEN)
        if counting:
            ytop = Y3D + BH / 2 + 0.04
            pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
            for n, (i, j) in enumerate(pairs):
                pr = ease(c.phase("count", 0.04 + 0.05 * n, 0.1 + 0.05 * n))
                arc(dax, bx(i) - SO, bx(j) - SO, ytop, 0.18 + 0.2 * (j - i), A, CYAN, prog=pr)
            for n, i in enumerate(range(4)):
                pr = ease(c.phase("count", 0.52 + 0.06 * n, 0.6 + 0.06 * n))
                arc(dax, bx(i) - SO, bx(4) - SO, ytop, 0.18 + 0.2 * (4 - i), A, GOLD, prog=pr, lw=4)
            c1 = ease(c.phase("count", 0.2, 0.32)) * A
            c2 = ease(c.phase("count", 0.7, 0.82)) * A
            P.label(dax, -0.15, -0.5, f"d⁴ :  {N_D4} exchange pairs", CYAN, 30, c1 * (1 - c2))
            P.label(dax, -0.15, -0.5, f"d⁵ :  {N_D5} exchange pairs", GOLD, 33, c2, glow_col=GOLD)
            P.label(dax, -0.15, -0.95, "more exchange → more stable", WHITE, 24,
                    ease(c.phase("count", 0.82, 0.95)) * A)

    # ---- scene S: five d orbitals, one electron each → a spherical (symmetrical) cloud
    if S > 0.01:
        m = P.ease_io(c.phase("symm", 0.3, 0.7))
        gs = ease(c.phase("symm", 0.62, 0.85))
        d_orbitals3d(c, S, m, gs, -62 + 14 * (t - c.beat("symm")["start"]))
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.9, "5 d orbitals · 1 e⁻ each", WHITE, 30, S * ease(c.phase("symm", 0.08, 0.25)) * (1 - ease(c.phase("symm", 0.3, 0.45))))
        P.label(dax, 0, -1.85, "evenly spread = SYMMETRICAL", GOLD, 30, S * gs, glow_col=GOLD)

    # ---- scene Cu: copper — 3d⁹ 4s² → 3d¹⁰ 4s¹
    if Cu > 0.01:
        cs = c.beat("copper")["start"]
        dax = c.area(-0.05, -0.05, 5.5 - 0.06 * (t - cs))
        f = ease(c.phase("copper", 0.35, 0.65))
        hl = ease(c.phase("copper", 0.68, 0.85))
        config(dax, c, Cu, 5, 4, 1, (4, 1), f, False, hl)
        ta = Cu * (1 - ease(c.phase("copper", 0.45, 0.55)))
        P.label(dax, 0.15, 1.62, "Cu (Z = 29):  3d⁹ 4s² ?", WHITE, 30, ta)
        P.label(dax, 0.15, 1.62, "Cu = [Ar] 3d¹⁰ 4s¹", GOLD, 32, Cu * ease(c.phase("copper", 0.55, 0.7)), glow_col=GOLD)
        P.label(dax, 0.25, -1.8, "FULLY filled d¹⁰", GOLD, 32, Cu * hl, glow_col=GOLD)

    # ---- scene D: the rule
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        w, h = 0.56, 0.62
        for r, (name, ups, downs, tag, col) in enumerate((("Cr", 5, 0, "half-filled", CYAN),
                                                           ("Cu", 5, 5, "fully filled", PINK))):
            y = 1.35 - 1.25 * r
            ra = ease(c.phase("math", 0.1 + 0.15 * r, 0.3 + 0.15 * r))
            P.label(dax, -2.25, y, name, WHITE, 34, ra)
            for k in range(5):
                xk = -1.45 + (k + 0.5) * w
                obox(dax, xk, y, ra, D_COL, hl=1.0, w=w, h=h)
                if k < ups:
                    electron(dax, xk - 0.12, y, 1, ra, s=0.75)
                if k < downs:
                    electron(dax, xk + 0.12, y, -1, ra, s=0.75)
            P.label(dax, 2.1, y, tag, col, 26, ra, glow_col=col)
        P.label(dax, 0, -1.25, "= EXTRA STABLE", GOLD, 42, ease(c.phase("math", 0.45, 0.7)), glow_col=GOLD)

    c.steps([("Cr: 3d⁵ 4s¹   ·   Cu: 3d¹⁰ 4s¹", 0.0, WHITE),
             ("d⁵ and d¹⁰ = extra stable", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "Cr, Cu आउफ़बाउ क्यों तोड़ते?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("आउफ़बाउ से क्रोमियम थ्री डी फ़ोर होना चाहिए, पर असल में थ्री डी फ़ाइव है। क्यों?",
                     "आउफ़बाउ: Cr = [Ar] 3d⁴ 4s²   असल में: [Ar] 3d⁵ 4s¹  क्यों?"),
        "close":    ("थ्री डी और फ़ोर एस की ऊर्जा लगभग बराबर है, इसलिए इलेक्ट्रॉन आसानी से खिसकता है।",
                     "3d और 4s की ऊर्जा बहुत पास → एक e⁻ आसानी से खिसकता है"),
        "hop":      ("फ़ोर एस का एक इलेक्ट्रॉन ऊपर जाता है। अब हर डी कक्षक में एक इलेक्ट्रॉन है।",
                     "4s का एक e⁻ 3d में → 3d⁵: हर d कक्षक में एक e⁻ (अर्धपूरित)"),
        "exchange": ("समान चक्रण वाले इलेक्ट्रॉन आपस में जगह बदल सकते हैं, इससे विनिमय ऊर्जा मुक्त होती है।",
                     "समान चक्रण वाले e⁻ जगह बदलते हैं → विनिमय ऊर्जा मुक्त"),
        "count":    ("चार इलेक्ट्रॉन से छह विनिमय, पाँच से दस। जितना ज़्यादा विनिमय, उतना ज़्यादा स्थायित्व।",
                     "विनिमय युग्म:  d⁴ → ⁴C₂ = 6,   d⁵ → ⁵C₂ = 10  → ज़्यादा स्थायी"),
        "symm":     ("अर्धपूरित डी उपकोश पूरी तरह सममित भी होता है, इसलिए और भी स्थायी।",
                     "अर्धपूरित d⁵ → e⁻ समान रूप से फैले → सममित → कम ऊर्जा"),
        "copper":   ("कॉपर में भी यही होता है। थ्री डी नाइन, थ्री डी टेन बन जाता है। पूर्णपूरित।",
                     "Cu: [Ar] 3d⁹ 4s² ✗  →  [Ar] 3d¹⁰ 4s¹ ✓  (पूर्णपूरित d)"),
        "math":     ("अर्धपूरित और पूर्णपूरित उपकोश अतिरिक्त स्थायी होते हैं।",
                     "अर्धपूरित d⁵ और पूर्णपूरित d¹⁰ = अतिरिक्त स्थायी"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""⚛️ JEE WHY? (हिंदी) — क्रोमियम और कॉपर आउफ़बाउ क्रम का पालन क्यों नहीं करते?

📋 आउफ़बाउ के अनुसार: Cr = [Ar] 3d⁴ 4s² · Cu = [Ar] 3d⁹ 4s²
✅ वास्तविक: Cr = [Ar] 3d⁵ 4s¹ · Cu = [Ar] 3d¹⁰ 4s¹

⚖️ 3d और 4s की ऊर्जा बहुत पास है → एक इलेक्ट्रॉन आसानी से खिसक जाता है
🔄 उपकोश में समान चक्रण वाले इलेक्ट्रॉन जगह बदलते हैं → विनिमय ऊर्जा मुक्त होती है
🔢 विनिमय युग्म: d⁴ → ⁴C₂ = {N_D4} · d⁵ → ⁵C₂ = {N_D5} → ज़्यादा विनिमय, ज़्यादा स्थायित्व
🌐 अर्धपूरित और पूर्णपूरित उपकोश पूरी तरह सममित भी होते हैं

➡️ अर्धपूरित (d⁵) और पूर्णपूरित (d¹⁰) उपकोश अतिरिक्त स्थायी होते हैं।

परमाणु की संरचना — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #AtomicStructure #Chemistry #JEE2027""",
}
