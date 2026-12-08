"""WHY? — Why is |x| continuous at 0 but NOT differentiable?  (Class 12 Maths · Continuity and Differentiability)"""
import math
import numpy as np
from matplotlib.patches import Circle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = r"Why is $|x|$ continuous but NOT differentiable?"
TAGS = "Class 12 Maths"
PLAN_RANK = 10
END_Y = 0.445
BEATS = [
    ("hook",   "Why is mod x continuous at zero, but not differentiable?",
               "Why is |x| continuous at 0 but NOT differentiable?", 3.8),
    ("graph",  "Here is y equals mod x. A V, with a sharp corner at zero.",
               "Here is y = |x|. A V, with a sharp corner at 0.", 3.8),
    ("cont",   "Draw it without lifting your pen. No gap at zero, so it's continuous.",
               "Draw it without lifting your pen. No gap at 0 → CONTINUOUS.", 4.6),
    ("left",   "On the left, y equals minus x. Slope minus one, all the way to zero.",
               "Left side: y = −x. Slope = −1, all the way to 0.", 4.6),
    ("right",  "On the right, y equals x. Slope plus one.",
               "Right side: y = x, slope = +1.", 3.6),
    ("corner", "So at the corner, which tangent? Minus one, or plus one? No single answer.",
               "At the corner: which tangent? Slope −1 or +1? No single answer.", 4.8),
    ("math",   "Left hand derivative minus one, right hand plus one. Not equal, so no derivative at zero.",
               "LHD = −1, RHD = +1. Not equal → no derivative at x = 0.", 5.4),
    ("rule",   "Remember: differentiable means continuous, but not the other way round.",
               "Remember: differentiable ⇒ continuous, but NOT the other way round.", 4.8),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """📈 WHY? — Why is |x| continuous at 0 but NOT differentiable?

Draw y = |x| — a V with a sharp corner at 0.
✏️ No lifting the pen, no gap → CONTINUOUS ✅
↙️ Left side: slope −1 (LHD = −1)
↗️ Right side: slope +1 (RHD = +1)
LHD ≠ RHD → no single tangent at the corner → NOT differentiable ❌

Rule: differentiable ⇒ continuous, but continuous ⇏ differentiable.
Class 12 Maths — Continuity and Differentiability. 🧠

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Calculus #Continuity #Differentiability #Class12Maths #BoardExam2027 #CBSE"""

f = lambda x: abs(x)
XL = 1.65                                    # the V is drawn on [-XL, XL]


def slope_quotient(h):
    """(f(0 + h) − f(0)) / h — the difference quotient whose one-sided limits are LHD and RHD."""
    return (f(h) - f(0.0)) / h


# every number on screen is computed here
LHD = round(slope_quotient(-1e-9))           # −1
RHD = round(slope_quotient(+1e-9))           # +1
assert (LHD, RHD) == (-1, 1)


# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "sharp corner": "नुकीला कोना", "no break → CONTINUOUS": "कोई टूट नहीं → संतत",
    "slope": "ढाल", r"differentiable $\Rightarrow$ continuous (not reverse!)": "अवकलनीय ⇒ संतत (उल्टा नहीं!)",
    r"LHD $\neq$ RHD → not differentiable at 0": "LHD ≠ RHD → 0 पर अवकलनीय नहीं",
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



def draw(c):
    dax = c.area(0.0, 0.85, 4.4)
    ax_a = ease(c.phase("hook", 0.15, 0.6))
    dax.plot([-2.1, 2.1], [0, 0], color=GREY, lw=2, alpha=ax_a, zorder=1)
    dax.plot([0, 0], [-0.35, 2.05], color=GREY, lw=2, alpha=ax_a, zorder=1)
    if ax_a > 0:
        dax.text(2.08, -0.13, "x", color=GREY, fontsize=22, ha="right", va="top", alpha=ax_a, style="italic")
        dax.text(0.08, 2.0, "y", color=GREY, fontsize=22, ha="left", va="top", alpha=ax_a, style="italic")
        dax.text(-0.07, -0.08, "0", color=LTGREY, fontsize=22, ha="right", va="top", alpha=ax_a, zorder=9)

    # the V, drawn left to right during the hook/graph
    va = ease(c.phase("hook", 0.3, 1.0))
    if va > 0:
        xs = np.linspace(-XL, lerp(-XL, XL, va), 300)
        dim = 1 - 0.55 * ease(c.phase("left", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.3)))
        dax.plot(xs, [f(x) for x in xs], color=WHITE, lw=4.5, alpha=dim, zorder=3, solid_capstyle="round")
    la = ease(c.phase("graph", 0.15, 0.5)) * (1 - ease(c.phase("left", 0.0, 0.2)))
    if la > 0:
        outline(dax.text(1.05, 1.75, r"$y = |x|$", color=GOLD, fontsize=32, ha="center", va="center", alpha=la, zorder=9))
    ka = back_out(c.phase("graph", 0.5, 0.85)) * (1 - ease(c.phase("cont", 0.0, 0.15)))
    if ka > 0:
        dax.add_patch(Circle((0, 0), 0.16 * min(1.2, ka), facecolor="none", edgecolor=PINK, lw=3.5,
                             alpha=min(1, ka), zorder=7))
        outline(dax.text(0.0, -0.33, L("sharp corner"), color=PINK, fontsize=22, ha="center", va="center",
                         alpha=min(1, ka), zorder=9))

    # continuity: a pen dot traces the whole V without a break
    pa = c.phase("cont", 0.05, 0.75)
    if c.at("cont") and not c.at("left"):
        px = lerp(-XL, XL, ease(pa))
        xs = np.linspace(-XL, px, 200)
        dax.plot(xs, [f(x) for x in xs], color=GREEN, lw=7, alpha=0.9, zorder=4, solid_capstyle="round")
        dax.add_patch(Circle((px, f(px)), 0.075, color=GOLD, zorder=8))
        ca = ease(c.phase("cont", 0.65, 0.9))
        if ca > 0:
            outline(dax.text(0.0, 1.25, L("no break → CONTINUOUS"), color=GREEN, fontsize=26, ha="center",
                             va="center", alpha=ca, zorder=9))
            c.text(0.5, 0.455, r"$\lim_{x\to 0^-}|x| = \lim_{x\to 0^+}|x| = |0| = 0$", size=32, color=WHITE,
                   alpha=ca, max_w=0.9)

    # one-sided slopes: a point slides in towards 0 and the secant slope is read out
    for name, side, col, eqn, lx in [("left", -1, PINK, r"$y = -x$", -1.05), ("right", 1, CYAN, r"$y = x$", 1.05)]:
        a = ease(c.phase(name, 0.0, 0.2))
        if a <= 0 or c.at("corner"):
            if c.at("corner") and not c.at("rule"):           # keep both coloured arms
                xs = np.linspace(0, side * XL, 2)
                dax.plot(xs, [f(x) for x in xs], color=col, lw=6, zorder=4, solid_capstyle="round")
            continue
        xs = np.linspace(0, side * XL, 2)
        dax.plot(xs, [f(x) for x in xs], color=col, lw=6, alpha=a, zorder=4, solid_capstyle="round")
        outline(dax.text(lx, 1.75, eqn, color=col, fontsize=30, ha="center", va="center", alpha=a, zorder=9))
        if name == "left" and c.at("right"):
            continue                                         # left arm stays, its read-out makes way
        h = side * lerp(1.4, 0.02, ease(c.phase(name, 0.15, 0.85)))
        dax.add_patch(Circle((h, f(h)), 0.075, color=GOLD, alpha=a, zorder=8))
        # rise / run triangle under the arm
        dax.plot([h, h, 0], [f(h), 0, 0], color=GOLD, lw=2, ls=(0, (4, 3)), alpha=0.8 * a, zorder=5)
        m = slope_quotient(h)
        c.pill(0.5, 0.455, 0.62, 0.056, col, alpha=a, dark="#0b1630")
        c.text(0.5, 0.455, f"h = {h:+.2f}   →   {L('slope')} = {m:+.0f}".replace("-", "−"), size=34, color=col, alpha=a)

    # the corner: two different tangent candidates
    if c.at("corner") and not c.at("rule"):
        ta = ease(c.phase("corner", 0.25, 0.55)) * (1 - ease(c.phase("math", 0.6, 0.9)))
        TL = 1.2
        for m, col in [(LHD, PINK), (RHD, CYAN)]:
            dax.plot([-TL, TL], [-m * TL, m * TL], color=col, lw=3, ls=(0, (6, 4)), alpha=ta, zorder=5)
        rk = c.phase("corner", 0.45, 1.0)
        if rk > 0 and ta > 0:                                # a tangent that can't settle on one slope
            ang = math.radians(45 * math.sin(2 * math.pi * 1.5 * rk))
            dx, dy = TL * math.cos(ang), TL * math.sin(ang)
            dax.plot([-dx, dx], [-dy, dy], color=GOLD, lw=5, alpha=ta, zorder=6, solid_capstyle="round")
            outline(dax.text(0.0, 1.05, "?", color=GOLD, fontsize=60, fontweight="bold", ha="center", va="center",
                             alpha=ta, zorder=9))
        for m, col, x in [(LHD, PINK, -1.05), (RHD, CYAN, 1.05)]:
            outline(dax.text(x, 1.75, f"{L('slope')} {m:+d}".replace("-", "−"), color=col, fontsize=28, ha="center", va="center",
                             alpha=ta, zorder=9))
        dax.add_patch(Circle((0, 0), 0.06, color=GOLD, alpha=ease(c.phase("corner", 0.0, 0.3)), zorder=8))

    c.steps([(rf"LHD $= \lim_{{h\to 0^-}}\frac{{|h|}}{{h}} = {LHD}$", 0.05, PINK),
             (rf"RHD $= \lim_{{h\to 0^+}}\frac{{|h|}}{{h}} = +{RHD}$", 0.30, CYAN),
             (L(r"LHD $\neq$ RHD → not differentiable at 0"), 0.58, GOLD)], ys=(0.372, 0.306, 0.240))

    ra = ease(c.phase("rule", 0.05, 0.3)) * (1 - ease(c.phase("end", 0.0, 0.2)))
    if ra > 0:
        c.pill(0.5, 0.445, 0.92, 0.058, GREEN, alpha=ra, dark="#06231a")
        c.text(0.5, 0.445, L(r"differentiable $\Rightarrow$ continuous (not reverse!)"), size=27,
               color=GREEN, alpha=ra)


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "|x| संतत पर अवकलनीय क्यों नहीं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("मॉड एक्स शून्य पर संतत है, पर अवकलनीय क्यों नहीं? एक तस्वीर से समझिए।",
                   "|x| शून्य पर संतत, पर अवकलनीय क्यों नहीं? एक तस्वीर से समझिए।"),
        "graph":  ("यह है वाई बराबर मॉड एक्स। अंग्रेज़ी के वी जैसा, और शून्य पर एक नुकीला कोना।",
                   "यह है y = |x|. V जैसा आकार, 0 पर नुकीला कोना।"),
        "cont":   ("पेन उठाए बिना इसे बनाइए। शून्य पर न कोई छलाँग, न कोई खाली जगह। यानी संतत।",
                   "पेन उठाए बिना बनाइए। 0 पर न छलाँग, न खाली जगह → संतत"),
        "left":   ("अब ढाल देखिए। बाईं ओर वाई बराबर माइनस एक्स है, तो ढाल माइनस एक, शून्य तक।",
                   "अब ढाल। बाईं ओर: y = −x, ढाल = −1, ठीक 0 तक।"),
        "right":  ("दाईं ओर वाई बराबर एक्स है, तो ढाल प्लस एक।",
                   "दाईं ओर: y = x, ढाल = +1"),
        "corner": ("तो कोने पर स्पर्श रेखा कौन सी? ढाल माइनस एक या प्लस एक? कोई एक उत्तर नहीं।",
                   "कोने पर स्पर्श रेखा कौन सी? ढाल −1 या +1? कोई एक उत्तर नहीं।"),
        "math":   ("बायाँ अवकलज माइनस एक, दायाँ अवकलज प्लस एक। दोनों बराबर नहीं, इसलिए शून्य पर अवकलज नहीं।",
                   "बायाँ अवकलज −1, दायाँ +1 → बराबर नहीं, 0 पर अवकलज नहीं"),
        "rule":   ("बोर्ड परीक्षा का नियम। अवकलनीय फलन हमेशा संतत होता है, पर संतत फलन हमेशा अवकलनीय नहीं।",
                   "नियम: अवकलनीय ⇒ संतत, पर उल्टा ज़रूरी नहीं"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """📈 WHY? (हिंदी) — |x| शून्य पर संतत है, पर अवकलनीय क्यों नहीं?

y = |x| बनाइए — V जैसा आकार, 0 पर नुकीला कोना।
✏️ पेन उठाए बिना, कोई खाली जगह नहीं → संतत ✅
↙️ बाईं ओर: ढाल −1 (बायाँ अवकलज = −1)
↗️ दाईं ओर: ढाल +1 (दायाँ अवकलज = +1)
LHD ≠ RHD → कोने पर कोई एक स्पर्श रेखा नहीं → अवकलनीय नहीं ❌

नियम: अवकलनीय ⇒ संतत, पर संतत फलन हमेशा अवकलनीय नहीं।
कक्षा 12 गणित — सांतत्य तथा अवकलनीयता। 🧠

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class12Maths #Calculus #BoardExam2027""",
}
