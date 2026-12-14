"""WHY? — Why does the discriminant D = b² − 4ac predict the nature of roots?  (Class 10 Maths · Quadratic Equations)

Plan premise said "real / equal / complex roots": Class 10 NCERT says "no real roots" for D < 0 (complex numbers are
not in the Class 10 syllabus), so the reel uses NCERT's three cases.
"""
import math
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = r"Why does $b^{2} - 4ac$ decide the ROOTS?"
TAGS = "Class 10 Maths"
PLAN_RANK = 93
BEATS = [
    ("hook",  "Why does b squared minus four a c predict the roots? Watch one graph.",
              "Why does D = b² − 4ac predict the roots? Watch ONE graph.", 3.4),
    ("graph", "The roots are where the curve cuts the x axis.",
              "Roots of x² − 2x + c = 0 → where the curve cuts the x-axis.", 3.4),
    ("split", "The formula says: from the middle, step root D by two a, both ways.",
              "x = −b/2a ± √D/2a → from the MIDDLE, step √D/2a both ways.", 4.4),
    ("pos",   "Here D is sixteen. Step two each way: two different roots, minus one and three.",
              "c = −3 → D = 16 > 0 → step 2 → two DISTINCT real roots: −1 and 3", 4.8),
    ("zero",  "Lift the curve. D becomes zero, so the step is zero. Both roots meet.",
              "D = 0 → step = 0 → two EQUAL real roots: 1 and 1", 4.6),
    ("neg",   "Lift more. D is negative, and its square root is not real. No crossing, no real roots.",
              "D < 0 → √D is not a real number → curve MISSES the axis → NO real roots", 5.0),
    ("math",  "So the sign of D tells you the roots, before you solve anything.",
              "The SIGN of D predicts the roots — before you solve!", 4.6),
    ("exam",  "Board favourite: find k for equal roots? Put D equal to zero.",
              "Board favourite: \"find k for equal roots\" → put D = 0", 3.6),
    ("end",   "Follow C B S E Mock for more why videos.",
              "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """📈 WHY? — Why does D = b² − 4ac predict the nature of roots?

Roots of ax² + bx + c = 0 = where the graph cuts the x-axis.
Formula: x = −b/2a ± √D/2a → start at the middle, step √D/2a both ways.
D > 0 → two DISTINCT real roots ✌️
D = 0 → step is 0 → two EQUAL real roots 🎯
D < 0 → √D is not real → NO real roots ❌

Board favourite: "find k for equal roots" → just put D = 0.
Quadratic Equations — Class 10 Maths, finally makes sense. 🧠

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #QuadraticEquations #Discriminant #Class10Maths #VisualMaths #BoardExam2027 #CBSE"""

A, B = 1, -2                       # y = x² − 2x + c
C_POS, C_ZERO, C_NEG = -3, 1, 3    # D = 16, 0, −8
SY = 0.5                           # vertical squash so the parabola fits the frame
MID = -B / (2 * A)                 # = 1
YTOP = 2.6
END_Y = 0.393

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "roots!": "मूल!", "middle = −b/2a = 1": "बीच = −b/2a = 1", "1 and 1": "1 और 1",
    "gap — never\ntouches the axis": "अंतर — अक्ष को\nकभी नहीं छूता",
    "D > 0 → two distinct real roots": "D > 0 → दो भिन्न वास्तविक मूल",
    "D = 0 → two equal real roots": "D = 0 → दो बराबर वास्तविक मूल",
    "D < 0 → no real roots": "D < 0 → कोई वास्तविक मूल नहीं",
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


def disc(c):
    return B * B - 4 * A * c


def c_now(c):
    cz = ease(c.phase("zero", 0.05, 0.5))
    cn = ease(c.phase("neg", 0.05, 0.45))
    return lerp(lerp(C_POS, C_ZERO, cz), C_NEG, cn)


def curve(dax, cc, color, lw, alpha, frac=1.0, z=3):
    r = 3.4 * frac                                   # drawn outwards from the vertex
    xs = np.linspace(MID - r, MID + r, 400)
    ys = SY * (A * xs ** 2 + B * xs + cc)
    ys[ys > YTOP] = np.nan
    dax.plot(xs, ys, color=color, lw=lw, alpha=alpha, zorder=z, solid_capstyle="round")


def fmt(v):
    v = int(round(v))
    return f"−{-v}" if v < 0 else f"{v}"


def draw(c):
    dax = c.area(1.0, 0.15, 6.8)
    in_sum = c.at("math")
    ax_a = ease(c.phase("hook", 0.1, 0.5))
    dax.plot([-2.5, 4.5], [0, 0], color=GREY, lw=2.5, alpha=ax_a, zorder=1)
    dax.plot([0, 0], [-2.3, 2.6], color=GREY, lw=2, alpha=ax_a * 0.7, zorder=1)
    outline(dax.text(4.2, 0.22, "x", color=LTGREY, fontsize=24, style="italic", ha="right", alpha=ax_a, zorder=5))

    cc = c_now(c)
    D = disc(cc)
    k = 0.0 if D < 1e-9 else math.sqrt(D) / (2 * A)          # the step √D/2a
    col = GREEN if D > 0.25 else (GOLD if D > -0.25 else PINK)

    # summary: the three cases on one picture
    if in_sum:
        sa = ease(c.phase("math", 0.05, 0.4))
        curve(dax, C_POS, GREEN, 4, 0.9 * sa)
        curve(dax, C_ZERO, GOLD, 4, 0.9 * sa)
        for x0 in (MID - 2, MID + 2):
            dax.add_patch(Circle((x0, 0), 0.11, color=GREEN, alpha=sa, zorder=8))
        dax.add_patch(Circle((MID, 0), 0.11, color=GOLD, alpha=sa, zorder=8))

    ca = c.phase("hook", 0.3, 0.95)
    if ca > 0:
        curve(dax, cc, PINK if in_sum else WHITE, 5, 1.0, frac=ca, z=4)
    la = ease(c.phase("graph", 0.0, 0.3)) * (1 - ease(c.phase("end", 0.0, 0.2)))
    if la > 0:
        outline(dax.text(3.25, -1.75, r"$y = x^{2} - 2x + c$", color=LTGREY, fontsize=28, ha="center",
                         va="center", alpha=la, zorder=6))

    # roots flash where the curve cuts the axis (graph beat)
    ga = ease(c.phase("graph", 0.45, 0.7)) * (1 - ease(c.phase("split", 0.0, 0.15)))
    if ga > 0:
        for x0 in (MID - 2, MID + 2):
            dax.add_patch(Circle((x0, 0), 0.15 * back_out(min(1, ga)), color=CYAN, alpha=ga, zorder=8))
        outline(dax.text(MID, 0.45, L("roots!"), color=CYAN, fontsize=30, fontweight="bold", ha="center",
                         alpha=ga, zorder=9))

    # the formula as a picture: middle point + steps of √D/2a (split → neg)
    if c.at("split") and not in_sum:
        sa = ease(c.phase("split", 0.05, 0.35))
        dax.plot([MID, MID], [-2.2, 2.15], color=GOLD, lw=2, ls=(0, (6, 4)), alpha=0.7 * sa, zorder=2)
        dax.add_patch(Circle((MID, 0), 0.1, color=GOLD, alpha=sa, zorder=9))
        if not c.at("neg"):
            outline(dax.text(MID, 2.4, L("middle = −b/2a = 1"), color=GOLD, fontsize=24, fontweight="bold",
                             ha="center", alpha=sa, zorder=9))
        st = ease(c.phase("split", 0.4, 0.8))
        kk = k * st
        if kk > 0.03:
            for d in (-1, 1):
                dax.add_patch(FancyArrowPatch((MID, 0.0), (MID + d * kk, 0.0), arrowstyle="-|>", mutation_scale=26,
                                              color=CYAN, lw=5, alpha=sa, zorder=7))
            if kk > 0.6:
                for d in (-1, 1):
                    outline(dax.text(MID + d * kk / 2, 0.32, r"$\frac{\sqrt{D}}{2a}$", color=CYAN, fontsize=26,
                                     ha="center", va="center", alpha=sa, zorder=9))
        # root dots and values
        ra = ease(c.phase("pos", 0.45, 0.7))
        if ra > 0 and D > -0.25:
            for d in ((-1, 1) if D > 0.25 else (0,)):
                dax.add_patch(Circle((MID + d * k, 0), 0.14, color=col, alpha=ra, zorder=10))
            if D > 0.25 and not c.at("zero"):
                for d, lab in ((-1, "−1"), (1, "3")):
                    outline(dax.text(MID + d * (k + 0.45), -0.4, lab, color=GREEN, fontsize=30, fontweight="bold",
                                     ha="center", va="center", alpha=ra, zorder=9))
        za = ease(c.phase("zero", 0.6, 0.8)) * (1 - ease(c.phase("neg", 0.0, 0.1)))
        if za > 0:
            outline(dax.text(MID, -0.45, L("1 and 1"), color=GOLD, fontsize=30, fontweight="bold", ha="center",
                             va="center", alpha=za, zorder=9))
        na = ease(c.phase("neg", 0.45, 0.7))
        if na > 0:
            vy = SY * (cc - 1)
            dax.plot([MID, MID], [0.08, vy - 0.08], color=PINK, lw=4, alpha=na, zorder=8)
            outline(dax.text(MID + 0.25, vy / 2, L("gap — never\ntouches the axis"), color=PINK, fontsize=24,
                             fontweight="bold", ha="left", va="center", alpha=na, zorder=9))

    # live read-out of D under the picture
    if c.at("split") and not in_sum:
        ra = ease(c.phase("split", 0.0, 0.2))
        c.text(0.5, 0.375, rf"$D = b^{{2}} - 4ac = (-2)^{{2}} - 4(1)({fmt(cc)})$ = {fmt(D)}", size=34,
               color=WHITE, alpha=ra, max_w=0.92)
        if c.at("pos"):
            sa = ease(c.phase("pos", 0.2, 0.4))
            msg = ("D > 0 → two distinct real roots" if D > 0.25 else
                   "D = 0 → two equal real roots" if D > -0.25 else "D < 0 → no real roots")
            c.text(0.5, 0.325, L(msg), size=34, color=col, alpha=sa)

    # summary lines
    for i, (s, colr) in enumerate([("D > 0 → two distinct real roots", GREEN),
                                   ("D = 0 → two equal real roots", GOLD),
                                   ("D < 0 → no real roots", PINK)]):
        a = ease(c.phase("math", 0.3 + 0.18 * i, 0.45 + 0.18 * i))
        if a <= 0:
            continue
        y = 0.350 - 0.052 * i
        if colr == GOLD and c.at("exam"):
            ea = ease(c.phase("exam", 0.2, 0.45))
            c.pill(0.5, y, 0.80 * back_out(ea) if ea < 1 else 0.80, 0.048, GOLD, alpha=ea, dark="#2a2000")
        c.text(0.5, y - 0.006 * (1 - a), L(s), size=36, color=colr, alpha=a)


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "b² − 4ac मूल कैसे बताता है?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":  ("बी स्क्वेयर्ड माइनस चार ए सी, यानी विविक्तकर, मूलों की प्रकृति कैसे बताता है? एक ग्राफ़ देखिए।",
                  "विविक्तकर D = b² − 4ac मूलों की प्रकृति कैसे बताता है?"),
        "graph": ("मूल वहीं हैं, जहाँ वक्र एक्स अक्ष को काटता है।",
                  "x² − 2x + c = 0 के मूल → जहाँ वक्र x-अक्ष को काटता है"),
        "split": ("सूत्र कहता है: बीच के बिंदु से, दोनों ओर रूट डी बटा दो ए चलिए।",
                  "x = −b/2a ± √D/2a → बीच से दोनों ओर √D/2a चलिए"),
        "pos":   ("यहाँ डी सोलह है। दोनों ओर दो कदम: दो भिन्न मूल, माइनस एक और तीन।",
                  "c = −3 → D = 16 > 0 → दो भिन्न वास्तविक मूल: −1 और 3"),
        "zero":  ("वक्र को ऊपर उठाइए। डी शून्य, तो कदम भी शून्य। दोनों मूल एक हो गए।",
                  "D = 0 → कदम = 0 → दो बराबर वास्तविक मूल: 1 और 1"),
        "neg":   ("और ऊपर उठाइए। डी ऋणात्मक है, उसका वर्गमूल वास्तविक नहीं। वक्र अक्ष को नहीं काटता।",
                  "D < 0 → √D वास्तविक नहीं → कोई वास्तविक मूल नहीं"),
        "math":  ("तो डी का चिह्न, हल करने से पहले ही मूल बता देता है।",
                  "D का चिह्न हल करने से पहले ही मूल बता देता है!"),
        "exam":  ("बोर्ड का पसंदीदा सवाल: बराबर मूलों के लिए के का मान? बस डी बराबर शून्य रखिए।",
                  "बोर्ड का पसंदीदा: बराबर मूलों के लिए k ज्ञात करें → D = 0 रखें"),
        "end":   ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """📈 WHY? (हिंदी) — विविक्तकर D = b² − 4ac मूलों की प्रकृति कैसे बताता है?

ax² + bx + c = 0 के मूल = जहाँ ग्राफ़ x-अक्ष को काटता है।
सूत्र: x = −b/2a ± √D/2a → बीच के बिंदु से दोनों ओर √D/2a चलिए।
D > 0 → दो भिन्न वास्तविक मूल ✌️
D = 0 → कदम 0 → दो बराबर वास्तविक मूल 🎯
D < 0 → √D वास्तविक नहीं → कोई वास्तविक मूल नहीं ❌

बोर्ड का पसंदीदा सवाल: "बराबर मूलों के लिए k ज्ञात कीजिए" → बस D = 0 रखिए।
कक्षा 10 द्विघात समीकरण — अब रटना नहीं, समझना। 🧠

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #QuadraticEquations #Discriminant #Class10Maths #BoardExam2027""",
}
