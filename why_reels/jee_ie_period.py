"""JEE WHY? — Why does ionisation energy increase across a period?  (Classification of Elements · Periodicity)"""
import math

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 194
TITLE = "Why does IONISATION energy rise across a period?"
TAGS = "JEE Chemistry · Periodicity"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",   "Removing an electron: lithium, five twenty kilojoules. Fluorine, sixteen eighty one. Why?",
               "IE₁: Li 520 → F 1681 kJ/mol. Why 3× harder?", 4.6),
    ("pull",   "Each step adds a proton, but the electrons stay in the same shell.",
               "Li → F: +1 proton each step, but the SAME shell (n = 2)", 4.8),
    ("zeff",   "Same-shell electrons shield poorly, so effective nuclear charge rises and the atom shrinks.",
               "Poor shielding → Zeff ≈ 1.3 → 5.2 · radius 152 → 64 pm", 5.2),
    ("well",   "Stronger pull from closer in means a deeper energy well. Climbing out costs more.",
               "Stronger pull + closer → deeper well → more energy to remove e⁻", 5.4),
    ("graph",  "Real values climb from five twenty for lithium to two thousand eighty for neon.",
               "IE₁ (kJ/mol), Li → Ne:  520 → 2080", 5.0),
    ("dips",   "Two dips: boron's two p electron is shielded, and oxygen's paired electrons repel.",
               "Dips: B (2p e⁻ shielded by 2s) · O (paired 2p e⁻ repel)", 5.6),
    ("math",   "Same shell, stronger pull, tighter grip. Ionisation energy rises.",
               "Same shell + higher Zeff → tighter grip → IE ↑", 3.6),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """⚡ JEE WHY? — Why does ionisation energy INCREASE across a period?

Li needs 520 kJ/mol to lose its outer electron… F needs 1681 — over 3× more!

➕ Li → F: one more proton each step, but every new electron enters the SAME shell (n = 2)
🛡️ Same-shell electrons shield each other poorly → Zeff rises ≈ 1.3 (Li) → 5.2 (F)
🔵 Atom shrinks 152 → 64 pm → outer electron is closer AND pulled harder
🕳️ Deeper energy well → more energy needed to pull it out

📊 IE₁ (kJ/mol): Li 520 · Be 899 · B 801 · C 1086 · N 1402 · O 1314 · F 1681 · Ne 2080 (NCERT)
⚠️ Exam favourite — two dips:
   B < Be: boron's 2p electron is shielded by the 2s electrons
   O < N: two of oxygen's 2p electrons are paired → extra repulsion

Same shell + higher Zeff → tighter grip → IE ↑ across a period.

Classification of Elements & Periodicity — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #PeriodicTable #IonisationEnergy #Chemistry #JEE2027"""

# Period 2: symbol, Z, atomic radius / pm (NCERT Table 3.6), first ionisation enthalpy / kJ mol⁻¹ (NCERT Table 3.7)
EL = [("Li", 3, 152, 520), ("Be", 4, 111, 899), ("B", 5, 88, 801), ("C", 6, 77, 1086),
      ("N", 7, 74, 1402), ("O", 8, 66, 1314), ("F", 9, 64, 1681)]
NE_IE = 2080
IE_ALL = [e[3] for e in EL] + [NE_IE]
SYM_ALL = [e[0] for e in EL] + ["Ne"]


def zeff(z):
    """Slater's rules for a 2s/2p electron: 1s pair shields 0.85 each, other n = 2 electrons 0.35 each."""
    return z - (2 * 0.85 + (z - 3) * 0.35)


ZEFF = [zeff(e[1]) for e in EL]            # 1.30 … 5.20
RATIO = EL[-1][3] / EL[0][3]               # 3.23 → "3× harder"
NUC, CORE, VAL, SHELL = "#ff5e6c", "#2ad4ff", "#ffd23f", "#4da3ff"
R_LI = 1.30                                # 3D units for Li's 152 pm


# ---------------------------------------------------------------- 3D atom
def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def rotz(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], v[2]])


def fib_dirs(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]


DIRS = fib_dirs(7)[[3, 0, 5, 2, 6, 1, 4]]


def ring_pts(r, tilt, spin):
    th = np.linspace(0, 2 * np.pi, 160)
    p = np.c_[r * np.cos(th), r * np.sin(th) * math.cos(tilt), r * np.sin(th) * math.sin(tilt)]
    return np.array([rotz(q, spin) for q in p])


def atom3d(c, a, r_shell, z, n_val, new_a, azim, t, pull=0.0, core_glow=0.0, lim=1.55):
    elev = 16
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=lim, zoom=1.45)
    vv = view_vec(elev, azim)
    u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:16j]
    a3.plot_surface(r_shell * np.cos(u) * np.sin(v), r_shell * np.sin(u) * np.sin(v), r_shell * np.cos(v),
                    color=SHELL, alpha=0.06 * a, linewidth=0, shade=False, zorder=1)
    for tilt, spin in ((0.0, 0.0), (1.05, 0.6), (-1.05, 2.2)):
        p = ring_pts(r_shell, tilt, spin + 0.15 * t)
        d = p @ vv
        for front, al, zo in ((False, 0.22, 2), (True, 0.65, 30)):
            q = p.copy()
            q[(d > 0) != front] = np.nan
            a3.plot(q[:, 0], q[:, 1], q[:, 2], color=SHELL, lw=2.2, alpha=al * a, zorder=zo)
    items = []
    for s in (-1, 1):
        q = rotz(np.array([0.24 * s, 0, 0.06 * s]), 1.8 * t)
        items.append((q @ vv, lambda q=q: P.ball3d(a3, *q, 0.065, CORE, alpha=a, n=14, zorder=10 + q @ vv * 8)))
    for k in range(n_val):
        q = rotz(DIRS[k] * r_shell, 0.5 * t)
        al = a * (new_a if k == n_val - 1 else 1.0)
        items.append((q @ vv, lambda q=q, al=al: P.ball3d(a3, *q, 0.09, VAL, alpha=al, n=22, zorder=10 + q @ vv * 8)))
        if pull > 0.01:
            items.append((q @ vv - 0.01, lambda q=q: a3.quiver(*q, *(-0.45 * q), color=PINK, lw=2.5, alpha=a * pull,
                                                               arrow_length_ratio=0.35, zorder=10 + q @ vv * 8)))
    items.append((0.0, lambda: P.ball3d(a3, 0, 0, 0, 0.13 + 0.008 * z, NUC, alpha=a, n=20, zorder=10)))
    if core_glow > 0.01:
        items.append((-0.3, lambda: P.ball3d(a3, 0, 0, 0, 0.34, CORE, alpha=0.18 * a * core_glow, n=20, zorder=9)))
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    return a3


# ---------------------------------------------------------------- energy well
def well_curve(r, depth, r0):
    """Illustrative attraction well: E(r) = −depth·r0/√(r² + r0²) (0 far away, −depth at the nucleus)."""
    return -depth * r0 / np.sqrt(r ** 2 + r0 ** 2)


def draw_well(dax, x0, depth, r0, col, a, e_y_frac=1.0, label=None, ie=None, arrow=1.0):
    top = 1.55
    r = np.linspace(-1.25, 1.25, 200)
    y = top + well_curve(r, depth, r0)
    ln, = dax.plot(x0 + r, y, color=col, lw=4, alpha=a, zorder=6, solid_capstyle="round")
    P.glow(ln, col, widths=(14, 7), alpha=0.2 * a)
    dax.fill_between(x0 + r, y, top, color=col, alpha=0.10 * a, lw=0, zorder=5)
    ey = top - depth * 0.86                     # electron's level inside the well
    dax.plot([x0 - 0.55, x0 + 0.55], [ey, ey], color=WHITE, lw=2, ls=(0, (4, 3)), alpha=0.7 * a, zorder=6)
    P.sphere(dax, x0, ey + 0.13, 0.13, VAL, alpha=a, zorder=8)
    if arrow > 0.01:
        y1 = lerp(ey + 0.3, top + 0.02, arrow)
        dax.annotate("", xy=(x0 + 0.72, y1), xytext=(x0 + 0.72, ey),
                     arrowprops=dict(arrowstyle="-|>", color=PINK, lw=3.2, alpha=a, mutation_scale=24), zorder=9)
        if ie is not None:
            P.label(dax, x0 + 0.8, (ey + top) / 2, f"{ie}", PINK, 24, a * arrow, ha="left", glow_col=PINK)
    if label:
        P.label(dax, x0, -1.62, label, WHITE, 28, a)


def orb_boxes(dax, x, y, s2, p2, hl, a, bw=0.5):
    """Orbital boxes 2s | 2p 2p 2p with ↑ / ↓ arrows; hl = index of the box to highlight."""
    xs = [x - 1.5 * bw - 0.12, x - 0.5 * bw + 0.1, x + 0.5 * bw + 0.1, x + 1.5 * bw + 0.1]
    fills = [s2] + p2
    for k, (bx, nf) in enumerate(zip(xs, fills)):
        on = (k == hl)
        dax.add_patch(Rectangle((bx - bw / 2, y - bw / 2), bw, bw, facecolor=(PINK if on else "#0e1a33"),
                                edgecolor=PINK if on else SHELL, lw=2.4, alpha=a * (0.35 if on else 0.9), zorder=6))
        if on:
            dax.add_patch(Rectangle((bx - bw / 2, y - bw / 2), bw, bw, facecolor="none", edgecolor=PINK, lw=2.4,
                                    alpha=a, zorder=7))
        arr = {0: "", 1: "↑", 2: "↑↓"}[nf]
        if arr:
            P.label(dax, bx, y, arr, WHITE, 28, a, zorder=8)
    P.label(dax, xs[0], y - 0.45, "2s", LTGREY, 20, a)
    P.label(dax, xs[2], y - 0.45, "2p", LTGREY, 20, a)


# ---------------------------------------------------------------- frame
def draw(c):
    t = c.t
    Hk = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("pull", 0.0, 0.18)))
    A = ease(c.phase("pull", 0.08, 0.28)) * (1 - ease(c.phase("well", 0.0, 0.15)))
    Wl = ease(c.phase("well", 0.08, 0.25)) * (1 - ease(c.phase("graph", 0.0, 0.15)))
    Gr = ease(c.phase("graph", 0.08, 0.25)) * (1 - ease(c.phase("dips", 0.0, 0.15)))
    Dp = ease(c.phase("dips", 0.08, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    M = ease(c.phase("math", 0.1, 0.35))

    # ---- hook: the cost of pulling the outer electron off Li vs F (arrows to scale)
    if Hk > 0.01:
        cam = lerp(6.3, 6.0, P.ease_io(c.phase("hook", 0.0, 1.0)))
        dax = c.area(0.0, 0.0, cam)
        s = P.spring(c.phase("hook", 0.05, 0.4))
        base = -0.95
        scale = 2.45 / EL[-1][3]
        for x, r, sym, ie, col, k in ((-1.4, 0.8, "Li", 520, "#c7cdd9", 0), (1.4, 0.8 * 64 / 152, "F", 1681, "#b7f36b", 1)):
            rr = r * s
            P.shadow(dax, x, base - r - 0.12, r * 2.1, 0.2, alpha=0.5 * Hk)
            for j in range(4):
                dax.add_patch(Circle((x, base), rr * (1.05 + 0.06 * j), color=SHELL, alpha=Hk * 0.06, lw=0, zorder=4))
            P.sphere(dax, x, base, rr, col, alpha=Hk * 0.95, zorder=6)
            P.label(dax, x, base, sym, WHITE, 42 if r > 0.6 else 30, Hk * min(1, s), zorder=13)
            g = P.ease_io(c.phase("hook", 0.25 + 0.15 * k, 0.6 + 0.15 * k))
            y0 = base + r + 0.12
            L = ie * scale * g
            if g > 0.01:
                dax.annotate("", xy=(x, y0 + L), xytext=(x, y0),
                             arrowprops=dict(arrowstyle="-|>", color=PINK, lw=4, alpha=Hk, mutation_scale=28), zorder=7)
                P.sphere(dax, x, y0 + L + 0.05, 0.12, VAL, alpha=Hk, zorder=9)
                P.label(dax, x + 0.25, y0 + L * 0.55, f"{int(round(ie * g))}", PINK, 28, Hk, ha="left", glow_col=PINK)
        P.label(dax, -0.05, 1.75, "kJ/mol to remove\nthe outer e⁻", LTGREY, 22, Hk * ease(c.phase("hook", 0.55, 0.8)))
        P.label(dax, 0, -2.08, f"F: {RATIO:.1f}× harder — why?", WHITE, 26, Hk * ease(c.phase("hook", 0.7, 0.9)))

    # ---- 3D atom Li → F: same shell, more protons, shell pulled in
    if A > 0.01:
        k = 6.0 * ease(c.phase("pull", 0.12, 0.95))
        i = min(6, int(k + 1e-6))
        f = k - i
        r_now = lerp(EL[i][2], EL[min(6, i + 1)][2], P.ease_io(f))
        j = i + 1 if (i < 6 and f > 0.15) else i
        sym, z, _, _ = EL[j]
        new_a = ease((f - 0.15) / 0.3) if j == i + 1 else 1.0
        zz = ease(c.phase("zeff", 0.0, 0.5)) if c.at("zeff") else 0.0
        pull = ease(c.phase("zeff", 0.35, 0.65)) if c.at("zeff") else 0.0
        atom3d(c, A, R_LI * r_now / 152, z, z - 2, new_a, -60 + 9 * t, t, pull=pull,
               core_glow=ease(c.phase("zeff", 0.1, 0.35)) if c.at("zeff") else 0.0, lim=lerp(1.55, 1.15, zz))
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, -2.35, 1.75, sym, WHITE, 50, A, glow_col=SHELL)
        P.label(dax, -2.35, 1.05, f"Z = {z}", NUC, 26, A)
        P.label(dax, 2.2, 1.85, f"r = {r_now:.0f} pm", GOLD, 26, A, glow_col=GOLD)
        if not c.at("zeff"):
            P.label(dax, 2.1, -1.2, "n = 2 shell", SHELL, 26, ease(c.phase("pull", 0.2, 0.4)) * A, glow_col=SHELL)
            P.label(dax, 0, -2.05, "+1 proton each step · no new shell", WHITE, 25, ease(c.phase("pull", 0.3, 0.5)) * A)
        else:
            ze = ZEFF[j]
            P.label(dax, 2.2, 1.35, f"Zeff ≈ {ze:.1f}", GOLD, 28, A * ease(c.phase("zeff", 0.05, 0.25)), glow_col=GOLD)
            P.label(dax, -2.15, -1.55, "1s core\nshields well", CORE, 22, A * ease(c.phase("zeff", 0.1, 0.3)), glow_col=CORE)
            P.label(dax, 2.15, -1.55, "same shell:\nshields poorly", VAL, 22, A * ease(c.phase("zeff", 0.25, 0.45)),
                    glow_col=VAL)
            P.label(dax, 0, -2.12, "Li 1.3 → F 5.2: outer e⁻ pulled harder", PINK, 24, pull * A)

    # ---- energy well: Li shallow vs F deep (depth ∝ IE₁)
    if Wl > 0.01:
        cam = lerp(6.2, 5.9, P.ease_io(c.phase("well", 0.0, 1.0)))
        dax = c.area(0.0, 0.0, cam)
        top = 1.55
        dmax = 2.75
        dax.plot([-2.75, 2.75], [top, top], color=LTGREY, lw=2, ls=(0, (6, 4)), alpha=0.7 * Wl, zorder=4)
        P.label(dax, 0, top + 0.32, "E = 0   (electron free)", LTGREY, 21, Wl)
        gL = ease(c.phase("well", 0.1, 0.35))
        gF = ease(c.phase("well", 0.35, 0.65))
        ar = ease(c.phase("well", 0.6, 0.85))
        dL = dmax * EL[0][3] / EL[-1][3] / 0.86 * 0.86
        dF = dmax
        if gL > 0.01:
            draw_well(dax, -1.35, dL * gL, 0.55, SHELL, Wl * gL, label="Li", ie=520, arrow=ar)
        if gF > 0.01:
            draw_well(dax, 1.35, dF * gF, 0.32, GREEN, Wl * gF, label="F", ie=1681, arrow=ar)
        P.label(dax, 0, -2.15, "deeper well = harder to climb out", WHITE, 25,
                Wl * ease(c.phase("well", 0.75, 0.95)))

    # ---- the real data: IE₁ across period 2 (NCERT)
    if Gr > 0.01:
        dax = c.area(0.0, 0.0, 6.2)
        base, sc = -1.4, 3.0 / NE_IE
        xs = [-2.6 + 0.743 * j for j in range(8)]
        dax.plot([-2.95, 2.95], [base, base], color=LTGREY, lw=2, alpha=0.6 * Gr, zorder=4)
        P.label(dax, 0, 2.17, "IE₁ / kJ mol⁻¹  (NCERT)", LTGREY, 21, Gr)
        g_line = P.ease_io(c.phase("graph", 0.12, 0.8))
        n_show = g_line * 7
        pts = [(x, base + ie * sc) for x, ie in zip(xs, IE_ALL)]
        for j in range(7):
            seg = max(0.0, min(1.0, n_show - j))
            if seg <= 0:
                break
            (x0, y0), (x1, y1) = pts[j], pts[j + 1]
            dip = (j in (1, 4))
            ln, = dax.plot([x0, lerp(x0, x1, seg)], [y0, lerp(y0, y1, seg)], color=PINK if dip else GOLD, lw=4,
                           alpha=Gr, zorder=6, solid_capstyle="round")
            P.glow(ln, PINK if dip else GOLD, widths=(12, 6), alpha=0.2)
        for j, ((x, y), sym, ie) in enumerate(zip(pts, SYM_ALL, IE_ALL)):
            ga = ease(n_show - j + 1) if j > 0 else ease(c.phase("graph", 0.08, 0.2))
            P.label(dax, x, base - 0.3, sym, WHITE, 22, Gr)
            if ga <= 0.01:
                continue
            dax.plot([x, x], [base, y], color=SHELL, lw=1.5, ls=(0, (2, 3)), alpha=0.5 * Gr * ga, zorder=5)
            dip = sym in ("B", "O")
            P.sphere(dax, x, y, 0.12, PINK if dip else VAL, alpha=Gr * ga, zorder=8)
            P.label(dax, x, y + 0.32, f"{ie}", PINK if dip else GOLD, 20, Gr * ga)
        P.label(dax, 0, -2.17, "overall trend: rises across the period", WHITE, 24,
                Gr * ease(c.phase("graph", 0.8, 0.95)))

    # ---- the two dips, with orbital boxes
    if Dp > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        r1 = ease(c.phase("dips", 0.1, 0.3)) * Dp
        r2 = ease(c.phase("dips", 0.5, 0.7)) * Dp
        P.label(dax, -1.45, 1.95, "Be  899", WHITE, 24, r1)
        P.label(dax, 1.45, 1.95, "B  801", PINK, 24, r1, glow_col=PINK)
        P.label(dax, 0, 1.95, ">", WHITE, 26, r1)
        orb_boxes(dax, -1.45, 1.3, 2, [0, 0, 0], None, r1)
        orb_boxes(dax, 1.45, 1.3, 2, [1, 0, 0], 1, r1)
        P.label(dax, 0, 0.42, "B: 2p e⁻ shielded by 2s → easier to remove", GOLD, 22,
                ease(c.phase("dips", 0.25, 0.45)) * Dp)
        P.label(dax, -1.45, -0.2, "N  1402", WHITE, 24, r2)
        P.label(dax, 1.45, -0.2, "O  1314", PINK, 24, r2, glow_col=PINK)
        P.label(dax, 0, -0.2, ">", WHITE, 26, r2)
        orb_boxes(dax, -1.45, -0.85, 2, [1, 1, 1], None, r2)
        orb_boxes(dax, 1.45, -0.85, 2, [2, 1, 1], 1, r2)
        P.label(dax, 0, -1.73, "O: paired 2p e⁻ repel → easier to remove", GOLD, 22,
                ease(c.phase("dips", 0.65, 0.85)) * Dp)
        P.label(dax, 0, -2.17, "exceptions — the trend still rises", LTGREY, 22, ease(c.phase("dips", 0.8, 0.95)) * Dp)

    # ---- the result
    if M > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.55, "same shell", SHELL, 40, M, glow_col=SHELL)
        P.label(dax, 0, 0.6, "+  higher $Z_{\\rm eff}$", GOLD, 40, ease(c.phase("math", 0.25, 0.5)), glow_col=GOLD)
        P.label(dax, 0, -0.45, "=  tighter grip", PINK, 44, ease(c.phase("math", 0.45, 0.7)), glow_col=PINK)

    c.steps([("same n,  Zeff ↑,  r ↓", 0.0, WHITE),
             ("IE ↑ across a period", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "आवर्त में IE क्यों बढ़ती है?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":   ("लीथियम का बाहरी इलेक्ट्रॉन निकालने में पाँच सौ बीस किलोजूल लगते हैं, फ़्लोरीन में सोलह सौ इक्यासी। क्यों?",
                   "IE₁: Li 520 → F 1681 kJ/mol. तीन गुना कठिन क्यों?"),
        "pull":   ("आवर्त में हर कदम पर एक प्रोटॉन जुड़ता है, पर इलेक्ट्रॉन उसी कोश में रहते हैं।",
                   "Li → F: हर कदम +1 प्रोटॉन, पर कोश वही (n = 2)"),
        "zeff":   ("एक ही कोश के इलेक्ट्रॉन कम परिरक्षण करते हैं, इसलिए प्रभावी नाभिकीय आवेश बढ़ता है और परमाणु सिकुड़ता है।",
                   "कम परिरक्षण → Zeff ≈ 1.3 → 5.2 · त्रिज्या 152 → 64 pm"),
        "well":   ("पास से ज़्यादा खिंचाव यानी गहरा ऊर्जा कुआँ। बाहर निकलने में ज़्यादा ऊर्जा लगती है।",
                   "ज़्यादा खिंचाव + पास → गहरा कुआँ → e⁻ निकालना कठिन"),
        "graph":  ("असली मान लीथियम के पाँच सौ बीस से नियॉन के दो हज़ार अस्सी तक बढ़ते हैं।",
                   "IE₁ (kJ/mol), Li → Ne:  520 → 2080"),
        "dips":   ("दो गिरावटें। बोरॉन का टू पी इलेक्ट्रॉन टू एस से परिरक्षित है। ऑक्सीजन के युग्मित इलेक्ट्रॉन प्रतिकर्षण करते हैं।",
                   "गिरावट: B (2p e⁻, 2s से परिरक्षित) · O (युग्मित 2p e⁻)"),
        "math":   ("वही कोश, ज़्यादा प्रभावी आवेश, कसी पकड़। इसलिए आवर्त में आयनन एन्थैल्पी बढ़ती है।",
                   "वही कोश + ज़्यादा Zeff → कसी पकड़ → IE ↑"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚡ JEE WHY? (हिंदी) — आवर्त में बाएँ से दाएँ आयनन एन्थैल्पी क्यों बढ़ती है?

Li का बाहरी इलेक्ट्रॉन निकालने में 520 kJ/mol… F में 1681 — तीन गुना से ज़्यादा!

➕ Li → F: हर कदम पर एक प्रोटॉन जुड़ता है, पर हर नया इलेक्ट्रॉन उसी कोश (n = 2) में जाता है
🛡️ एक ही कोश के इलेक्ट्रॉन एक-दूसरे का परिरक्षण कम करते हैं → Zeff ≈ 1.3 (Li) → 5.2 (F)
🔵 परमाणु सिकुड़ता है 152 → 64 pm → बाहरी इलेक्ट्रॉन पास भी, ज़्यादा खिंचा भी
🕳️ गहरा ऊर्जा कुआँ → इलेक्ट्रॉन निकालने में ज़्यादा ऊर्जा

📊 IE₁ (kJ/mol): Li 520 · Be 899 · B 801 · C 1086 · N 1402 · O 1314 · F 1681 · Ne 2080 (NCERT)
⚠️ परीक्षा में पसंदीदा — दो गिरावटें:
   B < Be: बोरॉन का 2p इलेक्ट्रॉन 2s इलेक्ट्रॉनों से परिरक्षित
   O < N: ऑक्सीजन के दो 2p इलेक्ट्रॉन युग्मित → ज़्यादा प्रतिकर्षण

वही कोश + ज़्यादा Zeff → कसी पकड़ → आवर्त में IE ↑

तत्वों का वर्गीकरण एवं आवर्तिता — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #PeriodicTable #IonisationEnergy #JEE2027""",
}
