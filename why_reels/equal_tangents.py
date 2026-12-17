"""WHY? — Why are the two tangents from an external point equal?  (Class 10 Maths, Circles — NCERT Theorem 10.2)"""
import math
import numpy as np
from matplotlib.patches import Polygon, Circle
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE

TITLE = "Why are TWO TANGENTS from a point EQUAL?"
TAGS = "Class 10 Maths"
PLAN_RANK = 134
BEATS = [
    ("hook",   "Two tangents from one point. Why are they always equal?",
               "Two tangents from one point. Why are they ALWAYS equal?", 3.4),
    ("radii",  "Join the centre to both touching points. These radii are equal.",
               "Join the centre O to A and B. Both are radii, so OA = OB.", 4.2),
    ("right",  "A radius always meets its tangent at ninety degrees.",
               "Radius ⊥ tangent at the touching point → 90° at A and at B.", 4.2),
    ("shared", "Now join O to P. Both triangles share this hypotenuse.",
               "Join OP. Both triangles share it, and it is the hypotenuse.", 4.2),
    ("fold",   "Right angle, hypotenuse, side. The triangles are congruent. Fold one over. It fits exactly!",
               "RHS → the triangles are congruent. Fold one over: it fits EXACTLY!", 5.4),
    ("move",   "Move P anywhere outside the circle. Both lengths change, but they always stay equal.",
               "Move P anywhere outside: both lengths change, but stay EQUAL.", 5.2),
    ("math",   "So P A equals P B. Every time.",
               "So PA = PB, every time.", 3.0),
    ("exam",   "Board favourite. For a quadrilateral around a circle, equal tangents prove this.",
               "Board favourite: for a quadrilateral around a circle, AB + CD = AD + BC", 5.6),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """⭕ WHY? — Why are the two tangents from an external point ALWAYS equal?

Join the centre O to A, B and P… and two right triangles appear:
✅ ∠OAP = ∠OBP = 90° (radius ⊥ tangent)
✅ OP = OP (common hypotenuse)
✅ OA = OB (radii)
→ △OAP ≅ △OBP (RHS) → PA = PB ✨ Fold one over, it fits exactly!

📝 Board favourite: a quadrilateral ABCD drawn around a circle → AB + CD = AD + BC. Just use equal tangents at all four corners.

Circles — Class 10 Maths. 📘

💾 Save it · 📤 Share with your maths group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Circles #Tangents #Class10Maths #VisualMaths #BoardExam2027 #CBSE"""

RAD = 3.0                                              # radius 3, OP = 5 → tangents 4 (3-4-5 triangle)


def rot(p, phi):
    return np.array([p[0] * math.cos(phi) - p[1] * math.sin(phi), p[0] * math.sin(phi) + p[1] * math.cos(phi)])


def place(c):
    """(OP, direction of P): still at (5, 0°), swings around during 'move' and comes back."""
    m = c.phase("move", 0.10, 0.95)
    return 5.0 + 0.8 * math.sin(2 * math.pi * m), math.radians(14) * math.sin(4 * math.pi * m)


def corner(dax, v, p, q, a, s=0.36):
    """Right-angle mark at v between the directions of p and q."""
    u = (p - v) / np.linalg.norm(p - v) * s
    w = (q - v) / np.linalg.norm(q - v) * s
    pts = np.array([v + u, v + u + w, v + w])
    dax.plot(pts[:, 0], pts[:, 1], color=WHITE, lw=3, alpha=a, zorder=7)


def hindi(c):
    """Hindi render? matplotlib can't shape Devanagari, so the drawing then shows symbols only, no English words."""
    return any("\u0900" <= ch <= "\u097f" for ch in c.beats[0]["cap"])


def seg(dax, p, q, color, lw, a=1.0, z=5, **k):
    dax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, alpha=a, zorder=z, solid_capstyle="round", **k)


def tag(dax, p, s, color, a, size=32):
    outline(dax.text(p[0], p[1], s, color=color, fontsize=size, fontweight="bold", ha="center", va="center",
                     alpha=a, zorder=10))


def main_scene(c, dax, al):
    d, phi = place(c)
    tx, ty = RAD * RAD / d, RAD * math.sqrt(d * d - RAD * RAD) / d
    O, P = np.zeros(2), rot((d, 0), phi)
    A, B = rot((tx, ty), phi), rot((tx, -ty), phi)

    ca = ease(c.phase("hook", 0.0, 0.25))
    t = np.linspace(0, 2 * math.pi * ca, 220)
    dax.plot(RAD * np.cos(t), RAD * np.sin(t), color=CYAN, lw=4, alpha=al, zorder=2)
    ha = ease(c.phase("hook", 0.15, 0.6))
    for T, name in ((A, "A"), (B, "B")):
        E = P + (T - P) * 1.30                           # the tangent runs on past the touching point
        seg(dax, P, P + (E - P) * ha, GOLD, 2.5, 0.55 * al, 4)
        seg(dax, P, P + (T - P) * min(1, ha * 1.3), GOLD, 6, al, 6)
        la = ease(c.phase("hook", 0.5, 0.75)) * al
        dax.add_patch(Circle(T, 0.13, color=WHITE, alpha=la, zorder=8))
        tag(dax, T * 1.20 + rot((0.12, 0), phi), name, WHITE, la)
    dax.add_patch(Circle(P, 0.15, color=GOLD, alpha=ha * al, zorder=8))
    tag(dax, P + rot((0.5, 0), phi), "P", GOLD, ha * al, 36)

    ra = ease(c.phase("radii", 0.1, 0.5))
    if ra > 0:
        dax.add_patch(Circle(O, 0.13, color=WHITE, alpha=al * ra, zorder=8))
        tag(dax, (-0.48, 0), "O", WHITE, al * ra)
        for T in (A, B):
            seg(dax, O, T * ra, GREEN, 6, al, 6)
    rr = ease(c.phase("right", 0.25, 0.6)) * al
    if rr > 0:
        for T, s in ((A, 1), (B, -1)):
            corner(dax, T, O, P, rr)
            n = (-T / np.linalg.norm(T) + (P - T) / np.linalg.norm(P - T))
            tag(dax, T + n / np.linalg.norm(n) * 1.02, "90°", WHITE, rr * (1 - ease(c.phase("shared", 0.0, 0.2))), 24)
    sa = ease(c.phase("shared", 0.1, 0.5))
    if sa > 0:
        seg(dax, O, P * sa, PURPLE, 6, al, 6)
        fa = ease(c.phase("shared", 0.5, 0.85)) * al
        dax.add_patch(Polygon([O, A, P], closed=True, facecolor=GOLD, edgecolor="none", alpha=0.22 * fa, zorder=3))
        dax.add_patch(Polygon([O, B, P], closed=True, facecolor=PINK, edgecolor="none", alpha=0.30 * fa, zorder=3))

    # the lower triangle folds over OP and lands on the upper one
    f = ease(c.phase("fold", 0.42, 0.80))
    if f > 0 and not c.at("math"):
        k = math.cos(math.pi * f)                         # height of B seen from above while it turns over
        near = 1 + 0.14 * math.sin(math.pi * f)           # a little bigger while it is lifted towards us
        out = (1 - ease(c.phase("move", 0.0, 0.10))) * al
        F = np.array([tx, -ty * k * near])
        dax.add_patch(Polygon([O, F, P], closed=True, facecolor=PINK, edgecolor=WHITE, lw=3, alpha=0.62 * out, zorder=7))
        ok = ease(c.phase("fold", 0.82, 0.92)) * out
        if ok > 0:
            tag(dax, (A + P) / 2 + np.array([0.75, 0.75]), "✓" if hindi(c) else "exact fit!", PINK, ok, 44 if hindi(c) else 28)
    return d


def quad_scene(c, dax, al):
    """Quadrilateral ABCD around a circle: equal tangents share a colour."""
    r = 2.15
    o = np.array([1.5, -0.05])
    angs = [math.radians(x) for x in (75, -5, -95, -190)]   # touching points on AB, BC, CD, DA
    tp = [o + r * np.array([math.cos(x), math.sin(x)]) for x in angs]
    cols = {"A": GOLD, "B": PINK, "C": GREEN, "D": PURPLE}
    ca = ease(c.phase("exam", 0.0, 0.2)) * al
    dax.add_patch(Circle(o, r, facecolor="none", edgecolor=CYAN, lw=4, alpha=ca, zorder=3))
    for i, (name, i0, i1) in enumerate((("A", 3, 0), ("B", 0, 1), ("C", 1, 2), ("D", 2, 3))):
        a0, a1 = angs[i0], angs[i1]
        if name == "A":
            a0 += 2 * math.pi
        mid, half = (a0 + a1) / 2, abs(a0 - a1) / 2
        u = np.array([math.cos(mid), math.sin(mid)])
        V = o + u * r / math.cos(half)
        g = ease(c.phase("exam", 0.12 + 0.11 * i, 0.30 + 0.11 * i))
        for T in (tp[i0], tp[i1]) if g > 0.08 else ():
            seg(dax, V, V + (T - V) * g, cols[name], 8, ca, 5)
        tag(dax, V + u * 0.45, name, cols[name], ca * g, 34)
    for T in tp:
        dax.add_patch(Circle(T, 0.12, color=WHITE, alpha=ca, zorder=8))


def draw(c):
    dax = c.area(1.5, -0.05, 10.4)
    q = ease(c.phase("exam", 0.0, 0.12)) * (1 - ease(c.phase("end", 0.0, 0.15)))
    d = 5.0
    if q < 1:
        d = main_scene(c, dax, 1 - q)
    if q > 0:
        quad_scene(c, dax, q)

    # checklist R-H-S, one line per beat
    if not c.at("move"):
        for beat, y, s, col in (("radii", 0.352, "OA = OB   (radii)", GREEN),
                                ("right", 0.300, "∠OAP = ∠OBP = 90°   (radius ⊥ tangent)", WHITE),
                                ("shared", 0.248, "OP = OP   (common hypotenuse)", PURPLE)):
            a = ease(c.phase(beat, 0.45, 0.7))
            if a > 0:
                c.text(0.5, y, s.split("   ")[0] if hindi(c) else s, size=34, color=col, alpha=a, max_w=0.9)
    elif not c.at("math"):
        ra = ease(c.phase("move", 0.0, 0.12))
        L = math.sqrt(d * d - RAD * RAD)
        c.text(0.5, 0.345, f"PA = {L:.1f} cm      PB = {L:.1f} cm", size=40, color=GOLD, alpha=ra, max_w=0.9)
        c.text(0.5, 0.290, f"OA = OB = {RAD:.0f} cm,  OP = {d:.1f} cm", size=28, color=WHITE, alpha=ra)
    elif c.at("exam") and not c.at("end"):
        c.steps([("" if hindi(c) else "same colour = equal tangents", 0.25, WHITE),
                 ("AB + CD = AD + BC", 0.62, GOLD)], ys=(0.352, 0.290), beat="exam")
    else:
        c.steps([("△OAP ≅ △OBP   (RHS)", 0.0, WHITE),
                 ("PA = PB", 0.3, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "दो स्पर्श रेखाएँ बराबर क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("एक बिंदु से वृत्त पर दो स्पर्श रेखाएँ। ये हमेशा बराबर क्यों होती हैं?",
                   "एक बिंदु से दो स्पर्श रेखाएँ। हमेशा बराबर क्यों?"),
        "radii":  ("केंद्र को दोनों स्पर्श बिंदुओं से मिलाइए। दोनों त्रिज्याएँ बराबर हैं।",
                   "केंद्र O को A और B से मिलाइए। दोनों त्रिज्याएँ: OA = OB"),
        "right":  ("स्पर्श बिंदु पर त्रिज्या, स्पर्श रेखा पर हमेशा लंब होती है।",
                   "त्रिज्या ⊥ स्पर्श रेखा → A और B दोनों पर 90°"),
        "shared": ("अब ओ को पी से मिलाइए। यह दोनों त्रिभुजों का एक ही कर्ण है।",
                   "अब OP मिलाइए। यह दोनों त्रिभुजों का उभयनिष्ठ कर्ण है।"),
        "fold":   ("समकोण, कर्ण, भुजा। दोनों त्रिभुज सर्वांगसम हैं। एक को मोड़िए, दूसरे पर ठीक बैठ गया!",
                   "RHS → दोनों त्रिभुज सर्वांगसम। एक को मोड़िए, ठीक दूसरे पर!"),
        "move":   ("पी को वृत्त के बाहर कहीं भी ले जाइए। लंबाइयाँ बदलती हैं, पर बराबर ही रहती हैं।",
                   "P को बाहर कहीं भी ले जाइए: लंबाइयाँ बदलेंगी, पर बराबर रहेंगी।"),
        "math":   ("इसलिए पी ए बराबर पी बी। हर बार।",
                   "इसलिए PA = PB, हर बार।"),
        "exam":   ("बोर्ड का पसंदीदा सवाल। वृत्त के परिगत चतुर्भुज में, बराबर स्पर्श रेखाओं से यह सिद्ध कीजिए।",
                   "बोर्ड का पसंदीदा सवाल: परिगत चतुर्भुज में AB + CD = AD + BC"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⭕ WHY? (हिंदी) — बाह्य बिंदु से खींची गई दो स्पर्श रेखाएँ हमेशा बराबर क्यों होती हैं?

केंद्र O को A, B और P से मिलाइए… दो समकोण त्रिभुज बन जाते हैं:
✅ ∠OAP = ∠OBP = 90° (त्रिज्या ⊥ स्पर्श रेखा)
✅ OP = OP (उभयनिष्ठ कर्ण)
✅ OA = OB (त्रिज्याएँ)
→ △OAP ≅ △OBP (RHS) → PA = PB ✨ एक को मोड़िए, दूसरे पर ठीक बैठ जाता है!

📝 बोर्ड का पसंदीदा सवाल: वृत्त के परिगत चतुर्भुज ABCD में AB + CD = AD + BC. बस चारों शीर्षों से बराबर स्पर्श रेखाएँ लगाइए।

वृत्त — कक्षा 10 गणित। 📘

💾 सेव करें · 📤 अपने मैथ्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Maths #Circles #Tangents #BoardExam2027""",
}
