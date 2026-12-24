"""WHY? — Why is √2 irrational?  (Class 10 Maths · Real Numbers) — proof by contradiction, drawn with squares.

NCERT Class 10, Ch. 1 (Theorem 1.3): assume √2 = p/q with p, q coprime → p² = 2q² → p even (Theorem 1.2) → p = 2c
→ q² = 2c² → q even → common factor 2, contradiction. The squares are drawn to scale: side p = √2 · side q.
"""
import math
from decimal import Decimal, getcontext
from matplotlib.patches import Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, GREY

TITLE = r"Why is $\sqrt{2}$ IRRATIONAL?"
TAGS = "Class 10 Maths"
PLAN_RANK = 23
BEATS = [
    ("hook",   "Root two never ends, never repeats. Why can't it be a fraction?",
               "√2 never ends, never repeats. Why can't it be a FRACTION?", 3.6),
    ("assume", "Suppose it can. Root two is p over q, with no common factor.",
               "Suppose √2 = p/q in lowest terms: NO common factor.", 4.0),
    ("square", "Square both sides. p squared is two q squared, so p squared is even.",
               "Square both sides: p² = 2q² → p² is EVEN.", 4.0),
    ("peven",  "Odd times odd is odd. So p must be even. Write p as two c.",
               "Odd × odd = odd → p must be EVEN. Write p = 2c.", 4.2),
    ("qeven",  "Then four c squared is two q squared. So q squared is two c squared. q is even!",
               "4c² = 2q² → q² = 2c² → q is EVEN too!", 4.8),
    ("clash",  "Both p and q are even. A common factor of two! But we said none.",
               "p and q BOTH even → common factor 2. But we said NONE!", 4.4),
    ("math",   "Contradiction. So root two is irrational.",
               "Contradiction! The assumption was wrong → √2 is IRRATIONAL.", 3.4),
    ("exam",   "A board favourite. The same steps prove root three and root five irrational.",
               "Board favourite! Same steps (3 or 5 in place of 2) prove √3, √5 irrational.", 4.0),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """📐 WHY? — Why is √2 irrational?

Suppose √2 = p/q in lowest terms (no common factor)…
Square it: p² = 2q² → p² even → p even → p = 2c
4c² = 2q² → q² = 2c² → q even too!
Both even = common factor 2 ❌ Contradiction → √2 is IRRATIONAL ✨

The squares are drawn to scale: one p-square = two q-squares.
Real Numbers — Class 10 Maths. The same steps prove √3 and √5 irrational. 🧠

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #RealNumbers #Class10Maths #Irrational #BoardExam2027 #CBSE #MathsTricks"""

getcontext().prec = 40
ROOT2 = Decimal(2).sqrt()
DIGITS = str(ROOT2)[:14]                     # "1.414213562373"
S2 = math.sqrt(2)                            # side of the p-square when the q-square has side 1
C = S2 / 2                                   # side of the c-square (p = 2c)
assert abs(S2 * S2 - 2) < 1e-12 and abs(2 * C * C - 1) < 1e-12     # p² = 2q² and q² = 2c², to scale

# frame y of a drawing y (area: width 4.8, cy 0): 0.6175 + 0.1172·y
Y1 = -0.60                                   # bottom of row 1 (p² = q² + q²)
Y2 = -1.76                                   # bottom of row 2 (q² = c² + c²)

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
# Hindi labels avoid $…$ mathtext: mathtext cannot draw Devanagari, so they use Unicode (√2, p², q²).
HI_LABELS = {
    "lowest terms · NO common factor": "सरलतम रूप · कोई उभयनिष्ठ गुणनखंड नहीं",
    "p = 2c   and   q is even": "p = 2c   और   q सम है",
    "BOTH divisible by 2 !": "दोनों 2 से विभाज्य!",
    "EVEN": "सम",
    r"Let $\sqrt{2} = \dfrac{p}{q}$,  p and q co-prime": "मान लें √2 = p/q,  p, q सहअभाज्य",
    r"so $p^{2}$ is even": "अतः p² सम है",
    "odd × odd = odd   →   p is even": "विषम × विषम = विषम  →  p सम है",
    r"$q^{2} = 2c^{2}$   →   q is even": "q² = 2c²  →  q भी सम है",
    "2 divides both p and q": "2 से p और q दोनों विभाज्य",
    "✗  contradicts 'co-prime'": "✗  'सहअभाज्य' से विरोधाभास",
    r"$\sqrt{2}$ is IRRATIONAL": "√2 अपरिमेय है",
    "Same steps, with 3 or 5 in place of 2:": "यही चरण, 2 की जगह 3 या 5 रखकर:",
    r"$\sqrt{3}$ ,  $\sqrt{5}$  are irrational too": "√3, √5 भी अपरिमेय हैं",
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



def _fade_out(c, beat, a=0.88, z=1.0):
    return 1 - ease(c.phase(beat, a, z))


def _sq(dax, x, y, s, col, a, label=None, fs=30, fill=0.30, lw=3):
    if a <= 0:
        return
    dax.add_patch(Rectangle((x, y), s, s, facecolor=col, edgecolor=col, alpha=fill * a, lw=0, zorder=2))
    dax.add_patch(Rectangle((x, y), s, s, facecolor="none", edgecolor=col, alpha=a, lw=lw, zorder=3))
    if label:
        outline(dax.text(x + s / 2, y + s / 2, label, color=WHITE, fontsize=fs, fontweight="bold",
                         ha="center", va="center", alpha=a, zorder=9))


def _sign(dax, x, y, s, a, col=WHITE, fs=40):
    if a > 0:
        outline(dax.text(x, y, s, color=col, fontsize=fs, fontweight="bold", ha="center", va="center", alpha=a, zorder=9))


def draw(c):
    dax = c.area(0.11, 0.0, 4.8)

    # ── hook: the decimal that never ends ──
    ha = ease(c.phase("hook", 0.05, 0.25)) * _fade_out(c, "assume", 0.0, 0.25)
    if ha > 0:
        n = int(lerp(3, len(DIGITS), ease(c.phase("hook", 0.05, 0.75))))
        c.text(0.5, 0.70, r"$\sqrt{2}$ = " + DIGITS[:n] + "…", size=48, color=CYAN, alpha=ha)
        qa = ease(c.phase("hook", 0.55, 0.85)) * ha
        c.text(0.5, 0.60, r"= $\dfrac{p}{q}$  ?", size=52, color=GOLD, alpha=qa)

    # ── the assumption card (top) ──
    ca = ease(c.phase("assume", 0.05, 0.3)) * _fade_out(c, "math", 0.0, 0.2)
    if ca > 0:
        c.pill(0.5, 0.772, 0.42, 0.078, GOLD, alpha=ca, dark="#2a2000")
        c.text(0.5, 0.772, r"$\sqrt{2} = \dfrac{p}{q}$", size=40, color=GOLD, alpha=ca)
    # "no common factor" tag: shown when assumed, comes back struck out in the clash
    ta = ease(c.phase("assume", 0.35, 0.6)) * _fade_out(c, "square", 0.0, 0.2)
    cl = ease(c.phase("clash", 0.0, 0.25)) * _fade_out(c, "math", 0.0, 0.2)
    if ta > 0:
        c.text(0.5, 0.705, L("lowest terms · NO common factor"), size=28, color=GREEN, alpha=ta)
    if cl > 0:
        c.text(0.5, 0.705, L("lowest terms · NO common factor"), size=28, color=GREEN, alpha=cl)
        st = ease(c.phase("clash", 0.45, 0.65))
        if st > 0:
            c.ax.plot([0.2, lerp(0.2, 0.8, st)], [0.705, 0.705], color=PINK, lw=5, transform=c.ax.transAxes, zorder=11)
        ba = ease(c.phase("clash", 0.15, 0.4))
        c.text(0.5, 0.60, L("p = 2c   and   q is even"), size=36, color=WHITE, alpha=ba)
        c.text(0.5, 0.52, L("BOTH divisible by 2 !"), size=42, color=PINK, alpha=ease(c.phase("clash", 0.35, 0.55)))

    # ── row 1: one p-square = two q-squares (to scale) ──
    r1 = ease(c.phase("square", 0.1, 0.45)) * _fade_out(c, "clash", 0.0, 0.15)
    dim = lerp(1.0, 0.55, ease(c.phase("qeven", 0.35, 0.6)))
    if r1 > 0:
        a = r1 * dim
        px = -2.06
        grid = ease(c.phase("peven", 0.45, 0.75))
        _sq(dax, px, Y1, S2, GOLD, a, None)
        if grid < 1:
            outline(dax.text(px + S2 / 2, Y1 + S2 / 2, r"$p^{2}$", color=WHITE, fontsize=36, ha="center",
                             va="center", alpha=a * (1 - grid), zorder=9))
        if grid > 0:                          # p = 2c: the p-square is four c-squares
            dax.plot([px + C, px + C], [Y1, Y1 + S2 * grid], color=GOLD, lw=2.5, alpha=a, zorder=4)
            dax.plot([px, px + S2 * grid], [Y1 + C, Y1 + C], color=GOLD, lw=2.5, alpha=a, zorder=4)
            for i in range(2):
                for j in range(2):
                    outline(dax.text(px + C * (i + 0.5), Y1 + C * (j + 0.5), r"$c^{2}$", color=WHITE, fontsize=24,
                                     ha="center", va="center", alpha=a * grid, zorder=9))
            for i in range(2):
                outline(dax.text(px - 0.14, Y1 + C * (i + 0.5), "c", color=GOLD, fontsize=24, fontweight="bold",
                                 ha="center", va="center", alpha=a * grid, zorder=9))
        sa = ease(c.phase("square", 0.3, 0.6)) * dim * _fade_out(c, "clash", 0.0, 0.15)
        _sign(dax, -0.40, Y1 + S2 / 2, "=", sa)
        _sq(dax, -0.12, Y1, 1.0, CYAN, sa, r"$q^{2}$")
        _sign(dax, 1.08, Y1 + 0.5, "+", sa)
        _sq(dax, 1.28, Y1, 1.0, CYAN, sa, r"$q^{2}$")
        ev = ease(c.phase("square", 0.7, 0.9)) * _fade_out(c, "peven", 0.0, 0.2) * dim
        if ev > 0:
            outline(dax.text(px + S2 / 2, Y1 - 0.16, L("EVEN"), color=GREEN, fontsize=24, fontweight="bold",
                             ha="center", va="center", alpha=ev * r1, zorder=9))

    # ── row 2: one q-square = two c-squares — the same picture, smaller ──
    r2 = ease(c.phase("qeven", 0.35, 0.7)) * _fade_out(c, "clash", 0.0, 0.15)
    if r2 > 0:
        qx = -1.00
        _sq(dax, qx, Y2, 1.0, CYAN, r2, r"$q^{2}$")
        _sign(dax, 0.28, Y2 + 0.5, "=", r2)
        _sq(dax, 0.56, Y2, C, GOLD, r2, r"$c^{2}$", fs=26)
        _sign(dax, 1.50, Y2 + C / 2, "+", r2)
        _sq(dax, 1.73, Y2, C, GOLD, r2, r"$c^{2}$", fs=26)

    # ── the working, one beat at a time ──
    work = {
        "assume": [(r"Let $\sqrt{2} = \dfrac{p}{q}$,  p and q co-prime", WHITE)],
        "square": [(r"$2 = \dfrac{p^{2}}{q^{2}}$   →   $p^{2} = 2q^{2}$", WHITE),
                   (r"so $p^{2}$ is even", GREEN)],
        "peven":  [(r"odd × odd = odd   →   p is even", WHITE),
                   (r"p = 2c", GREEN)],
        "qeven":  [(r"$(2c)^{2} = 2q^{2}$   →   $4c^{2} = 2q^{2}$", WHITE),
                   (r"$q^{2} = 2c^{2}$   →   q is even", GREEN)],
        "clash":  [(r"2 divides both p and q", WHITE),
                   (r"✗  contradicts 'co-prime'", PINK)],
    }
    name = c.cur["name"]
    for k, (s, col) in enumerate(work.get(name, [])):
        a = ease(c.phase(name, 0.12 + 0.3 * k, 0.32 + 0.3 * k)) * _fade_out(c, name, 0.94, 1.0)
        if a > 0:
            c.text(0.5, (0.345, 0.285)[k] - 0.008 * (1 - a), L(s), size=36, color=col, alpha=a, max_w=0.9)

    # ── result ──
    ma = ease(c.phase("math", 0.15, 0.45))
    if ma > 0 and not c.at("end"):
        c.text(0.5, 0.68, r"$\sqrt{2} \neq \dfrac{p}{q}$", size=64, color=PINK, alpha=ma * _fade_out(c, "exam", 0.0, 0.2))
        ga = ease(c.phase("math", 0.45, 0.7))
        w = 0.62
        c.pill(0.5, 0.32, w * back_out(ga), 0.062, GOLD, alpha=ga, dark="#2a2000")
        c.text(0.5, 0.32, L(r"$\sqrt{2}$ is IRRATIONAL"), size=44, color=GOLD, alpha=ga)
    xa = ease(c.phase("exam", 0.1, 0.4))
    if xa > 0 and not c.at("end"):
        c.text(0.5, 0.66, L("Same steps, with 3 or 5 in place of 2:"), size=30, color=WHITE, alpha=xa)
        c.text(0.5, 0.58, L(r"$\sqrt{3}$ ,  $\sqrt{5}$  are irrational too"), size=42, color=CYAN,
               alpha=ease(c.phase("exam", 0.35, 0.6)))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "√2 अपरिमेय क्यों है?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("रूट दो का दशमलव न ख़त्म होता है, न दोहराता है। फिर यह भिन्न क्यों नहीं बन सकता?",
                   "√2 कभी ख़त्म नहीं, कभी दोहराता नहीं। यह भिन्न क्यों नहीं बन सकता?"),
        "assume": ("मान लीजिए बन सकता है। रूट दो बराबर पी बटा क्यू, जहाँ पी और क्यू सहअभाज्य हैं।",
                   "मान लें √2 = p/q, जहाँ p, q सहअभाज्य: कोई उभयनिष्ठ गुणनखंड नहीं"),
        "square": ("दोनों ओर वर्ग कीजिए। पी स्क्वेयर्ड बराबर दो क्यू स्क्वेयर्ड। यानी पी स्क्वेयर्ड सम है।",
                   "वर्ग करें: p² = 2q² → p² सम है"),
        "peven":  ("विषम संख्या का वर्ग हमेशा विषम होता है। इसलिए पी सम है। पी को दो सी लिखिए।",
                   "विषम² हमेशा विषम → p सम है → p = 2c"),
        "qeven":  ("तब चार सी स्क्वेयर्ड बराबर दो क्यू स्क्वेयर्ड। तो क्यू स्क्वेयर्ड बराबर दो सी स्क्वेयर्ड। क्यू भी सम!",
                   "4c² = 2q² → q² = 2c² → q भी सम!"),
        "clash":  ("पी और क्यू दोनों सम हैं, यानी गुणनखंड दो उभयनिष्ठ है। पर हमने कहा था, कोई नहीं!",
                   "p और q दोनों सम → गुणनखंड 2 उभयनिष्ठ। पर मान्यता थी: कोई नहीं!"),
        "math":   ("यह विरोधाभास है। तो हमारी मान्यता ग़लत थी। रूट दो अपरिमेय है।",
                   "विरोधाभास! मान्यता ग़लत थी → √2 अपरिमेय है"),
        "exam":   ("बोर्ड परीक्षा का पसंदीदा प्रमाण। इन्हीं चरणों से रूट तीन और रूट पाँच भी अपरिमेय सिद्ध होते हैं।",
                   "बोर्ड का पसंदीदा! 2 की जगह 3 या 5 रखें → √3, √5 भी अपरिमेय"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """📐 WHY? (हिंदी) — √2 अपरिमेय क्यों है?

मान लीजिए √2 = p/q, जहाँ p और q सहअभाज्य हैं (कोई उभयनिष्ठ गुणनखंड नहीं)…
वर्ग करें: p² = 2q² → p² सम → p सम → p = 2c
4c² = 2q² → q² = 2c² → q भी सम!
दोनों सम = उभयनिष्ठ गुणनखंड 2 ❌ विरोधाभास → √2 अपरिमेय है ✨

वर्ग नाप से बने हैं: एक p-वर्ग = दो q-वर्ग।
कक्षा 10 गणित, वास्तविक संख्याएँ। इन्हीं चरणों से √3 और √5 भी अपरिमेय सिद्ध होते हैं। 🧠

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #RealNumbers #Class10Maths #BoardExam2027""",
}
