"""WHY? — Why is matrix multiplication not commutative (AB ≠ BA)?  (Class 12 Maths, Matrices)

One picture: a matrix is an ACTION. A = turn 90° anticlockwise, B = flip in the x-axis.
(AB)x = A(Bx) → B acts first. Flip-then-turn and turn-then-flip leave the same "F" in different places,
and row-by-column multiplication gives the same answer: AB ≠ BA.
"""
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why is AB ≠ BA for MATRICES?"
TAGS = "Class 12 Maths"
END_Y = 0.228
PLAN_RANK = 27
BEATS = [
    ("hook",    "Two times three equals three times two. So why is A B usually not equal to B A?",
                "2 × 3 = 3 × 2… so why is AB usually NOT equal to BA?", 3.8),
    ("actions", "Think of a matrix as an action. A turns a shape ninety degrees. B flips it over.",
                "A matrix is an ACTION. A = turn 90° ↺ · B = flip in the x-axis", 4.6),
    ("rule",    "A B times a point means A of B x. So B acts first, then A.",
                "(AB)x = A(Bx) → B acts FIRST, then A", 3.8),
    ("left",    "A B: flip first, then turn. The letter F lands here.",
                "AB: flip first, then turn…", 4.4),
    ("right",   "B A: turn first, then flip. Same two moves, but the F lands somewhere else!",
                "BA: turn first, then flip… same moves, DIFFERENT result!", 5.0),
    ("numbers", "Multiply row by column, and the numbers agree. A B and B A are different matrices.",
                "Row × column agrees: AB and BA are different matrices.", 4.8),
    ("exam",    "Exam tip. A plus B whole squared is A squared plus A B plus B A plus B squared.",
                "Exam tip: (A + B)² = A² + AB + BA + B², NOT A² + 2AB + B²", 5.2),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🔢 WHY? — Why is AB ≠ BA for matrices?

2 × 3 = 3 × 2… but matrices don't play by that rule. Why?
A matrix is an ACTION 🔄 — A = turn 90°, B = flip in the x-axis.
(AB)x = A(Bx) → B acts first, then A.
Flip-then-turn and turn-then-flip leave the same shape in DIFFERENT places ✨
Row × column confirms it: AB ≠ BA (in general).

📝 Exam tip: (A + B)² = A² + AB + BA + B² — never write 2AB unless AB = BA.

Matrices — Class 12 Maths. 📘

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Matrices #Class12Maths #VisualMaths #BoardExam2027 #CBSE #MathsTricks"""

# ── the maths, computed ──
A = np.array([[0, -1], [1, 0]])            # rotate 90° anticlockwise
B = np.array([[1, 0], [0, -1]])            # reflect in the x-axis
AB, BA = A @ B, B @ A
assert (AB == [[0, 1], [1, 0]]).all() and (BA == [[0, -1], [-1, 0]]).all() and not (AB == BA).all()
F = np.array([(0.25, 0.25), (0.50, 0.25), (0.50, 0.75), (0.95, 0.75), (0.95, 1.00), (0.50, 1.00),
              (0.50, 1.25), (1.25, 1.25), (1.25, 1.50), (0.25, 1.50)])   # an "F": no symmetry, so every move shows
assert np.allclose((AB @ F.T).T, F[:, ::-1])          # AB = reflection in y = x  → stays in quadrant I
assert np.allclose((BA @ F.T).T, -F[:, ::-1])         # BA = reflection in y = −x → lands in quadrant III

LX, RX = -1.9, 1.9                       # panel centres
PY = 0.55                                  # panel centre height
R = 1.60                                   # panel half-size


def rot(t):
    """Rotation by 90°·t anticlockwise (t = 1 → A)."""
    a = np.pi / 2 * t
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


def flip(t):
    """Smooth squash from I to B (t = 1 → B)."""
    return np.array([[1, 0], [0, 1 - 2 * t]])


# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "turn 90°": "90° घुमाओ", "flip": "पलटो", "1 · flip": "1 · पलटो", "2 · turn": "2 · घुमाओ",
    "1 · turn": "1 · घुमाओ", "2 · flip": "2 · पलटो", "B acts first, then A": "पहले B, फिर A",
}


def _lang():
    import sys
    for name in ("__main__", "why_kit"):
        g = getattr(sys.modules.get(name), "G", None)
        if g and "lang" in g:
            return g["lang"]
    return "en"


def L(s):
    if _lang() != "hi":
        return s
    _hindi_fonts()
    return HI_LABELS.get(s, s)


def _hindi_fonts():
    """Devanagari fallback after the house Latin font (matplotlib ≥ 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    fp = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(fp))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


def matrix(dax, x, y, M, color, a, label=None, size=30):
    """A 2×2 matrix with square brackets, centred on (x, y)."""
    if a <= 0:
        return
    dx, dy, bw, bh = 0.36, 0.30, 0.66, 0.58
    for i in range(2):
        for j in range(2):
            v = int(M[i][j])
            outline(dax.text(x + (j - 0.5) * 2 * dx, y + (0.5 - i) * 2 * dy, f"{v}".replace("-", "−"), color=WHITE,
                             fontsize=size, fontweight="bold", ha="center", va="center", alpha=a, zorder=9))
    for s in (-1, 1):
        xb = x + s * bw
        dax.plot([xb - s * 0.10, xb, xb, xb - s * 0.10], [y + bh, y + bh, y - bh, y - bh], color=color, lw=3,
                 alpha=a, zorder=8, solid_capstyle="round", clip_on=False)
    if label:
        outline(dax.text(x - bw - 0.12, y, label, color=color, fontsize=size, fontweight="bold", ha="right",
                         va="center", alpha=a, zorder=9))


def axes_cross(dax, cx, a):
    dax.plot([cx - R, cx + R], [PY, PY], color=GREY, lw=2, alpha=a, zorder=1)
    dax.plot([cx, cx], [PY - R, PY + R], color=GREY, lw=2, alpha=a, zorder=1)


def shape(dax, cx, M, color, a, ghost=False):
    P = (M @ F.T).T + np.array([cx, PY])
    if ghost:
        dax.add_patch(Polygon(P, closed=True, facecolor="none", edgecolor=LTGREY, lw=2, ls=(0, (4, 3)),
                              alpha=0.55 * a, zorder=2))
    else:
        dax.add_patch(Polygon(P, closed=True, facecolor=color, edgecolor=WHITE, lw=2.5, alpha=0.85 * a, zorder=4))


def step_tag(dax, x, y, s, color, a):
    if a > 0:
        outline(dax.text(x, y, L(s), color=color, fontsize=26, fontweight="bold", ha="center", va="center",
                         alpha=a, zorder=9))


def draw(c):
    dax = c.area(0.0, 0.15, 7.2)

    # hook: numbers commute… do matrices?
    ha = ease(c.phase("hook", 0.05, 0.35)) * (1 - ease(c.phase("actions", 0.0, 0.25)))
    if ha > 0:
        outline(dax.text(0, 1.3, "2 × 3 = 3 × 2  ✓", color=GREEN, fontsize=46, fontweight="bold", ha="center",
                         va="center", alpha=ha, zorder=9))
        hb = ease(c.phase("hook", 0.4, 0.7)) * ha
        outline(dax.text(0, -0.3, "AB = BA  ?", color=PINK, fontsize=54, fontweight="bold", ha="center",
                         va="center", alpha=hb, zorder=9))

    # the two actions, shown as matrices
    ma = ease(c.phase("actions", 0.15, 0.45)) * (1 - ease(c.phase("left", 0.0, 0.2)))
    if ma > 0:
        matrix(dax, LX + 0.25, 1.45, A, CYAN, ma, "A =")
        mb = min(ma, ease(c.phase("actions", 0.45, 0.75)))
        matrix(dax, RX + 0.25, 1.45, B, PURPLE, mb, "B =")
        step_tag(dax, LX, 0.25, "turn 90°", CYAN, ma)
        step_tag(dax, RX, 0.25, "flip", PURPLE, mb)
        # tiny demo arrows under the matrices
        dax.add_patch(FancyArrowPatch((LX - 0.5, -0.35), (LX + 0.5, -0.35), connectionstyle="arc3,rad=0.6",
                                      arrowstyle="-|>", mutation_scale=26, color=CYAN, lw=3, alpha=ma, zorder=6))
        dax.add_patch(FancyArrowPatch((RX, -0.05), (RX, -0.85), arrowstyle="<|-|>", mutation_scale=26,
                                      color=PURPLE, lw=3, alpha=mb, zorder=6))

    # the order rule
    if c.at("rule") and not c.at("left"):
        c.steps([(r"$(AB)\,x = A\,(B\,x)$", 0.05, WHITE), (L("B acts first, then A"), 0.45, GOLD)],
                ys=(0.352, 0.290), beat="rule")

    # two panels
    pa = ease(c.phase("left", 0.0, 0.2))
    if pa <= 0:
        return
    for cx, name, col in ((LX, "AB", CYAN), (RX, "BA", PINK)):
        ra2 = pa if name == "AB" else ease(c.phase("right", 0.0, 0.15))
        axes_cross(dax, cx, pa)
        shape(dax, cx, np.eye(2), WHITE, pa, ghost=True)
        outline(dax.text(cx, PY + R + 0.35, name, color=col, fontsize=44, fontweight="bold", ha="center",
                         va="center", alpha=ra2, zorder=9))

    # left: B first (flip), then A (turn)
    f1 = ease(c.phase("left", 0.15, 0.5))
    t1 = ease(c.phase("left", 0.55, 0.9))
    shape(dax, LX, rot(t1) @ flip(f1), CYAN, pa)
    step_tag(dax, LX - 0.9, PY - R - 0.3, "1 · flip", PURPLE, ease(c.phase("left", 0.15, 0.3)))
    step_tag(dax, LX + 0.9, PY - R - 0.3, "2 · turn", CYAN, ease(c.phase("left", 0.55, 0.7)))

    # right: A first (turn), then B (flip)
    rp = ease(c.phase("right", 0.0, 0.15))
    if rp > 0:
        t2 = ease(c.phase("right", 0.1, 0.4))
        f2 = ease(c.phase("right", 0.45, 0.75))
        shape(dax, RX, flip(f2) @ rot(t2), PINK, rp)
        step_tag(dax, RX - 0.9, PY - R - 0.3, "1 · turn", CYAN, ease(c.phase("right", 0.1, 0.25)))
        step_tag(dax, RX + 0.9, PY - R - 0.3, "2 · flip", PURPLE, ease(c.phase("right", 0.45, 0.6)))
    da = ease(c.phase("right", 0.8, 0.95))
    if da > 0:
        outline(dax.text(0, PY, "≠", color=GOLD, fontsize=72, fontweight="bold", ha="center", va="center",
                         alpha=da, zorder=9))

    # the numbers agree
    na = ease(c.phase("numbers", 0.1, 0.4))
    if na > 0:
        matrix(dax, LX + 0.45, PY - R - 1.1, AB, CYAN, na, "AB =", size=28)
        matrix(dax, RX + 0.45, PY - R - 1.1, BA, PINK, ease(c.phase("numbers", 0.35, 0.65)), "BA =", size=28)

    if c.at("exam"):
        c.steps([(r"$(A+B)^{2} \neq A^{2} + 2AB + B^{2}$", 0.05, WHITE),
                 (r"$(A+B)^{2} = A^{2} + AB + BA + B^{2}$", 0.4, GOLD)], ys=(0.352, 0.290), beat="exam")


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "आव्यूहों में AB ≠ BA क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("दो गुणा तीन, तीन गुणा दो के बराबर है। तो आव्यूहों में ए बी, बी ए क्यों नहीं?",
                    "2 × 3 = 3 × 2… तो आव्यूहों में AB ≠ BA क्यों?"),
        "actions": ("आव्यूह को एक क्रिया समझिए। ए आकृति को नब्बे डिग्री घुमाता है, बी उसे पलट देता है।",
                    "आव्यूह = एक क्रिया। A = 90° घुमाओ ↺ · B = x-अक्ष में पलटो"),
        "rule":    ("ए बी गुणा एक्स का मतलब है ए, बी एक्स पर। यानी पहले बी, फिर ए।",
                    "(AB)x = A(Bx) → पहले B, फिर A"),
        "left":    ("ए बी: पहले पलटो, फिर घुमाओ। अक्षर एफ यहाँ पहुँचता है।",
                    "AB: पहले पलटो, फिर घुमाओ…"),
        "right":   ("बी ए: पहले घुमाओ, फिर पलटो। वही दो क्रियाएँ, पर एफ कहीं और पहुँच गया!",
                    "BA: पहले घुमाओ, फिर पलटो… वही क्रियाएँ, अलग परिणाम!"),
        "numbers": ("पंक्ति गुणा स्तंभ करके देखिए। ए बी और बी ए सच में अलग आव्यूह हैं।",
                    "पंक्ति × स्तंभ भी यही कहता है: AB और BA अलग हैं।"),
        "exam":    ("परीक्षा टिप। ए प्लस बी का वर्ग, ए स्क्वेयर्ड प्लस ए बी प्लस बी ए प्लस बी स्क्वेयर्ड।",
                    "परीक्षा टिप: 2AB नहीं! (A+B)² = A² + AB + BA + B²"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🔢 WHY? (हिंदी) — आव्यूहों में AB ≠ BA क्यों होता है?

2 × 3 = 3 × 2… पर आव्यूह यह नियम नहीं मानते। क्यों?
आव्यूह एक क्रिया है 🔄 — A = 90° घुमाओ, B = x-अक्ष में पलटो।
(AB)x = A(Bx) → पहले B, फिर A।
पहले पलटो फिर घुमाओ, या पहले घुमाओ फिर पलटो — आकृति अलग-अलग जगह पहुँचती है ✨
पंक्ति × स्तंभ से भी यही मिलता है: AB ≠ BA (व्यापक रूप में)।

📝 परीक्षा टिप: (A + B)² = A² + AB + BA + B² — 2AB तभी लिखें जब AB = BA हो।

आव्यूह — कक्षा 12 गणित। 📘

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class12Maths #Matrices #BoardExam2027""",
}
