"""NEET WHY? — Why are mitochondria called the powerhouse of the cell?  (Cell: The Unit of Life · Respiration)"""
import functools
import math

import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 263
TITLE = "Why are mitochondria the cell's POWERHOUSE?"
TAGS = "NEET Biology · Cell: The Unit of Life"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                  "NEET aspirants — can you answer this?", 2.6),
    ("hook",      "Why are mitochondria called the powerhouse of the cell? What power do they make?",
                  "Mitochondria = 'powerhouse of the cell'. But WHAT power do they make?", 4.6),
    ("structure", "Two membranes. The inner one folds into cristae, around the matrix.",
                  "Double membrane: outer smooth, inner folded into CRISTAE; inside = MATRIX", 4.8),
    ("krebs",     "In the matrix, the Krebs cycle strips electrons from pyruvate onto N A D H.",
                  "Pyruvate → matrix → Krebs cycle → e⁻ loaded onto NADH + FADH₂", 5.4),
    ("pump",      "The chain on the cristae passes electrons along and pumps protons out.",
                  "Inner membrane: ETS passes e⁻ along → pumps H⁺ into the intermembrane space", 5.0),
    ("synthase",  "Protons rush back through A T P synthase, turning A D P into A T P.",
                  "H⁺ flow back through ATP synthase (F₀–F₁):  ADP + Pi → ATP", 5.4),
    ("oxygen",    "Oxygen takes the last electrons, forming water. No oxygen, no A T P.",
                  "O₂ = final e⁻ acceptor → H₂O.  No O₂ → the chain stops", 4.6),
    ("count",     "Of thirty eight A T P per glucose, thirty six are made here.",
                  "1 glucose → 38 ATP (NCERT):  36 made inside mitochondria", 4.8),
    ("math",      "More folds, more membrane, more A T P. That's the powerhouse.",
                  "More cristae → more membrane → more ATP = POWERHOUSE", 4.4),
    ("end",       "Follow C B S E Mock for more NEET why videos.",
                  "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """⚡ NEET WHY? — Why are mitochondria called the POWERHOUSE of the cell?

Because they make most of the cell's energy currency — ATP.

1️⃣ Double membrane: outer smooth, inner folded into CRISTAE; inside = MATRIX
2️⃣ Matrix: Krebs cycle strips electrons from pyruvate → NADH + FADH₂
3️⃣ Cristae: ETS passes e⁻ along and pumps H⁺ into the intermembrane space
4️⃣ H⁺ flow back through ATP synthase (F₀–F₁) → ADP + Pi → ATP
5️⃣ O₂ is the final e⁻ acceptor → H₂O (no O₂ → no ATP from the chain)

📊 1 glucose → 38 ATP (NCERT) — 36 of them made inside mitochondria
➡️ More cristae = more membrane = more ATP

Cell: The Unit of Life + Respiration in Plants — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #Mitochondria #CellBiology #Biology"""

# ---------------------------------------------------------------- numbers (NCERT Class 11, Respiration in Plants)
NADH_ATP, FADH_ATP = 3, 2
TALLY = {"glycolysis ATP": 2, "glycolysis NADH": 2, "link NADH": 2, "Krebs ATP": 2, "Krebs NADH": 6, "Krebs FADH2": 2}
CYTO = TALLY["glycolysis ATP"]
MITO = (TALLY["glycolysis NADH"] + TALLY["link NADH"] + TALLY["Krebs NADH"]) * NADH_ATP \
    + TALLY["Krebs FADH2"] * FADH_ATP + TALLY["Krebs ATP"]
TOTAL = CYTO + MITO
assert (CYTO, MITO, TOTAL) == (2, 36, 38)

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
STEP1, STEP2 = "e⁻ flow → H⁺ flow → ATP", "more cristae → more ATP"
HI_LABELS = {
    "mitochondrion": "माइटोकॉन्ड्रिया",
    "powerhouse… of WHAT?": "शक्ति गृह… पर कौन सी शक्ति?",
    "outer membrane": "बाहरी झिल्ली",
    "inner membrane": "भीतरी झिल्ली",
    "cristae (folds)": "क्रिस्टी (तहें)",
    "matrix": "आधात्री",
    "intermembrane space": "अंतराझिल्ली अवकाश",
    "inner\nmembrane": "भीतरी\nझिल्ली",
    "ATP synthase": "ATP सिंथेज़",
    "Krebs\ncycle": "क्रेब्स\nचक्र",
    "pyruvate": "पाइरुवेट",
    "H⁺ pile up": "H⁺ जमा होते हैं",
    "final e⁻ acceptor": "अंतिम e⁻ ग्राही",
    "cytoplasm": "कोशिकाद्रव्य",
    "glycolysis": "ग्लाइकोलिसिस",
    "mitochondria": "माइटोकॉन्ड्रिया",
    f"1 glucose  →  {TOTAL} ATP": f"1 ग्लूकोज़  →  {TOTAL} ATP",
    f"{MITO} of {TOTAL}": f"{TOTAL} में से {MITO}",
    "POWERHOUSE": "शक्ति गृह",
    f"{MITO} of {TOTAL} ATP made here": f"{TOTAL} में से {MITO} ATP यहीं बनते हैं",
    STEP1: "e⁻ प्रवाह → H⁺ प्रवाह → ATP",
    STEP2: "ज़्यादा क्रिस्टी → ज़्यादा ATP",
}


def _lang():
    import sys
    for name in ("__main__", "why_kit"):
        g = getattr(sys.modules.get(name), "G", None)
        if g and "lang" in g:
            return g["lang"]
    return "en"


def L(s):
    return HI_LABELS.get(s, s) if _lang() == "hi" else s


def _hindi_fonts():
    """Devanagari fallback after the house Latin font (matplotlib >= 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    f = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(f))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


def lab(dax, x, y, s, color="white", size=22, alpha=1.0, **kw):
    """P.label in the reel's language."""
    t = L(s)
    if t != s:
        size = size * 1.05
    return P.label(dax, x, y, t, color, size, alpha, **kw)


OUTER, IMS, INNER, MATRIX = "#ff9f43", "#3b1d12", "#ff5fa2", "#4a2778"
ATPC, HC, EC = "#ffd23f", "#ff5fa2", "#ffe680"
A_, C_, B_ = 1.38, 0.74, 0.62            # mitochondrion semi-axes: length (x), height (z), depth (y)


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- 3D mitochondrion (front half cut away)
@functools.lru_cache(maxsize=1)
def section():
    """Outline curves of the cut face (y = 0): outer ring, inner membrane with cristae folds."""
    th = np.linspace(0, 2 * np.pi, 240)
    outer = np.c_[A_ * np.cos(th), C_ * np.sin(th)]
    ims = np.c_[0.93 * A_ * np.cos(th), 0.88 * C_ * np.sin(th)]
    ai, ci = 0.86 * A_, 0.78 * C_
    xs = np.linspace(-ai, ai, 1600)
    base = ci * np.sqrt(np.clip(1 - (xs / ai) ** 2, 0, 1))
    top, bot = base.copy(), -base.copy()
    w = 0.055
    for xk in (-0.82, -0.36, 0.10, 0.56):                  # cristae hanging from the top
        d = np.abs(xs - xk) / w
        m = d < 1
        top[m] -= (1.15 * ci) * np.sqrt(1 - d[m] ** 2) ** 0.3 * np.clip(base[m] / ci, 0.2, 1)
    for xk in (-0.60, -0.13, 0.33, 0.80):                  # cristae rising from the bottom
        d = np.abs(xs - xk) / w
        m = d < 1
        bot[m] += (1.15 * ci) * np.sqrt(1 - d[m] ** 2) ** 0.3 * np.clip(base[m] / ci, 0.2, 1)
    inner = np.r_[np.c_[xs, top], np.c_[xs[::-1], bot[::-1]]]
    return outer, ims, inner


@functools.lru_cache(maxsize=1)
def shell():
    t, f = np.mgrid[0:np.pi:40j, 0:np.pi:22j]
    return A_ * np.cos(t), B_ * np.sin(t) * np.sin(f), C_ * np.sin(t) * np.cos(f)


def mito3d(c, a, azim, elev=22, zoom=1.7, glow=0.0, sparks=0.0):
    from matplotlib.colors import LightSource
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.45, zoom=zoom)
    X, Y, Z = shell()
    a3.plot_surface(X, Y, Z, color=OUTER, shade=True, lightsource=LightSource(azdeg=300, altdeg=45),
                    linewidth=0, antialiased=True, alpha=a, zorder=2)
    outer, ims, inner = section()

    def face(pts, fc, z, ec="none", lw=0.0, al=1.0):
        v = [list(zip(pts[:, 0], np.zeros(len(pts)), pts[:, 1]))]
        pc = Poly3DCollection(v, facecolor=fc, edgecolor=ec, linewidths=lw, alpha=a * al, zorder=z)
        a3.add_collection3d(pc)
        return pc

    face(outer, OUTER, 5, ec="#ffd0a0", lw=2.0)
    face(ims, IMS, 6)
    pc = face(inner, MATRIX, 7, ec=INNER, lw=4.0)
    if glow > 0:
        P.glow(pc, INNER, widths=(16, 8), alpha=0.22 * glow)
    # matrix contents: circular DNA + ribosomes (decor)
    th = np.linspace(0, 2 * np.pi, 60)
    a3.plot(0.22 + 0.13 * np.cos(th), np.full_like(th, -0.01), -0.02 + 0.07 * np.sin(th), color="#9fe3ff", lw=2,
            alpha=a * 0.8, zorder=8)
    rng = np.random.default_rng(3)
    rx, rz = rng.uniform(-0.9, 0.9, 14), rng.uniform(-0.25, 0.25, 14)
    a3.scatter(rx, np.full(14, -0.01), rz, s=14, color="#d9c8ff", alpha=a * 0.7, depthshade=False, zorder=8)
    if sparks > 0.01:                       # ATP sparks streaming out of the mitochondrion
        k = np.arange(18)
        ph = (c.t * 0.35 + k / 18) % 1.0
        ang = k * 2.399
        r = 0.2 + 1.2 * ph
        sx, sz = r * np.cos(ang) * 1.1, r * np.sin(ang) * 0.75
        sy = -0.3 - 0.6 * ph
        al = sparks * a * np.clip(np.sin(ph * np.pi) * 1.4, 0, 1)
        for i in range(18):
            a3.scatter([sx[i]], [sy[i]], [sz[i]], s=140, color=ATPC, alpha=float(al[i]) * 0.35, depthshade=False,
                       zorder=30)
            a3.scatter([sx[i]], [sy[i]], [sz[i]], s=40, color="white", alpha=float(al[i]), depthshade=False, zorder=31)
    return a3


def to2d(a3, dax, x, y, z):
    from mpl_toolkits.mplot3d import proj3d
    a3.apply_aspect()
    X, Y, _ = proj3d.proj_transform(x, y, z, a3.get_proj())
    return dax.transData.inverted().transform(a3.transData.transform((X, Y)))


def pointer(dax, lx, ly, px, py, col, a):
    if a > 0.01:
        dax.plot([lx, px], [ly, py], color=col, lw=2, alpha=a * 0.8, zorder=11)
        dax.scatter([px], [py], s=60, color=col, alpha=a, zorder=11, linewidths=0)


# ---------------------------------------------------------------- 2.5D zoom: one crista (membrane section)
MEM_Y, MEM_H = 0.55, 0.62                  # membrane centre and thickness
CX = (-2.15, -1.05, 0.05)                  # ETS complexes
SX = 1.75                                  # ATP synthase
F1 = (SX, -0.78, 0.45)
BOX2 = [0.0, 0.335, 1.0, 0.49]            # taller drawing box for the 2D scenes (steps appear only later)


def blob(dax, x, y, w, h, color, a, z=6):
    if a > 0.01:
        dax.imshow(P._sphere_img(color), extent=(x - w, x + w, y - h, y + h), zorder=z, alpha=min(1, a),
                   interpolation="bilinear")


def membrane(dax, a, x0, x1):
    top, bot = MEM_Y + MEM_H / 2, MEM_Y - MEM_H / 2
    dax.add_patch(FancyBboxPatch((x0, bot), x1 - x0, MEM_H, boxstyle="square,pad=0", facecolor="#2a1633",
                                 edgecolor="none", alpha=0.9 * a, zorder=3))
    xs = np.arange(x0 + 0.08, x1, 0.17)
    busy = [(cx - 0.36, cx + 0.36) for cx in CX] + [(SX - 0.34, SX + 0.34)]
    for x in xs:
        if any(lo < x < hi for lo, hi in busy):
            continue
        for y, s in ((top - 0.07, -1), (bot + 0.07, 1)):
            dax.plot([x - 0.03, x - 0.03], [y, y + s * 0.2], color="#c98fb0", lw=1.5, alpha=0.7 * a, zorder=3.5)
            dax.plot([x + 0.03, x + 0.03], [y, y + s * 0.2], color="#c98fb0", lw=1.5, alpha=0.7 * a, zorder=3.5)
            P.sphere(dax, x, y, 0.075, INNER, alpha=a, zorder=4)


def mol(dax, x, y, r, col, text, a, tsize=18, z=9):
    if a <= 0.01:
        return
    P.sphere(dax, x, y, r, col, alpha=a, zorder=z)
    if text:
        lab(dax, x, y - r - 0.2, text, col, tsize, a, zorder=z + 1)


def hplus(dax, x, y, a, size=0.11, z=9):
    if a > 0.01:
        P.sphere(dax, x, y, size, HC, alpha=a, zorder=z)
        dax.text(x, y, "+", ha="center", va="center", fontsize=13, fontweight="bold", color="white",
                 alpha=min(1, a), zorder=z + 0.5)


def electron(dax, x, y, a, z=12):
    if a > 0.01:
        g = dax.scatter([x], [y], s=520, color=EC, alpha=0.25 * a, linewidths=0, zorder=z)
        dax.scatter([x], [y], s=110, color="white", alpha=a, linewidths=0, zorder=z + 0.1)
        return g


def crista_scene(c, dax, a):
    t = c.t
    membrane(dax, a, -3.6, 3.6)
    lab(dax, -0.2, 2.4, "intermembrane space", LTGREY, 22, a)
    lab(dax, -2.45, -2.4, "matrix", "#c9b6ff", 24, a)
    lab(dax, -2.95, MEM_Y + 0.66, "inner\nmembrane", INNER, 20, a * 0.95, ha="left")
    # ETS complexes
    for k, (x, col) in enumerate(zip(CX, (CYAN, PURPLE, GREEN))):
        P.shadow(dax, x + 0.05, MEM_Y - 0.55, 0.7, 0.12, alpha=0.35 * a)
        blob(dax, x, MEM_Y, 0.30, 0.52, col, a)
    la = a * ease(c.phase("pump", 0.0, 0.25))
    lab(dax, CX[1], MEM_Y + 0.95, "ETS", CYAN, 26, la, glow_col=CYAN)
    # ATP synthase: F0 in the membrane, stalk, F1 knob in the matrix
    blob(dax, SX, MEM_Y, 0.30, 0.38, ORANGE, a)
    dax.plot([SX, SX], [MEM_Y - 0.3, F1[1] + F1[2] * 0.6], color="#ffcf99", lw=7, alpha=a, zorder=5)
    P.sphere(dax, F1[0], F1[1], F1[2], "#ffb347", alpha=a, zorder=6)
    spin = ease(c.phase("synthase", 0.1, 0.3)) * (0 if c.at("count") else 1)
    rot = 3.2 * max(0.0, t - c.beat("synthase")["start"]) * spin
    for j in range(3):                       # rotor stripes
        ang = rot + j * 2 * math.pi / 3
        xs = F1[0] + F1[2] * 0.85 * math.sin(ang) * np.cos(np.linspace(-1.2, 1.2, 12))
        ys = F1[1] + F1[2] * 0.85 * np.sin(np.linspace(-1.2, 1.2, 12))
        vis = math.cos(ang) > 0
        dax.plot(xs, ys, color="#7a3e00", lw=3, alpha=a * (0.8 if vis else 0.0), zorder=6.5)
    sa = a * ease(c.phase("synthase", 0.0, 0.2))
    lab(dax, SX + 0.15, MEM_Y + 0.9, "ATP synthase", ORANGE, 24, sa, glow_col=ORANGE)
    lab(dax, SX + 0.55, MEM_Y, "F₀", ORANGE, 22, sa)
    lab(dax, SX, F1[1] - 0.68, "F₁", "#ffb347", 22, sa)

    # ---- Krebs cycle in the matrix
    kx, ky, kr = -0.95, -1.45, 0.55
    ka = a * (1 - 0.55 * ease(c.phase("pump", 0.0, 0.3)))
    if c.at("krebs"):
        wa = ka * ease(c.phase("krebs", 0.15, 0.35))
        ang0 = math.degrees(t * 1.6)
        arc = Arc((kx, ky), 2 * kr, 2 * kr, theta1=ang0, theta2=ang0 + 300, color=GOLD, lw=5, alpha=wa, zorder=7)
        dax.add_patch(arc)
        P.glow(arc, GOLD, widths=(12, 6), alpha=0.2 * wa)
        hx, hy = kx + kr * math.cos(math.radians(ang0 + 300)), ky + kr * math.sin(math.radians(ang0 + 300))
        tx, ty = -math.sin(math.radians(ang0 + 300)), math.cos(math.radians(ang0 + 300))
        if wa > 0.01:
            dax.add_patch(FancyArrowPatch((hx - 0.01 * tx, hy - 0.01 * ty), (hx + 0.12 * tx, hy + 0.12 * ty),
                                          arrowstyle="-|>,head_length=0.5,head_width=0.35", mutation_scale=22,
                                          color=GOLD, alpha=wa, zorder=7))
        lab(dax, kx, ky, "Krebs\ncycle", GOLD, 22, wa)
        # pyruvate drops in from the top, through the gap between complexes I and II, into the wheel
        pf = ease(c.phase("krebs", 0.0, 0.32))
        if pf < 1:
            mol(dax, lerp(-1.6, kx - 0.6, ease((pf - 0.75) / 0.25)), lerp(2.3, ky + 0.45, pf), 0.16, "#9be15d",
                "pyruvate", ka * (1 - ease(c.phase("krebs", 0.28, 0.34))), 20)
        # NADH / FADH2 leave the wheel toward complex I
        for k, (name, col, d) in enumerate((("NADH", CYAN, 0.0), ("FADH₂", PURPLE, 0.12))):
            q = ease(c.phase("krebs", 0.45 + d, 0.8 + d))
            if q > 0:                      # NADH → complex I, FADH2 → complex II
                x = lerp(kx - 0.35 + 0.6 * k, CX[k] - 0.05 + 0.5 * k, q)
                y = lerp(ky + 0.45, -0.3, q)
                mol(dax, x, y, 0.14, col, name, ka * (1 - 0.6 * ease(c.phase("pump", 0.2, 0.5))), 20)
        ca = ease(c.phase("krebs", 0.5, 0.7)) * ka * (1 - ease(c.phase("pump", 0.0, 0.2)))
        cy = lerp(ky + 0.2, ky + 0.55, ease(c.phase("krebs", 0.5, 1.0)))
        mol(dax, kx + 0.95, cy, 0.12, "#b0bec5", "", ca)
        lab(dax, kx + 0.95, cy + 0.32, "CO₂", "#cfd8dc", 20, ca)

    # ---- electrons hop along the chain, H+ are pumped up
    if c.at("pump"):
        ea = a * ease(c.phase("pump", 0.1, 0.25))
        path = [(CX[0], MEM_Y - 0.9), (CX[0], MEM_Y), (CX[1], MEM_Y), (CX[2], MEM_Y), (CX[2] + 0.5, -0.75)]
        cyc = ((t - c.beat("pump")["start"]) * 0.5) % 1.0
        seg = cyc * (len(path) - 1)
        i = min(int(seg), len(path) - 2)
        f = P.ease_io(seg - i)
        ex = lerp(path[i][0], path[i + 1][0], f)
        ey = lerp(path[i][1], path[i + 1][1], f) + 0.25 * math.sin(f * math.pi) * (1 if 0 < i < 3 else 0)
        electron(dax, ex, ey, ea)
        lab(dax, ex, ey + 0.34, "e⁻", EC, 22, ea)
        # protons pumped from the matrix up through each complex
        for k, x in enumerate(CX):
            pp = ((t - c.beat("pump")["start"]) * 0.55 + k * 0.33) % 1.0
            hplus(dax, x + 0.36, lerp(-0.3, 1.8, P.ease_io(pp)), ea * math.sin(pp * math.pi) ** 0.5)
        # the crowd of H+ in the intermembrane space grows
        n = int(14 * ease(c.phase("pump", 0.2, 0.9))) if not c.at("count") else 14
        rng = np.random.default_rng(5)
        px, py = rng.uniform(-3.0, 3.0, 14), rng.uniform(1.3, 2.05, 14)
        for j in range(n):
            hplus(dax, px[j] + 0.05 * math.sin(t * 2 + j), py[j] + 0.04 * math.cos(t * 2.3 + j), a * 0.9, 0.1)
        if not c.at("synthase"):
            lab(dax, 2.2, 2.4, "H⁺ pile up", HC, 22, ea * ease(c.phase("pump", 0.5, 0.75)), glow_col=HC)

    # ---- protons flow back through ATP synthase → ATP
    if c.at("synthase"):
        fa = a * ease(c.phase("synthase", 0.05, 0.2))
        for k in range(3):
            pp = ((t - c.beat("synthase")["start"]) * 0.7 + k / 3) % 1.0
            hplus(dax, SX, lerp(1.65, MEM_Y - 0.35, pp), fa * math.sin(pp * math.pi) ** 0.5)
        dax.add_patch(FancyArrowPatch((SX - 0.45, 1.7), (SX - 0.45, MEM_Y - 0.1),
                                      arrowstyle="-|>,head_length=0.6,head_width=0.4", mutation_scale=22,
                                      color=HC, lw=3.5, alpha=fa * 0.9, zorder=8))
        for k in range(3):                           # ATP tokens leave the F1 head
            q = ((t - c.beat("synthase")["start"]) * 0.4 + k / 3) % 1.0
            ga = fa * ease(q / 0.2) * (1 - ease((q - 0.8) / 0.2))
            x, y = lerp(F1[0] + 0.5, 2.65, q), lerp(F1[1] - 0.1, -1.55, q)
            mol(dax, x, y, 0.17, ATPC, "", ga, z=10)
        lab(dax, 2.6, -0.3, "ATP", ATPC, 24, fa, glow_col=ATPC)
        lab(dax, 1.6, -2.05, "ADP + Pi → ATP", ATPC, 24, a * ease(c.phase("synthase", 0.35, 0.6)), glow_col=ATPC)

    # ---- oxygen is the final electron acceptor
    if c.at("oxygen"):
        oa = a * ease(c.phase("oxygen", 0.05, 0.3))
        ox, oy = CX[2] + 0.55, -0.75
        w = ease(c.phase("oxygen", 0.35, 0.65))
        if w < 1:
            for s in (-1, 1):
                P.sphere(dax, ox + s * 0.14 * (1 + w), oy, 0.16, "#ff4d5e", alpha=oa * (1 - w), zorder=10)
            lab(dax, ox, oy - 0.42, "O₂", "#ff8a95", 22, oa * (1 - w))
        if w > 0:
            P.sphere(dax, ox, oy, 0.17, "#ff4d5e", alpha=oa * w, zorder=10)
            for s in (-1, 1):
                P.sphere(dax, ox + s * 0.2, oy - 0.13, 0.1, "#f2f5fb", alpha=oa * w, zorder=10.5)
            lab(dax, ox, oy - 0.45, "H₂O", "#9fe3ff", 22, oa * w, glow_col="#9fe3ff")
        lab(dax, 0.6, -1.6, "final e⁻ acceptor", "#ff8a95", 22, oa * ease(c.phase("oxygen", 0.2, 0.45)))


def count_scene(c, dax, a):
    lab(dax, 0, 2.2, f"1 glucose  →  {TOTAL} ATP", GOLD, 34, a * ease(c.phase("count", 0.0, 0.2)), glow_col=GOLD)
    # cytoplasm card (glycolysis) — left
    la = a * ease(c.phase("count", 0.1, 0.3))
    if la > 0.01:
        dax.add_patch(FancyBboxPatch((-2.85, -1.45), 1.5, 2.75, boxstyle="round,pad=0,rounding_size=0.15",
                                     facecolor="#0e1a33", edgecolor=CYAN, lw=2.5, alpha=0.85 * la, zorder=4))
        lab(dax, -2.1, 0.95, "cytoplasm", CYAN, 22, la)
        for k in range(CYTO):
            P.sphere(dax, -2.1, 0.25 - 0.55 * k, 0.2, ATPC, alpha=la, zorder=6)
        lab(dax, -2.1, -1.0, f"{CYTO}", WHITE, 30, la)
        lab(dax, -2.1, -1.75, "glycolysis", LTGREY, 20, la)
    # mitochondria card — right, 6 x 6 grid of ATP
    ra = a * ease(c.phase("count", 0.25, 0.45))
    if ra > 0.01:
        dax.add_patch(FancyBboxPatch((-0.95, -1.45), 3.85, 2.75, boxstyle="round,pad=0,rounding_size=0.15",
                                     facecolor="#1d1030", edgecolor=ORANGE, lw=2.5, alpha=0.85 * ra, zorder=4))
        lab(dax, 0.98, 0.95, "mitochondria", ORANGE, 22, ra, glow_col=ORANGE)
        side = int(round(math.sqrt(MITO)))
        for k in range(MITO):
            ga = a * ease(c.phase("count", 0.3 + 0.012 * k, 0.36 + 0.012 * k))
            i, j = k % side, k // side
            P.sphere(dax, -0.35 + 0.5 * i, 0.45 - 0.33 * j, 0.15, ATPC, alpha=ga, zorder=6)
        lab(dax, 0.98, -1.75, f"{MITO} of {TOTAL}", ORANGE, 28, a * ease(c.phase("count", 0.75, 0.9)),
                glow_col=ORANGE)


def draw(c):
    t = c.t
    if _lang() == "hi":
        _hindi_fonts()
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("krebs", 0.0, 0.15)))
    B = ease(c.phase("krebs", 0.05, 0.2)) * (1 - ease(c.phase("count", 0.0, 0.15)))
    Cn = ease(c.phase("count", 0.05, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    D = ease(c.phase("math", 0.1, 0.35))

    if A > 0.01:
        zoom = 1.55
        azim = -90 + 14 * math.sin(t * 0.32)
        elev = 22 + 4 * math.sin(t * 0.21)
        sp = ease(c.phase("hook", 0.3, 0.6)) * (1 - ease(c.phase("structure", 0.0, 0.2)))
        a3 = mito3d(c, A, azim, elev, zoom, glow=ease(c.phase("structure", 0.4, 0.7)), sparks=sp)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("hook") and not c.at("structure"):
            lab(dax, 0, 1.95, "mitochondrion", OUTER, 30, A * ease(c.phase("hook", 0.15, 0.4)), glow_col=OUTER)
            lab(dax, 0, -1.95, "powerhouse… of WHAT?", GOLD, 28, A * ease(c.phase("hook", 0.5, 0.75)))
        if c.at("structure"):
            outer, ims, inner = section()
            n = len(inner) // 2
            top, bot = inner[:n], inner[n:]
            it = top[np.argmin(np.abs(top[:, 0] + 0.13))]             # inner membrane, top wall (no fold here)
            cr = bot[np.abs(bot[:, 0] - 0.33) < 0.06][:, 1].max()   # tip of a bottom crista
            ot = outer[np.argmin(np.abs(outer[:, 0] + 0.75) + 10 * (outer[:, 1] < 0))]
            labs = ((0.1, 0.25, "outer membrane", OUTER, (-1.25, 1.95), (ot[0], -0.02, ot[1])),
                    (0.35, 0.5, "inner membrane", INNER, (1.35, 1.95), (it[0], -0.02, it[1])),
                    (0.5, 0.65, "cristae (folds)", INNER, (1.6, -1.95), (0.33, -0.02, cr - 0.1)),
                    (0.65, 0.8, "matrix", "#c9b6ff", (-1.6, -1.95), (-0.71, -0.02, 0.0)))
            for a0, a1, s, col, (lx, ly), p3 in labs:
                la = A * ease(c.phase("structure", a0, a1))
                px, py = to2d(a3, dax, *p3)
                pointer(dax, lx, ly + (-0.2 if ly > 0 else 0.2), px, py, col, la)
                lab(dax, lx, ly, s, col, 24, la, glow_col=col)

    if B > 0.01:
        cx = 0.04 * math.sin(t * 0.3)
        dax = c.area(cx, 0.0, lerp(6.35, 6.15, P.ease_io(c.phase("pump", 0.0, 1.0))), box=BOX2)
        crista_scene(c, dax, B)

    if Cn > 0.01:
        dax = c.area(0.0, 0.0, 6.2, box=BOX2)
        count_scene(c, dax, Cn)

    if D > 0.01:
        a3 = mito3d(c, D, -90 + 16 * math.sin(t * 0.4), 20, 1.4, glow=1.0, sparks=1.0)
        dax = c.area(0.0, 0.0, 6.0)
        lab(dax, 0, 1.9, "POWERHOUSE", GOLD, 46, D, glow_col=GOLD)
        lab(dax, 0, -1.4, f"{MITO} of {TOTAL} ATP made here", WHITE, 28, ease(c.phase("math", 0.3, 0.6)))

    c.steps([(L(STEP1), 0.0, WHITE), (L(STEP2), 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "माइटोकॉन्ड्रिया शक्ति गृह क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":      ("माइटोकॉन्ड्रिया को कोशिका का शक्ति गृह क्यों कहते हैं? ये कौन सी शक्ति बनाते हैं?",
                      "माइटोकॉन्ड्रिया = कोशिका का शक्ति गृह। पर कौन सी शक्ति?"),
        "structure": ("दो झिल्लियाँ। भीतरी झिल्ली मुड़कर क्रिस्टी बनाती है, और अंदर आधात्री होती है।",
                      "दोहरी झिल्ली: भीतरी झिल्ली की तहें = क्रिस्टी; अंदर = आधात्री"),
        "krebs":     ("आधात्री में क्रेब्स चक्र पाइरुवेट से इलेक्ट्रॉन निकालकर एन ए डी एच में भरता है।",
                      "पाइरुवेट → आधात्री → क्रेब्स चक्र → e⁻ NADH + FADH₂ में"),
        "pump":      ("क्रिस्टी पर इलेक्ट्रॉन परिवहन तंत्र इलेक्ट्रॉन आगे बढ़ाता है और प्रोटॉन बाहर पंप करता है।",
                      "भीतरी झिल्ली: ETS e⁻ आगे बढ़ाता है → H⁺ अंतराझिल्ली अवकाश में"),
        "synthase":  ("प्रोटॉन ए टी पी सिंथेज़ से लौटते हैं और ए डी पी को ए टी पी बनाते हैं।",
                      "H⁺ ATP सिंथेज़ (F₀–F₁) से वापस:  ADP + Pi → ATP"),
        "oxygen":    ("ऑक्सीजन आख़िरी इलेक्ट्रॉन लेकर जल बनाती है। ऑक्सीजन नहीं, तो ए टी पी नहीं।",
                      "O₂ = अंतिम e⁻ ग्राही → H₂O.  O₂ नहीं → शृंखला रुक जाती है"),
        "count":     ("एक ग्लूकोज़ के अड़तीस ए टी पी में से छत्तीस यहीं, माइटोकॉन्ड्रिया में बनते हैं।",
                      "1 ग्लूकोज़ → 38 ATP:  36 माइटोकॉन्ड्रिया के अंदर"),
        "math":      ("ज़्यादा तहें, ज़्यादा झिल्ली, ज़्यादा ए टी पी। यही है शक्ति गृह।",
                      "ज़्यादा क्रिस्टी → ज़्यादा झिल्ली → ज़्यादा ATP = शक्ति गृह"),
        "end":       ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                      "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚡ NEET WHY? (हिंदी) — माइटोकॉन्ड्रिया को कोशिका का शक्ति गृह क्यों कहते हैं?

क्योंकि कोशिका की ऊर्जा मुद्रा — ATP — का ज़्यादातर हिस्सा यहीं बनता है।

1️⃣ दोहरी झिल्ली: बाहरी चिकनी, भीतरी मुड़कर क्रिस्टी बनाती है; अंदर = आधात्री
2️⃣ आधात्री: क्रेब्स चक्र पाइरुवेट से इलेक्ट्रॉन निकालता है → NADH + FADH₂
3️⃣ क्रिस्टी: ETS इलेक्ट्रॉन आगे बढ़ाता है, H⁺ को अंतराझिल्ली अवकाश में पंप करता है
4️⃣ H⁺ ATP सिंथेज़ (F₀–F₁) से वापस बहते हैं → ADP + Pi → ATP
5️⃣ O₂ अंतिम इलेक्ट्रॉन ग्राही है → H₂O (O₂ नहीं → शृंखला से ATP नहीं)

📊 1 ग्लूकोज़ → 38 ATP (NCERT) — इनमें से 36 माइटोकॉन्ड्रिया के अंदर
➡️ ज़्यादा क्रिस्टी = ज़्यादा झिल्ली = ज़्यादा ATP

कोशिका: जीवन की इकाई + पादप में श्वसन — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #Mitochondria #Biology""",
}
