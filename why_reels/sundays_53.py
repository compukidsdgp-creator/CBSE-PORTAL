"""WHY? — Why is P(53 Sundays) 2/7 in a leap year but 1/7 in a normal year?  (Class 10 Maths, Probability)"""
from fractions import Fraction
from pathlib import Path

import numpy as np
from matplotlib.patches import FancyBboxPatch
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, GREY, DRAW_BOX, W

TITLE = "Why 53 SUNDAYS: 2/7 in a LEAP year?"
TAGS = "Class 10 Maths"
PLAN_RANK = 135
BEATS = [
    ("hook",   "Why is fifty three Sundays in a leap year two by seven?",
               "53 Sundays in a LEAP year: why 2/7, not 1/7?", 3.8),
    ("weeks",  "Three hundred sixty six days. Fifty two full weeks use three hundred sixty four.",
               "366 days = 52 full weeks (364 days) + 2 extra days", 5.0),
    ("sure",   "Each full week has one Sunday. So fifty two Sundays are certain.",
               "Each full week has 1 Sunday → 52 Sundays for sure.", 4.2),
    ("extra",  "Everything depends on the two extra days, which come back to back.",
               "It all depends on the 2 extra days — always back-to-back.", 4.2),
    ("pairs",  "Sunday Monday, Monday Tuesday, and so on. Just seven possible pairs.",
               "Possible pairs: Sun–Mon, Mon–Tue, … Sat–Sun → 7 pairs", 5.0),
    ("count",  "Only two of them contain a Sunday.",
               "Only 2 pairs have a Sunday: Sun–Mon and Sat–Sun.", 4.4),
    ("math",   "So the probability is two by seven, not one by seven!",
               "P(53 Sundays) = 2/7 — not 1/7!", 4.0),
    ("normal", "A normal year has just one extra day. So it is one by seven.",
               "Normal year: 365 = 52 × 7 + 1 → 1 extra day → P = 1/7", 5.2),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """📅 WHY? — Why is P(53 Sundays) = 2/7 in a LEAP year, but 1/7 in a normal year?

Leap year: 366 days = 52 full weeks (364 days) + 2 extra days.
52 full weeks → 52 Sundays for sure ✅
The 2 extra days come back-to-back: Sun–Mon, Mon–Tue, … Sat–Sun → 7 equally likely pairs.
Only 2 of them have a Sunday (Sun–Mon, Sat–Sun) → P = 2/7 ✨

Normal year: 365 = 52 × 7 + 1 → just 1 extra day → P = 1/7.
⚠️ Exam trap: writing 1/7 for a leap year. Always count the extra days first!

Probability — Class 10 Maths. 📘

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Probability #Class10Maths #VisualMaths #BoardExam2027 #CBSE #MathsTricks"""

# ── every number on screen comes from here ──
DAYS = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
DAYS_HI = ["रवि", "सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि"]
LEAP, NORMAL = 366, 365
WEEKS, EXTRA = divmod(LEAP, 7)                       # 52, 2
WEEKS_N, EXTRA_N = divmod(NORMAL, 7)                 # 52, 1
PAIRS = [(i, (i + 1) % 7) for i in range(7)]         # the 2 extra days are consecutive
GOOD = [p for p in PAIRS if 0 in p]                  # pairs that contain a Sunday
P_LEAP = Fraction(len(GOOD), len(PAIRS))
P_NORMAL = Fraction(1, 7)                            # 1 extra day, 7 equally likely days, 1 of them Sunday
assert (WEEKS, EXTRA, WEEKS_N, EXTRA_N) == (52, 2, 52, 1) and P_LEAP == Fraction(2, 7)
START = 4                                            # the drawn year starts on a Thursday (any day works)
SUN_AT = (0 - START) % 7                             # position of Sunday inside every 7-day block

SPAN = 10.0                                          # drawing width in data units
PX = DRAW_BOX[2] * W / SPAN                          # pixels per data unit
FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
_IMG = {}


def hindi(c):
    """Hindi render? matplotlib can't shape Devanagari, so day names are drawn with Pillow (raqm) instead."""
    return any("\u0900" <= ch <= "\u097f" for ch in c.beats[0]["cap"])


def _deva(s, color, pt):
    """Devanagari label as an RGBA array (None if Pillow has no complex-script shaping)."""
    key = (s, color, pt)
    if key not in _IMG:
        try:
            from PIL import Image, ImageDraw, ImageFont, features
            if not features.check("raqm") or not FONT.exists():
                raise RuntimeError
            px = int(pt * 100 / 72)
            f = ImageFont.truetype(str(FONT), px, layout_engine=ImageFont.Layout.RAQM)
            l, t, r, b = f.getbbox(s, stroke_width=4)
            im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((4 - l, 4 - t), s, font=f, fill=color, stroke_width=0 if color == NAVY else 4, stroke_fill=NAVY)
            _IMG[key] = np.asarray(im)
        except Exception:
            _IMG[key] = None
    return _IMG[key]


def day_label(c, dax, x, y, d, color, a, pt=26):
    if a <= 0:
        return
    if hindi(c):
        img = _deva(DAYS_HI[d], color, pt)
        if img is not None:
            h, w = img.shape[:2]
            dax.imshow(img, extent=(x - w / PX / 2, x + w / PX / 2, y - h / PX / 2, y + h / PX / 2),
                       alpha=a, zorder=11, interpolation="bilinear")
            return
    t = dax.text(x, y, DAYS[d], color=color, fontsize=pt, fontweight="bold", ha="center", va="center",
                 alpha=a, zorder=11)
    if color != NAVY:
        outline(t, 4)


def tile(dax, x, y, w, h, face, edge, a, lw=3, z=6, fa=0.9):
    if a <= 0:
        return
    dax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.08",
                                 facecolor=face, edgecolor=edge, lw=lw, alpha=a * fa, zorder=z))


def grid(c, dax):
    """52 seven-day blocks (4 columns × 13 rows), Sunday cell in gold, plus the 2 extra days."""
    out = 1 - ease(c.phase("extra", 0.0, 0.35))
    if out <= 0:
        return
    build = 0.35 * ease(c.phase("hook", 0.1, 1.0)) + 0.65 * ease(c.phase("weeks", 0.0, 0.55))
    shown = int(round(build * WEEKS))
    sun = ease(c.phase("sure", 0.1, 0.75))           # Sundays light up one block after another
    lit = int(round(sun * WEEKS))
    cw, ch, gap = 0.30, 0.27, 0.30
    bw = 7 * cw
    x0 = -(4 * bw + 3 * gap) / 2
    for i in range(shown):
        col, row = i // 13, i % 13
        bx, by = x0 + col * (bw + gap), 3.55 - row * 0.345
        for k in range(7):
            is_sun = (k == SUN_AT)
            face = GOLD if (is_sun and i < lit) else (CYAN if not is_sun else "#3a4a6a")
            dax.add_patch(FancyBboxPatch((bx + k * cw + 0.02, by - ch), cw - 0.04, ch, boxstyle="square,pad=0",
                                         facecolor=face, edgecolor="none", alpha=out * (0.95 if face == GOLD else 0.45),
                                         zorder=4))
    ea = ease(c.phase("weeks", 0.55, 0.85)) * out
    for k in range(EXTRA):                            # the 2 extra days, just after the last week
        tile(dax, -0.55 + 1.1 * k, -1.65, 0.95, 0.80, PINK, PINK, ea, fa=0.55)
        outline(dax.text(-0.55 + 1.1 * k, -1.65, "?", color=WHITE, fontsize=34, fontweight="bold", ha="center",
                         va="center", alpha=ea, zorder=11), 4)
    if c.at("sure"):
        la = ease(c.phase("sure", 0.05, 0.3)) * out
        outline(dax.text(-0.0, -2.85, f"{lit} ☀" if hindi(c) else f"{lit} Sundays", color=GOLD, fontsize=44, fontweight="bold", ha="center",
                         va="center", alpha=la, zorder=11), 5)


def pair_cards(c, dax):
    """The two extra days on top, and the 7 possible back-to-back pairs below."""
    a = ease(c.phase("extra", 0.25, 0.6)) * (1 - ease(c.phase("normal", 0.0, 0.25)))
    if a <= 0:
        return
    # the 2 extra days, lifted up and enlarged
    up = ease(c.phase("extra", 0.25, 0.75))
    ty, tw = lerp(-1.65, 2.75, up), lerp(0.95, 1.40, up)
    cyc = c.phase("pairs", 0.10, 0.85)               # top pair runs through the 7 possibilities
    k = min(6, int(cyc * 7)) if c.at("pairs") else -1
    if c.at("count"):
        k = -2
    for j in range(EXTRA):
        x = (j - 0.5) * (tw + 0.15)
        d = PAIRS[k][j] if k >= 0 else None
        face = GOLD if d == 0 else PINK
        tile(dax, x, ty, tw, 1.05, face, face, a, fa=0.75 if d == 0 else 0.55)
        if d is None:
            outline(dax.text(x, ty, "?", color=WHITE, fontsize=40, fontweight="bold", ha="center", va="center",
                             alpha=a, zorder=11), 4)
        else:
            day_label(c, dax, x, ty, d, NAVY if d == 0 else WHITE, a, 28)
    if not c.at("pairs"):
        return
    # 7 cards: 4 on the first row, 3 on the second
    hi = ease(c.phase("count", 0.15, 0.55))
    for n, (d1, d2) in enumerate(PAIRS):
        ca = ease(c.phase("pairs", 0.10 + 0.11 * n, 0.22 + 0.11 * n)) * a
        if ca <= 0:
            continue
        row = 0 if n < 4 else 1
        idx = n if n < 4 else n - 4
        cnt = 4 if row == 0 else 3
        x = (idx - (cnt - 1) / 2) * 2.36
        y = 0.75 if row == 0 else -1.35
        good = (d1, d2) in GOOD
        dim = 1 - 0.7 * hi if not good else 1.0
        if good and hi > 0:
            tile(dax, x, y, 2.24, 1.34, "none", GOLD, ca * hi, lw=5, z=5, fa=1.0)
        for j, d in enumerate((d1, d2)):
            tx = x + (j - 0.5) * 1.02
            sun = (d == 0)
            tile(dax, tx, y, 0.95, 1.12, GOLD if sun else "#16244a", GOLD if sun else CYAN, ca * dim,
                 fa=0.95 if sun else 0.9)
            day_label(c, dax, tx, y, d, NAVY if sun else WHITE, ca * dim, 26)
        if good and hi > 0:
            outline(dax.text(x + 1.05, y + 0.74, "✓", color=GREEN, fontsize=34, fontweight="bold", ha="center",
                             va="center", alpha=ca * hi, zorder=12), 4)


def single_days(c, dax):
    """Normal year: 1 extra day, 7 equally likely days, 1 of them Sunday."""
    a = ease(c.phase("normal", 0.2, 0.5)) * (1 - ease(c.phase("end", 0.0, 0.2)))
    if a <= 0:
        return
    tile(dax, 0, 2.75, 1.40, 1.05, PINK, PINK, a, fa=0.55)
    outline(dax.text(0, 2.75, "?", color=WHITE, fontsize=40, fontweight="bold", ha="center", va="center",
                     alpha=a, zorder=11), 4)
    hi = ease(c.phase("normal", 0.55, 0.8))
    for d in range(7):
        x = (d - 3) * 1.32
        ta = ease(c.phase("normal", 0.25 + 0.04 * d, 0.40 + 0.04 * d)) * a
        sun = (d == 0)
        dim = 1 - 0.7 * hi if not sun else 1.0
        tile(dax, x, 0.0, 1.2, 1.3, GOLD if sun else "#16244a", GOLD if sun else CYAN, ta * dim,
             fa=0.95 if sun else 0.9)
        day_label(c, dax, x, 0.0, d, NAVY if sun else WHITE, ta * dim, 26)
        if sun and hi > 0:
            outline(dax.text(x, 1.05, "✓", color=GREEN, fontsize=34, fontweight="bold", ha="center", va="center",
                             alpha=ta * hi, zorder=12), 4)


def draw(c):
    dax = c.area(0.0, 0.0, SPAN)
    grid(c, dax)
    pair_cards(c, dax)
    single_days(c, dax)
    h = hindi(c)
    frac = lambda f: rf"$\frac{{{f.numerator}}}{{{f.denominator}}}$"
    if c.at("weeks") and not c.at("pairs"):
        a1 = ease(c.phase("weeks", 0.3, 0.5))
        c.text(0.5, 0.352, f"{WEEKS} × 7 = {WEEKS * 7}", size=40, color=CYAN, alpha=a1)
        a2 = ease(c.phase("weeks", 0.65, 0.85))
        c.text(0.5, 0.296, f"{LEAP} − {WEEKS * 7} = {EXTRA}", size=40, color=PINK, alpha=a2)
    elif c.at("pairs") and not c.at("math"):
        n = sum(1 for i in range(7) if c.phase("pairs", 0.10 + 0.11 * i, 0.22 + 0.11 * i) > 0.5)
        c.text(0.5, 0.352, f"{n} " + ("" if h else "possible pairs"), size=40, color=WHITE,
               alpha=ease(c.phase("pairs", 0.1, 0.25)))
        if c.at("count"):
            c.text(0.5, 0.296, f"{len(GOOD)} " + ("☀ ✓" if h else "with a Sunday ✓"), size=40, color=GOLD,
                   alpha=ease(c.phase("count", 0.4, 0.6)))
    elif c.at("math") and not c.at("normal"):
        c.steps([(f"{LEAP} = {WEEKS} × 7 + {EXTRA}", 0.0, WHITE),
                 (("P(53 ☀) = " if h else "P(53 Sundays) = ") + frac(P_LEAP), 0.15, GOLD)], ys=(0.352, 0.290))
    elif c.at("normal") and not c.at("end"):
        c.steps([(f"{NORMAL} = {WEEKS_N} × 7 + {EXTRA_N}", 0.15, WHITE),
                 (("P(53 ☀) = " if h else "P(53 Sundays) = ") + frac(P_NORMAL), 0.6, GOLD)],
                ys=(0.352, 0.290), beat="normal")


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "53 रविवार: लीप वर्ष में 2/7 क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("लीप वर्ष में तिरपन रविवार की प्रायिकता दो बटा सात क्यों है? एक बटा सात क्यों नहीं?",
                   "लीप वर्ष में 53 रविवार: 2/7 क्यों, 1/7 क्यों नहीं?"),
        "weeks":  ("लीप वर्ष में तीन सौ छियासठ दिन होते हैं। बावन पूरे सप्ताह, तीन सौ चौंसठ दिन ले लेते हैं।",
                   "366 दिन = 52 पूरे सप्ताह (364 दिन) + 2 अतिरिक्त दिन"),
        "sure":   ("हर पूरे सप्ताह में ठीक एक रविवार होता है। तो बावन रविवार तो पक्के हैं।",
                   "हर सप्ताह में 1 रविवार → 52 रविवार पक्के"),
        "extra":  ("अब सब कुछ बचे हुए दो दिनों पर टिका है। ये हमेशा लगातार आते हैं।",
                   "सब कुछ बचे हुए 2 दिनों पर टिका है — हमेशा लगातार"),
        "pairs":  ("ये रविवार सोमवार, सोमवार मंगलवार, ऐसे ही हो सकते हैं। कुल सात संभव जोड़े।",
                   "संभव जोड़े: रवि–सोम, सोम–मंगल, … शनि–रवि → 7 जोड़े"),
        "count":  ("सिर्फ़ दो जोड़ों में रविवार है। रविवार सोमवार, और शनिवार रविवार।",
                   "सिर्फ़ 2 जोड़ों में रविवार: रवि–सोम और शनि–रवि"),
        "math":   ("इसलिए तिरपन रविवार की प्रायिकता दो बटा सात है। एक बटा सात नहीं!",
                   "P(53 रविवार) = 2/7 — 1/7 नहीं!"),
        "normal": ("साधारण वर्ष में तीन सौ पैंसठ दिन होते हैं। सिर्फ़ एक अतिरिक्त दिन, इसलिए एक बटा सात।",
                   "साधारण वर्ष: 365 = 52×7 + 1 → P = 1/7"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """📅 WHY? (हिंदी) — लीप वर्ष में 53 रविवार की प्रायिकता 2/7, पर साधारण वर्ष में 1/7 क्यों?

लीप वर्ष: 366 दिन = 52 पूरे सप्ताह (364 दिन) + 2 अतिरिक्त दिन।
52 पूरे सप्ताह → 52 रविवार पक्के ✅
2 अतिरिक्त दिन हमेशा लगातार आते हैं: रवि–सोम, सोम–मंगल, … शनि–रवि → 7 समप्रायिक जोड़े।
इनमें से सिर्फ़ 2 में रविवार है (रवि–सोम, शनि–रवि) → P = 2/7 ✨

साधारण वर्ष: 365 = 52 × 7 + 1 → सिर्फ़ 1 अतिरिक्त दिन → P = 1/7
⚠️ परीक्षा की गलती: लीप वर्ष के लिए 1/7 लिख देना। पहले अतिरिक्त दिन गिनिए!

प्रायिकता — कक्षा 10 गणित। 📘

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Maths #Probability #BoardExam2027""",
}
