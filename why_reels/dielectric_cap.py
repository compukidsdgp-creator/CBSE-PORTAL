"""WHY? — Why does a dielectric increase capacitance?  (Class 12 Physics · Electrostatic Potential and Capacitance)
Follows NCERT Class 12 Physics Part I, Ch. 2, 'Dielectrics and polarisation' and 'Effect of dielectric on capacitance':
the field E₀ polarises the slab, net charge appears only on its faces (−σp near the +plate, +σp near the −plate),
their field opposes E₀, so E = E₀/K, V = Ed = V₀/K for the same Q, and C = Q/V = K·C₀ (K > 1).
K = 4 and the 12 µC / 12 V numbers are illustrative only (no real material is claimed)."""
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why does a DIELECTRIC raise CAPACITANCE?"
TAGS = "Class 12 Physics"
PLAN_RANK = 32

# illustrative numbers, all computed here
K = 4
Q_UC = 12                       # charge on the plates, µC (kept fixed)
V0 = 12                         # voltage without the slab, V
C0 = Q_UC / V0                  # µF
V1 = V0 / K                     # voltage with the slab
C1 = Q_UC / V1                  # µF
assert abs(C1 - K * C0) < 1e-9


def _n(x):
    return f"{x:g}"


BEATS = [
    ("hook",    "Plastic between capacitor plates makes them store more charge. Why?",
                "PLASTIC between capacitor plates → MORE charge stored. Why?", 3.6),
    ("plates",  "Plus Q and minus Q on the plates make a field, E naught.",
                "+Q and −Q on the plates → a field E₀ between them.", 3.6),
    ("slab",    "Slide in a dielectric. Its charges can't flow, but they can shift.",
                "Slide in a DIELECTRIC: charges can't flow… but they can SHIFT.", 4.0),
    ("stretch", "Plus shifts down, minus shifts up. Every molecule becomes a dipole.",
                "+ shifts down, − shifts up → every molecule is a DIPOLE (polarisation).", 4.2),
    ("surface", "Inside, they cancel. Only the faces stay charged, opposite to the plates.",
                "Inside they CANCEL. Only the FACES stay charged: − near +Q, + near −Q.", 4.6),
    ("oppose",  "Their field points up. So the field inside drops to E naught by K.",
                "The faces' field points UP → field drops to E₀/K", 4.2),
    ("volt",    "V equals E d. Same charge, K times less voltage.",
                "V = E·d → same Q, but V is K times SMALLER.", 3.8),
    ("math",    "C is Q over V, so C becomes K C naught. More charge for the same voltage.",
                "C = Q/V → C = K·C₀. More charge at the same voltage!", 4.6),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """⚡ WHY? — Why does a DIELECTRIC increase capacitance?

Plates with +Q and −Q make a field E₀ between them.
Slide in an insulator → its charges can't flow, but they SHIFT: every molecule becomes a dipole (polarisation).
Inside, neighbours cancel — only the FACES stay charged: − near +Q, + near −Q.

Their field points the OTHER way → E = E₀/K → V = Ed falls K times.
C = Q/V → C = K·C₀ ✨ (on a battery: K times more charge!)

Electrostatic Potential & Capacitance — Class 12 Physics. 📘

💾 Save it · 📤 Share with your physics group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Capacitance #Dielectric #Class12Physics #Electrostatics #CBSE #BoardExam2027"""

PX = 2.85                       # plate half-width
PY = 1.75                       # plate y (top +, bottom −)
SX, SY = 2.75, PY - 0.09        # slab half-size: it fills the gap (NCERT case)
COLS = [-2.25, -1.35, -0.45, 0.45, 1.35, 2.25]
ROWS = [1.15, 0.0, -1.15]
ARROW_X = [-1.8, 0.0, 1.8]
RTXT = 0.447                    # read-out line under the capacitor (figure fraction)


# ── picture text in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
def _lang():
    import sys
    for name in ("__main__", "why_kit"):
        g = getattr(sys.modules.get(name), "G", None)
        if g and "lang" in g:
            return g["lang"]
    return "en"


def T(en, hi):
    return hi if _lang() == "hi" else en


def _hindi_fonts():
    """Devanagari fallback after the house Latin font (matplotlib ≥ 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    f = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(f))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


def arrow(dax, x, y0, y1, color, a, lw=4, z=5, ms=26):
    if a <= 0.01 or abs(y1 - y0) < 0.05:
        return
    dax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                                  alpha=a, zorder=z, shrinkA=0, shrinkB=0))


def draw(c):
    hi = _lang() == "hi"
    if hi:
        _hindi_fonts()
    hs = 1.15 if hi else 1.0                     # Devanagari reads smaller at the same point size
    dax = c.area(0.0, -0.35, 7.2)
    a0 = ease(c.phase("hook", 0.05, 0.4))
    endfade = 1 - ease(c.phase("end", 0.0, 0.3))

    # plates with their charges
    for y, sgn, col in ((PY, "+", PINK), (-PY, "−", CYAN)):
        dax.add_patch(Rectangle((-PX, y - 0.09), 2 * PX, 0.18, facecolor=col, edgecolor="none", alpha=a0, zorder=6))
        for x in np.linspace(-2.5, 2.5, 10):
            outline(dax.text(x, y + (0.32 if sgn == "+" else -0.32), sgn, ha="center", va="center", fontsize=24,
                             color=col, fontweight="bold", alpha=a0, zorder=7), 4)
    la = ease(c.phase("plates", 0.05, 0.35))
    outline(dax.text(-PX - 0.15, PY + 0.32, "+Q", ha="right", va="center", fontsize=26, color=PINK,
                     fontweight="bold", alpha=la, zorder=7))
    outline(dax.text(-PX - 0.15, -PY - 0.32, "−Q", ha="right", va="center", fontsize=26, color=CYAN,
                     fontweight="bold", alpha=la, zorder=7))

    # slab slides in from the right
    sa = ease(c.phase("slab", 0.0, 0.55))
    off = lerp(8.5, 0.0, sa)
    if c.at("slab"):
        dax.add_patch(FancyBboxPatch((-SX + off, -SY), 2 * SX, 2 * SY, boxstyle="round,pad=0,rounding_size=0.12",
                                     facecolor="#3b2d6b", edgecolor=PURPLE, lw=2.5, alpha=0.75, zorder=2))
    # molecules: + and − clouds that separate along the field
    st = ease(c.phase("stretch", 0.1, 0.6))
    sep = 0.17 * st
    inner = 1 - 0.75 * ease(c.phase("surface", 0.1, 0.45))
    if c.at("slab"):
        for ri, y in enumerate(ROWS):
            for x in COLS:
                mx = x + off
                edge_top, edge_bot = ri == 0, ri == len(ROWS) - 1
                ap = 1.0 if edge_bot else inner        # + of the bottom row is the bottom face charge
                am = 1.0 if edge_top else inner        # − of the top row is the top face charge
                if st < 0.05:
                    dax.add_patch(Circle((mx, y), 0.2, facecolor=PURPLE, edgecolor=WHITE, lw=1.5, alpha=0.9, zorder=4))
                    continue
                dax.add_patch(Ellipse((mx, y), 0.46, 0.40 + 2 * sep, facecolor="none", edgecolor=WHITE, lw=1.4,
                                      alpha=0.55 * inner, zorder=3))
                dax.add_patch(Circle((mx, y - sep), 0.16, facecolor=PINK, edgecolor="none", alpha=0.95 * ap, zorder=4))
                dax.add_patch(Circle((mx, y + sep), 0.16, facecolor=CYAN, edgecolor="none", alpha=0.95 * am, zorder=4))
                dax.text(mx, y - sep, "+", ha="center", va="center", fontsize=16, color=NAVY, fontweight="bold",
                         alpha=ap, zorder=5)
                dax.text(mx, y + sep - 0.01, "−", ha="center", va="center", fontsize=16, color=NAVY, fontweight="bold",
                         alpha=am, zorder=5)
    if c.at("stretch") and not c.at("surface"):
        pa = ease(c.phase("stretch", 0.55, 0.8))
        c.text(0.5, RTXT, T("every molecule → a tiny DIPOLE", "हर अणु → एक छोटा द्विध्रुव"), size=28 * hs, color=WHITE, alpha=pa)

    # face-charge glow and labels
    fa = ease(c.phase("surface", 0.35, 0.7))
    if fa > 0:
        for y, col in ((ROWS[0] + 0.17, CYAN), (ROWS[-1] - 0.17, PINK)):
            dax.add_patch(Rectangle((-SX, y - 0.3), 2 * SX, 0.6, facecolor=col, edgecolor="none",
                                    alpha=0.18 * fa, zorder=3))
    if c.at("surface") and not c.at("oppose"):
        c.text(0.5, RTXT, T("inside: + and − cancel → only the FACES are charged",
                             "अंदर + और − कट गए → सिर्फ़ सतहों पर आवेश"), size=26 * hs, color=WHITE,
               alpha=ease(c.phase("surface", 0.1, 0.35)), max_w=0.94)

    # field arrows: E₀ before the slab; inside the slab they shrink to E₀/K
    shrink = ease(c.phase("oppose", 0.35, 0.8))
    ea = ease(c.phase("plates", 0.3, 0.6))
    top, bot = PY - 0.2, -PY + 0.2
    for x in ARROW_X:
        if not c.at("slab") or sa < 0.95:
            arrow(dax, x, top, bot, WHITE, ea, lw=4)
        else:
            mid, half = 0.0, (SY - 0.1) * lerp(1.0, 1.0 / K, shrink)
            col = WHITE if shrink < 0.5 else GOLD
            arrow(dax, x, mid + half, mid - half, col, 1.0, lw=4, z=6)
    if ea > 0 and not c.at("stretch"):
        outline(dax.text(ARROW_X[-1] + 0.15, 0.35, "E₀", ha="left", va="center", fontsize=28, color=WHITE,
                         fontweight="bold", alpha=ea * (1 - ease(c.phase("slab", 0.0, 0.3))), zorder=8))
    # opposing field of the face charges (upward, green)
    oa = ease(c.phase("oppose", 0.05, 0.3)) * (1 - ease(c.phase("volt", 0.0, 0.3)))
    if oa > 0:
        for x in (-0.9, 0.9):
            arrow(dax, x, -1.0, 1.0, GREEN, oa, lw=4, z=6)
    if c.at("oppose") and not c.at("volt"):
        ga = ease(c.phase("oppose", 0.05, 0.25)) * (1 - ease(c.phase("oppose", 0.45, 0.55)))
        c.text(0.5, RTXT, T("green: field of the FACES, pointing UP", "हरा: सतहों का क्षेत्र, ऊपर की ओर"), size=27 * hs, color=GREEN, alpha=ga)
        c.text(0.5, RTXT, T("gold: net field inside = E₀/K", "सुनहरा: अंदर कुल क्षेत्र = E₀/K"), size=28 * hs, color=GOLD,
               alpha=ease(c.phase("oppose", 0.55, 0.7)))

    # read-out under the capacitor
    va = ease(c.phase("volt", 0.1, 0.35))
    vv = lerp(V0, V1, ease(c.phase("volt", 0.35, 0.8)))
    if va > 0 and not c.at("math"):
        c.text(0.5, RTXT, f"Q = {Q_UC} µC {T('(same)', '(वही)')}   ·   V = {vv:.0f} V", size=28, color=WHITE, alpha=va)
    ma = ease(c.phase("math", 0.0, 0.2)) * endfade
    if ma > 0:
        c.text(0.5, RTXT, f"C₀ = {Q_UC}/{V0} = {_n(C0)} µF  →  C = {Q_UC}/{_n(V1)} = {_n(C1)} µF   (K = {K})",
               size=26, color=WHITE, alpha=ma, max_w=0.94)
    c.steps([("E = E₀/K  →  V = V₀/K", 0.05, WHITE),
             ("C = Q/V = K·C₀", 0.4, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "परावैद्युत से C क्यों बढ़े?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("संधारित्र की प्लेटों के बीच प्लास्टिक डालो, तो वह ज़्यादा आवेश रखता है। क्यों?",
                    "प्लेटों के बीच प्लास्टिक → ज़्यादा आवेश! क्यों?"),
        "plates":  ("प्लेटों पर प्लस क्यू और माइनस क्यू आवेश है, बीच में विद्युत क्षेत्र ई नॉट।",
                    "प्लेटों पर +Q और −Q → बीच में क्षेत्र E₀"),
        "slab":    ("अब परावैद्युत डालिए। इसके आवेश बह नहीं सकते, पर थोड़ा खिसक सकते हैं।",
                    "परावैद्युत डालिए: आवेश बहते नहीं… पर खिसकते हैं"),
        "stretch": ("धन आवेश नीचे, ऋण आवेश ऊपर खिसकता है। हर अणु द्विध्रुव बन जाता है।",
                    "+ नीचे, − ऊपर → हर अणु द्विध्रुव (ध्रुवण)"),
        "surface": ("अंदर आवेश एक दूसरे को काट देते हैं। सिर्फ़ दोनों सतहों पर आवेश बचता है।",
                    "अंदर आवेश कट जाते हैं → सिर्फ़ सतहों पर आवेश"),
        "oppose":  ("इन सतही आवेशों का क्षेत्र ऊपर की ओर है। अंदर क्षेत्र घटकर ई नॉट बटा के।",
                    "सतहों का क्षेत्र ऊपर → अंदर E = E₀/K"),
        "volt":    ("वी बराबर ई डी। आवेश वही, पर विभवांतर अब के गुना कम।",
                    "V = E·d → Q वही, पर V, K गुना कम"),
        "math":    ("सी बराबर क्यू बटा वी, तो धारिता के सी नॉट। उसी विभवांतर पर ज़्यादा आवेश।",
                    "C = Q/V → C = K·C₀ → उसी V पर ज़्यादा आवेश!"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚡ WHY? (हिंदी) — परावैद्युत डालने से संधारित्र की धारिता क्यों बढ़ती है?

+Q और −Q वाली प्लेटों के बीच क्षेत्र E₀ होता है।
कुचालक डालिए → आवेश बहते नहीं, पर खिसकते हैं: हर अणु द्विध्रुव बन जाता है (ध्रुवण)।
अंदर आवेश एक-दूसरे को काट देते हैं — सिर्फ़ सतहों पर बचते हैं: +Q के पास −, −Q के पास +

इनका क्षेत्र उल्टी दिशा में → E = E₀/K → V = Ed, K गुना कम।
C = Q/V → C = K·C₀ ✨ (बैटरी से जुड़ा हो तो K गुना ज़्यादा आवेश!)

स्थिरवैद्युत विभव तथा धारिता — कक्षा 12 भौतिकी। 📘

💾 सेव करें · 📤 अपने फ़िज़िक्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Capacitance #Dielectric #Class12Physics #BoardExam2027""",
}
