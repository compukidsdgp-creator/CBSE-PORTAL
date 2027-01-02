"""WHY? — Why does dry HCl gas NOT change the colour of dry blue litmus?  (Class 10 Acids, Bases and Salts)"""
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why doesn't DRY HCl gas change DRY litmus?"
TAGS = "Class 10 Science"
PLAN_RANK = 34
BEATS = [
    ("hook",  "Acids turn blue litmus red. Why does dry H C L gas leave dry litmus blue?",
              "Acids turn blue litmus RED… why does DRY HCl gas leave DRY litmus BLUE?", 4.6),
    ("test",  "Hang a dry blue litmus strip in a jar of dry H C L gas.",
              "Hang a DRY blue litmus strip in a jar of DRY HCl gas.", 3.8),
    ("dry",   "It stays blue. Each H C L molecule keeps its hydrogen.",
              "It stays BLUE. Each HCl molecule keeps its hydrogen.", 4.4),
    ("wet",   "Now a wet blue strip. It turns red at once!",
              "Now a WET blue strip… it turns RED at once!", 3.6),
    ("water", "Water pulls H C L apart. The H plus joins water, forming hydronium ions.",
              "Water pulls HCl apart: H⁺ joins water → H₃O⁺ (hydronium) + Cl⁻", 5.6),
    ("ions",  "H plus ions make an acid act like one. Dry gas has none.",
              "H⁺ ions make an acid ACT like one. Dry gas has NONE.", 4.2),
    ("math",  "No water, no hydrogen ions, no colour change.",
              "No water → no H⁺ ions → no colour change.", 3.4),
    ("exam",  "Board tip: acids act as acids only in water. H plus never exists alone.",
              "Board tip: acids act as acids only in WATER. H⁺ never exists alone.", 4.6),
    ("end",   "Follow C B S E Mock for more why videos.",
              "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🧪 WHY? — Why does DRY HCl gas NOT change the colour of DRY blue litmus?

NCERT activity: make HCl gas (common salt + conc. H₂SO₄) and test it with dry and wet blue litmus.
🟦 Dry litmus → stays blue ❌   🟥 Wet litmus → turns red ✅

💧 Water pulls HCl apart: HCl + H₂O → H₃O⁺ + Cl⁻
An acid acts as an acid only through its H⁺ ions — and they form only in water.
H⁺ never exists alone → always H⁺(aq) or H₃O⁺ (hydronium ion).

Acids, Bases and Salts — Class 10 Science. 📘 Assertion–reason favourite!

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #AcidsBasesSalts #Litmus #Class10Science #Chemistry #CBSE #BoardExams"""

BLUE, RED, CL_COL, O_COL = "#3b7bff", "#ff4d4d", GREEN, "#ff6b5a"
rng = np.random.default_rng(34)
GAS = rng.uniform([-2.4, -0.15], [2.4, 1.6], (16, 2))         # HCl molecules in the jar
ANG = rng.uniform(0, 2 * np.pi, 16)
DRY_X, WET_X = -1.35, 1.35


def hcl(dax, x, y, ang, a, s=1.0, z=4):
    """H–Cl molecule: big green Cl, small white H bonded to it."""
    hx, hy = x + 0.34 * s * np.cos(ang), y + 0.34 * s * np.sin(ang)
    dax.plot([x, hx], [y, hy], color=LTGREY, lw=3 * s, alpha=a, zorder=z)
    dax.add_patch(Circle((x, y), 0.22 * s, facecolor=CL_COL, edgecolor=NAVY, lw=1.5, alpha=a, zorder=z + 1))
    dax.add_patch(Circle((hx, hy), 0.13 * s, facecolor=WHITE, edgecolor=NAVY, lw=1.5, alpha=a, zorder=z + 1))


def strip(dax, x, col, a, wet=0.0, top=1.95, bot=-0.35, w=0.62):
    dax.plot([x, x], [2.25, top], color=LTGREY, lw=2, alpha=a, zorder=6)
    dax.add_patch(FancyBboxPatch((x - w / 2, bot), w, top - bot, boxstyle="round,pad=0,rounding_size=0.08",
                                 facecolor=col, edgecolor=WHITE, lw=2, alpha=a, zorder=7))
    if wet > 0:
        for k, (dx, dy) in enumerate([(-0.12, 1.5), (0.15, 1.0), (-0.1, 0.45), (0.12, -0.05), (0.0, 0.7)]):
            dax.add_patch(Circle((x + dx, dy), 0.07, color=CYAN, alpha=a * wet, zorder=8))
        dax.add_patch(Circle((x + 0.05, bot - 0.14), 0.06, color=CYAN, alpha=a * wet, zorder=8))


def mix(c1, c2, f):
    f = max(0.0, min(1.0, f))
    a = np.array([int(c1[i:i + 2], 16) for i in (1, 3, 5)])
    b = np.array([int(c2[i:i + 2], 16) for i in (1, 3, 5)])
    r = (a + (b - a) * f).astype(int)
    return "#%02x%02x%02x" % tuple(r)


def label(dax, x, y, s, col, a, size=22):
    if a > 0.01:
        outline(dax.text(x, y, s, ha="center", va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=10))


def draw(c):
    dax = c.area(0.0, 0.0, 7.0)
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.35))
    wa = ease(c.phase("water", 0.0, 0.15))                 # molecule close-up
    ia = ease(c.phase("ions", 0.0, 0.15))                  # two surfaces side by side
    ma = ease(c.phase("math", 0.0, 0.25))
    jar = a0 * (1 - wa)
    # ── scene 1: the jar with two litmus strips ──
    if jar > 0.01:
        dax.add_patch(FancyBboxPatch((-3.0, -1.5), 6.0, 3.75, boxstyle="round,pad=0,rounding_size=0.25",
                                     facecolor="#12304a", edgecolor=LTGREY, lw=3, alpha=jar * 0.55, zorder=2))
        for k, (gx, gy) in enumerate(GAS):
            x = gx + 0.15 * np.sin(t * 0.9 + k * 1.3)
            y = gy + 0.15 * np.cos(t * 0.7 + k * 2.1)
            hcl(dax, x, y, ANG[k] + 0.6 * t, jar * ease(c.phase("hook", 0.15, 0.5)) * 0.9, s=0.8)
        label(dax, 0, -1.2, "dry HCl gas", LTGREY, jar * ease(c.phase("hook", 0.3, 0.6)), 20)
        sa = ease(c.phase("test", 0.1, 0.45))
        if sa > 0:
            strip(dax, DRY_X, BLUE, jar * sa)
            label(dax, DRY_X, -0.75, "DRY", WHITE, jar * sa, 22)
        wv = ease(c.phase("wet", 0.0, 0.3))
        if wv > 0:
            red = ease(c.phase("wet", 0.35, 0.75))
            strip(dax, WET_X, mix(BLUE, RED, red), jar * wv, wet=1.0)
            label(dax, WET_X, -0.75, "WET", CYAN, jar * wv, 22)
        da = ease(c.phase("dry", 0.15, 0.4)) * (1 - ease(c.phase("wet", 0.0, 0.15)))
        label(dax, 0, -2.2, "dry strip stays BLUE — no change", BLUE, jar * da, 21)
        ra = ease(c.phase("wet", 0.55, 0.8))
        label(dax, 0, -2.2, "wet strip turns RED!", RED, jar * ra, 23)
    # ── scene 2: water pulls HCl apart ──
    w2 = wa * (1 - ia)
    if w2 > 0.01:
        f = ease(c.phase("water", 0.25, 0.7))              # H travels from Cl to O
        clx, cly = -1.5, 0.3
        ox, oy = 1.4, 0.3
        RH, RO, RC, BL = 0.3, 0.55, 0.65, 0.85
        # water molecule: O with two H
        for ang in (np.radians(-50), np.radians(-130)):
            hx, hy = ox + BL * np.cos(ang), oy + BL * np.sin(ang)
            dax.plot([ox, hx], [oy, hy], color=LTGREY, lw=6, alpha=w2, zorder=5)
            dax.add_patch(Circle((hx, hy), RH, facecolor=WHITE, edgecolor=NAVY, lw=2, alpha=w2, zorder=6))
            dax.text(hx, hy, "H", ha="center", va="center", fontsize=18, color=NAVY, fontweight="bold", alpha=w2, zorder=7)
        dax.add_patch(Circle((ox, oy), RO, facecolor=O_COL, edgecolor=NAVY, lw=2, alpha=w2, zorder=6))
        dax.text(ox, oy, "O", ha="center", va="center", fontsize=24, color=NAVY, fontweight="bold", alpha=w2, zorder=7)
        # chlorine drifts away as Cl⁻
        clx_now = lerp(clx, clx - 0.4, f)
        start = np.array([clx + 1.0, cly])
        end = np.array([ox, oy + BL])
        hp = start + (end - start) * f + np.array([0, 0.7 * np.sin(np.pi * f)])
        if f < 0.5:
            dax.plot([clx_now, hp[0]], [cly, hp[1]], color=LTGREY, lw=6, alpha=w2 * (1 - 2 * f), zorder=5)
        else:
            dax.plot([ox, hp[0]], [oy, hp[1]], color=LTGREY, lw=6, alpha=w2 * (2 * f - 1), zorder=5)
        dax.add_patch(Circle((clx_now, cly), RC, facecolor=CL_COL, edgecolor=NAVY, lw=2, alpha=w2, zorder=6))
        dax.text(clx_now, cly, "Cl", ha="center", va="center", fontsize=26, color=NAVY, fontweight="bold", alpha=w2, zorder=7)
        dax.add_patch(Circle(tuple(hp), RH, facecolor=GOLD, edgecolor=NAVY, lw=2, alpha=w2, zorder=7))
        dax.text(hp[0], hp[1], "H", ha="center", va="center", fontsize=18, color=NAVY, fontweight="bold", alpha=w2, zorder=8)
        b4 = 1 - ease(c.phase("water", 0.25, 0.4))
        label(dax, clx + 0.5, -1.2, "HCl", CL_COL, w2 * b4, 28)
        label(dax, ox, -1.2, "H₂O", CYAN, w2 * b4, 28)
        af = ease(c.phase("water", 0.65, 0.85))
        label(dax, clx_now, -1.2, "Cl⁻", CL_COL, w2 * af, 30)
        label(dax, ox, -1.2, "H₃O⁺", GOLD, w2 * af, 30)
        label(dax, clx_now + 0.75, cly + 0.65, "−", WHITE, w2 * af, 30)
        label(dax, ox + 0.85, oy + 0.75, "+", WHITE, w2 * af, 30)
        label(dax, 0, 2.15, "in water…", CYAN, w2 * ease(c.phase("water", 0.05, 0.25)), 26)
        label(dax, 0, -2.1, "HCl + H₂O → H₃O⁺ + Cl⁻", WHITE, w2 * ease(c.phase("water", 0.75, 0.95)), 28)
    # ── scene 3: dry surface vs wet surface ──
    s3 = ia * (1 - ma)
    if s3 > 0.01:
        for x0, col, name, ncol in ((-3.2, BLUE, "DRY strip", WHITE), (0.2, RED, "WET strip", CYAN)):
            dax.add_patch(FancyBboxPatch((x0, -1.55), 3.0, 0.5, boxstyle="round,pad=0,rounding_size=0.08",
                                         facecolor=col, edgecolor=WHITE, lw=2, alpha=s3, zorder=4))
            label(dax, x0 + 1.5, 2.0, name, ncol, s3, 24)
        # left: intact molecules bouncing over the dry paper
        for k in range(5):
            x = -2.9 + 0.6 * k + 0.1 * np.sin(t * 1.3 + k)
            y = 0.2 + 0.55 * abs(np.sin(t * 1.6 + k * 0.9)) + (0.55 if k % 2 else 0.0)
            hcl(dax, x, y, 0.8 * t + k, s3, s=0.9, z=5)
        # right: water film with ions
        dax.add_patch(Rectangle((0.2, -1.05), 3.0, 1.9, facecolor="#1d5a8a", edgecolor="none", alpha=s3 * 0.55, zorder=3))
        for k, (x, y) in enumerate([(0.65, 0.35), (1.7, 0.35), (2.75, 0.35), (0.65, -0.6), (1.7, -0.6), (2.75, -0.6)]):
            h3o = (k + (k >= 3)) % 2 == 0
            x += 0.07 * np.sin(t * 1.5 + k)
            y += 0.07 * np.cos(t * 1.3 + 2 * k)
            dax.add_patch(Circle((x, y), 0.32, facecolor=GOLD if h3o else CL_COL, edgecolor=NAVY, lw=2, alpha=s3, zorder=6))
            dax.text(x, y, "+" if h3o else "−", ha="center", va="center", fontsize=24, color=NAVY, fontweight="bold",
                     alpha=s3, zorder=7)
        outline(dax.text(1.05, 1.25, "H₃O⁺", ha="center", va="center", fontsize=21, color=GOLD, fontweight="bold",
                         alpha=s3, zorder=10))
        outline(dax.text(2.35, 1.25, "Cl⁻", ha="center", va="center", fontsize=21, color=CL_COL, fontweight="bold",
                         alpha=s3, zorder=10))
        ta = ease(c.phase("ions", 0.3, 0.6))
        label(dax, -1.7, -2.05, "no H⁺ → blue", BLUE, s3 * ta, 22)
        label(dax, 1.7, -2.05, "H⁺ ions → red", RED, s3 * ta, 22)
    # ── scene 4: the rule ──
    if ma > 0.01:
        ex = ease(c.phase("exam", 0.0, 0.25))
        m = ma * (1 - ex)
        label(dax, 0, 1.3, "no water", CYAN, m, 40)
        label(dax, 0, 0.3, "no H⁺ ions", GOLD, m * ease(c.phase("math", 0.2, 0.45)), 40)
        label(dax, 0, -0.7, "no colour change", BLUE, m * ease(c.phase("math", 0.4, 0.65)), 40)
        label(dax, 0, 1.1, "H⁺ never exists ALONE", PINK, ex, 34)
        label(dax, 0, -0.2, "always H⁺(aq) or H₃O⁺", GOLD, ease(c.phase("exam", 0.3, 0.55)), 34)
    c.steps([("dry HCl: molecules only → no H⁺", 0.0, WHITE),
             ("HCl + H₂O → H₃O⁺ + Cl⁻", 0.35, GOLD)], ys=(0.345, 0.285))


# ── Hindi version (voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "सूखी HCl गैस बेअसर क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":  ("हाइड्रोक्लोरिक अम्ल नीला लिटमस लाल करता है। फिर शुष्क एच सी एल गैस बेअसर क्यों?",
                  "हाइड्रोक्लोरिक अम्ल नीला लिटमस लाल करता है… फिर शुष्क HCl गैस सूखे लिटमस पर बेअसर क्यों?"),
        "test":  ("एक जार में शुष्क एच सी एल गैस भरिए, और अंदर सूखा नीला लिटमस पत्र लटकाइए।",
                  "जार में शुष्क HCl गैस भरिए, अंदर सूखा नीला लिटमस पत्र लटकाइए।"),
        "dry":   ("कुछ नहीं होता। पत्र नीला ही रहता है। हर एच सी एल अणु अपना हाइड्रोजन पकड़े रहता है।",
                  "कुछ नहीं! पत्र नीला ही रहा। हर HCl अणु अपना हाइड्रोजन पकड़े है।"),
        "wet":   ("अब गीला नीला लिटमस पत्र लटकाइए। वह तुरंत लाल हो जाता है!",
                  "अब आर्द्र (गीला) नीला पत्र… तुरंत लाल!"),
        "water": ("पानी अणु को तोड़ देता है। हाइड्रोजन आयन पानी से जुड़कर हाइड्रोनियम आयन बनाता है।",
                  "पानी HCl को तोड़ता है: H⁺ पानी से जुड़ता है → H₃O⁺ (हाइड्रोनियम) + Cl⁻"),
        "ions":  ("यही हाइड्रोजन आयन अम्ल को अम्ल जैसा व्यवहार देते हैं। शुष्क गैस में ये होते ही नहीं।",
                  "H⁺ आयन ही अम्ल को अम्लीय बनाते हैं। शुष्क गैस में ये हैं ही नहीं।"),
        "math":  ("पानी नहीं, तो हाइड्रोजन आयन नहीं, और रंग में कोई बदलाव नहीं।",
                  "पानी नहीं → H⁺ आयन नहीं → रंग नहीं बदला।"),
        "exam":  ("बोर्ड टिप। अम्ल केवल पानी में ही अम्लीय व्यवहार दिखाते हैं, क्योंकि हाइड्रोजन आयन अकेले नहीं रहते।",
                  "बोर्ड टिप: अम्ल सिर्फ़ पानी में अम्लीय। H⁺ अकेला नहीं रहता → H⁺(aq) या H₃O⁺"),
        "end":   ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧪 WHY? (हिंदी) — शुष्क HCl गैस सूखे नीले लिटमस का रंग क्यों नहीं बदलती?

NCERT क्रियाकलाप: HCl गैस बनाइए (साधारण नमक + सांद्र H₂SO₄) और शुष्क व आर्द्र नीले लिटमस से जाँचिए।
🟦 सूखा लिटमस → नीला ही रहता है ❌   🟥 गीला लिटमस → लाल हो जाता है ✅

💧 पानी HCl को तोड़ता है: HCl + H₂O → H₃O⁺ + Cl⁻
अम्ल अपने H⁺ आयनों से ही अम्लीय व्यवहार दिखाता है — और ये केवल पानी में बनते हैं।
H⁺ अकेला नहीं रहता → हमेशा H⁺(aq) या H₃O⁺ (हाइड्रोनियम आयन)।

अम्ल, क्षारक एवं लवण — कक्षा 10 विज्ञान। 📘 अभिकथन–कारण का पसंदीदा प्रश्न!

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #AcidsBasesSalts #Litmus #Class10Science #Chemistry #BoardExam2027""",
}
