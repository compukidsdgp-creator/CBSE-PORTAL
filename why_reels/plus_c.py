"""WHY? — Why do we always add '+ C' after an indefinite integral?  (Class 12 Maths · Integrals)

Picture: y = x² + C for several C. Every copy is the same curve lifted up or down, so at any x all tangents are
parallel (slope 2x). Differentiation wipes out C (derivative of a constant is 0), so integrating 2x cannot know
which copy it came from → ∫2x dx = x² + C. One known point fixes C (a particular curve)."""
import numpy as np
from matplotlib.patches import Circle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = r"Why always $+\,C$ after an INTEGRAL?"
TAGS = "Class 12 Maths"
PLAN_RANK = 19
END_Y = 0.434

CS = [-2, -1, 0, 1, 2]                          # the family y = x² + C that is drawn
COLS = {-2: PURPLE, -1: CYAN, 0: WHITE, 1: GREEN, 2: PINK}
SY = 0.50                                       # vertical squash so the whole family fits the frame
XR = 1.40                                       # curves drawn for |x| ≤ XR
f = lambda x, C: x ** 2 + C
df = lambda x: 2 * x                            # same for every C
PX, PY = 1, 3                                   # the "known point" used to fix C
C_FIX = PY - PX ** 2                            # 3 = 1² + C  →  C = 2
assert C_FIX in CS
X_T0, X_T1 = 1.0, -0.7                          # tangents slide from x = 1 to x = −0.7

BEATS = [
    ("hook",     "Why do we always add plus C after an integral? One picture shows why.",
                 "Why always + C after an integral? One picture shows why.", 3.8),
    ("curve",    "Draw y equals x squared. Its derivative is two x.",
                 "Draw y = x². Its derivative is 2x.", 3.4),
    ("shift",    "Now lift the same curve up by one and two, or drop it down.",
                 "Lift it up or drop it: x² ± 1, x² ± 2…", 4.4),
    ("tangent",  "At any x, every copy has the same slope. The tangents are parallel.",
                 "At ANY x, every copy has the SAME slope: the tangents are parallel.", 4.6),
    ("zero",     "A constant never changes, so its derivative is zero. All give two x.",
                 "A constant never changes → its derivative is 0. All give 2x.", 5.0),
    ("back",     "Now go backwards. Given only two x, which curve did it come from? We can't tell.",
                 "Now go BACKWARDS: given only 2x… which curve did it come from? Can't tell!", 5.0),
    ("math",     "So the integral of two x is x squared plus C. C can be any constant.",
                 "∫ 2x dx = x² + C, where C can be ANY constant.", 4.4),
    ("pin",      "One point fixes C. Through one comma three, three equals one plus C. C is two.",
                 "ONE point fixes C. Through (1, 3): 3 = 1 + C → C = 2", 5.4),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """∫ WHY? — Why do we always add "+ C" after an indefinite integral?

Draw y = x², then lift it up or drop it down: x² + 1, x² + 2, x² − 1…
At any x, every copy has the SAME slope → the tangents are parallel 📈
The derivative of a constant is 0 → ALL of them have derivative 2x.

So going backwards from 2x, we can't tell which curve it came from:
∫ 2x dx = x² + C ✨ (C = any constant)
One known point fixes C — e.g. through (1, 3): 3 = 1 + C → C = 2.

Class 12 Integrals — never lose marks for a missing "+ C" again. 🧠

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Integration #Calculus #Class12Maths #VisualMaths #BoardExam2027 #CBSE"""


# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {"every slope": "हर ढाल", "which curve?": "कौन-सा वक्र?"}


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


def lab(C):
    return r"$x^{2}$" if C == 0 else (rf"$x^{{2}} + {C}$" if C > 0 else rf"$x^{{2}} - {-C}$")


def tangent_x(c):
    x = lerp(X_T0, X_T1, ease(c.phase("tangent", 0.35, 0.85)))
    return lerp(x, X_T0, ease(c.phase("zero", 0.0, 0.3)))


def draw(c):
    dax = c.area(0.15, 0.42, 5.0)
    ax_a = ease(c.phase("hook", 0.2, 0.7))
    dax.plot([-2.1, 2.1], [0, 0], color=GREY, lw=2, alpha=ax_a, zorder=1)
    dax.plot([0, 0], [-1.3, 2.2], color=GREY, lw=2, alpha=ax_a, zorder=1)
    outline(dax.text(2.12, -0.05, "x", color=GREY, fontsize=22, style="italic", ha="left", va="top", alpha=ax_a))
    outline(dax.text(0.08, 2.2, "y", color=GREY, fontsize=22, style="italic", ha="left", va="top", alpha=ax_a))

    pin = ease(c.phase("pin", 0.35, 0.6))           # fade every copy but the fixed one
    back_q = ease(c.phase("back", 0.3, 0.55)) * (1 - ease(c.phase("math", 0.6, 0.95)))

    # the base curve y = x²
    ca = c.phase("curve", 0.05, 0.55)
    if ca > 0:
        xs = np.linspace(-XR, lerp(-XR, XR, ca), 200)
        dax.plot(xs, SY * f(xs, 0), color=WHITE, lw=4.5, zorder=4, solid_capstyle="round",
                 alpha=1 - 0.8 * pin * (C_FIX != 0))
    # the lifted / dropped copies
    order = [1, 2, -1, -2]
    for i, C in enumerate(order):
        a = ease(c.phase("shift", 0.08 + 0.2 * i, 0.3 + 0.2 * i))
        if a <= 0:
            continue
        xs = np.linspace(-XR, XR, 200)
        al = 1 - 0.8 * pin * (C != C_FIX)
        dax.plot(xs, SY * (f(xs, 0) + C * a), color=COLS[C], lw=4.5 if C == C_FIX and pin > 0 else 3.5,
                 alpha=al, zorder=3, solid_capstyle="round")
    # labels at the right end
    for i, C in enumerate([0] + order):
        a = ease(c.phase("curve", 0.5, 0.8)) if C == 0 else ease(c.phase("shift", 0.25 + 0.2 * (i - 1), 0.4 + 0.2 * (i - 1)))
        a *= 1 - 0.8 * pin * (C != C_FIX)
        if a > 0:
            outline(dax.text(XR + 0.07, SY * f(XR, C), lab(C), color=COLS[C], fontsize=21, ha="left", va="center",
                             alpha=a, zorder=9, bbox=dict(facecolor=NAVY, edgecolor="none", pad=1.5, alpha=a)))

    # parallel tangents (same x on every copy)
    tg = ease(c.phase("tangent", 0.0, 0.25)) * (1 - ease(c.phase("back", 0.0, 0.25)))
    if tg > 0:
        x = tangent_x(c)
        m = df(x)
        TL = 0.42
        dxl = TL / np.sqrt(1 + (SY * m) ** 2)
        dax.plot([x, x], [-1.25, 2.15], color=GOLD, lw=1.5, ls=(0, (4, 4)), alpha=0.6 * tg, zorder=2)
        for C in [0] + order:
            y = SY * f(x, C)
            dax.plot([x - dxl, x + dxl], [y - SY * m * dxl, y + SY * m * dxl], color=GOLD, lw=4.5, alpha=tg,
                     zorder=6, solid_capstyle="round")
            dax.add_patch(Circle((x, y), 0.055, color=GOLD, alpha=tg, zorder=7))
        if not c.at("zero"):
            c.pill(0.5, 0.385, 0.80, 0.052, GOLD, alpha=tg, dark="#0b1630")
            c.text(0.5, 0.385, f"x = {x:.1f}  →  {L('every slope')} = 2x = {m:.1f}".replace("-", "−"), size=30, color=GOLD, alpha=tg)

    za = ease(c.phase("zero", 0.15, 0.4)) * (1 - ease(c.phase("back", 0.0, 0.2)))
    if za > 0:
        c.text(0.5, 0.385, r"$\dfrac{d}{dx}\,(x^{2} + C) = 2x + 0 = 2x$", size=36, color=WHITE, alpha=za)

    # backwards: the family is the answer, so every copy gets a "?"
    if back_q > 0:
        for C in [0] + order:
            outline(dax.text(-XR - 0.12, SY * f(-XR, C), "?", color=COLS[C], fontsize=30, fontweight="bold",
                             ha="right", va="center", alpha=back_q, zorder=9))
        ba = ease(c.phase("back", 0.05, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.2)))
        c.text(0.5, 0.385, f"2x  →  {L('which curve?')}", size=38, color=WHITE, alpha=ba)

    # one point fixes C
    pa = back_out(c.phase("pin", 0.1, 0.4))
    if pa > 0:
        py = SY * f(PX, C_FIX)
        dax.add_patch(Circle((PX, py), 0.075 * min(1, pa), color=GOLD, zorder=10))
        outline(dax.text(PX - 0.12, py + 0.12, f"({PX}, {PY})", color=GOLD, fontsize=24, fontweight="bold",
                         ha="right", va="bottom", alpha=min(1, pa), zorder=10))
    c.steps([(r"$\dfrac{d}{dx}\,(x^{2} + C) = 2x$", 0.05, WHITE),
             (r"$\int 2x\,dx = x^{2} + C$", 0.4, GOLD)], ys=(0.346, 0.284))
    sa = ease(c.phase("pin", 0.45, 0.7))
    if sa > 0:
        c.text(0.5, 0.229, f"({PX}, {PY}):  {PY} = {PX}² + C  →  C = {C_FIX}", size=32, color=PINK, alpha=sa)


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "समाकलन के बाद + C क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("समाकलन के बाद हम हमेशा प्लस सी क्यों लगाते हैं? एक तस्वीर से समझिए।",
                    "समाकलन के बाद हमेशा + C क्यों? एक तस्वीर से समझिए।"),
        "curve":   ("वाई बराबर एक्स स्क्वेयर्ड का वक्र खींचिए। इसका अवकलज दो एक्स है।",
                    "y = x² खींचिए। इसका अवकलज 2x है।"),
        "shift":   ("अब इसी वक्र को एक और दो ऊपर उठाइए, फिर एक और दो नीचे खिसकाइए।",
                    "वही वक्र ऊपर-नीचे: x² ± 1, x² ± 2…"),
        "tangent": ("किसी भी एक्स पर, हर वक्र की ढाल एक जैसी है। सारी स्पर्श रेखाएँ समांतर हैं।",
                    "किसी भी x पर हर वक्र की ढाल समान: स्पर्श रेखाएँ समांतर हैं।"),
        "zero":    ("अचर कभी बदलता नहीं, इसलिए उसका अवकलज शून्य होता है। तो हर वक्र का अवकलज दो एक्स।",
                    "अचर का अवकलज 0 → हर वक्र का अवकलज 2x"),
        "back":    ("अब उल्टा चलिए। आपको सिर्फ़ दो एक्स दिया है। यह किस वक्र से आया? बता ही नहीं सकते।",
                    "उल्टा चलिए: सिर्फ़ 2x… कौन-सा वक्र? पता नहीं!"),
        "math":    ("इसलिए दो एक्स का समाकलन, एक्स स्क्वेयर्ड प्लस सी। यहाँ सी कोई भी अचर हो सकता है।",
                    "∫ 2x dx = x² + C, जहाँ C कोई भी अचर है।"),
        "pin":     ("एक बिंदु, जैसे एक कॉमा तीन, सी तय करता है। तीन बराबर एक प्लस सी, यानी सी दो।",
                    "एक बिंदु दीजिए, जैसे (1, 3): 3 = 1 + C → C = 2"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """∫ WHY? (हिंदी) — अनिश्चित समाकलन के बाद हमेशा "+ C" क्यों लगाते हैं?

y = x² खींचिए, फिर उसे ऊपर-नीचे खिसकाइए: x² + 1, x² + 2, x² − 1…
किसी भी x पर हर वक्र की ढाल समान → स्पर्श रेखाएँ समांतर 📈
अचर का अवकलज 0 होता है → सबका अवकलज 2x है।

इसलिए 2x से उल्टा चलें तो पता नहीं चलता कि वक्र कौन-सा था:
∫ 2x dx = x² + C ✨ (C = स्वेच्छ अचर)
एक बिंदु मिलते ही C तय — जैसे (1, 3) से: 3 = 1 + C → C = 2

कक्षा 12 समाकलन — अब "+ C" भूलकर अंक नहीं कटेंगे। 🧠

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Integration #Calculus #Class12Maths #BoardExam2027""",
}
