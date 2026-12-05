"""JEE WHY? — Why is a function a special type of relation?  (Sets, Relations and Functions)"""
import functools
import math
from itertools import product

import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 227
TITLE = "Why is a FUNCTION a special relation?"
TAGS = "JEE Maths · Sets, Relations and Functions"
BEATS = [
    ("challenge", "J E E aspirants, can you answer this?",
                 "JEE aspirants — can you answer this?", 2.6),
    ("hook",     "Every function is a relation, but not every relation is a function. What makes it special?",
                 "Every function is a relation… but not every relation is a function. Why?", 4.6),
    ("relation", "A relation from A to B is any set of arrows. Here, nine arrows are possible.",
                 "Relation = ANY subset of A × B   (3 × 3 = 9 possible pairs)", 4.8),
    ("rule",     "A function adds one rule. Every element of A sends exactly one arrow.",
                 "Function: EVERY x in A has EXACTLY ONE image in B", 4.6),
    ("break",    "One input with two arrows, or with none, and it is no longer a function.",
                 "Two arrows from one x — NO.   No arrow from an x — NO.", 4.8),
    ("share",    "But two inputs may share an output. Minus two and two both go to four.",
                 "Many-one is allowed ✓   f(x) = x²:  −2 → 4,  2 → 4", 4.8),
    ("test",     "On a graph, draw vertical lines. One hit means function. Two hits, not a function.",
                 "Vertical line test:  y = x² passes (1 hit),  y² = x fails (2 hits)", 5.4),
    ("math",     "Here, five hundred twelve relations are possible, but only twenty seven are functions.",
                 "A, B with 3 elements each:  2⁹ = 512 relations, only 3³ = 27 functions", 5.4),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is a FUNCTION a special type of relation?

🔗 A relation from A to B is ANY subset of A × B — any set of arrows.
With 3 elements in each set: 3 × 3 = 9 possible pairs.

✅ A function adds ONE strict rule: every x in A has EXACTLY ONE image in B.
❌ One x with two arrows → not a function
❌ An x with no arrow → not a function
✅ Two x's sharing one output is fine (many-one): f(x) = x², −2 → 4, 2 → 4

📈 Graph check: vertical line test — y = x² passes, y² = x fails.

🔢 JEE favourite: |A| = m, |B| = n → 2ᵐⁿ relations but only nᵐ functions.
Here: 2⁹ = 512 relations, only 3³ = 27 functions!

Sets, Relations & Functions — JEE Main Maths. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Functions #Relations #Maths #JEE2027"""

A_EL, B_EL = (-2, 1, 2), (1, 4, 9)
YS = (1.2, 0.0, -1.2)
TALL = [0.0, 0.335, 1.0, 0.495]          # drawing box for the mapping / graph scenes (no steps there)
AX, BX = -1.55, 1.55                      # set centres
SA, SB = AX + 0.25, BX - 0.25             # element sphere x
F_ARROWS = [(i, B_EL.index(a * a)) for i, a in enumerate(A_EL)]    # x² : −2→4, 1→1, 2→4
REL = [(0, 0), (1, 1), (1, 2), (2, 1)]    # an arbitrary relation (1 has two images, so not a function)
A_COL, B_COL = "#4da3ff", "#a98bff"


@functools.lru_cache(maxsize=1)
def relation_grid():
    """All 2^9 relations A→B (bitmask order) and whether each is a function."""
    pairs = list(product(range(3), range(3)))
    out = []
    for m in range(2 ** len(pairs)):
        chosen = [p for k, p in enumerate(pairs) if m >> k & 1]
        out.append(all(sum(1 for a, _ in chosen if a == x) == 1 for x in range(3)))
    return out


def bez(p0, p1, bend=0.0, n=40):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + bend
    s = np.linspace(0, 1, n)[:, None]
    return (1 - s) ** 2 * np.array(p0) + 2 * s * (1 - s) * np.array([mx, my]) + s ** 2 * np.array(p1)


def arrow(dax, i, j, col, a, prog=1.0, lw=4.5, glow=True, ls="-", z=8):
    if a <= 0.01 or prog <= 0.01:
        return
    p0, p1 = (SA + 0.25, YS[i]), (SB - 0.27, YS[j])
    pts = bez(p0, p1, 0.18 if i == j else 0.0)
    n = max(2, int(len(pts) * prog))
    ln = dax.plot(pts[:n, 0], pts[:n, 1], color=col, lw=lw, alpha=a, zorder=z, ls=ls, solid_capstyle="round")[0]
    if glow:
        P.glow(ln, col, widths=(14, 8), alpha=0.22)
    if prog > 0.9:
        hd = FancyArrowPatch(tuple(pts[n - 3]), tuple(pts[n - 1]), arrowstyle="-|>,head_length=0.6,head_width=0.38",
                             mutation_scale=26, color=col, lw=0, alpha=a, zorder=z + 0.5)
        dax.add_patch(hd)


def sets(dax, a, t):
    """The two sets as glowing glass ovals with lit-sphere elements."""
    for cx, col, name, els, sx, lx in ((AX, A_COL, "A", A_EL, SA, AX - 0.45), (BX, B_COL, "B", B_EL, SB, BX + 0.45)):
        P.shadow(dax, cx + 0.08, -2.12, 1.6, 0.22, alpha=0.45 * a)
        for k in range(4):
            dax.add_patch(Ellipse((cx, 0), 1.7 + k * 0.07, 3.85 + k * 0.07, facecolor="none", edgecolor=col,
                                  lw=2, alpha=a * 0.10 * (4 - k), zorder=3))
        dax.add_patch(Ellipse((cx, 0), 1.7, 3.85, facecolor=col, edgecolor=col, lw=2.5, alpha=a * 0.13, zorder=3))
        dax.add_patch(Ellipse((cx, 0), 1.7, 3.85, facecolor="none", edgecolor=col, lw=2.5, alpha=a * 0.9, zorder=3))
        P.label(dax, cx, 2.25, name, col, 36, a, glow_col=col)
        for k, (v, y) in enumerate(zip(els, YS)):
            bob = 0.025 * math.sin(t * 1.6 + k + cx)
            P.sphere(dax, sx, y + bob, 0.21, col, alpha=a, zorder=6)
            P.label(dax, lx, y + bob, str(v).replace("-", "−"), WHITE, 30, a)


def cross(dax, x, y, a, s=0.22):
    if a <= 0.01:
        return
    for d in (1, -1):
        ln = dax.plot([x - s, x + s], [y - d * s, y + d * s], color=PINK, lw=6, alpha=a, zorder=12, solid_capstyle="round")[0]
        P.glow(ln, PINK, widths=(14, 8), alpha=0.3)


def tick(dax, x, y, a, s=0.2):
    if a <= 0.01:
        return
    ln = dax.plot([x - s, x - s * 0.25, x + s], [y, y - s * 0.7, y + s * 0.8], color=GREEN, lw=6, alpha=a, zorder=12,
                  solid_capstyle="round", solid_joinstyle="round")[0]
    P.glow(ln, GREEN, widths=(14, 8), alpha=0.3)


def mini_graph(dax, cx, a, kind, sweep):
    """Small axes centred at cx; kind 'fn' = y = x², 'no' = y² = x; a vertical line sweeps across."""
    if kind == "fn":
        ox, oy = cx, -1.4
        dax.plot([cx - 1.35, cx + 1.35], [oy, oy], color=LTGREY, lw=2, alpha=a * 0.7, zorder=4)
        u = np.linspace(-1.45, 1.45, 120)
        xs, ys, col = ox + 0.82 * u, oy + 1.25 * u ** 2, GREEN
        lu = 1.2 * math.sin(sweep)
        lx = ox + 0.82 * lu
        hits = [(lx, oy + 1.25 * lu ** 2)]
    else:
        ox, oy = cx - 1.0, 0.0
        dax.plot([ox - 0.3, ox + 2.15], [oy, oy], color=LTGREY, lw=2, alpha=a * 0.7, zorder=4)
        v = np.linspace(-1.75, 1.75, 140)
        xs, ys, col = ox + 0.62 * v ** 2, oy + v, PINK
        lx = ox + lerp(0.2, 1.7, 0.5 + 0.5 * math.sin(sweep))
        vv = math.sqrt((lx - ox) / 0.62)
        hits = [(lx, oy + vv), (lx, oy - vv)]
    dax.plot([ox, ox], [-2.0, 1.9], color=LTGREY, lw=2, alpha=a * 0.7, zorder=4)
    ln = dax.plot(xs, ys, color=col, lw=5.5, alpha=a, zorder=6, solid_capstyle="round")[0]
    P.glow(ln, col, widths=(16, 8), alpha=0.25)
    dax.plot([lx, lx], [-2.05, 1.95], color=GOLD, lw=3, ls=(0, (5, 4)), alpha=a * 0.9, zorder=7)
    for hx, hy in hits:
        P.sphere(dax, hx, hy, 0.15, GOLD, alpha=a, zorder=9)


def draw(c):
    t = c.t
    # slow camera: drift in and slightly sideways through the reel
    total = c.beats[-1]["end"]
    cam = P.ease_io(t / total)
    A = ease(c.phase("hook", 0.0, 0.22)) * (1 - ease(c.phase("test", 0.0, 0.15)))
    T = ease(c.phase("test", 0.08, 0.28)) * (1 - ease(c.phase("math", 0.0, 0.18)))
    M = ease(c.phase("math", 0.08, 0.3))

    if A > 0.01:
        dax = c.area(lerp(0.12, -0.05, cam), lerp(-0.08, 0.0, cam), lerp(5.95, 5.6, cam), box=TALL)
        sets(dax, A, t)
        mid_lab_y = -2.3
        if c.at("hook") and not c.at("relation"):
            ha = ease(c.phase("hook", 0.35, 0.6)) * A
            P.label(dax, 0, 0.0, "?", GOLD, 90, ha, glow_col=GOLD)
        if c.at("relation") and not c.at("rule"):
            allp = ease(c.phase("relation", 0.05, 0.45))
            for i in range(3):
                for j in range(3):
                    arrow(dax, i, j, LTGREY, A * 0.35 * allp, prog=allp, lw=2, glow=False)
            ra = ease(c.phase("relation", 0.55, 0.85))
            for k, (i, j) in enumerate(REL):
                arrow(dax, i, j, CYAN, A, prog=ease(c.phase("relation", 0.55 + 0.07 * k, 0.75 + 0.07 * k)))
            P.label(dax, 0, mid_lab_y, "9 possible arrows — pick ANY", CYAN, 26, A * ra)
        if c.at("rule"):
            for k, (i, j) in enumerate(F_ARROWS):
                if c.at("break") and not c.at("share") and i == 2:
                    continue
                pr = 1.0 if c.at("break") else ease(c.phase("rule", 0.1 + 0.18 * k, 0.35 + 0.18 * k))
                arrow(dax, i, j, GOLD, A * (0.45 if (c.at("break") and not c.at("share")) else 1), prog=pr)
            if c.at("rule") and not c.at("break"):
                for k in range(3):
                    tick(dax, SA - 1.05, YS[k] - 0.0, A * ease(c.phase("rule", 0.45 + 0.12 * k, 0.6 + 0.12 * k)))
                P.label(dax, 0, mid_lab_y, "each x → exactly ONE arrow", GOLD, 27, A * ease(c.phase("rule", 0.5, 0.8)),
                        glow_col=GOLD)
        if c.at("break") and not c.at("share"):
            b1 = ease(c.phase("break", 0.05, 0.35))
            arrow(dax, 1, 2, PINK, A, prog=b1)
            cross(dax, SA - 1.05, YS[1], A * ease(c.phase("break", 0.25, 0.4)))
            P.label(dax, 0.05, 1.95, "two images — NO", PINK, 26, A * ease(c.phase("break", 0.2, 0.4)))
            b2 = ease(c.phase("break", 0.5, 0.7))
            if b2 > 0:
                arrow(dax, 2, 1, PINK, A * 0.6 * b2, prog=1.0, lw=2.5, glow=False, ls=(0, (4, 4)))
                cross(dax, SA - 1.05, YS[2], A * b2)
                P.label(dax, 0.05, -1.95, "no image — NO", PINK, 26, A * b2)
        if c.at("share"):
            sh = ease(c.phase("share", 0.15, 0.45))
            pul = 0.5 + 0.5 * math.sin(t * 6)
            for k in range(6):
                dax.add_patch(Ellipse((SB, YS[1]), 0.55 + k * 0.09 + 0.05 * pul, 0.55 + k * 0.09 + 0.05 * pul,
                                      color=GREEN, alpha=A * sh * 0.07, lw=0, zorder=5))
            tick(dax, SB + 0.95, YS[1] + 0.35, A * sh)
            P.label(dax, 0, mid_lab_y, "many-one is fine ✓", GREEN, 26, A * ease(c.phase("share", 0.35, 0.6)),
                    glow_col=GREEN)
            P.label(dax, 0, 2.25, "f(x) = x²", GOLD, 30, A * ease(c.phase("share", 0.05, 0.3)), glow_col=GOLD)

    if T > 0.01:
        dax = c.area(0.0, 0.0, 6.0, box=TALL)
        sweep = (t - c.beat("test")["start"]) * 1.6 - math.pi / 2
        la = ease(c.phase("test", 0.15, 0.35)) * T
        ra = ease(c.phase("test", 0.45, 0.65)) * T
        if la > 0.01:
            mini_graph(dax, -1.55, la, "fn", sweep)
            P.label(dax, -1.55, 2.3, "y = x²", GREEN, 28, la, glow_col=GREEN)
            P.label(dax, -1.55, -2.38, "1 hit — passes", GREEN, 26, la)
        if ra > 0.01:
            mini_graph(dax, 1.55, ra, "no", sweep)
            P.label(dax, 1.55, 2.3, "y² = x", PINK, 28, ra, glow_col=PINK)
            P.label(dax, 1.55, -2.38, "2 hits — fails", PINK, 26, ra)
        dax.plot([0, 0], [-2.2, 2.2], color=LTGREY, lw=1, alpha=0.25 * T, zorder=3)

    if M > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        grid = relation_grid()
        cols, rows, sp = 32, 16, 0.168
        xs = (np.arange(512) % cols - (cols - 1) / 2) * sp
        ys = 0.25 - (np.arange(512) // cols - (rows - 1) / 2) * sp
        fn = np.array(grid)
        reveal = ease(c.phase("math", 0.1, 0.45))
        n_show = int(512 * reveal)
        dax.scatter(xs[:n_show][~fn[:n_show]], ys[:n_show][~fn[:n_show]], s=40, color=CYAN, alpha=0.5 * M,
                    linewidths=0, zorder=5)
        ga = ease(c.phase("math", 0.45, 0.65)) * M
        dax.scatter(xs[fn], ys[fn], s=260, color=GOLD, alpha=0.25 * ga, linewidths=0, zorder=6)
        dax.scatter(xs[fn], ys[fn], s=90, color=GOLD, alpha=ga, linewidths=0, zorder=7)
        if n_show and ga < 0.5:
            dax.scatter(xs[:n_show][fn[:n_show]], ys[:n_show][fn[:n_show]], s=40, color=CYAN, alpha=0.5 * M,
                        linewidths=0, zorder=5)
        P.label(dax, 0, 1.95, "512 relations", CYAN, 34, M * ease(c.phase("math", 0.1, 0.3)), glow_col=CYAN)
        P.label(dax, 0, -1.6, "only 27 are functions", GOLD, 34, ga, glow_col=GOLD)

    c.steps([("2ᵐⁿ relations,  nᵐ functions", 0.0, WHITE),
             ("each x → exactly one image", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "फलन एक विशेष संबंध क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE की तैयारी? इसका जवाब दो!"),
        "hook":     ("हर फलन एक संबंध है, पर हर संबंध फलन नहीं होता। फलन में ख़ास क्या है?",
                     "हर फलन एक संबंध है… पर हर संबंध फलन नहीं। क्यों?"),
        "relation": ("ए से बी तक संबंध, तीरों का कोई भी समूह है। यहाँ नौ तीर संभव हैं।",
                     "संबंध = A × B का कोई भी उपसमुच्चय  (3 × 3 = 9 युग्म)"),
        "rule":     ("फलन में एक शर्त जुड़ती है। ए के हर अवयव से ठीक एक तीर निकलता है।",
                     "फलन: A के हर x का ठीक एक प्रतिबिंब B में"),
        "break":    ("किसी अवयव से दो तीर निकलें, या एक भी नहीं, तो वह फलन नहीं रहता।",
                     "एक x से दो तीर — नहीं।  किसी x से तीर नहीं — नहीं।"),
        "share":    ("पर दो अवयवों का प्रतिबिंब एक हो सकता है। माइनस दो और दो, दोनों चार पर जाते हैं।",
                     "बहु-एक फलन मान्य ✓   f(x) = x²:  −2 → 4,  2 → 4"),
        "test":     ("ग्राफ़ पर खड़ी रेखा खींचो। एक बार कटे तो फलन, दो बार कटे तो नहीं।",
                     "ऊर्ध्वाधर रेखा परीक्षण:  y = x² पास,  y² = x फ़ेल"),
        "math":     ("यहाँ पाँच सौ बारह संबंध संभव हैं, पर फलन सिर्फ़ सत्ताईस।",
                     "3-3 अवयव:  2⁹ = 512 संबंध, पर सिर्फ़ 3³ = 27 फलन"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — फलन एक विशेष प्रकार का संबंध क्यों है?

🔗 A से B तक संबंध = A × B का कोई भी उपसमुच्चय — तीरों का कोई भी समूह।
दोनों समुच्चयों में 3-3 अवयव: 3 × 3 = 9 संभव युग्म।

✅ फलन की एक कड़ी शर्त: A के हर x का B में ठीक एक प्रतिबिंब।
❌ एक x से दो तीर → फलन नहीं
❌ किसी x से कोई तीर नहीं → फलन नहीं
✅ दो x का एक ही प्रतिबिंब मान्य (बहु-एक): f(x) = x², −2 → 4, 2 → 4

📈 ग्राफ़ पर: ऊर्ध्वाधर रेखा परीक्षण — y = x² पास, y² = x फ़ेल।

🔢 JEE का पसंदीदा: |A| = m, |B| = n → 2ᵐⁿ संबंध, पर सिर्फ़ nᵐ फलन।
यहाँ: 2⁹ = 512 संबंध, सिर्फ़ 3³ = 27 फलन!

संबंध एवं फलन — JEE Main गणित। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Functions #Relations #JEE2027""",
}
