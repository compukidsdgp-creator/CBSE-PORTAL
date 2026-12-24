"""NEET WHY? — Why is xylem called a complex tissue?  (Anatomy of Flowering Plants · Tissues)"""
import math

import numpy as np
from matplotlib.colors import LightSource
from matplotlib.patches import Circle, FancyArrowPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 261
TITLE = "Why is xylem a COMPLEX tissue?"
TAGS = "NEET Biology · Anatomy of Flowering Plants"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                  "NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Parenchyma is a simple tissue. Why is xylem a complex tissue?",
                 "Parenchyma: SIMPLE tissue.  Xylem: COMPLEX tissue.  Why?", 4.8),
    ("simple",   "A simple tissue has only one type of cell. Xylem has four different types.",
                 "SIMPLE tissue: ONE cell type.  Xylem: FOUR different cell types", 4.4),
    ("tracheid", "First, tracheids. Long dead cells with thick lignified walls and tapering ends.",
                 "① TRACHEIDS: elongated, DEAD, thick lignified walls, tapering ends", 4.8),
    ("vessel",   "Second, vessels. Dead cells joined end to end into long tubes.",
                 "② VESSELS: dead vessel members joined end to end → long tube (angiosperms)", 5.0),
    ("fibre",    "Third, xylem fibres. Walls so thick that the lumen almost disappears. They give strength.",
                 "③ XYLEM FIBRES: very thick walls, lumen almost obliterated → strength", 4.8),
    ("paren",    "Fourth, xylem parenchyma. The only living cells. They store starch and fat.",
                 "④ XYLEM PARENCHYMA: LIVING, thin cellulose walls → store starch, fat", 5.0),
    ("math",     "Four cell types, working as one unit for water and support. That's complex.",
                 "Many cell types + ONE unit (water + support) = COMPLEX tissue", 5.0),
    ("end",      "Follow C B S E Mock for more NEET why videos.",
                 "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why is xylem called a COMPLEX tissue?

🟢 SIMPLE tissue = only ONE type of cell (parenchyma, collenchyma, sclerenchyma)
🔵 COMPLEX tissue = MORE than one type of cell, working together as ONE unit

Xylem has FOUR kinds of elements:
1️⃣ Tracheids — elongated, dead, thick lignified walls, tapering ends
2️⃣ Vessels — vessel members joined end to end into long tubes; dead (absent in gymnosperms)
3️⃣ Xylem fibres — very thick walls, lumen almost obliterated → strength
4️⃣ Xylem parenchyma — the only LIVING cells; thin cellulose walls; store starch, fat, tannins

➡️ 4 cell types + 1 job (conduct water & minerals + give support) = COMPLEX tissue (phloem too!)

Anatomy of Flowering Plants — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #PlantAnatomy #Xylem #Biology"""

TRA, VES, FIB, PAR = "#ff9f43", "#a98bff", "#ff5fa2", "#3ddc97"
WATER = "#7fe3ff"
LS = LightSource(azdeg=315, altdeg=45)
LEFT = [0.0, 0.405, 0.56, 0.425]
MID = [0.22, 0.405, 0.56, 0.425]
CHIPS = (("Tracheid", TRA, "tracheid"), ("Vessel", VES, "vessel"), ("Fibre", FIB, "fibre"),
         ("Parenchyma", PAR, "paren"))


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


# ---------------------------------------------------------------- 3D cell shapes (surfaces of revolution)
def revolve(a3, x, y, zs, rs, color, alpha, z, n=26):
    u = np.linspace(0, 2 * np.pi, n)
    X = x + rs[:, None] * np.cos(u)[None, :]
    Y = y + rs[:, None] * np.sin(u)[None, :]
    Z = np.repeat(zs[:, None], n, axis=1)
    a3.plot_surface(X, Y, Z, color=color, shade=True, lightsource=LS, linewidth=0, antialiased=True,
                    alpha=max(0.0, min(1.0, alpha)), zorder=z)


def spindle(h, r, taper, m=40):
    """Elongated cell with tapering (pointed) ends: radius r, half-length h."""
    zs = np.linspace(-h, h, m)
    rs = r * np.clip((h - np.abs(zs)) / taper, 0, 1) ** 0.75
    return zs, rs


def tracheid(a3, x, y, zc, h, a, vv, zb=20, pits=True, s=1.0):
    zs, rs = spindle(h, 0.16 * s, 0.55 * h)
    revolve(a3, x, y, zc + zs, rs, TRA, a, zb)
    if pits and a > 0.05:                      # bordered pits on the side facing the viewer
        front = math.atan2(vv[1], vv[0])
        for k in range(7):
            zz = -0.42 * h + 0.14 * h * k
            for du in (-0.45, 0.0, 0.45):
                u = front + du + 0.2 * (k % 2)
                r = 0.16 * s * min(1, (h - abs(zz)) / (0.55 * h)) ** 0.75 * 1.02
                a3.scatter(x + r * math.cos(u), y + r * math.sin(u), zc + zz, s=16 * s, color="#5a2e0a",
                           alpha=a * 0.9, depthshade=False, zorder=zb + 0.5)


def fibre(a3, x, y, zc, h, a, zb=20, s=1.0):
    zs, rs = spindle(h, 0.085 * s, 0.75 * h)
    revolve(a3, x, y, zc + zs, rs, FIB, a, zb)


def vessel(a3, x, y, zc, h, a, t, zb=20, water=0.0, s=1.0, n_mem=4):
    """Vessel members stacked end to end; perforation plates (rims) and annular lignin rings."""
    R = 0.26 * s
    L = 2 * h / n_mem
    u = np.linspace(0, 2 * np.pi, 40)
    for k in range(n_mem):
        z0 = zc - h + k * L
        zs = np.linspace(z0, z0 + L, 10)
        bulge = 1 + 0.06 * np.sin(np.pi * (zs - z0) / L)
        revolve(a3, x, y, zs, R * bulge, VES, a * 0.55, zb)
        for f in (0.33, 0.66):                 # annular thickenings
            zz = z0 + f * L
            a3.plot(x + R * 1.06 * np.cos(u), y + R * 1.06 * np.sin(u), np.full_like(u, zz), color="#5b3fb0",
                    lw=2.2 * s, alpha=a, zorder=zb + 0.3)
        a3.plot(x + R * 1.0 * np.cos(u), y + R * 1.0 * np.sin(u), np.full_like(u, z0), color="#e4dbff",
                lw=3.2 * s, alpha=a, zorder=zb + 0.4)
    a3.plot(x + R * np.cos(u), y + R * np.sin(u), np.full_like(u, zc + h), color="#e4dbff", lw=3.2 * s, alpha=a,
            zorder=zb + 0.4)
    if water > 0.01:
        rng = np.random.default_rng(3)
        n = 26
        ph, rr, an = rng.random(n), rng.random(n) * 0.6 * R, rng.random(n) * 2 * np.pi
        zz = zc - h + ((ph + 0.22 * t) % 1.0) * 2 * h
        a3.scatter(x + rr * np.cos(an), y + rr * np.sin(an), zz, s=34 * s, color=WATER, alpha=water * a,
                   depthshade=False, zorder=zb + 0.6)


def parenchyma(a3, x, y, zc, h, a, zb=20, s=1.0, n_cell=4, nuclei=True):
    """A column of short, living, thin-walled cells, each with a nucleus."""
    R = 0.15 * s
    L = 2 * h / n_cell
    for k in range(n_cell):
        z0 = zc - h + k * L
        zs = np.linspace(-L / 2, L / 2, 14)
        rs = R * (1 - (np.abs(zs) / (L / 2)) ** 6) ** 0.25
        revolve(a3, x, y, z0 + L / 2 + zs, rs * 0.96, PAR, a * 0.45, zb, n=22)
        if nuclei:
            P.ball3d(a3, x + 0.02 * s, y, z0 + L / 2 + 0.03 * L, 0.06 * s, "#14532d", alpha=a, n=14, zorder=zb + 0.5)


# ---------------------------------------------------------------- the bundle (all four together)
BUNDLE = [  # (kind, x, y, half-length)
    ("ves", 0.0, 0.0, 1.05), ("tra", 0.44, 0.10, 0.95), ("tra", -0.36, 0.26, 0.9), ("tra", -0.12, -0.44, 0.92),
    ("fib", 0.30, -0.36, 1.0), ("fib", -0.44, -0.18, 0.98), ("fib", 0.14, 0.44, 0.96),
    ("par", 0.52, -0.12, 0.72), ("par", -0.30, 0.48, 0.70),
]
KCOL = {"ves": VES, "tra": TRA, "fib": FIB, "par": PAR}


def bundle(c, box, a, azim, t, lim=1.0, explode=0.0, water=0.0, zoom=1.0, elev=14, focus=None):
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=lim, box=box, zoom=zoom)
    vv = view_vec(elev, azim)
    items = []
    for kind, x, y, h in BUNDLE:
        f = 1 + 0.9 * explode
        px, py = x * f, y * f
        d = px * vv[0] + py * vv[1]
        aa = a * (1.0 if focus is None or focus == kind else 0.22)
        items.append((d, kind, px, py, h, aa))
    for d, kind, px, py, h, aa in sorted(items, key=lambda it: it[0]):
        zb = 20 + d * 5
        if kind == "ves":
            vessel(a3, px, py, 0.0, h, aa, t, zb, water=water, s=0.85, n_mem=4)
        elif kind == "tra":
            tracheid(a3, px, py, 0.0, h, aa, vv, zb, pits=False, s=0.9)
            if water > 0.01:
                rng = np.random.default_rng(int(px * 100) % 97)
                ph = rng.random(6)
                zz = -0.6 * h + ((ph + 0.15 * t) % 1.0) * 1.2 * h
                a3.scatter(np.full(6, px), np.full(6, py), zz, s=30, color=WATER, alpha=water * aa,
                           depthshade=False, zorder=zb + 0.6)
        elif kind == "fib":
            fibre(a3, px, py, 0.0, h, aa, zb, s=1.0)
        else:
            parenchyma(a3, px, py, 0.0, h, aa, zb, s=0.9, n_cell=4)
    return a3


def simple_tissue(c, box, a, azim, lim=1.0, zoom=1.0, elev=14):
    """Parenchyma: identical living cells packed together."""
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=lim, box=box, zoom=zoom)
    vv = view_vec(elev, azim)
    pts = []
    for iz, zz in enumerate((-0.78, -0.26, 0.26, 0.78)):
        for ix in (-1, 0, 1):
            for iy in (-1, 0, 1):
                if abs(ix) + abs(iy) == 2:
                    continue
                off = 0.18 * (iz % 2)
                pts.append((ix * 0.42 + off, iy * 0.42, zz))
    for p in sorted(pts, key=lambda p: np.dot(p, vv)):
        d = np.dot(p, vv)
        P.ball3d(a3, *p, 0.22, PAR, alpha=a, n=18, zorder=20 + d * 5)
    return a3


# ---------------------------------------------------------------- 2.5D cross-sections
def section(dax, x, y, R, wall, col, a, living=False, label_lumen=True):
    P.shadow(dax, x + 0.04, y - R - 0.12, 2 * R, 0.2, alpha=0.4 * a)
    outer = Circle((x, y), R, facecolor=col, edgecolor="white", lw=1.5, alpha=a, zorder=6)
    dax.add_patch(outer)
    P.glow(outer, col, widths=(16, 8), alpha=0.18)
    dax.add_patch(Circle((x - 0.25 * R, y + 0.3 * R), R * 0.5, color="white", alpha=0.10 * a, lw=0, zorder=6.2))
    ri = R * (1 - wall)
    dax.add_patch(Circle((x, y), ri, facecolor="#d7f7e4" if living else "#0a1226", edgecolor="#ffffff",
                         lw=1.0, alpha=a, zorder=7))
    if living:
        P.sphere(dax, x + 0.18 * ri, y - 0.1 * ri, 0.32 * ri, "#2f7a4a", alpha=a, zorder=8)
        for k in range(5):
            ang = 1.3 * k + 0.4
            P.sphere(dax, x + 0.62 * ri * math.cos(ang), y + 0.62 * ri * math.sin(ang), 0.1 * ri, "#f3e6b5",
                     alpha=a * 0.9, zorder=8)


def element_panel(c, a, key, name, col, wall, living, feats, t):
    """Right-hand column: element name, cross-section, feature list."""
    dax = c.area(0.0, 0.0, 6.0)
    na = ease(c.phase(key, 0.0, 0.18)) * a
    P.label(dax, 1.55, 1.98, name, col, 32 if len(name) < 14 else 27, na, glow_col=col)
    sa = ease(c.phase(key, 0.12, 0.35)) * a
    section(dax, 1.55, 0.78, 0.82, wall, col, sa, living)
    P.label(dax, 1.55, -0.28, "cross-section", LTGREY, 20, sa * 0.9)
    for k, (txt, fc) in enumerate(feats):
        fa = ease(c.phase(key, 0.3 + 0.17 * k, 0.45 + 0.17 * k)) * a
        P.label(dax, 1.55, -0.8 - 0.48 * k, txt, fc, 24, fa)
    return dax


def chips(c, a):
    """Running tally of the four cell types under the picture."""
    for k, (txt, col, key) in enumerate(CHIPS):
        ca = ease(c.phase(key, 0.0, 0.15)) * a
        if ca <= 0.01:
            continue
        x = 0.135 + 0.243 * k
        cur = c.cur["name"] == key
        c.pill(x, 0.362, 0.225, 0.036, col, alpha=ca, fill_alpha=0.95 if cur else 0.75,
               dark="#2a2300" if cur else "#0b1428", lw=3 if cur else 1.8)
        c.text(x, 0.362, txt, size=21, color=col if not cur else WHITE, alpha=ca)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("tracheid", 0.0, 0.14)))
    E = {k: ease(c.phase(k, 0.04, 0.2)) * (1 - ease(c.phase(n, 0.0, 0.14)))
         for k, n in (("tracheid", "vessel"), ("vessel", "fibre"), ("fibre", "paren"), ("paren", "math"))}
    M = ease(c.phase("math", 0.05, 0.25))
    sway = 10 * math.sin(t * 0.4)

    if A > 0.01:
        L = [0.0, 0.405, 0.5, 0.425]
        Rb = [0.5, 0.405, 0.5, 0.425]
        ex = ease(c.phase("simple", 0.2, 0.7))
        simple_tissue(c, L, A, -60 + 12 * t + sway, lim=1.25, zoom=2.25)
        bundle(c, Rb, A, -60 + 12 * t + sway, t, lim=1.25, explode=0.3 * ex, zoom=2.2)
        dax = c.area(0.0, 0.0, 6.0)
        la = ease(c.phase("hook", 0.15, 0.4)) * A
        P.label(dax, -1.5, 2.0, "Parenchyma", PAR, 28, la)
        P.label(dax, 1.5, 2.0, "Xylem", VES, 30, la)
        P.label(dax, -1.5, -1.95, "SIMPLE", WHITE, 30, ease(c.phase("hook", 0.3, 0.55)) * A)
        P.label(dax, 1.5, -1.95, "COMPLEX ?", GOLD, 30, ease(c.phase("hook", 0.55, 0.8)) * A, glow_col=GOLD)
        if c.at("simple"):
            sa = ease(c.phase("simple", 0.1, 0.35)) * A
            P.label(dax, -1.5, 1.6, "1 cell type", WHITE, 26, sa)
            P.label(dax, 1.5, 1.6, "4 cell types", GOLD, 26, ease(c.phase("simple", 0.5, 0.75)) * A, glow_col=GOLD)
        dax.plot([0, 0], [-1.7, 1.4], color=LTGREY, lw=1.2, alpha=0.35 * A, ls=(0, (4, 4)))

    az = -65 + 14 * t
    if E["tracheid"] > 0.01:
        a = E["tracheid"]
        a3 = P.axes3d(c, elev=12, azim=az, lim=0.95, box=LEFT, zoom=1.15)
        h = lerp(0.7, 1.3, ease(c.phase("tracheid", 0.0, 0.4)))
        for dx, dz in ((-0.30, -0.25), (0.30, 0.25)):       # two overlapping tracheids, tapering ends side by side
            tracheid(a3, dx * 1.25, 0.0, dz, h * 0.9, a, view_vec(12, az), zb=20 + dx * 2, s=1.6)
        element_panel(c, a, "tracheid", "TRACHEID", TRA, 0.32, False,
                      (("DEAD · no protoplasm", PINK), ("thick lignified wall", TRA), ("tapering ends · pits", WHITE)), t)
    if E["vessel"] > 0.01:
        a = E["vessel"]
        a3 = P.axes3d(c, elev=14, azim=az, lim=0.95, box=LEFT, zoom=1.15)
        vessel(a3, 0.0, 0.0, 0.0, 1.3, a, t, zb=20, water=ease(c.phase("vessel", 0.55, 0.8)), s=1.75, n_mem=4)
        dax = element_panel(c, a, "vessel", "VESSEL", VES, 0.14, False,
                            (("DEAD members, end to end", PINK), ("wide lumen → water", WATER),
                             ("typical of angiosperms", WHITE)), t)
    if E["fibre"] > 0.01:
        a = E["fibre"]
        a3 = P.axes3d(c, elev=12, azim=az, lim=0.95, box=LEFT, zoom=1.15)
        for k, (dx, dy, dz) in enumerate(((-0.38, 0.1, 0.12), (0.0, -0.1, -0.12), (0.38, 0.1, 0.08))):
            fibre(a3, dx, dy, dz, 1.3, a, zb=20 + k, s=2.1)
        element_panel(c, a, "fibre", "XYLEM FIBRE", FIB, 0.82, False,
                      (("very thick walls", FIB), ("lumen almost gone", WHITE), ("→ mechanical strength", GOLD)), t)
    if E["paren"] > 0.01:
        a = E["paren"]
        a3 = P.axes3d(c, elev=14, azim=az, lim=0.95, box=LEFT, zoom=1.15)
        parenchyma(a3, 0.0, 0.0, 0.0, 1.25, a, zb=20, s=2.7, n_cell=4)
        element_panel(c, a, "paren", "XYLEM PARENCHYMA", PAR, 0.08, True,
                      (("LIVING cells ✓", PAR), ("thin cellulose walls", WHITE), ("store starch, fat", GOLD)), t)

    if M > 0.01:
        bundle(c, MID, M, -60 + 12 * t, t, lim=1.15, explode=0.25, water=ease(c.phase("math", 0.3, 0.6)), zoom=1.5)
        dax = c.area(0.0, 0.0, 6.0)
        la = ease(c.phase("math", 0.1, 0.35)) * M
        for (txt, col), (x, y) in zip(((c_[0], c_[1]) for c_ in CHIPS),
                                      ((-2.15, 1.05), (2.15, 1.05), (-2.15, -0.75), (2.15, -0.75))):
            P.label(dax, x, y, txt, col, 25, la)
        P.label(dax, 0, 2.0, "ONE unit", GOLD, 34, ease(c.phase("math", 0.3, 0.55)) * M, glow_col=GOLD)
        wa = ease(c.phase("math", 0.45, 0.7)) * M
        P.label(dax, -2.15, 0.15, "water ↑", WATER, 26, wa)
        P.label(dax, 2.15, 0.15, "support", WHITE, 26, wa)

    chips(c, 1.0 - ease(c.phase("end", 0.0, 0.2)))
    c.steps([("many cell types + one unit = COMPLEX", 0.5, GOLD)], ys=(0.300,))


HINDI = {
    "title": "जाइलम जटिल ऊतक क्यों है?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("मृदूतक एक सरल ऊतक है। तो जाइलम जटिल ऊतक क्यों है?",
                     "मृदूतक: सरल ऊतक।  जाइलम: जटिल ऊतक।  क्यों?"),
        "simple":   ("सरल ऊतक में सिर्फ़ एक तरह की कोशिकाएँ होती हैं। जाइलम में चार तरह की।",
                     "सरल ऊतक: एक ही प्रकार की कोशिका।  जाइलम: चार प्रकार की कोशिकाएँ"),
        "tracheid": ("पहली, वाहिनिकाएँ। लंबी, मृत कोशिकाएँ, मोटी लिग्निनयुक्त भित्ति और नुकीले सिरे।",
                     "① वाहिनिकाएँ: लंबी, मृत, मोटी लिग्निनयुक्त भित्ति, नुकीले सिरे"),
        "vessel":   ("दूसरी, वाहिकाएँ। मृत कोशिकाएँ सिरे से सिरा जुड़कर लंबी नली बनाती हैं।",
                     "② वाहिकाएँ: मृत सदस्य सिरे से सिरा जुड़े → लंबी नली (आवृतबीजी)"),
        "fibre":    ("तीसरी, जाइलम तंतु। भित्ति इतनी मोटी कि अवकाशिका लगभग ख़त्म। ये मज़बूती देते हैं।",
                     "③ जाइलम तंतु: बहुत मोटी भित्ति, अवकाशिका लगभग लुप्त → मज़बूती"),
        "paren":    ("चौथी, जाइलम मृदूतक। सिर्फ़ यही जीवित कोशिकाएँ हैं, जो मंड और वसा जमा करती हैं।",
                     "④ जाइलम मृदूतक: जीवित, पतली सेलुलोस भित्ति → मंड, वसा का संचय"),
        "math":     ("चार तरह की कोशिकाएँ, एक इकाई बनकर पानी पहुँचाती हैं और सहारा देती हैं। यही जटिल ऊतक है।",
                     "कई प्रकार की कोशिकाएँ + एक इकाई (जल + सहारा) = जटिल ऊतक"),
        "end":      ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — जाइलम को जटिल ऊतक क्यों कहते हैं?

🟢 सरल ऊतक = सिर्फ़ एक प्रकार की कोशिकाएँ (मृदूतक, स्थूलकोण ऊतक, दृढ़ ऊतक)
🔵 जटिल ऊतक = एक से ज़्यादा प्रकार की कोशिकाएँ, जो मिलकर एक इकाई की तरह काम करती हैं

जाइलम के चार अवयव:
1️⃣ वाहिनिकाएँ — लंबी, मृत, मोटी लिग्निनयुक्त भित्ति, नुकीले सिरे
2️⃣ वाहिकाएँ — वाहिका सदस्य सिरे से सिरा जुड़कर लंबी नली; मृत (अनावृतबीजी में नहीं होतीं)
3️⃣ जाइलम तंतु — बहुत मोटी भित्ति, अवकाशिका लगभग लुप्त → मज़बूती
4️⃣ जाइलम मृदूतक — एकमात्र जीवित कोशिकाएँ; पतली सेलुलोस भित्ति; मंड, वसा, टैनिन का संचय

➡️ 4 प्रकार की कोशिकाएँ + 1 काम (जल व खनिज का संवहन + सहारा) = जटिल ऊतक (फ्लोएम भी!)

पुष्पी पादपों का शारीर — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #PlantAnatomy #Xylem""",
}
