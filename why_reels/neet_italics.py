"""NEET WHY? — Why are scientific names printed in italics (or underlined)?  (The Living World · binomial nomenclature)"""
import math

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, PathPatch, Rectangle
from matplotlib.path import Path as MPath
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 256
TITLE = "Why are scientific names in ITALICS?"
TAGS = "NEET Biology · The Living World"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                  "NEET aspirants — can you answer this?", 2.6),
    ("hook",      "A mango has many names across India. Its scientific name is always slanted. Why?",
                  "Aam, Amba, Mango… yet the SCIENTIFIC name is always in italics. Why?", 4.6),
    ("many",      "Common names change with place. Science needs one name the whole world understands.",
                  "Common names change with place. Science needs ONE universal name.", 4.2),
    ("binomial",  "Linnaeus gave each organism two words: genus, then specific epithet.",
                  "Binomial nomenclature (Linnaeus): GENUS + specific epithet", 4.0),
    ("latin",     "These names are Latin or Latinised. Italics mark that Latin origin.",
                  "Names are Latin or Latinised → ITALICS show their Latin origin", 4.0),
    ("standout",  "On a page of English, the slanted name stands out at once.",
                  "In any text the italic name STANDS OUT — not an ordinary word", 4.4),
    ("hand",      "You can't write italics by hand, so each word is underlined separately.",
                  "Handwritten? You can't slant → UNDERLINE each word SEPARATELY", 4.0),
    ("caps",      "The genus starts with a capital letter, the epithet with a small one.",
                  "Genus → Capital first letter · epithet → small:  Mangifera indica", 4.4),
    ("math",      "Printed, italics. Handwritten, underlined. One name worldwide.",
                  "Printed → italics · Handwritten → underlined", 3.4),
    ("end",       "Follow C B S E Mock for more NEET why videos.",
                  "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why are scientific names written in italics (or underlined)?

🥭 Mango = Aam, Amba, Mamidi, Mango… common names change with place → confusion
✅ Science needs ONE universal name → binomial nomenclature (Carolus Linnaeus)

1️⃣ Two words: GENUS + specific epithet → Mangifera indica
2️⃣ Names are Latin or Latinised → printed in ITALICS to show their Latin origin
3️⃣ Handwritten → each word UNDERLINED SEPARATELY
4️⃣ Genus starts with a CAPITAL letter, epithet with a small letter

The italic name stands out in any text — never mistaken for an ordinary word.

The Living World — NEET Biology (Class 11 NCERT). 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #BinomialNomenclature #LivingWorld #Biology"""

GEN, EPI = "Mangifera", "indica"
GEN_COL, EPI_COL = GOLD, CYAN
NAMES = ["Aam", "Amba", "Mamidi", "Maanga", "Mango"]
NAME_COL = [PINK, GREEN, PURPLE, "#ff9f43", CYAN]
DZ = -0.12
SLANT = 14.0                                   # italic slant, degrees
FB = FontProperties(family="DejaVu Sans", weight="bold")
FS = FontProperties(family="DejaVu Serif")


# ---------------------------------------------------------------- text as shapes (so it can slant smoothly)
def word_path(s, size, prop=FB):
    p = TextPath((0, 0), s, size=size, prop=prop)
    ex = p.get_extents()
    return p, ex.x0, ex.x1, ex.y1


def name_layout(width=5.2, prop=FB):
    """Sizes/positions of the two words so 'Mangifera indica' spans `width`, centred on x = 0."""
    pg, g0, g1, _ = word_path(GEN, 1.0, prop)
    pe_, e0, e1, _ = word_path(EPI, 1.0, prop)
    gap = 0.38
    tot = (g1 - g0) + gap + (e1 - e0)
    k = width / tot
    xg = -width / 2 - g0 * k
    xe = -width / 2 + (g1 - g0 + gap) * k - e0 * k
    return k, xg, xe, (g1 - g0) * k, (e1 - e0) * k


def draw_word(dax, s, x, y, size, color, alpha, slant=0.0, prop=FB, zorder=8, glow_col=None, outline=True):
    if alpha <= 0.01:
        return None
    p, _, _, _ = word_path(s, size, prop)
    tr = Affine2D().skew_deg(slant, 0).translate(x, y)
    path = tr.transform_path(p)
    if glow_col:
        for w, a in ((22, 0.06), (12, 0.12)):
            dax.add_patch(PathPatch(path, facecolor="none", edgecolor=glow_col, lw=w, alpha=alpha * a,
                                    zorder=zorder - 0.2, joinstyle="round"))
    if outline:
        dax.add_patch(PathPatch(path, facecolor="none", edgecolor=P.NAVY, lw=7, alpha=alpha, zorder=zorder - 0.1,
                                joinstyle="round"))
    patch = PathPatch(path, facecolor=color, edgecolor="none", alpha=alpha, zorder=zorder)
    dax.add_patch(patch)
    return patch


def big_name(dax, y, alpha, slant, width=5.2, gcol=GEN_COL, ecol=EPI_COL, glow=True):
    k, xg, xe, wg, we = name_layout(width)
    draw_word(dax, GEN, xg, y, k, gcol, alpha, slant, glow_col=gcol if glow else None)
    draw_word(dax, EPI, xe, y, k, ecol, alpha, slant, glow_col=ecol if glow else None)
    return k, xg, xe, wg, we


# ---------------------------------------------------------------- 3D mango with its many local names orbiting
def mango3d(a3, alpha, spin):
    u, v = np.mgrid[0:2 * np.pi:64j, 0:np.pi:34j]
    # kidney-ish mango: an ellipsoid bent a little, tilted
    X = 0.55 * np.cos(u) * np.sin(v)
    Y = 0.46 * np.sin(u) * np.sin(v)
    Z = 0.78 * np.cos(v)
    X = X + 0.16 * (Z / 0.78) ** 2 - 0.08 * (Z / 0.78)
    ca, sa = math.cos(spin), math.sin(spin)
    Xr, Yr = ca * X - sa * Y, sa * X + ca * Y
    # colour: green-yellow at the bottom → golden → red blush near the stalk side
    h = (Z / 0.78 + 1) / 2
    g = np.array(to_rgb("#c8d63a")); y = np.array(to_rgb("#ffc531")); r = np.array(to_rgb("#ff5a3c"))
    blush = np.clip((h - 0.55) / 0.45, 0, 1) * np.clip((X + 0.2) / 0.7, 0, 1)
    base = (g * (1 - np.clip(h * 1.6, 0, 1))[..., None] + y * np.clip(h * 1.6, 0, 1)[..., None])
    col = base * (1 - blush[..., None]) + r * blush[..., None]
    # lambert light from top-left-front
    nx, ny, nz = np.cos(u) * np.sin(v) / 0.55, np.sin(u) * np.sin(v) / 0.46, np.cos(v) / 0.78
    nrm = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    nxr, nyr = (ca * nx - sa * ny) / nrm, (sa * nx + ca * ny) / nrm
    L = np.array([-0.3, -0.75, 0.6]); L /= np.linalg.norm(L)
    lam = np.clip(nxr * L[0] + nyr * L[1] + nz / nrm * L[2], 0, 1)
    shade = 0.32 + 0.68 * lam + 0.35 * lam ** 30
    fc = np.clip(col * shade[..., None], 0, 1)
    fc = np.dstack([fc, np.full(fc.shape[:2], alpha)])
    a3.plot_surface(Xr, Yr, Z + DZ, facecolors=fc, linewidth=0, antialiased=True, shade=False, zorder=10)
    # stalk + leaf
    a3.plot([0.02, 0.06], [0, 0], [0.76 + DZ, 0.98 + DZ], color="#6b4a2b", lw=5, alpha=alpha, zorder=11)
    s = np.linspace(0, 1, 20)
    lx = 0.06 + 0.55 * s
    lz = 0.98 + 0.25 * s
    w = 0.16 * np.sin(np.pi * s)
    pts_x = np.r_[lx, lx[::-1]]
    pts_z = np.r_[lz + w, (lz - w)[::-1]]
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    verts = [list(zip(pts_x * ca, pts_x * sa + 0.02 * np.r_[s, s[::-1]], pts_z + DZ))]
    a3.add_collection3d(Poly3DCollection(verts, facecolor="#2fa84f", edgecolor="#1f7a38", lw=1.5, alpha=alpha,
                                         zorder=11))


def orbit_names(a3, alpha, ang, radius, azim, elev, shake=0.0, t=0.0):
    e, a = math.radians(elev), math.radians(azim)
    vv = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    for k, (nm, col) in enumerate(zip(NAMES, NAME_COL)):
        th = ang + 2 * math.pi * k / len(NAMES)
        p = np.array([radius * math.cos(th), radius * math.sin(th), 0.35 * math.sin(th * 1.0 + 0.6) - 0.05 + DZ])
        p[2] += shake * 0.05 * math.sin(t * 23 + k * 2)
        d = float(p @ vv) / max(radius, 1e-3)              # -1 (behind) … +1 (in front)
        fa = alpha * (0.45 + 0.55 * (d + 1) / 2)
        size = 24 + 8 * (d + 1) / 2
        z = 15 if d > 0 else 5
        tx = a3.text(*p, nm, color=col, fontsize=size, fontweight="bold", ha="center", va="center", alpha=fa, zorder=z)
        import matplotlib.patheffects as pe
        tx.set_path_effects([pe.withStroke(linewidth=6, foreground=P.NAVY), pe.Normal()])


# ---------------------------------------------------------------- frame
def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("binomial", 0.15, 0.4)))      # 3D mango scene
    N = ease(c.phase("binomial", 0.15, 0.4)) * (1 - ease(c.phase("standout", 0.0, 0.15)))  # big name
    S = ease(c.phase("standout", 0.1, 0.3)) * (1 - ease(c.phase("hand", 0.0, 0.15)))       # page of text
    Hd = ease(c.phase("hand", 0.1, 0.25)) * (1 - ease(c.phase("caps", 0.0, 0.15)))         # notebook
    Cp = ease(c.phase("caps", 0.1, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.2)))           # capital rule
    D = ease(c.phase("math", 0.1, 0.35))

    if A > 0.01:
        azim = -90 + 10 * math.sin(t * 0.35)
        elev = 16 + 3 * math.sin(t * 0.5)
        conv = ease(c.phase("binomial", 0.0, 0.35))                     # names fly into the mango
        a3 = P.axes3d(c, elev=elev, azim=azim, lim=1.75, zoom=1.7)
        mango3d(a3, A, spin=0.25 * t)
        orbit_names(a3, A * (1 - conv), 0.55 * t, lerp(1.45, 0.1, conv), azim, elev,
                    shake=1.0 if (c.at("many") and not c.at("binomial")) else 0.0, t=t)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("hook") and not c.at("many"):
            P.label(dax, 0, 1.95, "one fruit, many names", WHITE, 28, A * ease(c.phase("hook", 0.15, 0.4)))
        if c.at("many") and not c.at("binomial"):
            ma = A * ease(c.phase("many", 0.05, 0.3))
            P.label(dax, 0, 1.95, "which name is right?", PINK, 30, ma, glow_col=PINK)
            P.label(dax, 0, -2.05, "science needs ONE name", GOLD, 30, A * ease(c.phase("many", 0.5, 0.75)),
                    glow_col=GOLD)

    if N > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        sl = SLANT * ease(c.phase("latin", 0.15, 0.55))
        pop = P.spring(c.phase("binomial", 0.2, 0.6))
        k, xg, xe, wg, we = big_name(dax, 0.05 - 0.15 * (1 - pop), N, sl)
        if not c.at("latin"):
            ba = N * ease(c.phase("binomial", 0.45, 0.75))
            for x0, w, lab, col in ((xg, wg, "GENUS", GEN_COL), (xe, we, "specific\nepithet", EPI_COL)):
                yb = -0.35
                dax.plot([x0, x0, x0 + w, x0 + w], [yb + 0.12, yb, yb, yb + 0.12], color=col, lw=3, alpha=ba,
                         zorder=7, solid_capstyle="round")
                P.label(dax, x0 + w / 2, yb - 0.55, lab, col, 28, ba)
            P.label(dax, 0, 1.75, "two words  =  binomial", WHITE, 28, N * ease(c.phase("binomial", 0.3, 0.6)))
        else:
            la = N * ease(c.phase("latin", 0.0, 0.3))
            P.label(dax, 0, 1.75, "Latin / Latinised", PURPLE, 32, la, glow_col=PURPLE)
            P.label(dax, 0, -1.05, "slant  =  Latin origin", GOLD, 30, N * ease(c.phase("latin", 0.5, 0.8)),
                    glow_col=GOLD)
            # slant guide lines
            ga = N * ease(c.phase("latin", 0.3, 0.6)) * 0.7
            for xx in (xg + 0.2, xe + 0.3, xe + we - 0.1):
                dx = math.tan(math.radians(sl)) * 0.75
                dax.plot([xx - 0.1, xx - 0.1 + dx], [-0.1, 0.65], color=WHITE, lw=2, ls=(0, (3, 3)), alpha=ga,
                         zorder=9)

    if S > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.shadow(dax, 0.08, -1.75, 4.8, 0.3, alpha=0.5 * S)
        dax.add_patch(FancyBboxPatch((-2.55, -1.6), 5.1, 3.25, boxstyle="round,pad=0,rounding_size=0.18",
                                     facecolor="#f3efe4", edgecolor="#cfc6ae", lw=2, alpha=0.95 * S, zorder=5))
        ink = "#2b2f3a"
        for yy, s in ((1.15, "The mango,"), (-0.75, "is India's national fruit"), (-1.25, "and grows in the tropics.")):
            dax.text(0, yy, s, ha="center", va="center", fontsize=25, color=ink, alpha=S * 0.85, zorder=6,
                     family="DejaVu Serif")
        pulse = 0.5 + 0.5 * math.sin(t * 5)
        hi = ease(c.phase("standout", 0.3, 0.55))
        k, xg, xe, wg, we = name_layout(4.3)
        dax.add_patch(FancyBboxPatch((-2.35, -0.15), 4.7, 0.95, boxstyle="round,pad=0,rounding_size=0.12",
                                     facecolor=GOLD, edgecolor="none", alpha=S * hi * (0.18 + 0.12 * pulse), zorder=5.5))
        draw_word(dax, GEN, xg, 0.12, k, "#a3460f", S, SLANT, outline=False, zorder=7)
        draw_word(dax, EPI, xe, 0.12, k, "#0f5f8a", S, SLANT, outline=False, zorder=7)
        P.label(dax, 0, 1.98, "spot it instantly", GOLD, 28, S * hi, glow_col=GOLD)

    if Hd > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.shadow(dax, 0.08, -1.55, 4.8, 0.3, alpha=0.5 * Hd)
        dax.add_patch(FancyBboxPatch((-2.55, -1.4), 5.1, 2.9, boxstyle="round,pad=0,rounding_size=0.14",
                                     facecolor="#fbf8ee", edgecolor="#d8d0b8", lw=2, alpha=0.97 * Hd, zorder=5))
        for yy in np.arange(-1.15, 1.4, 0.45):
            dax.plot([-2.45, 2.45], [yy, yy], color="#9cc3e6", lw=1.2, alpha=0.7 * Hd, zorder=5.2)
        dax.plot([-2.0, -2.0], [-1.4, 1.5], color="#e88a8a", lw=1.6, alpha=0.8 * Hd, zorder=5.2)
        k, xg, xe, wg, we = name_layout(4.0, FS)
        yb = -0.05
        wr = ease(c.phase("hand", 0.1, 0.45))
        xclip = lerp(-2.1, 2.2, wr)
        clip = Rectangle((-2.6, -1.0), xclip + 2.6, 2.0, transform=dax.transData)
        for s, x0 in ((GEN, xg), (EPI, xe)):
            pa = draw_word(dax, s, x0, yb, k, "#1d2a6b", Hd, 0.0, FS, outline=False, zorder=7)
            if pa is not None:
                pa.set_clip_path(clip)
        for j, (x0, w) in enumerate(((xg, wg), (xe, we))):
            u = ease(c.phase("hand", 0.45 + 0.2 * j, 0.62 + 0.2 * j))
            if u > 0.01:
                xs = np.linspace(x0 - 0.05, x0 - 0.05 + (w + 0.1) * u, 30)
                ys = yb - 0.2 + 0.02 * np.sin(xs * 9)
                ln = dax.plot(xs, ys, color="#e2245e", lw=4, alpha=Hd, zorder=8, solid_capstyle="round")[0]
        P.label(dax, 0, 1.92, "no slant by hand →", WHITE, 26, Hd * ease(c.phase("hand", 0.05, 0.3)))
        P.label(dax, 0, -1.95, "each word underlined separately", PINK, 28, Hd * ease(c.phase("hand", 0.75, 0.95)))

    if Cp > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        k, xg, xe, wg, we = big_name(dax, 0.05, Cp, SLANT, width=4.9)
        pM, m0, m1, mt = word_path("M", k)
        pI, i0, i1, it = word_path("i", k)
        sh = math.tan(math.radians(SLANT))
        for (x0, wd, top, lab, col, side, j) in ((xg + m0, m1 - m0, mt, "Capital", GEN_COL, 1, 0),
                                                 (xe + i0, i1 - i0, it, "small", EPI_COL, -1, 1)):
            ra = Cp * ease(c.phase("caps", 0.2 + 0.25 * j, 0.4 + 0.25 * j))
            if ra <= 0.01:
                continue
            cx = x0 + wd / 2 + sh * top / 2
            cy = 0.05 + top / 2
            ring = dax.add_patch(FancyBboxPatch((cx - wd / 2 - 0.14, cy - top / 2 - 0.14), wd + 0.28, top + 0.28,
                                                boxstyle="round,pad=0,rounding_size=0.12", facecolor="none",
                                                edgecolor=col, lw=3.5, alpha=ra, zorder=9))
            P.glow(ring, col, widths=(14, 8), alpha=0.2)
            P.label(dax, cx, 1.55 if side > 0 else 1.55, lab, col, 30, ra, glow_col=col)
            dax.annotate("", xy=(cx, cy + top / 2 + 0.2), xytext=(cx, 1.3),
                         arrowprops=dict(arrowstyle="-|>", color=col, lw=2.5, alpha=ra), zorder=9)
        P.label(dax, xg + wg / 2, -0.75, "genus", GEN_COL, 28, Cp * ease(c.phase("caps", 0.6, 0.8)))
        P.label(dax, xe + we / 2, -0.75, "epithet", EPI_COL, 28, Cp * ease(c.phase("caps", 0.6, 0.8)))

    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        big_name(dax, 0.75, D, SLANT, width=4.6)
        k, xg, xe, wg, we = name_layout(3.4, FS)
        draw_word(dax, GEN, xg, -0.75, k, WHITE, D * ease(c.phase("math", 0.3, 0.55)), 0.0, FS)
        draw_word(dax, EPI, xe, -0.75, k, WHITE, D * ease(c.phase("math", 0.3, 0.55)), 0.0, FS)
        ua = D * ease(c.phase("math", 0.45, 0.7))
        for x0, w in ((xg, wg), (xe, we)):
            dax.plot([x0 - 0.04, x0 + w + 0.04], [-0.93, -0.93], color=PINK, lw=4, alpha=ua, solid_capstyle="round",
                     zorder=8)
        P.label(dax, 0, 1.75, "printed", GOLD, 26, D)
        P.label(dax, 0, -0.08, "handwritten", PINK, 26, D * ease(c.phase("math", 0.3, 0.55)))

    c.steps([("printed → italics · handwritten → underline", 0.0, WHITE),
             ("one name, worldwide", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "वैज्ञानिक नाम तिरछे क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("भारत में ही आम के कई नाम हैं। पर उसका वैज्ञानिक नाम हमेशा तिरछा लिखा जाता है। क्यों?",
                     "आम, आंबा, मामिडी, मैंगो… पर वैज्ञानिक नाम हमेशा तिरछे अक्षरों में। क्यों?"),
        "many":     ("स्थानीय नाम जगह के साथ बदलते हैं। वैज्ञानिकों को ऐसा नाम चाहिए जो पूरी दुनिया समझे।",
                     "स्थानीय नाम जगह-जगह बदलते हैं → भ्रम। विज्ञान को एक सार्वभौमिक नाम चाहिए"),
        "binomial": ("लिनियस ने हर जीव को दो शब्द दिए। पहला वंश, दूसरा जाति संकेत पद।",
                     "द्विनाम पद्धति (लिनियस): वंश + जाति संकेत पद"),
        "latin":    ("ये नाम लैटिन भाषा के या लैटिन रूप में होते हैं। तिरछे अक्षर इसी लैटिन मूल को दिखाते हैं।",
                     "नाम लैटिन या लैटिनीकृत → तिरछे अक्षर = लैटिन मूल"),
        "standout": ("अंग्रेज़ी के पूरे पन्ने में तिरछा नाम तुरंत अलग दिखता है।",
                     "किसी भी पाठ में तिरछा नाम तुरंत अलग दिखता है"),
        "hand":     ("हाथ से तिरछा लिखना मुश्किल है, इसलिए दोनों शब्दों को अलग अलग रेखांकित करते हैं।",
                     "हाथ से लिखें तो → हर शब्द को अलग-अलग रेखांकित करें"),
        "caps":     ("वंश का पहला अक्षर बड़ा, और जाति संकेत पद का पहला अक्षर छोटा होता है।",
                     "वंश → पहला अक्षर Capital · जाति संकेत पद → small:  Mangifera indica"),
        "math":     ("छपाई में तिरछा, हाथ से लिखें तो रेखांकित। पूरी दुनिया में एक ही नाम।",
                     "छपाई → तिरछे अक्षर · हाथ से → रेखांकित"),
        "end":      ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — वैज्ञानिक नाम तिरछे अक्षरों में (या रेखांकित) क्यों लिखे जाते हैं?

🥭 आम = Aam, Amba, Mamidi, Mango… स्थानीय नाम जगह के साथ बदलते हैं → भ्रम
✅ विज्ञान को एक सार्वभौमिक नाम चाहिए → द्विनाम पद्धति (कैरोलस लिनियस)

1️⃣ दो शब्द: वंश + जाति संकेत पद → Mangifera indica
2️⃣ नाम लैटिन या लैटिनीकृत होते हैं → छपाई में तिरछे अक्षर (इटैलिक) = लैटिन मूल
3️⃣ हाथ से लिखें तो → हर शब्द अलग-अलग रेखांकित
4️⃣ वंश का पहला अक्षर बड़ा (Capital), जाति संकेत पद का छोटा (small)

तिरछा नाम किसी भी पाठ में तुरंत अलग दिखता है।

जीव जगत — NEET जीवविज्ञान (कक्षा 11 NCERT)। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #BinomialNomenclature #Biology""",
}
