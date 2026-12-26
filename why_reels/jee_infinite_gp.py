"""JEE WHY? — Why is the sum of an infinite GP, a/(1 − r), valid only when |r| < 1?  (Sequences and Series)"""
import math

import numpy as np
from matplotlib.patches import Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 232
TITLE = "Why does an INFINITE GP need |r| < 1?"
TAGS = "JEE Maths · Sequences and Series"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                  "JEE aspirants — can you answer this?", 2.6),
    ("hook",    "One plus half plus quarter, forever, is just two. Why only if mod r is below one?",
                "1 + ½ + ¼ + … = 2. Infinite terms, finite sum! Why |r| < 1?", 4.6),
    ("partial", "The sum of n terms is a into one minus r to the n, over one minus r.",
                "n terms:  Sₙ = a(1 − rⁿ)/(1 − r)", 4.4),
    ("shrink",  "With r a half, r to the n keeps halving. So does the gap to two.",
                "r = ½:  rⁿ = ½, ¼, ⅛ … → 0.  The gap to 2 halves too", 4.6),
    ("limit",   "So S n settles at a over one minus r. Exactly two.",
                "rⁿ → 0  ⇒  Sₙ → a/(1 − r) = 2", 4.4),
    ("grow",    "Now r is two. One, two, four, eight. The sum shoots to infinity.",
                "r = 2:  1 + 2 + 4 + 8 + … → ∞", 4.6),
    ("minus",   "r is minus one? The sum flips: one, zero, one, zero. No limit.",
                "r = −1:  Sₙ = 1, 0, 1, 0 …  never settles", 5.0),
    ("rule",    "Only when mod r is less than one does r to the n shrink to zero.",
                "|r| < 1  ⇔  rⁿ → 0  ⇒  S∞ = a/(1 − r)", 4.4),
    ("math",    "J E E trap: for r equals two, the formula gives minus one. Nonsense!",
                "JEE trap: r = 2 → a/(1 − r) = −1 ✗  Nonsense!", 4.8),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is the infinite GP sum a/(1 − r) valid ONLY when |r| < 1?

➕ 1 + ½ + ¼ + ⅛ + … forever = 2 — infinitely many terms, a finite sum!

📐 Sum of n terms: Sₙ = a(1 − rⁿ)/(1 − r)
⬇️ r = ½: rⁿ = ½, ¼, ⅛ … → 0, so Sₙ = 1, 1.5, 1.75, 1.875 … → a/(1 − r) = 2 (the gap to 2 halves every step)
⬆️ r = 2: 1 + 2 + 4 + 8 + … → ∞ (rⁿ blows up)
🔁 r = −1: Sₙ = 1, 0, 1, 0 … never settles
➡️ Only |r| < 1 makes rⁿ → 0 → S∞ = a/(1 − r)

⚠️ JEE trap: r = 2 gives a/(1 − r) = −1 — nonsense. Check |r| < 1 before using the formula!

Sequences and Series (GP) — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #SequencesAndSeries #GeometricProgression #Maths #JEE2027"""

# ---------------------------------------------------------------- numbers (computed, not typed)
A0, R_HALF = 1.0, 0.5


def S(n, r, a=A0):
    """Sum of the first n terms of a GP (direct addition, not the formula)."""
    return sum(a * r ** k for k in range(n))


S_INF = A0 / (1 - R_HALF)
assert S_INF == 2.0
assert [S(n, 0.5) for n in (1, 2, 3, 4)] == [1, 1.5, 1.75, 1.875]
for n in range(1, 12):     # formula = direct sum, gap to 2 = 2·(½)ⁿ
    assert abs(S(n, 0.5) - A0 * (1 - 0.5 ** n) / (1 - 0.5)) < 1e-12
    assert abs((S_INF - S(n, 0.5)) - 2 * 0.5 ** n) < 1e-12
assert [S(n, 2) for n in (1, 2, 3, 4)] == [1, 3, 7, 15]
assert [S(n, -1) for n in (1, 2, 3, 4)] == [1, 0, 1, 0]
TRAP = A0 / (1 - 2)
assert TRAP == -1


def fmt(v):
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s


# ---------------------------------------------------------------- drawing helpers
BLOCK_COLS = ["#2ad4ff", "#4da3ff", "#6f8bff", "#8f7bff", "#a98bff", "#c07bff", "#d86bf0", "#ff5fa2",
              "#ff7f8f", "#ff9f43", "#ffd23f", "#ffd23f", "#ffd23f", "#ffd23f"]


def shade(col, k):
    from matplotlib.colors import to_rgb
    r, g, b = to_rgb(col)
    return (min(1, r * k), min(1, g * k), min(1, b * k)) if k <= 1 else \
        (r + (1 - r) * (k - 1), g + (1 - g) * (k - 1), b + (1 - b) * (k - 1))


def block(dax, x, y0, h, w, col, a, dep=0.42, z=6.0):
    """Isometric (2.5D) block: front face, lit top, darker side."""
    if a <= 0.01 or h <= 0.0005:
        return
    if dep <= 0:
        dax.add_patch(Polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h), (x - w / 2, y0 + h)], closed=True,
                              facecolor=shade(col, 0.92), edgecolor=shade(col, 1.35), lw=1.4, alpha=a, zorder=z))
        return
    dx, dy = dep * 0.62, dep * 0.38
    x0, x1, y1 = x - w / 2, x + w / 2, y0 + h
    front = Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, facecolor=shade(col, 0.92),
                    edgecolor=shade(col, 1.35), lw=1.4, alpha=a, zorder=z)
    side = Polygon([(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1, y1)], closed=True,
                   facecolor=shade(col, 0.55), edgecolor=shade(col, 1.1), lw=1.0, alpha=a, zorder=z)
    top = Polygon([(x0, y1), (x1, y1), (x1 + dx, y1 + dy), (x0 + dx, y1 + dy)], closed=True,
                  facecolor=shade(col, 1.35), edgecolor=shade(col, 1.5), lw=1.0, alpha=a, zorder=z + 0.01)
    for p in (front, side, top):
        dax.add_patch(p)
    # soft specular strip on the front face
    if h > 0.08 and dep > 0:
        dax.add_patch(Polygon([(x0 + 0.06, y0 + 0.04), (x0 + 0.16, y0 + 0.04), (x0 + 0.16, y1 - 0.04),
                               (x0 + 0.06, y1 - 0.04)], closed=True, facecolor="white", edgecolor="none",
                              alpha=0.13 * a, zorder=z + 0.02))


def tower(dax, x, base, u, terms, nf, a, w=1.8, col_of=None, z0=6.0, dep=0.42):
    """Stack blocks for terms[0..], nf blocks (fractional = the next block dropping in). Returns the top y."""
    y = base
    nfull = int(nf)
    for k, term in enumerate(terms):
        if k > nfull:
            break
        frac = 1.0 if k < nfull else nf - nfull
        if frac <= 0.001:
            break
        h = term * u
        drop = (1 - P.ease_io(frac)) * 0.45
        col = col_of(k) if col_of else BLOCK_COLS[min(k, len(BLOCK_COLS) - 1)]
        block(dax, x, y + drop, h, w, col, a * min(1, frac * 2.5), dep=dep, z=z0 + k * 0.05)
        y += h * (1.0 if k < nfull else P.ease_io(frac))
    return y


def dashed(dax, x0, x1, y, col, a, lw=3, z=9):
    if a <= 0.01:
        return
    ln = dax.plot([x0, x1], [y, y], color=col, lw=lw, ls=(0, (6, 4)), alpha=a, zorder=z)[0]
    P.glow(ln, col, widths=(14, 8), alpha=0.22)


def brace(dax, x, y0, y1, col, a, z=10):
    """A thin vertical bracket with end ticks between y0 and y1."""
    if a <= 0.01 or abs(y1 - y0) < 0.004:
        return
    ln = dax.plot([x, x], [y0, y1], color=col, lw=3, alpha=a, zorder=z, solid_capstyle="round")[0]
    P.glow(ln, col, widths=(12, 6), alpha=0.25)
    for y in (y0, y1):
        dax.plot([x - 0.1, x + 0.1], [y, y], color=col, lw=3, alpha=a, zorder=z)


def cross(dax, x, y, r, col, a, lw=7):
    if a <= 0.01:
        return
    for sx in (-1, 1):
        ln = dax.plot([x - r, x + r], [y - sx * r, y + sx * r], color=col, lw=lw, alpha=a, zorder=12,
                      solid_capstyle="round")[0]
        P.glow(ln, col, widths=(16, 9), alpha=0.25)


def tick(dax, x, y, r, col, a, lw=7):
    if a <= 0.01:
        return
    ln = dax.plot([x - r, x - 0.25 * r, x + r], [y, y - 0.7 * r, y + 0.8 * r], color=col, lw=lw, alpha=a, zorder=12,
                  solid_capstyle="round", solid_joinstyle="round")[0]
    P.glow(ln, col, widths=(16, 9), alpha=0.25)


def steps(c, items):
    """Working lines under the drawing: items = [(text, alpha, colour)]; GOLD = boxed answer."""
    import generate_formula_reel_v3 as R
    import generate_voice_reel as V
    for (s, a, col), y in zip(items, (0.352, 0.292)):
        if a <= 0.01:
            continue
        if col == GOLD:
            size = R.fit_size(s, 46, 0.80)
            w = max(0.40, V.text_w(s, size) + 0.10)
            c.pill(0.5, y, min(0.90, w), 0.056, GOLD, alpha=a, dark="#2a2000")
            c.text(0.5, y, s, size=size, color=GOLD, alpha=a)
        else:
            c.text(0.5, y, s, size=38, color=col, alpha=a, max_w=0.9)


# ---------------------------------------------------------------- scene A: r = ½ tower climbing to the ceiling 2
TX, BASE, U = -0.75, -1.95, 1.75
HALF_TERMS = [A0 * R_HALF ** k for k in range(16)]


def half_nf(c):
    if not c.at("partial"):
        return lerp(0, 9, P.ease_io(c.phase("hook", 0.05, 0.8)))
    if not c.at("shrink"):
        return lerp(9, 4, P.ease_io(c.phase("partial", 0.0, 0.18)))
    if not c.at("limit"):
        return lerp(4, 10, c.phase("shrink", 0.08, 0.92))
    return lerp(10, 14, c.phase("limit", 0.0, 0.6))


def scene_half(c, A):
    t = c.t
    # slow camera: a gentle push-in across the r = ½ beats
    cam = P.ease_io(min(1.0, (t - c.beat("hook")["start"]) / max(1e-6, c.beat("limit")["end"] - c.beat("hook")["start"])))
    dax = c.area(lerp(0.15, -0.05, cam), lerp(0.0, 0.05, cam), lerp(6.2, 5.8, cam))
    nf = half_nf(c)
    ceil = BASE + S_INF * U
    P.shadow(dax, TX + 0.2, BASE - 0.05, 2.9, 0.34, alpha=0.55 * A)
    top = tower(dax, TX, BASE, U, HALF_TERMS, nf, A)
    # the ceiling a/(1 − r) = 2
    pul = 0.85 + 0.15 * math.sin(t * 5) if c.at("limit") else 0.85
    dashed(dax, TX - 1.2, TX + 1.75, ceil, GOLD, A * pul)
    P.label(dax, TX - 1.5, ceil, "2", GOLD, 32, A, glow_col=GOLD)
    if c.at("hook") and not c.at("partial"):
        P.label(dax, 0.1, 2.02, "1 + ½ + ¼ + ⅛ + …  = 2", WHITE, 32, A * ease(c.phase("hook", 0.15, 0.4)))
        qa = ease(c.phase("hook", 0.55, 0.75)) * A
        P.label(dax, 1.85, -0.3, "|r| < 1 ?", PINK, 40, qa * (0.85 + 0.15 * math.sin(t * 7)), glow_col=PINK)
    # term labels a, ar, ar², ar³ (spread so the thin blocks stay readable)
    if c.at("partial") and not c.at("shrink"):
        names = ["a", "ar", "ar²", "ar³"]
        y, ly = BASE, -9.0
        for k in range(4):
            h = HALF_TERMS[k] * U
            yc = y + h / 2
            yl = max(yc, ly + 0.42)
            la = ease(c.phase("partial", 0.2 + 0.15 * k, 0.32 + 0.15 * k)) * A
            if la > 0.01:
                dax.plot([TX + 1.15, TX + 1.38], [yc, yl], color=LTGREY, lw=1.5, alpha=0.7 * la, zorder=9)
                P.label(dax, TX + 1.45, yl, names[k], CYAN if k == 0 else WHITE, 28, la, ha="left")
            ly = yl
            y += h
        sa = ease(c.phase("partial", 0.75, 0.95)) * A
        brace(dax, TX - 1.1, BASE, top, GREEN, sa)
        P.label(dax, TX - 1.5, (BASE + top) / 2, "S₄", GREEN, 30, sa)
    # live readout + a magnified view of the gap while r = ½ climbs
    if c.at("shrink"):
        n = max(1, int(nf + 1e-6))
        fx = c.area(0.0, 0.0, 6.0)
        ra = ease(c.phase("shrink", 0.05, 0.2)) * A
        if c.at("limit"):
            rows = [("n → ∞", WHITE), ("Sₙ → 2", GOLD), ("rⁿ → 0", PINK), ("gap → 0", PINK)]
        else:
            rows = [(f"n = {n}", WHITE), (f"Sₙ = {fmt(S(n, 0.5))}", GOLD), (f"rⁿ = {fmt(0.5 ** n)}", PINK),
                    (f"gap = {fmt(S_INF - S(n, 0.5))}", PINK)]
        for k, (txt, col) in enumerate(rows):
            P.label(fx, 1.0, 1.85 - 0.45 * k, txt, col, 28, ra, ha="left", glow_col=GOLD if k == 1 else None)
        # magnifier inset: the top of the tower, ×8
        bx = [0.615, 0.425, 0.355, 0.165]
        P.card(c, bx[0] + bx[2] / 2, bx[1] + bx[3] / 2, bx[2] + 0.012, bx[3] + 0.012, color=PINK, alpha=ra)
        if ra > 0.01:
            ia = c.area(TX + 0.35, ceil - 0.085, 0.27, box=bx)
            tower(ia, TX, BASE, U, HALF_TERMS, nf, ra, dep=0.0)
            dashed(ia, TX - 2, TX + 2, ceil, GOLD, ra, lw=4)
            brace(ia, TX + 0.28, min(top, ceil), ceil, PINK, ra)
            P.label(ia, TX + 0.31, ceil - 0.03, "gap", PINK, 22, ra * min(1.0, max(0.0, (ceil - top - 0.035) / 0.03)), ha="left")
            P.label(ia, TX + 0.22, ceil - 0.175, "×8 zoom", WHITE, 18, ra * 0.9, ha="left")



# ---------------------------------------------------------------- scene B: r = 2, the tower escapes
def scene_double(c, A):
    t = c.t
    dax = c.area(0.0, 0.0, 6.0)
    u, base = 0.42, -1.95
    terms = [2.0 ** k for k in range(8)]
    nf = lerp(0, 5.2, c.phase("grow", 0.05, 0.85))
    P.shadow(dax, TX + 0.2, base - 0.05, 2.6, 0.32, alpha=0.55 * A)
    pink = lambda k: ["#ff9f43", "#ff7f6b", "#ff5fa2", "#ff3d7f", "#ff2d55", "#ff2d55", "#ff2d55", "#ff2d55"][k]
    tower(dax, TX, base, u, terms, nf, A, col_of=pink)
    y = base
    for k in range(4):
        h = terms[k] * u
        la = A * ease((nf - k) * 2)
        if la > 0.01 and y + h / 2 < 2.0:
            P.label(dax, TX + 1.3, y + h / 2, f"+{terms[k]:.0f}" if k else "1", WHITE, 26, la, ha="left")
        y += h
    sa = ease(c.phase("grow", 0.55, 0.8)) * A
    P.label(dax, 1.85, 1.5, "→ ∞", PINK, 54, sa * (0.85 + 0.15 * math.sin(t * 7)), glow_col=PINK)
    P.label(dax, 1.85, 0.55, "Sₙ = 1, 3, 7, 15 …", WHITE, 26, ease(c.phase("grow", 0.3, 0.5)) * A)
    P.label(dax, 1.85, -0.15, "r = 2", "#ff9f43", 34, A)


# ---------------------------------------------------------------- scene C: r = −1, the sum flips 1, 0, 1, 0
def scene_flip(c, A):
    t = c.t
    dax = c.area(0.0, 0.0, 6.0)
    u, base = 1.75, -1.95
    P.shadow(dax, TX + 0.2, base - 0.05, 2.6, 0.32, alpha=0.55 * A)
    dashed(dax, TX - 1.15, TX + 1.6, base + u, LTGREY, 0.6 * A, lw=2)
    P.label(dax, TX - 1.45, base + u, "1", LTGREY, 26, A)
    P.label(dax, TX - 1.45, base + 0.05, "0", LTGREY, 26, A)
    shown = []
    for k in range(4):
        p = c.phase("minus", 0.08 + 0.2 * k, 0.24 + 0.2 * k)
        if p <= 0:
            break
        shown.append((k, p))
    h_now = 0.0
    if shown:
        k, p = shown[-1]
        pe_ = P.ease_io(p)
        if k % 2 == 0:      # + 1 : a block drops in
            h_now = u * pe_
            block(dax, TX, base + (1 - pe_) * 0.45, u, 1.8, CYAN, A * min(1, pe_ * 2))
            P.label(dax, TX + 1.35, base + u * 0.5, "+1", CYAN, 34, A * pe_, ha="left")
        else:               # − 1 : the block is pulled away
            block(dax, TX, base + 1.4 * pe_, u, 1.8, PINK, A * (1 - pe_))
            P.label(dax, TX + 1.35, base + u * 0.5, "−1", PINK, 34, A * (1 - abs(pe_ - 0.5) * 1.6), ha="left")
    seq = [1, 0, 1, 0]
    txt = ", ".join(str(seq[k]) for k, p in shown if p > 0.6)
    if txt:
        P.label(dax, 1.95, 1.55, "Sₙ:", WHITE, 28, A)
        P.label(dax, 1.95, 1.0, txt + (" …" if len(shown) == 4 else ""), GOLD, 30, A, glow_col=GOLD)
    P.label(dax, 1.95, -0.15, "r = −1", PINK, 34, A)
    na = ease(c.phase("minus", 0.82, 0.97)) * A
    P.label(dax, 1.95, 0.4, "never settles", PINK, 26, na)


# ---------------------------------------------------------------- scene D: the rule on the r number line
def scene_rule(c, A):
    t = c.t
    dax = c.area(0.0, 0.0, 6.0)
    k = 1.0           # 1 unit of r = 1 drawing unit
    y0 = -0.2
    ln = dax.plot([-2.7, 2.7], [y0, y0], color=LTGREY, lw=3, alpha=A, zorder=5)[0]
    ga = ease(c.phase("rule", 0.05, 0.3)) * A
    for w, al in ((0.55, 0.06), (0.38, 0.10), (0.22, 0.16)):
        dax.fill_between([-k, k], y0 - w, y0 + w, color=GREEN, alpha=al * ga, lw=0, zorder=4)
    band = dax.plot([-k, k], [y0, y0], color=GREEN, lw=9, alpha=ga, zorder=6, solid_capstyle="butt")[0]
    P.glow(band, GREEN, widths=(22, 12), alpha=0.3)
    for x in (-2, -1, 0, 1, 2):
        dax.plot([x * k, x * k], [y0 - 0.12, y0 + 0.12], color=WHITE, lw=2.5, alpha=A, zorder=7)
        P.label(dax, x * k, y0 - 0.45, {-2: "−2", -1: "−1", 0: "0", 1: "1", 2: "2"}[x], WHITE, 24, A)
    for x in (-1, 1):     # open ends: |r| = 1 is NOT allowed
        dax.scatter([x * k], [y0], s=260, facecolor=P.NAVY, edgecolor=GREEN, linewidths=3.5, alpha=ga, zorder=9)
    P.label(dax, 2.85, y0, "r", LTGREY, 26, A)
    P.label(dax, 0, y0 + 1.55, "|r| < 1  :  rⁿ → 0", GREEN, 32, ga, glow_col=GREEN)
    P.label(dax, 0, y0 + 2.05, "converges", GREEN, 26, ga)
    marks = [(0.5, True, "→ 2"), (2, False, "→ ∞"), (-1, False, "flips"), (1, False, "→ ∞")]
    for i, (x, ok, note) in enumerate(marks):
        ma = ease(c.phase("rule", 0.35 + 0.13 * i, 0.5 + 0.13 * i)) * A
        if ma <= 0.01:
            continue
        col = GREEN if ok else PINK
        P.sphere(dax, x * k, y0, 0.14, col, alpha=ma, zorder=10)
        if ok:     # the good one sits above the line, inside the green zone
            tick(dax, x * k, y0 + 0.72, 0.2, col, ma)
            P.label(dax, x * k + 0.45, y0 + 0.72, note, col, 26, ma, ha="left")
        else:
            cross(dax, x * k, y0 - 1.05, 0.17, col, ma)
            P.label(dax, x * k, y0 - 1.6, note, col, 26, ma)
    P.label(dax, 2.15, y0 + 0.75, "|r| ≥ 1", PINK, 26, ease(c.phase("rule", 0.6, 0.8)) * A)
    P.label(dax, -2.15, y0 + 0.75, "|r| ≥ 1", PINK, 26, ease(c.phase("rule", 0.6, 0.8)) * A)


# ---------------------------------------------------------------- scene E: the JEE trap
def scene_trap(c, A):
    t = c.t
    dax = c.area(0.0, 0.0, 6.0)
    P.label(dax, 0, 1.85, "1 + 2 + 4 + 8 + …  → ∞", WHITE, 40, A)
    pa = ease(c.phase("math", 0.15, 0.35)) * A
    P.label(dax, 0, 1.05, f"a / (1 − r) = 1 / (1 − 2) = {TRAP:.0f}".replace("-", "−"), PINK, 34, pa)
    xa = ease(c.phase("math", 0.35, 0.5)) * A
    s = 1 + 0.25 * (1 - P.spring(c.phase("math", 0.35, 0.6)))
    cross(dax, 0, 0.0, 0.42 * s, PINK, xa, lw=12)
    P.label(dax, 0, -1.0, "check |r| < 1 first!", GOLD, 36, ease(c.phase("math", 0.55, 0.75)) * A, glow_col=GOLD)


def draw(c):
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("grow", 0.0, 0.15)))
    B = ease(c.phase("grow", 0.05, 0.2)) * (1 - ease(c.phase("minus", 0.0, 0.1)))
    Cf = ease(c.phase("minus", 0.03, 0.12)) * (1 - ease(c.phase("rule", 0.0, 0.12)))
    D = ease(c.phase("rule", 0.04, 0.16)) * (1 - ease(c.phase("math", 0.0, 0.12)))
    E = ease(c.phase("math", 0.05, 0.2))
    if A > 0.01:
        scene_half(c, A)
    if B > 0.01:
        scene_double(c, B)
    if Cf > 0.01:
        scene_flip(c, Cf)
    if D > 0.01:
        scene_rule(c, D)
    if E > 0.01:
        scene_trap(c, E)
    # working lines under the picture
    f1 = ease(c.phase("partial", 0.1, 0.3)) * (1 - ease(c.phase("grow", 0.0, 0.15)))
    f2 = ease(c.phase("limit", 0.3, 0.5)) * (1 - ease(c.phase("grow", 0.0, 0.15)))
    g1 = ease(c.phase("grow", 0.2, 0.4)) * (1 - ease(c.phase("minus", 0.0, 0.1)))
    m1 = ease(c.phase("minus", 0.2, 0.4)) * (1 - ease(c.phase("rule", 0.0, 0.1)))
    r1 = ease(c.phase("rule", 0.1, 0.3))
    r2 = ease(c.phase("rule", 0.5, 0.7))
    if f1 > 0.01:
        steps(c, [("Sₙ = a(1 − rⁿ) / (1 − r)", f1, WHITE), ("rⁿ → 0  ⇒  S∞ = a / (1 − r)", f2, GOLD)])
    if g1 > 0.01:
        steps(c, [("r = 2:  rⁿ → ∞", g1, WHITE), ("", 0, WHITE)])
    if m1 > 0.01:
        steps(c, [("r = −1:  rⁿ = −1, 1, −1, 1 …", m1, WHITE), ("", 0, WHITE)])
    if r1 > 0.01:
        steps(c, [("|r| < 1  ⇔  rⁿ → 0", r1, WHITE), ("S∞ = a / (1 − r),  only if |r| < 1", r2, GOLD)])


HINDI = {
    "title": "अनंत GP को |r| < 1 क्यों चाहिए?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":    ("एक, आधा, चौथाई, ऐसे अनंत पद जोड़ो, योग सिर्फ़ दो! पर मॉड आर एक से कम क्यों?",
                    "1 + ½ + ¼ + … = 2. अनंत पद, सीमित योग! पर |r| < 1 क्यों?"),
        "partial": ("एन पदों का योग है, ए गुणा एक माइनस आर की घात एन, बटा एक माइनस आर।",
                    "n पदों का योग:  Sₙ = a(1 − rⁿ) / (1 − r)"),
        "shrink":  ("आर आधा हो, तो आर की घात एन हर बार आधी होती जाती है। दो से दूरी भी।",
                    "r = ½:  rⁿ = ½, ¼, ⅛ … → 0.  2 से दूरी हर बार आधी"),
        "limit":   ("आर की घात एन शून्य हुई, तो योग ए बटा एक माइनस आर पर रुकता है। यानी दो।",
                    "rⁿ → 0  ⇒  Sₙ → a/(1 − r) = 2"),
        "grow":    ("अब आर बराबर दो। एक, दो, चार, आठ। योग अनंत की ओर भागता है।",
                    "r = 2:  1 + 2 + 4 + 8 + … → ∞"),
        "minus":   ("और आर बराबर माइनस एक? योग एक और शून्य के बीच झूलता रहता है। कोई सीमा नहीं।",
                    "r = −1:  Sₙ = 1, 0, 1, 0 … कभी नहीं रुकता"),
        "rule":    ("सिर्फ़ जब मॉड आर एक से कम हो, तभी आर की घात एन शून्य की ओर जाती है।",
                    "|r| < 1  ⇔  rⁿ → 0  ⇒  S∞ = a/(1 − r)"),
        "math":    ("जे ई ई ट्रैप: आर बराबर दो पर सूत्र माइनस एक देता है। बिल्कुल ग़लत!",
                    "ट्रैप: r = 2 → a/(1 − r) = −1 ✗ पहले |r| < 1 जाँचो!"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — अनंत गुणोत्तर श्रेणी का योग a/(1 − r) सिर्फ़ |r| < 1 पर ही क्यों?

➕ 1 + ½ + ¼ + ⅛ + … अनंत तक = 2 — अनंत पद, फिर भी सीमित योग!

📐 n पदों का योग: Sₙ = a(1 − rⁿ)/(1 − r)
⬇️ r = ½: rⁿ = ½, ¼, ⅛ … → 0, इसलिए Sₙ = 1, 1.5, 1.75, 1.875 … → a/(1 − r) = 2
⬆️ r = 2: 1 + 2 + 4 + 8 + … → ∞
🔁 r = −1: Sₙ = 1, 0, 1, 0 … कभी नहीं रुकता
➡️ सिर्फ़ |r| < 1 पर rⁿ → 0 → S∞ = a/(1 − r)

⚠️ JEE ट्रैप: r = 2 पर a/(1 − r) = −1 — बिल्कुल ग़लत। सूत्र से पहले |r| < 1 जाँचो!

अनुक्रम और श्रेणी (GP) — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #SequencesAndSeries #GeometricProgression #JEE2027""",
}
