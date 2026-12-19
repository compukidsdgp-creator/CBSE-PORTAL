"""WHY? — Why is sin A always ≤ 1, while tan A can take any value?  (Class 10 Maths · Introduction to Trigonometry)

One right triangle ABC (right angle at B) with the base fixed: pulling the top up lets the perpendicular P beat the
base B (tan A = P/B > 1, no upper limit), but never the hypotenuse H (H² = P² + B², so sin A = P/H < 1).
The exam trap is NCERT Exercise 8.1 Q11: "sin θ = 4/3 for some angle θ" (false), "sec A = 12/5 for some A" (true).
"""
import math
import numpy as np
from matplotlib.patches import Polygon, Arc, Rectangle
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, GREY

PLAN_RANK = 136


def _sin(d):
    return math.sin(math.radians(d))


def _tan(d):
    return math.tan(math.radians(d))


# every number on screen and in the narration comes from here
T45, T60, T80, T89 = _tan(45), _tan(60), _tan(80), _tan(89)
S89 = _sin(89)
TAN_1000_AT = math.degrees(math.atan(1000))             # ≈ 89.94° — so "tan A can be 1000" is true for an acute A
assert abs(T45 - 1) < 1e-9 and round(T89) == 57 and f"{S89:.4f}" == "0.9998" and TAN_1000_AT < 90
assert 4 / 3 > 1 and 12 / 5 > 1                          # sin θ = 4/3 impossible; sec A = 12/5 possible (H/B ≥ 1)

TITLE = "Why is sin A ≤ 1 but tan A UNLIMITED?"
TAGS = "Class 10 Maths"
BEATS = [
    ("hook",    "Sine never goes above one, but tan can be a thousand. Same triangle! Why?",
                "sin A never crosses 1… but tan A can be 1000. Same triangle — why?", 4.2),
    ("ratios",  "Sine A is P over H. Tan A is P over B.",
                "sin A = P / H   ·   tan A = P / B", 3.6),
    ("stretch", "Fix the base, pull the top up. At forty five degrees, P equals B.",
                f"Base fixed, pull the top up… At 45°: P = B → tan 45° = {T45:.0f}", 4.8),
    ("tan",     "Pull further. P beats the base, so tan A crosses one.",
                f"P > B is allowed → tan A > 1   (tan 60° ≈ {T60:.2f})", 4.2),
    ("race",    "Near ninety, P shoots up. Tan eighty nine is about fifty seven!",
                f"B fixed, P huge: tan 80° ≈ {T80:.2f}, tan 89° ≈ {T89:.1f}. No upper limit!", 5.0),
    ("sin",     "But H grows too. H squared is P squared plus B squared, so H always wins.",
                "H² = P² + B² → H > P always → sin A = P/H < 1", 5.0),
    ("creep",   "So sine only creeps towards one. It never gets past it.",
                f"sin 89° ≈ {S89:.4f} — close to 1, never above it", 4.6),
    ("math",    "Trap! Sine theta equals four by three? False. Sec A equals twelve by five? True.",
                "NCERT trap: sin θ = 4/3 → FALSE · sec A = 12/5 → TRUE (sec A = H/B)", 5.2),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
END_Y = 0.418
CAPTION = f"""📐 WHY? — Why is sin A always ≤ 1, but tan A can be ANY value?

Same right triangle: sin A = P/H, tan A = P/B.
Keep the base fixed and pull the top up…
📈 P can beat the BASE → tan 45° = {T45:.0f}, tan 60° ≈ {T60:.2f}, tan 89° ≈ {T89:.1f} — no upper limit!
🔒 P can never beat the HYPOTENUSE (H² = P² + B²) → sin 89° ≈ {S89:.4f}, never above 1.

⚠️ NCERT trap (Ex 8.1): sin θ = 4/3 ❌ · sec A = 12/5 ✅ · sec A = 4/5 ❌ (sec A = H/B ≥ 1)

Introduction to Trigonometry — Class 10 Maths. 📘

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Trigonometry #Class10Maths #VisualMaths #BoardExam2027 #CBSE #MathsTricks"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "P": "लंब", "B": "आधार", "H": "कर्ण",
    "P = B": "लंब = आधार", "P > B": "लंब > आधार", "H > P": "कर्ण > लंब",
    "sin θ = 4/3 ?  FALSE  (P can't beat H)": "sin θ = 4/3 ?  गलत  (लंब > कर्ण असंभव)",
    "sec A = 12/5 ?  TRUE  (H > B)": "sec A = 12/5 ?  सही  (कर्ण > आधार)",
    "sin A ≤ 1, but tan A has no limit": "sin A ≤ 1, पर tan A की कोई सीमा नहीं",
}


def _lang():
    import sys
    for name in ("__main__", "why_kit"):
        g = getattr(sys.modules.get(name), "G", None)
        if g and "lang" in g:
            return g["lang"]
    return "en"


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


def L(s):
    if _lang() != "hi":
        return s
    _hindi_fonts()
    return HI_LABELS.get(s, s)


# geometry (data units): A at the left, right angle at B, base AB fixed
AX, AY = -2.25, -1.0
BASE = 1.5
BX = AX + BASE
YTOP = 2.4                        # top of the visible drawing area (camera below)
CAM_W = 5.4
K = 1.15                          # gauge scale: data units per 1.0 of ratio
SIN_X, TAN_X, BAR_W = 0.95, 2.0, 0.66
ONE_Y = AY + K                    # the "1" line on both gauges


def angle(c):
    """Angle A in degrees through the reel."""
    a = 30.0
    a = lerp(a, 45, ease(c.phase("stretch", 0.15, 0.6)))
    a = lerp(a, 60, ease(c.phase("tan", 0.05, 0.45)))
    a = lerp(a, 70, ease(c.phase("tan", 0.5, 0.95)))
    a = lerp(a, 89, ease(c.phase("race", 0.05, 0.8)))
    a = lerp(a, 72, ease(c.phase("sin", 0.0, 0.3)))
    a = lerp(a, 89, ease(c.phase("creep", 0.05, 0.75)))
    a = lerp(a, 65, ease(c.phase("math", 0.0, 0.3)))
    return a


def on_hyp(y, tn):
    """x of the hypotenuse at height y."""
    return AX + (y - AY) / tn


def draw(c):
    hi = _lang() == "hi"
    if hi:
        _hindi_fonts()
    dax = c.area(0.0, YTOP - CAM_W * 0.4250 * 1920 / 1080 / 2, CAM_W)
    A = angle(c)
    tn, sn = _tan(A), _sin(A)
    P = BASE * tn
    top = AY + P
    fade_end = 1 - ease(c.phase("end", 0.0, 0.25))

    a0 = ease(c.phase("hook", 0.05, 0.35))
    # triangle (clipped by the drawing area when P runs off the top)
    dax.add_patch(Polygon([[AX, AY], [BX, AY], [BX, top]], closed=True, facecolor=PURPLE, edgecolor="none",
                          alpha=0.22 * a0, zorder=2))
    hl_sin = ease(c.phase("sin", 0.3, 0.55)) * (1 - ease(c.phase("math", 0.0, 0.3)))
    dax.plot([AX, BX], [AY, AY], color=GREEN, lw=5, alpha=a0, zorder=4, solid_capstyle="round")
    dax.plot([BX, BX], [AY, top], color=PINK, lw=5 + 3 * hl_sin, alpha=a0, zorder=4, solid_capstyle="round")
    dax.plot([AX, BX], [AY, top], color=GOLD, lw=5 + 3 * hl_sin, alpha=a0, zorder=4, solid_capstyle="round")
    dax.plot([BX - 0.13, BX - 0.13, BX], [AY, AY + 0.13, AY + 0.13], color=WHITE, lw=2, alpha=a0, zorder=5)
    dax.add_patch(Arc((AX, AY), 0.62, 0.62, theta1=0, theta2=A, color=WHITE, lw=2.5, alpha=a0, zorder=5))
    outline(dax.text(AX - 0.12, AY - 0.05, "A", color=WHITE, fontsize=24, fontweight="bold", ha="right", va="center",
                     alpha=a0, zorder=9))
    # live angle under the base
    outline(dax.text((AX + BX) / 2, AY - 0.58, f"A = {A:.0f}°", color=WHITE, fontsize=24, fontweight="bold",
                     ha="center", va="center", alpha=a0 * fade_end, zorder=9))

    # side labels
    la = ease(c.phase("ratios", 0.05, 0.4)) * fade_end
    if la > 0:
        fs = 26 if hi else 30
        outline(dax.text((AX + BX) / 2, AY - 0.1, L("B"), color=GREEN, fontsize=fs, fontweight="bold", ha="center",
                         va="top", alpha=la, zorder=9))
        py = min(AY + P / 2, YTOP - 0.75)
        outline(dax.text(BX + 0.12, py, L("P"), color=PINK, fontsize=fs, fontweight="bold", ha="left", va="center",
                         alpha=la, zorder=9))
        hy = min(AY + P * 0.55, YTOP - 0.9)
        outline(dax.text(on_hyp(hy, tn) - 0.14, hy, L("H"), color=GOLD, fontsize=fs, fontweight="bold", ha="right",
                         va="center", alpha=la, zorder=9))

    # status tag between the triangle and the gauges
    tags = [("stretch", 0.5, "tan", 0.1, "P = B", CYAN), ("tan", 0.25, "race", 0.6, "P > B", CYAN),
            ("sin", 0.35, "math", 0.0, "H > P", GOLD)]
    for b0, f0, b1, f1, s, col in tags:
        ta = ease(c.phase(b0, f0, min(1, f0 + 0.2))) * (1 - ease(c.phase(b1, f1, min(1, f1 + 0.2))))
        if ta > 0:
            outline(dax.text(0.0, YTOP - 0.3, L(s), color=col, fontsize=26, fontweight="bold", ha="center", va="center",
                             alpha=ta, zorder=9))

    # gauges: sin A (stuck under 1) and tan A (no ceiling)
    ga = ease(c.phase("hook", 0.3, 0.7)) * fade_end
    if ga > 0:
        dax.plot([SIN_X - BAR_W / 2 - 0.25, TAN_X + BAR_W / 2 + 0.1], [ONE_Y, ONE_Y], color=WHITE, lw=2,
                 ls=(0, (6, 4)), alpha=0.8 * ga, zorder=3)
        outline(dax.text(SIN_X - BAR_W / 2 - 0.3, ONE_Y, "1", color=WHITE, fontsize=24, fontweight="bold",
                         ha="right", va="center", alpha=ga, zorder=9))
        for x, v, col, name in [(SIN_X, sn, PINK, "sin A"), (TAN_X, tn, CYAN, "tan A")]:
            h = K * v
            dax.add_patch(Rectangle((x - BAR_W / 2, AY), BAR_W, h, facecolor=col, edgecolor="white", lw=1.5,
                                    alpha=0.75 * ga, zorder=4))
            outline(dax.text(x, AY - 0.58, name, color=col, fontsize=24, fontweight="bold", ha="center",
                             va="center", alpha=ga, zorder=9))
            vy = AY + h + 0.25
            txt = f"{v:.4f}" if (name == "sin A" and v > 0.999) else f"{v:.2f}"
            if vy > YTOP - 0.3:                           # bar has left the frame: value pinned under the top
                vy = YTOP - 0.3
                txt = "↑ " + txt
            outline(dax.text(x, vy, txt, color=WHITE, fontsize=24, fontweight="bold", ha="center", va="center",
                             alpha=ga, zorder=10))
        # the sin bar pressing on its ceiling
        cl = ease(c.phase("creep", 0.3, 0.6)) * (1 - ease(c.phase("math", 0.0, 0.3)))
        if cl > 0:
            dax.plot([SIN_X - BAR_W / 2 - 0.08, SIN_X + BAR_W / 2 + 0.08], [ONE_Y, ONE_Y], color=GOLD, lw=5,
                     alpha=cl * ga, zorder=6)

    c.steps([(L("sin θ = 4/3 ?  FALSE  (P can't beat H)"), 0.05, PINK),
             (L("sec A = 12/5 ?  TRUE  (H > B)"), 0.35, GREEN),
             (L("sin A ≤ 1, but tan A has no limit"), 0.62, GOLD)])


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "sin A ≤ 1, tan A असीमित क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("साइन ए कभी एक से ऊपर नहीं जाता। पर टैन ए हज़ार भी हो सकता है। एक ही त्रिभुज! क्यों?",
                    "sin A कभी 1 से ऊपर नहीं… पर tan A 1000 भी! एक ही त्रिभुज — क्यों?"),
        "ratios":  ("साइन ए यानी लंब बटा कर्ण। टैन ए यानी लंब बटा आधार।",
                    "sin A = लंब / कर्ण  ·  tan A = लंब / आधार"),
        "stretch": ("आधार वही रखिए, और ऊपर का शीर्ष खींचिए। पैंतालीस डिग्री पर लंब, आधार के बराबर।",
                    f"आधार वही, शीर्ष ऊपर खींचिए… 45° पर लंब = आधार → tan 45° = {T45:.0f}"),
        "tan":     ("और खींचिए। अब लंब आधार से बड़ा है, इसलिए टैन ए एक से ऊपर चला गया।",
                    f"लंब > आधार हो सकता है → tan A > 1  (tan 60° ≈ {T60:.2f})"),
        "race":    ("नब्बे डिग्री के पास लंब तेज़ी से बढ़ता है, आधार वही। टैन नवासी, लगभग सत्तावन!",
                    f"आधार वही, लंब बहुत बड़ा: tan 89° ≈ {T89:.1f}. कोई ऊपरी सीमा नहीं!"),
        "sin":     ("पर कर्ण भी बढ़ता है। कर्ण का वर्ग, लंब के वर्ग और आधार के वर्ग का योग। कर्ण हमेशा बड़ा।",
                    "कर्ण² = लंब² + आधार² → कर्ण > लंब → sin A < 1"),
        "creep":   ("इसलिए साइन ए बस एक की ओर सरकता है। उसके पार कभी नहीं जाता।",
                    f"sin 89° ≈ {S89:.4f} — 1 के पास, पर कभी ऊपर नहीं"),
        "math":    ("परीक्षा में सावधान। साइन थीटा बराबर चार बटा तीन? गलत। सेक ए बराबर बारह बटा पाँच? सही।",
                    "सावधान: sin θ = 4/3 → गलत,  sec A = 12/5 → सही"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""📐 WHY? (हिंदी) — sin A हमेशा ≤ 1, पर tan A कुछ भी हो सकता है — क्यों?

एक ही समकोण त्रिभुज: sin A = लंब/कर्ण, tan A = लंब/आधार।
आधार वही रखिए और ऊपर का शीर्ष खींचिए…
📈 लंब, आधार से बड़ा हो सकता है → tan 45° = {T45:.0f}, tan 60° ≈ {T60:.2f}, tan 89° ≈ {T89:.1f} — कोई सीमा नहीं!
🔒 लंब, कर्ण से कभी बड़ा नहीं (कर्ण² = लंब² + आधार²) → sin 89° ≈ {S89:.4f}, 1 से ऊपर कभी नहीं।

⚠️ NCERT सावधान (प्रश्नावली 8.1): sin θ = 4/3 ❌ · sec A = 12/5 ✅ · sec A = 4/5 ❌ (sec A = कर्ण/आधार ≥ 1)

त्रिकोणमिति का परिचय — कक्षा 10 गणित। 📘

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Maths #Trigonometry #BoardExam2027""",
}
