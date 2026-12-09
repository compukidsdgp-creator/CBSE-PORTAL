"""WHY? — Why does nitric acid NOT liberate hydrogen with most metals?  (Class 10 Science · Metals and Non-metals)

NCERT Class 10 Science, Ch 3 (Reactions of metals with acids): "Hydrogen gas is not evolved when a metal reacts with
nitric acid. It is because HNO₃ is a strong oxidising agent. It oxidises the H₂ produced to water and itself gets
reduced to any of the nitrogen oxides (N₂O, NO, NO₂). But magnesium (Mg) and manganese (Mn) react with very dilute
HNO₃ to evolve H₂ gas."
"""
import math
import re
from collections import Counter

import numpy as np
from matplotlib.patches import Arc, Circle, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY


# ── every equation on screen is checked atom by atom ──
def _atoms(formula):
    """Atom count of one species, e.g. 'Mg(NO3)2' → {Mg:1, N:2, O:6}."""
    def parse(s, i=0):
        out = Counter()
        while i < len(s):
            if s[i] == "(":
                inner, i = parse(s, i + 1)
                m = re.match(r"\d*", s[i:]); n = int(m.group() or 1); i += len(m.group())
                for k, v in inner.items():
                    out[k] += v * n
            elif s[i] == ")":
                return out, i + 1
            else:
                m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                out[m.group(1)] += int(m.group(2) or 1); i += len(m.group())
        return out, i
    return parse(formula)[0]


def _side(terms):
    tot = Counter()
    for n, f in terms:
        for k, v in _atoms(f).items():
            tot[k] += n * v
    return tot


EQ_HCL = ([(1, "Zn"), (2, "HCl")], [(1, "ZnCl2"), (1, "H2")])
EQ_OX = ([(1, "H2"), (1, "O")], [(1, "H2O")])                    # H₂ + [O] → H₂O
EQ_MG = ([(1, "Mg"), (2, "HNO3")], [(1, "Mg(NO3)2"), (1, "H2")])
for _l, _r in (EQ_HCL, EQ_OX, EQ_MG):
    assert _side(_l) == _side(_r), (_l, _r)

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _show(eq, arrow="→", gas=""):
    def term(n, f):
        return (f"{n}" if n > 1 else "") + ("[O]" if f == "O" else f.translate(SUB))
    l, r = eq
    rs = [term(n, f) + (gas if f == "H2" else "") for n, f in r]
    return " + ".join(term(n, f) for n, f in l) + f" {arrow} " + " + ".join(rs)


HCL_TXT = _show(EQ_HCL, gas="↑")       # Zn + 2HCl → ZnCl₂ + H₂↑
OX_TXT = _show(EQ_OX)                  # H₂ + [O] → H₂O
MG_TXT = _show(EQ_MG, gas="↑")         # Mg + 2HNO₃ → Mg(NO₃)₂ + H₂↑
NOX = "N₂O / NO / NO₂"

TITLE = "Why no HYDROGEN from NITRIC acid?"
TAGS = "Class 10 Science"
PLAN_RANK = 12
END_Y = 0.393
BEATS = [
    ("hook",    "Why does nitric acid give no hydrogen with metals?",
                "Why does NITRIC acid give NO hydrogen with metals?", 3.4),
    ("hcl",     "Zinc in dilute hydrochloric acid gives hydrogen. A burning splint goes pop.",
                "Zn + dilute HCl → H₂ bubbles → burning splint goes POP!", 4.8),
    ("hno3",    "Zinc in dilute nitric acid. A gas comes off, but no pop.",
                "Zn + dilute HNO₃ → a gas comes off… but NO pop. No H₂!", 4.6),
    ("oxid",    "Nitric acid is a strong oxidising agent. It oxidises hydrogen to water.",
                "HNO₃ is a strong OXIDISING agent → it oxidises H₂ to H₂O.", 4.8),
    ("reduced", "It gets reduced itself, to N two O, N O, or N O two.",
                "HNO₃ itself gets REDUCED → N₂O, NO or NO₂.", 4.6),
    ("except",  "Exception: magnesium and manganese give hydrogen with very dilute nitric acid.",
                "Exception: Mg and Mn + VERY dilute HNO₃ → H₂", 5.0),
    ("math",    "So hydrogen is oxidised to water, and nitric acid is reduced to nitrogen oxides.",
                "Board answer: H₂ is oxidised to H₂O, HNO₃ is reduced to nitrogen oxides.", 5.4),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""🧪 WHY? — Why does nitric acid NOT give hydrogen with most metals?

Zinc + dilute HCl → H₂ bubbles, burning splint goes POP 💥 ({HCL_TXT})
Zinc + dilute HNO₃ → gas comes off… but NO pop ❌
Because HNO₃ is a strong OXIDISING agent: it oxidises the H₂ to water ({OX_TXT})
…and itself gets reduced to nitrogen oxides ({NOX}) 🟤

⚠️ Exception: Mg and Mn with VERY dilute HNO₃ do give H₂ ✅

Metals and Non-metals — Class 10 Science. A favourite 2-mark reasoning question! 📘

💾 Save it · 📤 Share with your science group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Chemistry #MetalsAndNonMetals #Class10Science #BoardExam2027 #CBSE #ScienceFacts"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "dilute HCl": "तनु HCl", "dilute HNO₃": "तनु HNO₃", "very dilute HNO₃": "अति तनु HNO₃",
    "POP!": "पॉप!", "no pop": "पॉप नहीं",
    "strong oxidising agent": "प्रबल ऑक्सीकारक",
    "reduced → " + NOX: "अपचयित → " + NOX,
    "HNO₃ oxidises H₂ → H₂O": "HNO₃, H₂ को H₂O में ऑक्सीकृत करता है",
    "HNO₃ is reduced → " + NOX: "HNO₃ अपचयित → " + NOX,
    "no H₂ gas (except Mg, Mn)": "H₂ गैस नहीं (Mg, Mn अपवाद)",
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


LX, RX = -1.75, 1.75            # test-tube centres
TW, TB, TT = 1.15, -1.5, 1.0    # tube width, bottom (of the straight part), top
LVL = 0.25                     # acid level
ACID = "#7fd6c2"
NOX_COL = "#c8742c"             # brown nitrogen-oxide fumes (NO turns to brown NO₂ in air)
rng = np.random.default_rng(12)
BUB = np.c_[rng.uniform(-0.38, 0.38, 16), rng.uniform(0, 1, 16), rng.uniform(0.05, 0.10, 16)]
FUME = np.c_[rng.uniform(-0.5, 0.5, 12), rng.uniform(0, 1, 12), rng.uniform(0.18, 0.32, 12)]


def tube(dax, x, a):
    if a <= 0:
        return
    r = TW / 2
    dax.plot([x - r, x - r], [TT, TB], color=LTGREY, lw=4, alpha=a, zorder=7)
    dax.plot([x + r, x + r], [TT, TB], color=LTGREY, lw=4, alpha=a, zorder=7)
    dax.add_patch(Arc((x, TB), TW, TW, theta1=180, theta2=360, color=LTGREY, lw=4, alpha=a, zorder=7))


def acid(dax, x, a, col=ACID):
    if a <= 0:
        return
    r = TW / 2 - 0.05
    t = np.linspace(math.pi, 2 * math.pi, 40)
    xs = np.r_[x - r, x + r * np.cos(t), x + r, x - r]
    ys = np.r_[LVL, TB + r * np.sin(t), LVL, LVL]
    dax.add_patch(Polygon(np.c_[xs, ys], closed=True, facecolor=col, edgecolor="none", alpha=0.30 * a, zorder=3))
    dax.plot([x - r, x + r], [LVL, LVL], color=col, lw=3, alpha=a, zorder=4)


def metal(dax, x, a, sym, la=1.0):
    if a <= 0:
        return
    col = "#9aa3ad" if sym == "Zn" else "#d7dde3"
    for dx, dy in ((-0.2, 0.0), (0.18, 0.04), (0.0, 0.22)):
        dax.add_patch(Circle((x + dx, TB - 0.28 + dy), 0.17, facecolor=col, edgecolor="#5d6670", lw=2, alpha=a, zorder=5))
    if la > 0:
        outline(dax.text(x, TB - 0.74, sym, ha="center", va="center", fontsize=22, fontweight="bold", color=WHITE,
                         alpha=a * la, zorder=10))


def bubbles(dax, x, a, t, speed=0.55):
    if a <= 0:
        return
    for bx, ph, r in BUB:
        f = (ph + speed * t) % 1.0
        y = lerp(TB - 0.1, LVL - 0.05, f)
        dax.add_patch(Circle((x + bx, y), r * (0.7 + 0.6 * f), facecolor="none", edgecolor=WHITE, lw=1.6,
                             alpha=a * 0.85, zorder=6))


def splint(dax, x, a, lit, t):
    """A wooden splint held over the tube mouth, burning tip down."""
    if a <= 0:
        return
    x0, y0, x1, y1 = x + 0.15, TT + 0.25, x + 1.05, TT + 1.35
    dax.plot([x0, x1], [y0, y1], color="#c49a6c", lw=8, alpha=a, zorder=8, solid_capstyle="round")
    if lit > 0:
        f = 1 + 0.12 * math.sin(t * 17 + x)
        for col, k in ((ORANGE, 1.0), (GOLD, 0.55)):
            h, w = 0.42 * k * f, 0.17 * k
            pts = [(x0 - w, y0), (x0 - w * 0.6, y0 + h * 0.45), (x0, y0 + h), (x0 + w * 0.6, y0 + h * 0.45), (x0 + w, y0)]
            dax.add_patch(Polygon(pts, closed=True, facecolor=col, edgecolor="none", alpha=a * lit, zorder=9))


def burst(dax, x, y, a, col=GOLD):
    if a <= 0:
        return
    for k in range(10):
        ang = 2 * math.pi * k / 10
        r0, r1 = 0.30, 0.30 + 0.32 * a
        dax.plot([x + r0 * math.cos(ang), x + r1 * math.cos(ang)], [y + r0 * math.sin(ang), y + r1 * math.sin(ang)],
                 color=col, lw=4, alpha=a, zorder=9, solid_capstyle="round")


def mark(dax, x, y, ok, a):
    if a <= 0:
        return
    if ok:
        dax.plot([x - 0.25, x - 0.05, x + 0.32], [y, y - 0.22, y + 0.3], color=GREEN, lw=7, alpha=a, zorder=9,
                 solid_capstyle="round", solid_joinstyle="round")
    else:
        for s in (1, -1):
            dax.plot([x - 0.25, x + 0.25], [y - 0.25 * s, y + 0.25 * s], color=PINK, lw=7, alpha=a, zorder=9,
                     solid_capstyle="round")


def label(dax, x, y, s, col, a, size=22):
    if a > 0:
        outline(dax.text(x, y, L(s), ha="center", va="center", fontsize=size, fontweight="bold", color=col,
                         alpha=min(1, a), zorder=10))


def fumes(dax, x, a, t):
    if a <= 0:
        return
    for fx, ph, r in FUME:
        f = (ph + 0.25 * t) % 1.0
        dax.add_patch(Circle((x + fx * (0.6 + 0.8 * f), lerp(TT - 0.1, TT + 0.85, f)), r * (0.8 + 0.8 * f),
                             facecolor=NOX_COL, edgecolor="none", alpha=a * 0.32 * (1 - f) ** 0.6, zorder=6))


def molecules(dax, x, a, t):
    """H₂ rising through the nitric acid turns into H₂O before it can escape."""
    if a <= 0:
        return
    for k in range(5):
        f = (k / 5 + 0.22 * t) % 1.0
        y = lerp(TB - 0.05, LVL - 0.15, f)
        xx = x + 0.22 * math.sin(k * 2.1 + t * 1.3)
        if f < 0.55:
            label(dax, xx, y, "H₂", PINK, a, size=19)
        else:
            label(dax, xx, y, "H₂O", CYAN, a, size=19)


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.2, 7.0)
    t = c.t
    a0 = ease(c.phase("hook", 0.0, 0.25))
    la = 1 - ease(c.phase("end", 0.0, 0.2))           # metal names make way for the follow pill

    # ── left tube: zinc + dilute HCl (stays for the whole reel as the comparison) ──
    tube(dax, LX, a0); acid(dax, LX, a0); metal(dax, LX, a0, "Zn", la)
    label(dax, LX, 2.68, "dilute HCl", ACID, a0)
    tube(dax, RX, a0)
    ex = c.at("except") and not c.at("math")
    right_metal = "Mg" if ex else "Zn"
    acid(dax, RX, a0, "#f2d27a")
    metal(dax, RX, a0 if not ex else ease(c.phase("except", 0.0, 0.25)), right_metal, la)
    label(dax, RX, 2.68, "very dilute HNO₃" if ex else "dilute HNO₃", GOLD, a0)
    if not c.at("hcl"):
        label(dax, 0, -0.4, "?", GOLD, ease(c.phase("hook", 0.45, 0.75)), size=64)

    # HCl side: bubbles + pop from 'hcl' on
    if c.at("hcl"):
        hb = ease(c.phase("hcl", 0.0, 0.25)) if not c.at("hno3") else 1.0
        bubbles(dax, LX, hb, t)
        if not c.at("hno3"):
            sa = ease(c.phase("hcl", 0.35, 0.55))
            splint(dax, LX, sa, 1.0, t)
            pop = ease(c.phase("hcl", 0.55, 0.75))
            burst(dax, LX + 0.15, TT + 0.25, pop)
            label(dax, LX, 2.15, "POP!", GOLD, pop, size=30)
            c.text(0.5, 0.345, HCL_TXT, size=34, color=WHITE, alpha=ease(c.phase("hcl", 0.3, 0.5)), max_w=0.92)
        else:
            label(dax, LX, 2.15, "H₂ ✓", GREEN, 1.0, size=26)

    # HNO₃ side
    if c.at("hno3") and not ex:
        gb = ease(c.phase("hno3", 0.0, 0.25)) if not c.at("oxid") else 1.0
        bubbles(dax, RX, gb * (0.55 if c.at("oxid") else 1.0), t, speed=0.4)
        if not c.at("oxid"):
            sa = ease(c.phase("hno3", 0.3, 0.5))
            splint(dax, RX, sa, 1.0, t)
            na = ease(c.phase("hno3", 0.55, 0.75))
            label(dax, RX, 2.15, "no pop", PINK, na, size=26)
            mark(dax, RX + 1.25, 2.15, False, na)
        if c.at("oxid"):
            molecules(dax, RX, ease(c.phase("oxid", 0.1, 0.35)), t)
        if c.at("oxid") and not c.at("reduced"):
            label(dax, RX, 2.15, "strong oxidising agent", GOLD, ease(c.phase("oxid", 0.0, 0.25)), size=22)
            c.text(0.5, 0.345, OX_TXT, size=38, color=CYAN, alpha=ease(c.phase("oxid", 0.35, 0.55)), max_w=0.92)
        if c.at("reduced"):
            fa = ease(c.phase("reduced", 0.1, 0.4)) if not c.at("except") else 1.0
            fumes(dax, RX, fa, t)
            label(dax, RX, 2.15, "reduced → " + NOX, NOX_COL, fa, size=22)

    # exception: Mg in very dilute HNO₃ gives H₂
    if ex:
        ea = ease(c.phase("except", 0.15, 0.4))
        bubbles(dax, RX, ea, t)
        sa = ease(c.phase("except", 0.35, 0.5))
        splint(dax, RX, sa, 1.0, t)
        pop = ease(c.phase("except", 0.5, 0.7))
        burst(dax, RX + 0.15, TT + 0.25, pop)
        label(dax, RX, 2.15, "POP!", GOLD, pop, size=30)
        c.text(0.5, 0.345, MG_TXT, size=34, color=WHITE, alpha=ease(c.phase("except", 0.3, 0.5)), max_w=0.92)

    # summary: right tube back to zinc + fumes, dimmed behind the working
    if c.at("math"):
        fumes(dax, RX, 0.8, t)
        molecules(dax, RX, 0.8, t)
        bubbles(dax, RX, 0.4, t, speed=0.4)
    c.steps([(L("HNO₃ oxidises H₂ → H₂O"), 0.05, WHITE),
             (L("HNO₃ is reduced → " + NOX), 0.30, WHITE),
             (L("no H₂ gas (except Mg, Mn)"), 0.55, GOLD)], ys=(0.345, 0.293, 0.236), beat="math")


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "HNO₃ से हाइड्रोजन क्यों नहीं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("नाइट्रिक अम्ल धातुओं के साथ हाइड्रोजन क्यों नहीं देता?",
                    "नाइट्रिक अम्ल धातुओं के साथ हाइड्रोजन क्यों नहीं देता?"),
        "hcl":     ("ज़िंक को तनु हाइड्रोक्लोरिक अम्ल में डालिए। हाइड्रोजन के बुलबुले, और जलती तीली से पॉप की आवाज़।",
                    "Zn + तनु HCl → H₂ के बुलबुले → जलती तीली से पॉप!"),
        "hno3":    ("अब ज़िंक को तनु नाइट्रिक अम्ल में डालिए। गैस निकलती है, पर पॉप नहीं होता।",
                    "Zn + तनु HNO₃ → गैस निकलती है… पर पॉप नहीं। H₂ नहीं!"),
        "oxid":    ("नाइट्रिक अम्ल एक प्रबल ऑक्सीकारक है। यह हाइड्रोजन को ऑक्सीकृत करके पानी बना देता है।",
                    "HNO₃ प्रबल ऑक्सीकारक है → H₂ को H₂O में बदल देता है।"),
        "reduced": ("नाइट्रिक अम्ल ख़ुद अपचयित होकर नाइट्रोजन के ऑक्साइड बनाता है: एन टू ओ, एन ओ, या एन ओ टू।",
                    "HNO₃ ख़ुद अपचयित → N₂O, NO या NO₂"),
        "except":  ("अपवाद: मैग्नीशियम और मैंगनीज़, अति तनु नाइट्रिक अम्ल के साथ हाइड्रोजन देते हैं।",
                    "अपवाद: Mg और Mn + अति तनु HNO₃ → H₂"),
        "math":    ("बोर्ड उत्तर: नाइट्रिक अम्ल हाइड्रोजन को पानी में ऑक्सीकृत करता है, और ख़ुद अपचयित हो जाता है।",
                    "बोर्ड उत्तर: HNO₃, H₂ को H₂O में ऑक्सीकृत करता है, ख़ुद अपचयित होता है।"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""🧪 WHY? (हिंदी) — नाइट्रिक अम्ल ज़्यादातर धातुओं के साथ हाइड्रोजन क्यों नहीं देता?

ज़िंक + तनु HCl → H₂ के बुलबुले, जलती तीली से पॉप की आवाज़ 💥 ({HCL_TXT})
ज़िंक + तनु HNO₃ → गैस निकलती है… पर पॉप नहीं ❌
क्योंकि HNO₃ एक प्रबल ऑक्सीकारक है: यह H₂ को ऑक्सीकृत करके पानी बना देता है ({OX_TXT})
…और ख़ुद नाइट्रोजन के ऑक्साइड ({NOX}) में अपचयित हो जाता है 🟤

⚠️ अपवाद: Mg और Mn, अति तनु HNO₃ के साथ H₂ देते हैं ✅

धातु एवं अधातु — कक्षा 10 विज्ञान। बोर्ड का पसंदीदा 2 अंक का प्रश्न! 📘

💾 सेव करें · 📤 अपने साइंस ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Science #MetalsAndNonMetals #BoardExam2027""",
}
