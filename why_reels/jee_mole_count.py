"""JEE WHY? — Why is the mole concept more useful than just using grams?  (Some Basic Concepts of Chemistry · Mole Concept)"""
import math

import numpy as np
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 188
TITLE = "Why count in MOLES, not grams?"
TAGS = "JEE Chemistry · Mole Concept"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",   "One gram of hydrogen balances one gram of oxygen. So why count in moles?",
               "1 g H₂ balances 1 g O₂. So why do chemists count in MOLES, not grams?", 4.6),
    ("equal",  "Same mass, but hydrogen has sixteen times more molecules.",
               "Same mass, NOT same count: 1 g H₂ has ~16× more molecules than 1 g O₂", 4.0),
    ("react",  "And molecules react by number: two hydrogen to one oxygen.",
               "Atoms react by NUMBER:  2 H₂ + O₂ → 2 H₂O   (2 : 1 by count)", 4.2),
    ("waste",  "Mix a gram of each, and most of the hydrogen is left over.",
               "1 g + 1 g → O₂ runs out first; ~87% of the H₂ is left over", 4.6),
    ("mole",   "So we count in moles: six point zero two two times ten to the twenty three.",
               "1 mole = 6.022 × 10²³ particles — a chemist's 'dozen'", 4.4),
    ("weigh",  "One mole weighs its molar mass: two grams of hydrogen, thirty two of oxygen.",
               "1 mol weighs its molar mass:  H₂ = 2 g,  O₂ = 32 g — SAME count!", 5.0),
    ("ratio",  "So four grams of hydrogen burns exactly thirty two grams of oxygen.",
               "4 g H₂ (2 mol) + 32 g O₂ (1 mol) → perfect 2 : 1, nothing left over", 4.4),
    ("math",   "Moles are mass over molar mass. Weigh in grams, think in moles.",
               "n = m / M  →  weigh in grams, react in moles", 3.6),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """⚖️ JEE WHY? — Why do chemists count in MOLES instead of just using grams?

1 g H₂ and 1 g O₂ weigh the same… but 1 g H₂ has ~16× more molecules!
(1 g H₂ ≈ 3.0 × 10²³ molecules · 1 g O₂ ≈ 1.9 × 10²² molecules)

⚛️ Atoms react by NUMBER: 2 H₂ + O₂ → 2 H₂O (2 : 1 by count)
❌ Mix 1 g + 1 g → O₂ runs out, ~87% of the H₂ is left over

🔢 1 mole = 6.022 × 10²³ particles, and it weighs its molar mass in grams
H₂ = 2 g · O₂ = 32 g → same count of molecules
✅ 4 g H₂ (2 mol) + 32 g O₂ (1 mol) → 36 g H₂O, nothing wasted

📐 n = m / M — weigh in grams, react in moles.

Mole Concept (Some Basic Concepts of Chemistry) — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #MoleConcept #Stoichiometry #Chemistry #JEE2027"""

# ---------------------------------------------------------------- numbers (computed, not typed)
NA = 6.02214e23
M_H2, M_O2 = 2.016, 31.998
RATIO_1G = M_O2 / M_H2                                  # ≈ 15.9 → "~16×" more H₂ molecules in 1 g
N1_H2, N1_O2 = NA / M_H2, NA / M_O2                    # ≈ 3.0e23, 1.9e22
LEFT_FRAC = 1 - 2 * (1 / M_O2) / (1 / M_H2)            # ≈ 0.874 of the H₂ unused when 1 g + 1 g
assert round(RATIO_1G) == 16 and round(LEFT_FRAC * 100) == 87

H_COL, O_COL, METAL = "#eef3fb", "#ff4d5e", "#d9b45a"
RH, RO = 0.085, 0.19                                    # 2.5D atom radii (pans / flask)
BIG = [0.0, 0.235, 1.0, 0.585]                          # taller drawing box (bottom steps only in "math")


def sci(x):
    e = int(math.floor(math.log10(x)))
    sup = str(e).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
    return f"{x / 10 ** e:.1f} × 10{sup}"


# ---------------------------------------------------------------- 2.5D molecules
def h2(dax, x, y, a, s=1.0, col=H_COL, z=8):
    r = RH * s
    P.sphere(dax, x - r * 0.8, y, r, col, alpha=a, zorder=z)
    P.sphere(dax, x + r * 0.8, y, r, col, alpha=a, zorder=z + 0.01)


def o2(dax, x, y, a, s=1.0, z=8):
    r = RO * s
    P.sphere(dax, x - r * 0.8, y, r, O_COL, alpha=a, zorder=z)
    P.sphere(dax, x + r * 0.8, y, r, O_COL, alpha=a, zorder=z + 0.01)


def pile_h2(n, cx, base, width=1.25):
    """Positions for n H₂ molecules stacked as a heap on a pan."""
    rows = {16: [5, 4, 4, 2, 1], 4: [3, 1], 8: [4, 3, 1]}.get(n, [n])
    pts, row, left = [], 0, n
    while left > 0:
        k = min(left, rows[min(row, len(rows) - 1)])
        xs = np.linspace(-(k - 1) / 2, (k - 1) / 2, k) * RH * 3.7 * (width / 1.25)
        for x in xs:
            pts.append((cx + x, base + RH + row * RH * 1.75))
        left -= k; row += 1
    return pts


def pile_o2(n, cx, base, sc=1.0):
    pts, row, left = [], 0, n
    rows = {4: [3, 1], 1: [1]}.get(n, [n])
    while left > 0:
        k = min(left, rows[min(row, len(rows) - 1)])
        xs = np.linspace(-(k - 1) / 2, (k - 1) / 2, k) * RO * sc * 3.7
        for x in xs:
            pts.append((cx + x, base + RO * sc + row * RO * sc * 1.75))
        left -= k; row += 1
    return pts


# ---------------------------------------------------------------- the balance
def balance(dax, a, tilt, left, right, lab_l, lab_r, col_l=WHITE, col_r=WHITE):
    """Beam balance. tilt > 0 → right pan lower. left/right(px, py): draw the pan contents."""
    if a <= 0.01:
        return
    py0, L, drop = 1.25, 1.95, 1.55
    P.shadow(dax, 0, -1.98, 3.4, 0.28, alpha=0.5 * a)
    dax.add_patch(FancyBboxPatch((-0.55, -2.0), 1.1, 0.16, boxstyle="round,pad=0,rounding_size=0.05",
                                 facecolor="#3a4766", edgecolor=METAL, lw=2, alpha=a, zorder=4))
    dax.plot([0, 0], [-1.85, py0], color=METAL, lw=7, alpha=a, zorder=4, solid_capstyle="round")
    ends = []
    for s in (-1, 1):
        ex, ey = s * L * math.cos(tilt), py0 + s * (-L * math.sin(tilt))
        ends.append((ex, ey))
    ln = dax.plot([ends[0][0], ends[1][0]], [ends[0][1], ends[1][1]], color=METAL, lw=8, alpha=a, zorder=5,
                  solid_capstyle="round")[0]
    P.glow(ln, METAL, widths=(14, 7), alpha=0.18 * a)
    P.sphere(dax, 0, py0, 0.13, METAL, alpha=a, zorder=6)
    # pointer + little scale
    dax.plot([0, 0.5 * math.sin(tilt)], [py0, py0 + 0.5 * math.cos(tilt)], color=GOLD, lw=3, alpha=a, zorder=5)
    th = np.linspace(-0.35, 0.35, 30)
    dax.plot(0.55 * np.sin(th), py0 + 0.55 * np.cos(th), color=LTGREY, lw=2, alpha=0.6 * a, zorder=5)
    for (ex, ey), fn, lab, col in ((ends[0], left, lab_l, col_l), (ends[1], right, lab_r, col_r)):
        pyp = ey - drop
        for dx in (-0.62, 0.62):
            dax.plot([ex, ex + dx], [ey, pyp + 0.02], color=LTGREY, lw=1.6, alpha=0.75 * a, zorder=5)
        dax.add_patch(Polygon([(ex - 0.78, pyp + 0.03), (ex + 0.78, pyp + 0.03), (ex + 0.55, pyp - 0.16),
                               (ex - 0.55, pyp - 0.16)], closed=True, facecolor="#8a96b3", edgecolor=METAL, lw=2,
                              alpha=a, zorder=7))
        dax.add_patch(Ellipse((ex, pyp + 0.03), 1.56, 0.12, facecolor="#c4cde0", edgecolor="none", alpha=a * 0.9,
                              zorder=7.1))
        fn(ex, pyp + 0.06)
        P.label(dax, ex, pyp - 0.48, lab, col, 26, a)


# ---------------------------------------------------------------- 3D: 2 H₂ + O₂ → 2 H₂O
def _view(elev, azim):
    e, z = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(z), math.cos(e) * math.sin(z), math.sin(e)])


def _water(cx, cz, up):
    hb = math.radians(104.5 / 2)
    o = np.array([cx, 0.0, cz])
    return o, [o + 0.44 * np.array([s * math.sin(hb), 0.0, -up * math.cos(hb)]) for s in (-1, 1)]


def reaction3d(c, a, p, azim):
    elev = 12
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.45, box=BIG)
    vv = _view(elev, azim)
    # reactants (left) — 2 H₂ and 1 O₂
    hs0 = [np.array([-1.18, 0.15, 0.85]), np.array([-0.78, 0.15, 0.85]),
           np.array([-1.18, -0.15, -0.85]), np.array([-0.78, -0.15, -0.85])]
    os0 = [np.array([-1.27, 0.0, 0.0]), np.array([-0.69, 0.0, 0.0])]
    # products (right) — 2 H₂O
    o1, h1 = _water(0.95, 0.62, 1)
    o2_, h2_ = _water(0.95, -0.55, 1)
    hs1, os1 = h1 + h2_, [o1, o2_]
    q = P.ease_io(p)
    atoms = []
    for k in range(4):
        pos = hs0[k] + (hs1[k] - hs0[k]) * q + np.array([0, 0.35 * math.sin(math.pi * q), 0])
        atoms.append((pos, 0.2, H_COL))
    for k in range(2):
        pos = os0[k] + (os1[k] - os0[k]) * q + np.array([0, -0.3 * math.sin(math.pi * q), 0])
        atoms.append((pos, 0.31, O_COL))
    # bonds that exist at this moment
    bonds = []
    if q < 0.5:
        bonds += [(0, 1), (2, 3), (4, 5)]
    else:
        bonds += [(0, 4), (1, 4), (2, 5), (3, 5)]
    ba = a * abs(q - 0.5) * 2
    for i, j in bonds:
        pi, pj = atoms[i][0], atoms[j][0]
        a3.plot([pi[0], pj[0]], [pi[1], pj[1]], [pi[2], pj[2]], color="#c9d3e6", lw=7, alpha=ba,
                solid_capstyle="round", zorder=10 + ((pi + pj) / 2) @ vv * 5)
    for pos, r, col in sorted(atoms, key=lambda x: x[0] @ vv):
        P.ball3d(a3, *pos, r, col, alpha=a, zorder=20 + pos @ vv * 5)
    return a3


# ---------------------------------------------------------------- flask scene (1 g + 1 g)
def waste_scene(dax, a, p, t):
    """16 H₂ + 1 O₂ (the 1 g : 1 g count ratio). 2 H₂ + O₂ → 2 H₂O; 14 H₂ stay unused."""
    grid = [(-2.3 + (k % 4) * 0.58, 1.25 - (k // 4) * 0.58) for k in range(16)]
    react = (3, 7)                                       # the two H₂ nearest the O₂
    ox, oy = 0.35, 0.3
    q = P.ease_io(p)
    # product spots
    prod = [(1.75, 0.75), (1.75, -0.3)]
    hb = math.radians(104.5 / 2)
    dim = 1 - 0.55 * ease((p - 0.75) / 0.25) if p > 0.75 else 1.0
    for k, (x, y) in enumerate(grid):
        if k in react:
            continue
        wob = 0.03 * math.sin(t * 2.3 + k)
        h2(dax, x, y + wob, a * dim, s=1.25, col=H_COL)
    for n, k in enumerate(react):
        x0, y0 = grid[k]
        px, py = prod[n]
        for side in (-1, 1):
            hx0, hy0 = x0 + side * RH * 1.0, y0
            hx1, hy1 = px + side * 0.33 * math.sin(hb), py - 0.33 * math.cos(hb)
            P.sphere(dax, lerp(hx0, hx1, q), lerp(hy0, hy1, q), RH * (1.25 + 0.1 * q), H_COL, alpha=a, zorder=9)
    for side, (px, py) in zip((-1, 1), prod):
        sx, sy = ox + side * RO * 0.8, oy
        P.sphere(dax, lerp(sx, px, q), lerp(sy, py, q), RO, O_COL, alpha=a, zorder=8.5)
    if p > 0.6:
        wa = ease((p - 0.6) / 0.2) * a
        P.label(dax, 1.75, -1.0, "2 H₂O", CYAN, 26, wa)
    if p > 0.75:
        la = ease((p - 0.75) / 0.2) * a
        dax.add_patch(FancyBboxPatch((-2.65, -0.8), 2.32, 2.4, boxstyle="round,pad=0,rounding_size=0.12",
                                     facecolor="none", edgecolor=PINK, lw=2.5, ls=(0, (5, 4)), alpha=la, zorder=6))
        P.label(dax, -1.5, -1.25, f"14 of 16 H₂ left over", PINK, 25, la, glow_col=PINK)
        P.label(dax, -1.5, -1.8, f"≈ {LEFT_FRAC * 100:.0f}% wasted", PINK, 28, la)
    if p < 0.35:
        P.label(dax, 0.35, -0.35, "1 O₂", O_COL, 24, a * (1 - ease((p - 0.2) / 0.15)))
        P.label(dax, -1.43, -1.25, "16 H₂", WHITE, 24, a * (1 - ease((p - 0.2) / 0.15)))


# ---------------------------------------------------------------- draw
def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("react", 0.0, 0.15)))          # 1 g vs 1 g balance
    B = ease(c.phase("react", 0.05, 0.25)) * (1 - ease(c.phase("waste", 0.0, 0.15)))       # 3D reaction
    Cw = ease(c.phase("waste", 0.05, 0.22)) * (1 - ease(c.phase("mole", 0.0, 0.15)))       # 1 g + 1 g flask
    Mo = ease(c.phase("mole", 0.08, 0.3)) * (1 - ease(c.phase("weigh", 0.0, 0.15)))        # 1 mol = N_A
    Wb = ease(c.phase("weigh", 0.08, 0.28)) * (1 - ease(c.phase("math", 0.0, 0.2)))        # mole balance
    D = ease(c.phase("math", 0.1, 0.35))

    # ---- scene A: 1 g H₂ vs 1 g O₂ — balanced, but 16 : 1 molecules
    if A > 0.01:
        zoom = 6.2 - 0.3 * P.ease_io(c.phase("hook", 0.0, 1.0)) + 0.3 * P.ease_io(c.phase("equal", 0.0, 1.0))
        dax = c.area(0.0, -0.35, zoom, box=BIG)
        settle = 0.06 * math.exp(-3 * max(0.0, t - c.beat("hook")["start"])) * math.cos(6 * t)
        hp = pile_h2(16, 0, 0)
        op = pile_o2(1, 0, 0)
        eq = ease(c.phase("equal", 0.05, 0.3))
        balance(dax, A, settle,
                lambda x, y: [h2(dax, x + px, y + py, A, z=8 + 0.01 * i) for i, (px, py) in enumerate(hp)],
                lambda x, y: [o2(dax, x + px, y + py, A) for px, py in op],
                "1 g H₂", "1 g O₂")
        if c.at("equal"):
            P.label(dax, -1.95, 1.95, "16 molecules", GOLD, 26, A * eq, glow_col=GOLD)
            P.label(dax, 1.95, 1.95, "1 molecule", GOLD, 26, A * ease(c.phase("equal", 0.2, 0.45)), glow_col=GOLD)
            P.label(dax, -1.95, -1.3, f"≈ {sci(N1_H2)}", WHITE, 22, A * ease(c.phase("equal", 0.45, 0.7)))
            P.label(dax, 1.95, -1.3, f"≈ {sci(N1_O2)}", WHITE, 22, A * ease(c.phase("equal", 0.5, 0.75)))
        elif c.at("hook"):
            P.label(dax, 0, -2.6, "equal mass…", WHITE, 28, A * ease(c.phase("hook", 0.25, 0.5)))

    # ---- scene B: real 3D — 2 H₂ + O₂ → 2 H₂O (atoms rearrange, slow orbit)
    if B > 0.01:
        p = c.phase("react", 0.3, 0.8)
        reaction3d(c, B, p, azim=-100 + 9 * (t - c.beat("react")["start"]))
        dax = c.area(0.0, 0.0, 6.0, box=BIG)
        P.label(dax, -1.95, 2.55, "2 H₂  +  1 O₂", WHITE, 28, B * (1 - ease(c.phase("react", 0.55, 0.75)) * 0.4))
        P.label(dax, 0.15, 0.0, "→", GOLD, 44, B * ease(c.phase("react", 0.2, 0.35)), glow_col=GOLD)
        P.label(dax, 1.9, 2.55, "2 H₂O", CYAN, 28, B * ease(c.phase("react", 0.7, 0.9)), glow_col=CYAN)
        P.label(dax, 0, -2.6, "2 : 1  by COUNT, not by mass", GOLD, 27, B * ease(c.phase("react", 0.15, 0.35)),
                glow_col=GOLD)

    # ---- scene C: 1 g + 1 g → most of the hydrogen is wasted
    if Cw > 0.01:
        dax = c.area(0.0, -0.25, 6.0, box=BIG)
        waste_scene(dax, Cw, c.phase("waste", 0.25, 0.75), t)
        P.label(dax, 0, 2.3, "1 g H₂  +  1 g O₂", WHITE, 27, Cw * (1 - 0.3 * ease(c.phase("waste", 0.7, 0.9))))

    # ---- scene D: 1 mole = 6.022 × 10²³ — counting by the dozen, but huge
    if Mo > 0.01:
        dax = c.area(0.0, -0.3, 6.0, box=BIG)
        k = ease(c.phase("mole", 0.1, 0.55))
        rng = np.random.default_rng(3)
        n = int(12 + 60 * k)
        pts = rng.random((72, 2)) * [5.2, 2.2] - [2.6, 0.2]
        for i in range(n):
            x, y = pts[i]
            P.sphere(dax, x, y + 0.04 * math.sin(t * 2 + i), 0.09, [H_COL, O_COL, CYAN, PURPLE][i % 4],
                     alpha=Mo * 0.85, zorder=6)
        card = FancyBboxPatch((-2.35, -1.75), 4.7, 1.25, boxstyle="round,pad=0,rounding_size=0.15",
                              facecolor="#0e1a33", edgecolor=GOLD, lw=2.2, alpha=0.9 * Mo, zorder=9)
        dax.add_patch(card)
        P.label(dax, 0, -0.88, "1 mole  =", WHITE, 28, Mo, zorder=13)
        P.label(dax, 0, -1.4, "6.022 × 10²³ particles", GOLD, 34, Mo * ease(c.phase("mole", 0.3, 0.55)),
                glow_col=GOLD, zorder=13)
        P.label(dax, 0, -2.08, "like 1 dozen = 12", LTGREY, 21, Mo * ease(c.phase("mole", 0.6, 0.8)), zorder=13)

    # ---- scene E: the balance again — 1 mol each (same count), then 4 g : 32 g = 2 : 1
    if Wb > 0.01:
        dax = c.area(0.0, -0.35, 6.2 - 0.25 * P.ease_io(c.phase("ratio", 0.0, 1.0)), box=BIG)
        r2 = ease(c.phase("ratio", 0.1, 0.35))
        tilt = math.radians(10) * ease(c.phase("weigh", 0.15, 0.45))
        nh = 4 + int(round(4 * r2))
        hp = pile_h2(nh, 0, 0, width=1.2)
        op = pile_o2(4, 0, 0, sc=0.62)
        balance(dax, Wb, tilt,
                lambda x, y: [h2(dax, x + px, y + py, Wb, s=1.25, z=8 + 0.01 * i) for i, (px, py) in enumerate(hp)],
                lambda x, y: [o2(dax, x + px, y + py, Wb, s=0.62, z=8 + 0.01 * i) for i, (px, py) in enumerate(op)],
                "4 g H₂" if r2 > 0.5 else "2 g H₂", "32 g O₂",
                GOLD if r2 > 0.5 else WHITE, WHITE)
        L = 1.95
        yl, yr = 1.25 + L * math.sin(tilt) + 0.0, 1.25 - L * math.sin(tilt)
        if not c.at("ratio"):
            P.label(dax, -1.95, 1.98, "1 mol", GREEN, 28, Wb * ease(c.phase("weigh", 0.35, 0.55)), glow_col=GREEN)
            P.label(dax, 1.95, 1.98, "1 mol", GREEN, 28, Wb * ease(c.phase("weigh", 0.4, 0.6)), glow_col=GREEN)
            P.label(dax, 0, -2.6, "same number of molecules", GOLD, 25, Wb * ease(c.phase("weigh", 0.6, 0.8)))
        else:
            P.label(dax, -1.95, 1.98, "2 mol", GREEN, 28, Wb * r2, glow_col=GREEN)
            P.label(dax, 1.95, 1.98, "1 mol", GREEN, 28, Wb, glow_col=GREEN)
            P.label(dax, 0, -2.6, "2 : 1  →  nothing left over ✓", GOLD, 26, Wb * ease(c.phase("ratio", 0.45, 0.7)),
                    glow_col=GOLD)

    # ---- scene F: the rule
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.0, "weigh in GRAMS", WHITE, 40, D)
        P.label(dax, 0, 0.05, "↓  ÷ molar mass", LTGREY, 28, ease(c.phase("math", 0.2, 0.45)))
        P.label(dax, 0, -0.95, "react in MOLES", GOLD, 44, ease(c.phase("math", 0.3, 0.55)), glow_col=GOLD)

    c.steps([("n = m / M", 0.0, WHITE),
             ("mole ratio = equation ratio", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "ग्राम नहीं, मोल में गिनती क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":   ("एक ग्राम हाइड्रोजन और एक ग्राम ऑक्सीजन तराज़ू पर बराबर हैं। फिर मोल में क्यों गिनते हैं?",
                   "1 g H₂ = 1 g O₂ तराज़ू पर बराबर। फिर गिनती मोल में क्यों?"),
        "equal":  ("द्रव्यमान बराबर है, पर हाइड्रोजन में सोलह गुना ज़्यादा अणु हैं।",
                   "द्रव्यमान बराबर, संख्या नहीं: 1 g H₂ में ~16 गुना ज़्यादा अणु"),
        "react":  ("और अभिक्रिया संख्या से होती है: हाइड्रोजन के दो अणु, ऑक्सीजन का एक अणु।",
                   "अभिक्रिया संख्या से:  2 H₂ + O₂ → 2 H₂O  (संख्या में 2 : 1)"),
        "waste":  ("एक-एक ग्राम मिलाओ, तो ज़्यादातर हाइड्रोजन बची रह जाती है।",
                   "1 g + 1 g → O₂ पहले ख़त्म; ~87% H₂ बच जाती है"),
        "mole":   ("इसलिए हम मोल में गिनते हैं: छह दशमलव शून्य दो दो गुणा दस की घात तेईस कण।",
                   "1 मोल = 6.022 × 10²³ कण — रसायन का 'दर्जन'"),
        "weigh":  ("एक मोल का द्रव्यमान उसका मोलर द्रव्यमान है: हाइड्रोजन दो ग्राम, ऑक्सीजन बत्तीस ग्राम।",
                   "1 मोल = मोलर द्रव्यमान:  H₂ = 2 g,  O₂ = 32 g — संख्या समान!"),
        "ratio":  ("तो चार ग्राम हाइड्रोजन ठीक बत्तीस ग्राम ऑक्सीजन के साथ पूरी जलती है।",
                   "4 g H₂ (2 मोल) + 32 g O₂ (1 मोल) → पूरा 2 : 1, कुछ नहीं बचता"),
        "math":   ("मोल बराबर द्रव्यमान बटा मोलर द्रव्यमान। तौलो ग्राम में, सोचो मोल में।",
                   "n = m / M  →  तौलो ग्राम में, अभिक्रिया मोल में"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚖️ JEE WHY? (हिंदी) — रसायनज्ञ ग्राम की जगह मोल में क्यों गिनते हैं?

1 g H₂ और 1 g O₂ का द्रव्यमान बराबर… पर 1 g H₂ में ~16 गुना ज़्यादा अणु!
(1 g H₂ ≈ 3.0 × 10²³ अणु · 1 g O₂ ≈ 1.9 × 10²² अणु)

⚛️ अभिक्रिया संख्या से होती है: 2 H₂ + O₂ → 2 H₂O (संख्या में 2 : 1)
❌ 1 g + 1 g मिलाओ → O₂ पहले ख़त्म, ~87% H₂ बच जाती है

🔢 1 मोल = 6.022 × 10²³ कण, और उसका द्रव्यमान = मोलर द्रव्यमान (ग्राम में)
H₂ = 2 g · O₂ = 32 g → अणुओं की संख्या समान
✅ 4 g H₂ (2 मोल) + 32 g O₂ (1 मोल) → 36 g H₂O, कुछ नहीं बचता

📐 n = m / M — तौलो ग्राम में, अभिक्रिया मोल में।

मोल संकल्पना (रसायन विज्ञान की कुछ मूल अवधारणाएँ) — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #MoleConcept #Chemistry #JEE2027""",
}
