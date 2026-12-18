"""JEE WHY? — Why does 4s fill before 3d, yet 4s electrons are removed first?  (Atomic Structure · d-block ions)"""
import math

import numpy as np
from matplotlib.patches import FancyBboxPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 191
TITLE = "Why does 4s fill FIRST but leave first?"
TAGS = "JEE Chemistry · Atomic Structure"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",   "Four s fills before three d. Yet in ions, four s electrons leave first. Why?",
               "4s FILLS before 3d… but 4s electrons LEAVE first. Why?", 5.0),
    ("rule",   "Filling follows n plus l. Four s gives four, three d gives five. Lower fills first.",
               "(n + l) rule:  4s → 4 + 0 = 4,   3d → 3 + 2 = 5  →  4s fills first", 5.0),
    ("swap",   "But from scandium on, electrons enter three d, and three d drops below four s.",
               "From Sc onwards 3d gets electrons → 3d drops BELOW 4s in energy", 5.0),
    ("outer",  "Three d is an inner shell. Four s is the outermost shell, farthest from the nucleus.",
               "3d = inner shell (n = 3)  ·  4s = OUTERMOST shell (n = 4)", 4.8),
    ("remove", "Ionisation removes the outermost, highest energy electrons first. Those are four s.",
               "Ionisation removes the OUTERMOST electrons first → 4s goes first", 4.6),
    ("iron",   "Iron is three d six, four s two. Iron two plus is just three d six.",
               "Fe: [Ar] 3d⁶ 4s²  →  Fe²⁺: [Ar] 3d⁶   (not 3d⁴ 4s²)", 6.0),
    ("math",   "So four s is first in, and first out.",
               "4s: first IN, first OUT", 3.0),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """⚛️ JEE WHY? — Why does 4s fill BEFORE 3d, yet 4s electrons are removed FIRST?

📈 Filling (Aufbau, n + l rule): 4s → 4 + 0 = 4, 3d → 3 + 2 = 5 → 4s fills first (K, Ca)

🔄 From Sc onwards electrons enter 3d — and 3d drops BELOW 4s in energy
🎯 3d is an inner shell (n = 3); 4s is the OUTERMOST shell (n = 4)
⚡ Ionisation removes the outermost electrons first → 4s goes first

🧪 Fe: [Ar] 3d⁶ 4s² → Fe²⁺: [Ar] 3d⁶ (not 3d⁴ 4s²) → Fe³⁺: [Ar] 3d⁵

4s: first IN, first OUT.

Atomic Structure + d-block ions — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #AtomicStructure #ElectronicConfiguration #Chemistry #JEE2027"""

NUC, D_COL, S_COL, E_COL = "#ff6b6b", "#a98bff", "#2ad4ff", "#ffd23f"
R4S = 1.30                      # 4s shell radius (3D units, schematic)
D_LEN = 0.62                    # 3d lobe reach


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


def atom3d(c, a, azim, d_fill=0.0, s_in=1.0, s_out=0.0, s_glow=0.0, d_glow=0.0):
    """Schematic atom: nucleus, compact 3d cloverleaf (n = 3), big 4s shell (n = 4) with its two electrons.
    s_in: 4s electrons arriving (0→1); s_out: 4s electrons flying away (0→1); d_fill: 3d electrons shown."""
    elev = 16
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.75, zoom=1.6, box=[0.0, 0.365, 1.0, 0.425])
    vv = view_vec(elev, azim)
    items = []
    # 4s shell: translucent sphere + two great-circle rings
    u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    X, Y, Z = R4S * np.cos(u) * np.sin(v), R4S * np.sin(u) * np.sin(v), R4S * np.cos(v)
    sh_a = a * (0.10 + 0.08 * s_glow)
    a3.plot_surface(X, Y, Z, color=S_COL, alpha=sh_a, linewidth=0, shade=True, zorder=2)
    th = np.linspace(0, 2 * np.pi, 120)
    for ring in ((R4S * np.cos(th), R4S * np.sin(th), 0 * th), (R4S * np.cos(th), 0 * th, R4S * np.sin(th))):
        a3.plot(*ring, color=S_COL, lw=1.6 + 1.4 * s_glow, alpha=a * (0.45 + 0.4 * s_glow), zorder=3)
    # 3d: d(x²−y²)-like cloverleaf, tilted so it reads as 3D
    tilt = math.radians(25)
    for k in range(4):
        ang = math.pi / 4 + k * math.pi / 2
        d = np.array([math.cos(ang), math.sin(ang) * math.cos(tilt), math.sin(ang) * math.sin(tilt)])
        ctr = d * D_LEN * 0.55
        items.append((ctr @ vv, lambda ctr=ctr, d=d: lobe(a3, ctr, d, D_LEN * 0.55, 0.22, D_COL,
                                                         a * (0.55 + 0.3 * d_glow), 20 + ctr @ vv * 5)))
        if d_fill > 0.01:
            q = ctr + d * 0.12
            items.append((q @ vv + 0.02, lambda q=q: P.ball3d(a3, *q, 0.08, "#e6dcff", alpha=a * d_fill,
                                                             zorder=21 + q @ vv * 5, n=12)))
    items.append((0.0, lambda: P.ball3d(a3, 0, 0, 0, 0.16, NUC, alpha=a, zorder=20)))
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    # 4s electrons on the shell (orbiting), arriving from far / leaving to far
    pts = []
    for k in range(2):
        ph = c.t * 0.9 + k * math.pi
        dirv = np.array([math.cos(ph), math.sin(ph) * 0.6, math.sin(ph) * 0.8 * (1 if k else -1) * 0.5 + 0.35])
        dirv /= np.linalg.norm(dirv)
        r = lerp(2.6, R4S, ease(s_in)) + 1.3 * ease(s_out)
        al = a * ease(s_in) * (1 - ease(s_out))
        if al > 0.01:
            p = dirv * r
            front = p @ vv > 0
            P.ball3d(a3, *p, 0.14, E_COL, alpha=al, zorder=40 if front else 1, n=26)
            pts.append(p)
    return a3, pts


def boxes(dax, x0, y, n, w, ups, downs, a, col, lab, lab_col=WHITE, gone=0.0, arrow_size=28):
    """n orbital boxes from x0; ups/downs = number of ↑ / ↓ arrows (Hund: singles first)."""
    for k in range(n):
        dax.add_patch(FancyBboxPatch((x0 + k * w, y - w * 0.55), w, w * 1.1, boxstyle="round,pad=0,rounding_size=0.04",
                                     facecolor="#101d3a", edgecolor=col, lw=2.2, alpha=a, zorder=6))
        for s, has in ((-1, k < ups), (1, k < downs)):
            if has:
                yy = y + 0.9 * gone
                al = a * (1 - gone)
                if al > 0.01:
                    P.label(dax, x0 + k * w + w / 2 + s * w * 0.17, yy, "↑" if s < 0 else "↓", E_COL, arrow_size, al,
                            zorder=8)
    P.label(dax, x0 + n * w / 2, y - w * 0.55 - 0.28, lab, lab_col, 26, a)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("rule", 0.0, 0.15)))
    E = ease(c.phase("rule", 0.05, 0.25)) * (1 - ease(c.phase("outer", 0.0, 0.15)))
    A2 = ease(c.phase("outer", 0.05, 0.25)) * (1 - ease(c.phase("iron", 0.0, 0.15)))
    F = ease(c.phase("iron", 0.05, 0.22)) * (1 - ease(c.phase("math", 0.0, 0.25)))
    D = ease(c.phase("math", 0.1, 0.4))

    # ---- scene A: the paradox — 4s electrons arrive first … and leave first
    if A > 0.01:
        s_in = c.phase("hook", 0.1, 0.4)
        s_out = c.phase("hook", 0.6, 0.85)
        atom3d(c, A, -60 + 10 * t, d_fill=0.0, s_in=s_in, s_out=s_out, s_glow=0.6)
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.95, "4s fills FIRST", GREEN, 32, A * ease(c.phase("hook", 0.2, 0.4)) * (1 - ease(c.phase("hook", 0.55, 0.65))),
                glow_col=GREEN)
        P.label(dax, 0, 1.95, "4s leaves FIRST ?!", PINK, 32, A * ease(c.phase("hook", 0.65, 0.8)), glow_col=PINK)
        P.label(dax, 0, -0.75, "3d", D_COL, 32, A * ease(c.phase("hook", 0.3, 0.5)))
        P.label(dax, 1.85, -1.35, "4s shell", S_COL, 32, A * ease(c.phase("hook", 0.3, 0.5)))

    # ---- scene E: energy ladder — (n + l) order for K, Ca, then the swap from Sc
    if E > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        sw = ease(c.phase("swap", 0.25, 0.75)) if c.at("swap") else 0.0
        y4s, y3d = lerp(-0.85, 0.45, sw), lerp(0.75, -1.15, sw)
        # energy axis
        dax.annotate("", xy=(-2.6, 1.55), xytext=(-2.6, -1.9),
                     arrowprops=dict(arrowstyle="-|>,head_length=0.8,head_width=0.4", color=LTGREY, lw=3, alpha=E))
        P.label(dax, -2.25, 1.85, "Energy", LTGREY, 24, E)
        w = 0.6
        # 4s: one box
        n4 = 0 if not c.at("rule") else (1 if c.phase("rule", 0.55, 1) > 0 else 0) + (1 if c.phase("rule", 0.75, 1) > 0 else 0)
        if c.at("swap"):
            n4 = 2
        boxes(dax, -1.85, y4s, 1, w, int(n4 >= 1), int(n4 >= 2), E, S_COL, "4s", S_COL, arrow_size=36)
        # 3d: five boxes
        boxes(dax, -0.45, y3d, 5, w, 1 if c.phase("swap", 0.65, 1) > 0 else 0, 0, E, D_COL, "3d", D_COL, arrow_size=36)
        ra = ease(c.phase("rule", 0.15, 0.4)) * E * (1 - sw)
        P.label(dax, -1.55, y4s + 0.6, "n + l = 4", S_COL, 26, ra)
        P.label(dax, 1.05, y3d + 0.6, "n + l = 5", D_COL, 26, ra)
        if not c.at("swap"):
            P.label(dax, 0.9, -1.75, "K, Ca: 4s fills first", GREEN, 28, ease(c.phase("rule", 0.5, 0.75)) * E, glow_col=GREEN)
        else:
            P.label(dax, 0.9, 1.85, "Sc onwards", GOLD, 32, ease(c.phase("swap", 0.05, 0.25)) * E, glow_col=GOLD)
            P.label(dax, 1.05, 0.45, "3d now LOWER\nthan 4s", PINK, 28, ease(c.phase("swap", 0.7, 0.9)) * E)
            P.label(dax, 0.9, 1.3, "Sc: [Ar] 3d¹ 4s²", WHITE, 26, ease(c.phase("swap", 0.75, 0.95)) * E)

    # ---- scene A2: 3d is inner (n = 3), 4s is outermost (n = 4) → 4s electrons go first
    if A2 > 0.01:
        s_out = c.phase("remove", 0.35, 0.8) if c.at("remove") else 0.0
        _, pts = atom3d(c, A2, -40 + 10 * (t - c.beat("outer")["start"]), d_fill=1.0, s_in=1.0, s_out=s_out,
                        s_glow=0.5 + 0.5 * math.sin(t * 5) if c.at("remove") else 0.3,
                        d_glow=0.4 if not c.at("remove") else 0.0)
        dax = c.area(0.0, 0.0, 6.0)
        oa = ease(c.phase("outer", 0.15, 0.4)) * A2
        P.label(dax, -1.95, -1.85, "3d: inner\nn = 3", D_COL, 28, oa, glow_col=D_COL)
        P.label(dax, 1.85, -1.85, "4s: outermost\nn = 4", S_COL, 28, ease(c.phase("outer", 0.4, 0.65)) * A2, glow_col=S_COL)
        if c.at("remove"):
            P.label(dax, 0, 1.95, "4s electrons leave first", GOLD, 30, ease(c.phase("remove", 0.1, 0.35)) * A2, glow_col=GOLD)
            P.label(dax, 2.3, 1.3, "− 2e⁻", PINK, 32, ease(c.phase("remove", 0.6, 0.85)) * A2)
        else:
            P.label(dax, 0, 1.95, "farther = higher energy", WHITE, 28, ease(c.phase("outer", 0.6, 0.85)) * A2)

    # ---- scene F: iron → Fe²⁺
    if F > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        gone = ease(c.phase("iron", 0.45, 0.7))
        P.label(dax, 0, 1.9, "Fe   [Ar] 3d⁶ 4s²", WHITE, 32, F * (1 - gone))
        P.label(dax, 0, 1.9, "Fe²⁺   [Ar] 3d⁶", GOLD, 34, F * gone, glow_col=GOLD)
        w = 0.62
        boxes(dax, -2.45, 0.45, 5, w, 5, 1, F, D_COL, "3d", D_COL, arrow_size=38)
        boxes(dax, 1.5, 0.45, 1, w, 1, 1, F, S_COL, "4s", S_COL, gone=gone, arrow_size=38)
        P.label(dax, 2.45, 1.4, "− 2e⁻", PINK, 30, F * ease(c.phase("iron", 0.5, 0.7)))
        na = ease(c.phase("iron", 0.72, 0.9)) * F
        P.label(dax, 0, -1.2, "✓ 3d⁶ stays", GREEN, 32, na)
        P.label(dax, 0, -1.9, "✗ not 3d⁴ 4s²", PINK, 32, ease(c.phase("iron", 0.8, 0.95)) * F)

    # ---- scene D: the result
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.2, "4s", S_COL, 70, D, glow_col=S_COL)
        P.label(dax, 0, -0.2, "first IN", GREEN, 44, D, glow_col=GREEN)
        P.label(dax, 0, -1.3, "first OUT", PINK, 44, ease(c.phase("math", 0.3, 0.6)), glow_col=PINK)

    c.steps([("filling: n + l  →  4s before 3d", 0.0, WHITE),
             ("ions: outermost 4s lost first", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "4s पहले भरता, पहले निकलता क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":   ("फ़ोर एस, थ्री डी से पहले भरता है। पर आयनों में फ़ोर एस इलेक्ट्रॉन पहले निकलते हैं। क्यों?",
                   "4s, 3d से पहले भरता है… पर आयन बनते समय 4s इलेक्ट्रॉन पहले निकलते हैं। क्यों?"),
        "rule":   ("भरने का क्रम एन प्लस एल से। फ़ोर एस का चार, थ्री डी का पाँच। कम वाला पहले।",
                   "(n + l) नियम:  4s → 4 + 0 = 4,  3d → 3 + 2 = 5  →  4s पहले"),
        "swap":   ("पर स्कैंडियम से थ्री डी भरने लगता है, और उसकी ऊर्जा फ़ोर एस से कम हो जाती है।",
                   "Sc से आगे 3d भरता है → 3d की ऊर्जा 4s से कम हो जाती है"),
        "outer":  ("थ्री डी अंदर का कोश है। फ़ोर एस सबसे बाहरी कोश है, नाभिक से सबसे दूर।",
                   "3d = अंदर का कोश (n = 3)  ·  4s = सबसे बाहरी कोश (n = 4)"),
        "remove": ("आयनन में सबसे बाहरी, सबसे ज़्यादा ऊर्जा वाले इलेक्ट्रॉन पहले निकलते हैं। यानी फ़ोर एस।",
                   "आयनन में सबसे बाहरी इलेक्ट्रॉन पहले निकलते हैं → पहले 4s"),
        "iron":   ("आयरन है थ्री डी सिक्स, फ़ोर एस टू। आयरन टू प्लस में बस थ्री डी सिक्स बचता है।",
                   "Fe: [Ar] 3d⁶ 4s²  →  Fe²⁺: [Ar] 3d⁶   (3d⁴ 4s² नहीं)"),
        "math":   ("यानी फ़ोर एस, पहले अंदर और पहले बाहर।",
                   "4s: पहले अंदर, पहले बाहर"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚛️ JEE WHY? (हिंदी) — 4s, 3d से पहले भरता है, फिर भी 4s इलेक्ट्रॉन पहले क्यों निकलते हैं?

📈 भरने का क्रम (आउफ़बाउ, n + l नियम): 4s → 4 + 0 = 4, 3d → 3 + 2 = 5 → 4s पहले (K, Ca)

🔄 Sc से आगे इलेक्ट्रॉन 3d में जाते हैं — और 3d की ऊर्जा 4s से कम हो जाती है
🎯 3d अंदर का कोश है (n = 3); 4s सबसे बाहरी कोश है (n = 4)
⚡ आयनन में सबसे बाहरी इलेक्ट्रॉन पहले निकलते हैं → पहले 4s

🧪 Fe: [Ar] 3d⁶ 4s² → Fe²⁺: [Ar] 3d⁶ (3d⁴ 4s² नहीं) → Fe³⁺: [Ar] 3d⁵

4s: पहले अंदर, पहले बाहर।

परमाणु की संरचना + d-ब्लॉक आयन — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #AtomicStructure #Chemistry #JEE2027""",
}
