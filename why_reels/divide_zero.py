"""WHY? — Why is 0 ÷ 5 = 0 but 5 ÷ 0 undefined?  (Class 10 Maths: Real Numbers p/q, q ≠ 0 · Trigonometry table)"""
import math
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY, GREY

TITLE = "Why is 5 ÷ 0 UNDEFINED?"
TAGS = "Class 10 Maths"
PLAN_RANK = 31
BEATS = [
    ("hook",   "Zero divided by five is zero. Five divided by zero? Undefined. Why?",
               "0 ÷ 5 = 0 … but 5 ÷ 0 = UNDEFINED. Why?", 3.6),
    ("rule",   "Twelve divided by four asks: what times four is twelve? Three. Division is a times question.",
               "12 ÷ 4 asks  ? × 4 = 12  →  3 rows of 4  →  3", 5.0),
    ("zero5",  "Zero divided by five asks: what times five is zero? Zero works.",
               "0 ÷ 5 asks  ? × 5 = 0  →  0 × 5 = 0 ✔", 4.0),
    ("try",    "Five divided by zero asks: what times zero is five? One, ten, a million: all give zero.",
               "5 ÷ 0 asks  ? × 0 = 5 … 1, 10, a million: all × 0 = 0", 5.6),
    ("shrink", "Divide five by tinier numbers. The answer explodes and never settles.",
               "5 ÷ 0.1 = 50 · 5 ÷ 0.01 = 500 · 5 ÷ 0.001 = 5000 … no end", 4.6),
    ("math",   "No number works. So five divided by zero is not defined.",
               "No number × 0 gives 5  →  5 ÷ 0 is NOT DEFINED", 4.0),
    ("exam",   "That's why tan ninety and cosec zero are not defined.",
               "Board exam: tan 90° and cosec 0° = 1 ÷ 0 → not defined", 4.0),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """➗ WHY? — Why is 0 ÷ 5 = 0, but 5 ÷ 0 is UNDEFINED?

Every division is a multiplication question:
12 ÷ 4 = ? asks "? × 4 = 12" → 3 ✅
0 ÷ 5 = ? asks "? × 5 = 0" → 0 works → 0 ÷ 5 = 0 ✅
5 ÷ 0 = ? asks "? × 0 = 5" → anything × 0 = 0, never 5 ❌ → NOT DEFINED

Bonus: 0 ÷ 0 — EVERY number works, so there's no single answer. Not defined either!

That's why tan 90°, cosec 0°, sec 90° and cot 0° are "not defined" in the trig table,
and why a rational number p/q needs q ≠ 0. Class 10 Maths. 📘

💾 Save it before your test · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #DivisionByZero #Class10Maths #VisualMaths #BoardExam2027 #CBSE #MathsTricks"""

# every number on screen is computed here
TRIES = [1, 2, 10, 100, 1000, 1_000_000]
PRODUCTS = [n * 0 for n in TRIES]                       # all 0
DIVS = [1, 0.5, 0.1, 0.01, 0.001]
QUOTS = [round(5 / d) for d in DIVS]                    # 5, 10, 50, 500, 5000
assert PRODUCTS == [0] * len(TRIES) and QUOTS == [5, 10, 50, 500, 5000]
assert 12 // 4 == 3 and 3 * 4 == 12 and 0 * 5 == 0
TAN90_DEN = round(math.cos(math.radians(90)), 12)       # cos 90° = 0 → tan 90° = 1 ÷ 0
assert TAN90_DEN == 0


def _fmt(n):
    return f"{n:,}" if n >= 10000 else str(n)


def _dec(d):
    return str(d).rstrip("0").rstrip(".") if d != int(d) else str(int(d))


# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
STEP1, STEP2 = "0 ÷ 5 = 0   (because 0 × 5 = 0)", "5 ÷ 0 is NOT DEFINED"
HI_LABELS = {
    "asks:": "पूछता है:", "row": "पंक्ति", "so  0 ÷ 5 = 0": "तो  0 ÷ 5 = 0", "we need 5": "चाहिए 5",
    "tried:": "आज़माया:", "5 ÷ (closer and closer to 0)": "5 ÷ (0 के और भी पास)",
    "NO number works": "कोई संख्या नहीं चलती", "5 ÷ 0 has no answer": "5 ÷ 0 का कोई उत्तर नहीं",
    "In your trig table": "त्रिकोणमिति तालिका में", "5 ÷ 0 → not defined": "5 ÷ 0 → अपरिभाषित",
    STEP1: "0 ÷ 5 = 0   (क्योंकि 0 × 5 = 0)", STEP2: "5 ÷ 0 अपरिभाषित है",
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
    fp = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(fp))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


def shown(c, name, a=0.0, z=0.15):
    """Alpha for content that lives only inside beat `name` (fades in at [a, z], fades out at the very end)."""
    if c.cur["name"] != name:
        return 0.0
    return ease(c.phase(name, a, z)) * (1 - ease(c.phase(name, 0.94, 1.0)))


def card(c, y, s, size, col, a):
    if a > 0:
        c.text(0.5, y - 0.006 * (1 - a), s, size=size, color=col, alpha=a, max_w=0.9)


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.0, 10.0, box=[0.04, 0.445, 0.92, 0.245])   # visual under the question card
    ylim = dax.get_ylim()

    # ── hook: the two facts side by side
    a = shown(c, "hook", 0.1, 0.35)
    b = shown(c, "hook", 0.45, 0.7)
    card(c, 0.770, "0 ÷ 5 = 0", 64, GREEN, a)
    card(c, 0.640, "5 ÷ 0 = ?", 64, PINK, b)

    # ── rule: 12 ÷ 4 asks ? × 4 = 12, the 12 dots snap into rows of 4
    ar = shown(c, "rule", 0.0, 0.12)
    card(c, 0.785, "12 ÷ 4 = ?", 56, WHITE, ar)
    card(c, 0.722, f"{L('asks:')}   ? × 4 = 12", 44, CYAN, ar * ease(c.phase("rule", 0.12, 0.25)))
    if ar > 0:
        rows_on = ease(c.phase("rule", 0.3, 0.62)) * 3
        for r in range(3):
            ra = min(1.0, max(0.0, rows_on - r))
            for k in range(4):
                i = 4 * r + k
                lx, ly = -4.2 + 0.76 * i, 0.1 + 0.45 * math.sin(i * 1.7)       # loose dots …
                x, y = -3.0 + 1.25 * k, 1.35 - 1.25 * r                         # … snap into a row of 4
                dax.add_patch(Circle((lerp(lx, x, ease(ra)), lerp(ly, y, ease(ra))), 0.36, color=GOLD, alpha=ar, zorder=5))
            if ra > 0.6:
                fa = ar * (ra - 0.6) / 0.4
                dax.add_patch(FancyBboxPatch((-3.55, 1.35 - 1.25 * r - 0.52), 4.85, 1.04,
                                             boxstyle="round,pad=0.02,rounding_size=0.5", facecolor="none",
                                             edgecolor=CYAN, lw=3, alpha=fa, zorder=4))
                outline(dax.text(1.75, 1.35 - 1.25 * r, f"{L('row')} {r + 1}", color=CYAN, fontsize=24, ha="left",
                                 va="center", alpha=fa, zorder=9))
        ans = ease(c.phase("rule", 0.62, 0.75)) * ar
        if ans > 0:
            outline(dax.text(4.1, 0.1, f"= {12 // 4}", color=GREEN, fontsize=44, fontweight="bold", ha="center",
                             va="center", alpha=ans, zorder=9))

    # ── zero5: ? × 5 = 0 → 0 works (five empty boxes)
    az = shown(c, "zero5", 0.0, 0.12)
    card(c, 0.785, "0 ÷ 5 = ?", 56, WHITE, az)
    card(c, 0.722, f"{L('asks:')}   ? × 5 = 0", 44, CYAN, az * ease(c.phase("zero5", 0.12, 0.25)))
    if az > 0:
        e = ease(c.phase("zero5", 0.3, 0.55)) * az
        for k in range(5):
            dax.add_patch(FancyBboxPatch((-4.4 + 1.85 * k, 0.2), 1.3, 1.3, boxstyle="round,pad=0.02,rounding_size=0.2",
                                         facecolor="none", edgecolor=GREY, lw=3, alpha=e, zorder=4))
            outline(dax.text(-3.75 + 1.85 * k, 0.85, "0", color=LTGREY, fontsize=28, ha="center", va="center",
                             alpha=e, zorder=9))
        ok = ease(c.phase("zero5", 0.6, 0.78)) * az
        if ok > 0:
            outline(dax.text(0, -1.2, f"0 × 5 = {0 * 5}  ✔", color=GREEN, fontsize=44, fontweight="bold", ha="center",
                             va="center", alpha=ok, zorder=9))
            outline(dax.text(0, -2.15, L("so  0 ÷ 5 = 0"), color=GREEN, fontsize=30, ha="center", va="center",
                             alpha=ok, zorder=9))

    # ── try: 5 ÷ 0 asks ? × 0 = 5, every guess gives 0
    at = shown(c, "try", 0.0, 0.1)
    card(c, 0.785, "5 ÷ 0 = ?", 56, WHITE, at)
    card(c, 0.722, f"{L('asks:')}   ? × 0 = 5", 44, PINK, at * ease(c.phase("try", 0.1, 0.22)))
    if at > 0:
        tb = ease(c.phase("try", 0.36, 0.45)) * at
        p = c.phase("try", 0.4, 0.92)
        i = min(len(TRIES) - 1, int(p * len(TRIES)))
        n, prod = TRIES[i], PRODUCTS[i]
        if tb > 0:
            dax.add_patch(FancyBboxPatch((-4.5, -0.05), 9.0, 1.6, boxstyle="round,pad=0.02,rounding_size=0.3",
                                         facecolor="#1a0a14", edgecolor=PINK, lw=3, alpha=tb, zorder=3))
            outline(dax.text(0, 0.75, f"{_fmt(n)} × 0 = {prod}", color=WHITE, fontsize=42, fontweight="bold",
                             ha="center", va="center", alpha=tb, zorder=9))
            outline(dax.text(0, -1.0, f"{prod} ≠ 5   ✘", color=PINK, fontsize=40, fontweight="bold", ha="center",
                             va="center", alpha=tb, zorder=9))
            tried = ", ".join(_fmt(t) for t in TRIES[:i + 1])
            outline(dax.text(0, -2.05, f"{L('tried:')} {tried}", color=LTGREY, fontsize=22, ha="center", va="center",
                             alpha=tb, zorder=9))
        else:
            g = ease(c.phase("try", 0.15, 0.3)) * at * (1 - ease(c.phase("try", 0.33, 0.37)))
            for k in range(5):
                dax.add_patch(Circle((-2.4 + 1.2 * k, 0.4), 0.42, color=GOLD, alpha=g, zorder=5))
            outline(dax.text(0, -1.0, L("we need 5"), color=GOLD, fontsize=32, ha="center", va="center", alpha=g, zorder=9))

    # ── shrink: 5 ÷ smaller numbers → bars shoot off the top
    ash = shown(c, "shrink", 0.0, 0.12)
    card(c, 0.785, L("5 ÷ (closer and closer to 0)"), 44, WHITE, ash)
    if ash > 0:
        base, top = ylim[0] + 0.75, ylim[1] - 0.35
        scale = (top - base) / 150.0     # 50 reaches a third: 500 and 5000 fly off the chart
        for k, (d, q) in enumerate(zip(DIVS, QUOTS)):
            ba = ease(c.phase("shrink", 0.1 + 0.15 * k, 0.25 + 0.15 * k)) * ash
            if ba <= 0:
                continue
            x = -3.8 + 1.9 * k
            h_full = q * scale
            h = min(h_full, top - base) * ba
            over = h_full > top - base
            dax.add_patch(Rectangle((x - 0.55, base), 1.1, h, facecolor=PINK if over else CYAN,
                                    edgecolor="none", alpha=0.85 * ash, zorder=4))
            outline(dax.text(x, base - 0.38, f"÷ {_dec(d)}", color=LTGREY, fontsize=20, ha="center", va="center",
                             alpha=ba, zorder=9))
            lab = f"{_fmt(q)}" + (" ↑" if over else "")
            ly = min(base + h + 0.35, top - 0.05) if not over else top - 0.45
            outline(dax.text(x, ly, lab, color=GOLD if not over else WHITE, fontsize=26, fontweight="bold",
                             ha="center", va="center", alpha=ba, zorder=9))
        dax.plot([-4.6, 4.6], [base, base], color=GREY, lw=2, alpha=ash, zorder=3)

    # ── math: the verdict
    am = shown(c, "math", 0.0, 0.2)
    card(c, 0.785, "? × 0 = 5", 56, WHITE, am)
    if am > 0:
        s = ease(c.phase("math", 0.2, 0.45)) * am
        outline(dax.text(0, 0.6, L("NO number works"), color=PINK, fontsize=46, fontweight="bold", ha="center",
                         va="center", alpha=s, zorder=9))
        outline(dax.text(0, -1.0, L("5 ÷ 0 has no answer"), color=WHITE, fontsize=32, ha="center", va="center",
                         alpha=s, zorder=9))

    # ── exam: where it shows up in Class 10
    ae = shown(c, "exam", 0.0, 0.15)
    card(c, 0.785, L("In your trig table"), 44, CYAN, ae)
    if ae > 0:
        r1 = ease(c.phase("exam", 0.1, 0.35)) * ae
        r2 = ease(c.phase("exam", 0.4, 0.65)) * ae
        outline(dax.text(0, 1.1, r"$\tan 90^{\circ} = \dfrac{\sin 90^{\circ}}{\cos 90^{\circ}} = \dfrac{1}{0}$",
                         color=WHITE, fontsize=36, ha="center", va="center", alpha=r1, zorder=9))
        outline(dax.text(0, -1.35, r"$\mathrm{cosec}\, 0^{\circ} = \dfrac{1}{\sin 0^{\circ}} = \dfrac{1}{0}$",
                         color=WHITE, fontsize=36, ha="center", va="center", alpha=r2, zorder=9))

    # ── end: the rule, once more
    aend = shown(c, "end", 0.0, 0.15)
    card(c, 0.770, "0 ÷ 5 = 0", 56, GREEN, aend)
    card(c, 0.660, L("5 ÷ 0 → not defined"), 50, PINK, aend)

    c.steps([(L(STEP1), 0.05, WHITE),
             (L(STEP2), 0.5, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "5 ÷ 0 अपरिभाषित क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("शून्य भाग पाँच, शून्य होता है। पर पाँच भाग शून्य? अपरिभाषित। क्यों?",
                   "0 ÷ 5 = 0 … पर 5 ÷ 0 अपरिभाषित। क्यों?"),
        "rule":   ("बारह भाग चार पूछता है, चार गुणा क्या बराबर बारह? तीन। हर भाग, गुणा का सवाल है।",
                   "12 ÷ 4 पूछता है ? × 4 = 12 → 4-4 की 3 पंक्तियाँ → 3"),
        "zero5":  ("शून्य भाग पाँच पूछता है, पाँच गुणा क्या बराबर शून्य? शून्य चलता है।",
                   "0 ÷ 5 पूछता है ? × 5 = 0 → 0 × 5 = 0 ✔"),
        "try":    ("पाँच भाग शून्य पूछता है, शून्य गुणा क्या बराबर पाँच? एक, दस, दस लाख, सब शून्य देते हैं।",
                   "5 ÷ 0 पूछता है ? × 0 = 5 … 1, 10, 10 लाख: सब × 0 = 0"),
        "shrink": ("पाँच को छोटी से छोटी संख्या से भाग दीजिए। उत्तर बढ़ता ही जाता है, कहीं रुकता नहीं।",
                   "5 ÷ 0.1 = 50 · 5 ÷ 0.01 = 500 · 5 ÷ 0.001 = 5000 … कोई अंत नहीं"),
        "math":   ("कोई भी संख्या काम नहीं करती। इसलिए पाँच भाग शून्य अपरिभाषित है।",
                   "कोई संख्या × 0 = 5 नहीं → 5 ÷ 0 अपरिभाषित"),
        "exam":   ("इसीलिए टैन नब्बे डिग्री और कोसेक शून्य डिग्री भी अपरिभाषित होते हैं।",
                   "बोर्ड परीक्षा: tan 90° और cosec 0° = 1 ÷ 0 → अपरिभाषित"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """➗ WHY? (हिंदी) — 0 ÷ 5 = 0, पर 5 ÷ 0 अपरिभाषित क्यों?

हर भाग असल में गुणा का सवाल है:
12 ÷ 4 = ? पूछता है "? × 4 = 12" → 3 ✅
0 ÷ 5 = ? पूछता है "? × 5 = 0" → 0 चलता है → 0 ÷ 5 = 0 ✅
5 ÷ 0 = ? पूछता है "? × 0 = 5" → कुछ भी × 0 = 0, कभी 5 नहीं ❌ → अपरिभाषित

बोनस: 0 ÷ 0 — हर संख्या चलती है, इसलिए कोई एक उत्तर नहीं। यह भी अपरिभाषित!

इसीलिए त्रिकोणमिति तालिका में tan 90°, cosec 0°, sec 90° और cot 0° अपरिभाषित हैं,
और परिमेय संख्या p/q में q ≠ 0 होना ज़रूरी है। कक्षा 10 गणित। 📘

💾 टेस्ट से पहले सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Maths #DivisionByZero #BoardExam2027""",
}
