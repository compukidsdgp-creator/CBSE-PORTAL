"""WHY? — Why does a wire stretched to double its length have FOUR times the resistance?  (Class 10 Electricity)"""
import math
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Polygon
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY

TITLE = "Stretch a wire 2×: why is R 4×?"
TAGS = "Class 10 Science"
PLAN_RANK = 133
BEATS = [
    ("hook",   "Stretch a wire to double its length. Why does its resistance become four times, not two?",
               "Stretch a wire to DOUBLE its length. Why does R become 4 times, not 2?", 4.4),
    ("trap",   "Most say two R. But that needs extra copper, from nowhere.",
               "Most say 2R. WRONG! That needs EXTRA copper, from nowhere.", 4.0),
    ("thin",   "No copper is added. So as it gets longer, it must get thinner.",
               "No copper is added → as it gets LONGER, it must get THINNER.", 4.2),
    ("vol",    "Volume, length times area, stays the same. Length doubles, so area becomes half.",
               "Volume = length × area stays the same. Length × 2 → area ÷ 2.", 5.0),
    ("len",    "Now resistance. The path is twice as long, so resistance doubles.",
               "Path is TWICE as long → R × 2", 3.8),
    ("area",   "And the area is only half, so resistance doubles again.",
               "Only HALF the area → R × 2 again", 3.4),
    ("math",   "Two times two is four. The new resistance is four R.",
               "2 × 2 = 4 → new resistance = 4R", 4.2),
    ("exam",   "Exam shortcut. Stretch to n times the length, and resistance becomes n squared times.",
               "Exam shortcut: stretch to n times the length → R becomes n² times.", 5.2),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🔌 WHY? — Stretch a wire to double its length. Why does R become 4 times, not 2?

The trap: "length doubles, so R doubles" ❌
But no new copper is added — the wire also gets THINNER! 👀

📏 Length × 2 → R doubles
⭕ Volume stays the same, so area ÷ 2 → R doubles again
✅ New R = ρ(2L) ÷ (A/2) = 4 × ρL/A = 4R

⚡ Exam shortcut: stretch to n times the length → R becomes n² times (3 times → 9R)
(Same wire, same temperature — resistivity ρ does not change.)

Electricity — Class 10 Science. 📘

💾 Save it · 📤 Share with a friend who would say 2R

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Resistance #Electricity #Class10Science #Physics #CBSE #BoardExams"""

# ── the physics: everything on screen comes from "volume is constant" ──
L0, R0 = 2.3, 0.62                       # drawn length and radius of the original wire


def radius(n, r0=R0):
    """Radius after stretching to n times the length at constant volume (πr²L fixed)."""
    return r0 / math.sqrt(n)


def r_times(n):
    """R_new / R_old = (length ratio) / (area ratio)."""
    return n / (radius(n) / R0) ** 2


R2, R3 = round(r_times(2)), round(r_times(3))
assert (R2, R3) == (4, 9)

X0, Y1, Y2, XC = -3.05, 1.45, -0.75, 2.62      # left end, the two rows, column of cut faces
LIGHT, DARK = np.array([1.0, 0.74, 0.52]), np.array([0.42, 0.17, 0.07])


def wire(dax, x0, y0, L, r, a, face="#ffc79a", wrong=False):
    """A shaded copper cylinder lying along x, with its cut face at the right end."""
    if a <= 0.01:
        return
    e = 0.30 * r                                # how round the ends look
    n = 44
    ys = np.linspace(-r, r, n + 1)
    for j in range(n):
        u0, u1 = ys[j] / r, ys[j + 1] / r
        b0, b1 = e * math.sqrt(max(0, 1 - u0 * u0)), e * math.sqrt(max(0, 1 - u1 * u1))
        k = math.exp(-(((u0 + u1) / 2 - 0.38) / 0.52) ** 2)
        col = DARK + (LIGHT - DARK) * k
        if wrong:
            col = 0.45 * col + 0.25
        dax.add_patch(Polygon([[x0 - b0, y0 + ys[j]], [x0 + L, y0 + ys[j]], [x0 + L, y0 + ys[j + 1]], [x0 - b1, y0 + ys[j + 1]]],
                              closed=True, facecolor=tuple(col), edgecolor=tuple(col), lw=0.8, alpha=a, zorder=4))
    dax.add_patch(Ellipse((x0 + L, y0), 2 * e, 2 * r, facecolor="#b9aaa4" if wrong else face, edgecolor="#7a3517", lw=1.5,
                          alpha=a, zorder=5))


def label(dax, x, y, s, size, col, a, **kw):
    if a > 0.01:
        outline(dax.text(x, y, s, ha=kw.get("ha", "center"), va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=9))


def ruler(dax, x0, L, y, s, a, col=CYAN):
    """Length arrow under a wire."""
    if a <= 0.01:
        return
    dax.add_patch(FancyArrowPatch((x0, y), (x0 + L, y), arrowstyle="<|-|>", mutation_scale=20, lw=3, color=col, alpha=a,
                                  shrinkA=0, shrinkB=0, zorder=6))
    label(dax, x0 + L / 2, y - 0.31, s, 28, col, a)


def cut_face(dax, y, r, s, a, size, glow=0.0):
    """The wire's cross-section, seen from the end (same scale as the wire)."""
    if a <= 0.01:
        return
    dax.add_patch(Circle((XC, y), r, facecolor="#c96f3a", edgecolor=PINK, lw=3 + 3 * glow, alpha=a, zorder=5))
    label(dax, XC, y, s, size, WHITE, a)


def electrons(dax, x0, y0, L, r, a, t, v, n=9):
    for k in range(n):
        if a <= 0.01:
            return
        f = (k / n + v * t / L) % 1.0
        fade = min(1, f / 0.06, (1 - f) / 0.06)
        y = y0 + 0.62 * r * math.sin(2.4 * k + 0.6)
        dax.add_patch(Circle((x0 + 0.06 + (L - 0.36) * f, y), 0.075, facecolor=CYAN, edgecolor="#04324a", lw=1.2,
                             alpha=a * max(0, fade), zorder=7))


def pull(dax, x0, x1, y, a):
    if a <= 0.01:
        return
    for x, d in ((x0 - 0.32, -1), (x1 + 0.25, 1)):
        dax.add_patch(FancyArrowPatch((x, y), (x + 0.55 * d, y), arrowstyle="-|>", mutation_scale=30, lw=6, color=GREEN,
                                      alpha=a, shrinkA=0, shrinkB=0, zorder=8))


def draw(c):
    dax = c.area(0.0, 0.0, 7.0)
    t = c.t
    ex = ease(c.phase("exam", 0.0, 0.18))
    a = ease(c.phase("hook", 0.0, 0.12)) * (1 - ex)

    # ── hook: one wire being pulled to double length, centred ──
    ho = a * (1 - ease(c.phase("trap", 0.0, 0.12)))
    if ho > 0.01:
        n = lerp(1, 2, ease(c.phase("hook", 0.18, 0.60)))
        Lh = L0 * n
        x0 = -Lh / 2
        wire(dax, x0, 0.75, Lh, radius(n), ho)
        pull(dax, x0, x0 + Lh, 0.75, ho)
        qa = ease(c.phase("hook", 0.55, 0.72))
        label(dax, 0, 2.05, "L  →  2L", 40, CYAN, ho * ease(c.phase("hook", 0.22, 0.4)))
        label(dax, 0, -0.95, f"R  →  {R2}R  ?", 58, GOLD, ho * qa)

    # ── the comparison: original on top, stretched below ──
    cmp_ = ease(c.phase("trap", 0.08, 0.25)) * (1 - ex)
    if cmp_ > 0.01:
        tl = ease(c.phase("thin", 0.0, 0.18))                        # wrong wire leaves, the real one arrives
        wrong = cmp_ * ease(c.phase("trap", 0.2, 0.4)) * (1 - tl)
        real = cmp_ * ease(c.phase("thin", 0.14, 0.28))
        n = lerp(1, 2, ease(c.phase("thin", 0.30, 0.85)))
        glow_l, glow_a = ease(c.phase("len", 0.0, 0.3)), ease(c.phase("area", 0.0, 0.3))
        faces = ease(c.phase("vol", 0.0, 0.2))
        el = ease(c.phase("len", 0.0, 0.25)) * cmp_

        wire(dax, X0, Y1, L0, R0, cmp_)
        ruler(dax, X0, L0, Y1 - 0.92, "L", cmp_)
        label(dax, 0.95, Y1, "R", 46, GOLD, cmp_)
        # wrong picture: longer but just as thick
        wire(dax, X0, Y2, 2 * L0, R0, wrong, wrong=True)
        if wrong > 0.01:
            dax.add_patch(Polygon([[X0 + L0, Y2 - R0 - 0.1], [X0 + 2 * L0 + 0.28, Y2 - R0 - 0.1], [X0 + 2 * L0 + 0.28, Y2 + R0 + 0.1],
                                   [X0 + L0, Y2 + R0 + 0.1]], closed=True, fill=False, edgecolor=PINK, lw=3.5,
                                  ls=(0, (5, 4)), alpha=wrong * ease(c.phase("trap", 0.5, 0.65)), zorder=8))
            label(dax, X0 + 1.5 * L0 + 0.1, Y2 - 1.08, "extra copper?", 28, PINK, wrong * ease(c.phase("trap", 0.5, 0.65)))
            label(dax, XC, Y2, "2R", 46, LTGREY, wrong)
            xa = wrong * ease(c.phase("trap", 0.35, 0.5))
            dax.plot([XC - 0.5, XC + 0.5], [Y2 - 0.32, Y2 + 0.32], color=PINK, lw=6, alpha=xa, zorder=10,
                     solid_capstyle="round")
            label(dax, XC, Y2 - 1.08, "wrong", 28, PINK, xa)
        # the real stretched wire
        wire(dax, X0, Y2, L0 * n, radius(n), real)
        mv = real * (1 - ease(c.phase("thin", 0.85, 1.0)))
        pull(dax, 99, X0 + L0 * n, Y2, mv)
        done = real * ease(c.phase("thin", 0.80, 0.95))
        ruler(dax, X0, 2 * L0, Y2 - 0.75, "2L", done, col=CYAN if glow_l < 0.5 or glow_a > 0.5 else GOLD)
        cut_face(dax, Y1, R0, "A", faces * cmp_, 32, glow_a)
        cut_face(dax, Y2, radius(2), "A/2", faces * cmp_ * ease(c.phase("vol", 0.5, 0.7)), 25, glow_a)
        label(dax, XC, Y1 + 0.93, "cut face", 20, PINK, faces * cmp_)
        label(dax, XC, Y2 - 1.0, f"{R2}R", 46, GOLD, cmp_ * ease(c.phase("math", 0.45, 0.6)))
        # same battery: field halves when length doubles, so the same electrons drift at half the speed
        electrons(dax, X0, Y1, L0, R0, el, t, 0.9)
        electrons(dax, X0, Y2, 2 * L0, radius(2), el, t, 0.45)

    # ── working under the picture, before the final equation ──
    va = ease(c.phase("vol", 0.05, 0.25)) * (1 - ease(c.phase("len", 0.0, 0.15)))
    if va > 0.01:
        c.text(0.5, 0.350, "Volume:  L × A", size=38, color=WHITE, alpha=va)
        c.text(0.5, 0.292, "=  2L × A/2", size=42, color=GOLD, alpha=va * ease(c.phase("vol", 0.55, 0.75)))
    mo = 1 - ease(c.phase("math", 0.0, 0.1))
    c.text(0.5, 0.350, "L × 2   →   R × 2", size=38, color=CYAN, alpha=mo * ease(c.phase("len", 0.35, 0.6)))
    c.text(0.5, 0.292, "A ÷ 2   →   R × 2", size=38, color=PINK, alpha=mo * ease(c.phase("area", 0.25, 0.55)))
    if c.at("math") and not c.at("exam"):
        c.steps([(r"$R_{new} = \rho\,\dfrac{2L}{A/2} = 4\,\rho\,\dfrac{L}{A}$", 0.10, WHITE),
                 (r"$R_{new} = 4R$", 0.45, GOLD)], ys=(0.345, 0.262))

    # ── exam shortcut: 1×, 2×, 3× — radii computed at constant volume ──
    if ex > 0.01:
        u = 1.5
        for k, (m, y) in enumerate(((1, 1.90), (2, 0.45), (3, -0.85))):
            ka = ex * ease(c.phase("exam", 0.08 + 0.16 * k, 0.26 + 0.16 * k))
            wire(dax, X0, y, u * m, radius(m, 0.5), ka)
            label(dax, X0 + u * m / 2, y - radius(m, 0.5) - 0.30, "L" if m == 1 else f"{m}L", 26, CYAN, ka)
            label(dax, 2.65, y, "R" if m == 1 else f"{round(r_times(m))}R", 44, GOLD, ka)
        pa = ease(c.phase("exam", 0.50, 0.65))
        if pa > 0.01:
            c.pill(0.5, 0.318, 0.86, 0.066, GOLD, alpha=pa, dark="#2a2000")
            c.text(0.5, 0.318, r"$L \times n$   →   $R \times n^{2}$", size=42, color=GOLD, alpha=pa, max_w=0.8)


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "तार 2 गुना खींचा, R 4 गुना क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("तार को खींचकर लंबाई दोगुनी कर दी। तो प्रतिरोध दोगुना नहीं, चार गुना क्यों हो जाता है?",
                   "तार खींचकर लंबाई दोगुनी की। R दोगुना नहीं, 4 गुना क्यों?"),
        "trap":   ("ज़्यादातर लोग कहेंगे, दो आर। गलत! उसके लिए तो और ताँबा चाहिए।",
                   "ज़्यादातर कहेंगे 2R. गलत! उसके लिए तो और ताँबा चाहिए।"),
        "thin":   ("ताँबा तो उतना ही है। इसलिए तार जितना लंबा होगा, उतना पतला भी होता जाएगा।",
                   "ताँबा उतना ही है → तार लंबा होगा, तो पतला भी होगा।"),
        "vol":    ("आयतन यानी लंबाई गुणा क्षेत्रफल, वही रहता है। लंबाई दोगुनी हुई, तो अनुप्रस्थ काट का क्षेत्रफल आधा।",
                   "आयतन = लंबाई × क्षेत्रफल, वही रहता है। लंबाई × 2 → क्षेत्रफल ÷ 2"),
        "len":    ("अब प्रतिरोध देखिए। रास्ता दोगुना लंबा है, तो प्रतिरोध दोगुना।",
                   "रास्ता दोगुना लंबा → प्रतिरोध × 2"),
        "area":   ("और क्षेत्रफल आधा रह गया, तो प्रतिरोध एक बार फिर दोगुना।",
                   "क्षेत्रफल आधा → प्रतिरोध फिर से × 2"),
        "math":   ("दो गुणा दो, यानी चार। नया प्रतिरोध हुआ चार आर।",
                   "2 × 2 = 4 → नया प्रतिरोध = 4R"),
        "exam":   ("परीक्षा के लिए याद रखिए। लंबाई खींचकर एन गुना करें, तो प्रतिरोध एन स्क्वेयर्ड गुना हो जाता है।",
                   "परीक्षा के लिए: खींचकर लंबाई n गुना → प्रतिरोध n² गुना"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🔌 WHY? (हिंदी) — तार को खींचकर लंबाई दोगुनी की, तो R दोगुना नहीं, 4 गुना क्यों?

आम गलती: "लंबाई दोगुनी, तो R भी दोगुना" ❌
पर ताँबा तो उतना ही है — तार पतला भी हो जाता है! 👀

📏 लंबाई × 2 → R दोगुना
⭕ आयतन वही रहता है, इसलिए अनुप्रस्थ काट का क्षेत्रफल ÷ 2 → R फिर से दोगुना
✅ नया R = ρ(2L) ÷ (A/2) = 4 × ρL/A = 4R

⚡ परीक्षा के लिए: खींचकर लंबाई n गुना → R n² गुना (3 गुना → 9R)
(वही तार, वही ताप — प्रतिरोधकता ρ नहीं बदलती।)

विद्युत — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 उस दोस्त को भेजें जो 2R कहेगा

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Resistance #Electricity #Class10Science #CBSE #BoardExams""",
}
