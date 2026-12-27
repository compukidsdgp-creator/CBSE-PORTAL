"""WHY? — Why does cutting an onion make us cry?  (Class 10 Science: Chemical Reactions + Control and Coordination)

Accuracy notes (checked before writing):
- In an intact onion cell the sulphur compound (a sulphoxide amino acid) and the enzyme alliinase are kept apart
  (cytoplasm vs vacuole). Cutting bursts the cells, they mix and react; a second enzyme turns the product into
  syn-propanethial-S-oxide, C3H6OS — a volatile gas (the "lachrymatory factor").
- The gas irritates the sensory nerve endings of the eye's surface; the tear (lacrimal) glands respond
  automatically — a reflex — and the tears dilute and wash it away.
- Deliberately NOT said: the popular claim that it "turns into sulphuric acid in your eye" (not established).
- Cold slows the enzyme reaction and the evaporation; a sharp knife crushes fewer cells.
"""
import math
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Wedge
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why does an ONION make us cry?"
TAGS = "Class 10 Science"
PLAN_RANK = 26
END_Y = 0.228

# molar mass of the tear gas, syn-propanethial-S-oxide C3H6OS (NCERT atomic masses C 12, H 1, O 16, S 32)
M_GAS = 3 * 12 + 6 * 1 + 1 * 16 + 1 * 32            # = 90 g/mol

BEATS = [
    ("hook",  "Why does cutting an onion make you cry? One reaction explains it.",
              "Why does cutting an ONION make you cry? One reaction explains it.", 3.6),
    ("cell",  "Each onion cell keeps a sulphur compound and an enzyme apart.",
              "Each onion cell keeps a SULPHUR compound and an ENZYME apart.", 3.8),
    ("cut",   "The knife bursts the cells. They mix, and react.",
              "The knife bursts the cells → they MIX and REACT!", 3.6),
    ("gas",   "A new, volatile sulphur gas forms, and drifts up to your eyes.",
              "A NEW substance: a volatile sulphur gas, C₃H₆OS, drifts up to your eyes.", 4.0),
    ("eye",   "It irritates the nerve endings in your eyes.",
              "It irritates the nerve endings in your eyes.", 3.2),
    ("tears", "Tear glands respond automatically. A reflex. Tears wash the gas away.",
              "Tear glands respond AUTOMATICALLY — a REFLEX! Tears wash the gas away.", 4.2),
    ("tip",   "Tip: chill the onion first. Cold slows the reaction, so less gas.",
              "TIP: chill the onion first. Cold = slower reaction = less gas.", 4.2),
    ("math",  "New substance plus gas: a chemical reaction. The tears: a reflex.",
              "New substance + gas = chemical reaction. Tears = reflex action.", 4.0),
    ("end",   "Follow C B S E Mock for more why videos.",
              "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🧅 WHY? — Why does cutting an onion make us cry?

Inside each onion cell, a sulphur compound and an enzyme are kept apart.
🔪 Cutting bursts the cells → they mix and REACT
→ a new volatile sulphur gas forms (syn-propanethial-S-oxide, C₃H₆OS) 💨
→ it irritates the nerve endings of your eyes → tear glands respond by REFLEX → tears wash it away 💧

❄️ Tip: chill the onion first (cold slows the reaction) and use a sharp knife.

Chemical Reactions + Control and Coordination — Class 10 Science. 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #KitchenChemistry #ChemicalReactions #ReflexAction #Class10Science #CBSE #BoardExams"""

ONION = (-1.75, -1.65)          # centre of the onion half (flat face down on the board)
CELL = (-0.45, 1.0)            # magnified cell
EYE = (1.95, 1.2)
YEL, ENZ, ONI = "#ffd23f", "#c084fc", "#d8a6e8"


def bez(p0, p1, p2, f):
    return ((1 - f) ** 2 * p0[0] + 2 * (1 - f) * f * p1[0] + f * f * p2[0],
            (1 - f) ** 2 * p0[1] + 2 * (1 - f) * f * p1[1] + f * f * p2[1])


def onion(dax, a, cut):
    """Half onion: purple dome with rings; after the cut a crack line down the middle."""
    x, y = ONION
    for k, r in enumerate([1.05, 0.85, 0.65, 0.45, 0.25]):
        dax.add_patch(Wedge((x, y), r, 0, 180, width=0.17 if k < 4 else None,
                            facecolor=ONI if k % 2 == 0 else "#f3e3f7", edgecolor="#8e44ad", lw=2, alpha=a, zorder=5))
    dax.plot([x - 0.06, x + 0.06, x], [y + 1.05, y + 1.25, y + 1.05], color="#8e44ad", lw=3, alpha=a, zorder=5)
    if cut > 0:
        dax.plot([x, x], [y, y + 1.05 * cut], color=NAVY, lw=4, alpha=a, zorder=6)


def knife(dax, a, f):
    """Blade comes down through the onion as f goes 0→1, then lifts off."""
    x, y = ONION
    top = lerp(y + 2.0, y + 0.05, f)
    dax.add_patch(Polygon([[x - 0.06, top], [x + 0.10, top], [x + 0.10, top + 1.15], [x - 0.06, top + 0.95]],
                          closed=True, facecolor="#cfd8e3", edgecolor="#7f8c9a", lw=2, alpha=a, zorder=7))
    dax.add_patch(FancyBboxPatch((x - 0.08, top + 1.15), 0.2, 0.6, boxstyle="round,pad=0,rounding_size=0.06",
                                 facecolor="#8d5a2b", edgecolor="#5c3a1a", lw=2, alpha=a, zorder=7))


def cell(dax, a, burst, mix, t):
    """Magnified onion cell: sulphur compound (gold) in the cytoplasm, enzyme (purple) inside the vacuole."""
    cx, cy = CELL
    dax.add_patch(FancyBboxPatch((cx - 1.1, cy - 0.78), 2.2, 1.56, boxstyle="round,pad=0,rounding_size=0.25",
                                 facecolor="#163828", edgecolor=GREEN, lw=3, alpha=a * 0.9, zorder=3,
                                 ls="-" if burst < 0.5 else (0, (4, 3))))
    vx, vy = cx + 0.45, cy
    if burst < 1:
        dax.add_patch(Circle((vx, vy), 0.5, facecolor="#2a1f45", edgecolor=ENZ, lw=2.5, alpha=a * (1 - burst), zorder=4))
    rng = np.random.default_rng(3)
    sx = rng.uniform(cx - 0.95, cx - 0.2, 9); sy = rng.uniform(cy - 0.6, cy + 0.6, 9)
    ex = vx + rng.uniform(-0.3, 0.3, 6); ey = vy + rng.uniform(-0.3, 0.3, 6)
    for i in range(9):
        dax.add_patch(Circle((sx[i] + 0.03 * math.sin(3 * t + i), sy[i]), 0.07, color=YEL, alpha=a, zorder=5))
    for i in range(6):                                    # enzymes drift out of the vacuole once it bursts
        tx, ty = sx[i] + 0.12, sy[i] + 0.05
        px, py = lerp(ex[i], tx, mix), lerp(ey[i], ty, mix)
        dax.add_patch(Polygon([[px - 0.08, py - 0.07], [px + 0.08, py - 0.07], [px, py + 0.09]], closed=True,
                              facecolor=ENZ, edgecolor="none", alpha=a, zorder=6))
    if mix > 0.6:                                         # reaction sparks where they meet
        sp = (mix - 0.6) / 0.4
        for i in range(6):
            outline(dax.text(sx[i] + 0.06, sy[i] + 0.02, "✦", color=WHITE, fontsize=14, ha="center", va="center",
                             alpha=a * sp * (0.6 + 0.4 * math.sin(8 * t + i)), zorder=7), w=3)


def eye(dax, a, red, t):
    x, y = EYE
    dax.add_patch(Ellipse((x, y), 1.8, 0.92, facecolor="#f6f6f6", edgecolor="#e8c39e", lw=4, alpha=a, zorder=4))
    if red > 0:
        for k in range(4):
            yy = y + 0.25 * (k - 1.5) / 1.5
            dax.plot([x - 0.85, x - 0.45], [yy * 0.9 + 0.1 * y, yy], color="#e63946", lw=1.6, alpha=a * red, zorder=5)
            dax.plot([x + 0.45, x + 0.85], [yy, yy * 0.9 + 0.1 * y], color="#e63946", lw=1.6, alpha=a * red, zorder=5)
    dax.add_patch(Circle((x, y), 0.34, color="#3a86ff", alpha=a, zorder=6))
    dax.add_patch(Circle((x, y), 0.15, color="#0b0b0b", alpha=a, zorder=7))
    dax.add_patch(Circle((x + 0.08, y + 0.1), 0.05, color=WHITE, alpha=a, zorder=8))
    lid = 0.12 * red * (0.5 + 0.5 * math.sin(6 * t))       # squinting
    dax.add_patch(Ellipse((x, y + 0.48 - lid), 1.9, 0.35 + 2 * lid, facecolor=NAVY, edgecolor="none", alpha=a, zorder=9))
    dax.plot([x - 0.85, x + 0.85], [y + 0.85, y + 0.95], color="#5c3a1a", lw=6, alpha=a, zorder=9, solid_capstyle="round")


def draw(c):
    dax = c.area(0.0, 0.15, 6.2)
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.35))
    ma = ease(c.phase("math", 0.0, 0.25))
    main = a0

    # chopping board + onion + knife
    dax.add_patch(FancyBboxPatch((-3.0, -1.85), 2.5, 0.2, boxstyle="round,pad=0,rounding_size=0.08",
                                 facecolor="#b07a46", edgecolor="#6e4a26", lw=2, alpha=main, zorder=4))
    kf = ease(c.phase("cut", 0.0, 0.45))
    lift = ease(c.phase("gas", 0.0, 0.4))
    onion(dax, main, kf)
    if c.at("hook") and lift < 1:
        kv = min(1.0, 1 - ease(c.phase("cell", 0.0, 0.15)) + ease(c.phase("cut", 0.0, 0.12)))
        if kv > 0:
            knife(dax, main * kv * (1 - lift), kf * (1 - lift))

    # magnified cell with a zoom guide down to the onion
    ca = ease(c.phase("cell", 0.0, 0.3))
    if ca > 0:
        cx, cy = CELL
        dax.plot([cx - 1.1, ONION[0] - 0.25], [cy - 0.78, ONION[1] + 0.8], color=GREEN, lw=1.5, ls=(0, (3, 3)),
                 alpha=main * ca * 0.7, zorder=2)
        dax.plot([cx + 1.1, ONION[0] + 0.25], [cy - 0.78, ONION[1] + 0.8], color=GREEN, lw=1.5, ls=(0, (3, 3)),
                 alpha=main * ca * 0.7, zorder=2)
        burst = ease(c.phase("cut", 0.35, 0.6))
        mix = ease(c.phase("cut", 0.5, 0.95))
        cell(dax, main * ca, burst, mix, t)
        la = ease(c.phase("cell", 0.3, 0.6)) * (1 - ease(c.phase("gas", 0.0, 0.2)))
        if la > 0:
            outline(dax.text(cx - 0.6, cy + 1.02, "sulphur\ncompound", color=YEL, fontsize=22, fontweight="bold",
                             ha="center", va="center", alpha=la, zorder=9, linespacing=0.95))
            outline(dax.text(cx + 0.75, cy + 1.02, "enzyme", color=ENZ, fontsize=22, fontweight="bold",
                             ha="center", va="center", alpha=la, zorder=9))
        ra = ease(c.phase("cut", 0.6, 0.85)) * (1 - ease(c.phase("gas", 0.0, 0.2)))
        if ra > 0:
            outline(dax.text(cx, cy - 1.0, "they MIX → react!", color=WHITE, fontsize=24, fontweight="bold",
                             ha="center", va="center", alpha=ra, zorder=9))

    # the eye on the right
    ea = ease(c.phase("hook", 0.2, 0.5))
    red = ease(c.phase("eye", 0.2, 0.6)) * (1 - 0.6 * ease(c.phase("tears", 0.5, 1.0)))
    eye(dax, main * ea, red, t)

    # gas rising from the onion to the eye (fewer molecules once the onion is chilled)
    ga = ease(c.phase("gas", 0.15, 0.45))
    cold = ease(c.phase("tip", 0.15, 0.5))
    if ga > 0:
        p0, p1, p2 = (ONION[0] + 0.3, ONION[1] + 1.2), (0.6, -1.2), (EYE[0] - 0.55, EYE[1] - 0.45)
        n = 12
        for k in range(n):
            if cold > 0 and k % 4 != 0 and k / n > 1 - cold:
                continue
            f = (k / n + 0.22 * t) % 1.0
            px, py = bez(p0, p1, p2, f)
            px += 0.08 * math.sin(5 * t + k)
            dax.add_patch(Circle((px, py), 0.09, color="#b8f2a0", alpha=main * ga * 0.85 * (1 - 0.5 * cold), zorder=8))
        gl = ga * (1 - ease(c.phase("tears", 0.0, 0.2)))
        if gl > 0:
            outline(dax.text(0.45, -1.25, f"C₃H₆OS gas\n(M = {M_GAS} g/mol)", color="#b8f2a0", fontsize=22,
                             fontweight="bold", ha="center", va="center", alpha=main * gl, zorder=9, linespacing=1.0))
    na = ease(c.phase("eye", 0.2, 0.5)) * (1 - ease(c.phase("tears", 0.0, 0.2)))
    if na > 0:
        outline(dax.text(EYE[0] + 0.25, EYE[1] - 0.9, "nerve endings\nirritated!", color=PINK, fontsize=22, fontweight="bold",
                         ha="center", va="center", alpha=main * na, zorder=9, linespacing=0.95))

    # tears: gland lights up, drops fall from the lower lid
    ta = ease(c.phase("tears", 0.0, 0.3))
    if ta > 0:
        gx, gy = EYE[0] + 0.78, EYE[1] + 0.55
        dax.add_patch(Ellipse((gx, gy), 0.42, 0.26, facecolor=CYAN, edgecolor=WHITE, lw=1.5,
                              alpha=main * ta * (0.6 + 0.4 * math.sin(7 * t)), zorder=10))
        outline(dax.text(EYE[0] + 0.2, EYE[1] + 1.25, "tear gland", color=CYAN, fontsize=21, fontweight="bold",
                         ha="center", va="center", alpha=main * ta, zorder=10))
        for k in range(3):
            f = (k / 3 + 0.6 * t) % 1.0
            dx = EYE[0] + 0.45 + 0.12 * k
            dy = EYE[1] - 0.45 - 1.0 * f
            dax.add_patch(Ellipse((dx, dy), 0.14, 0.22, color=CYAN, alpha=main * ta * (1 - f) * (1 - ma), zorder=10))
        ra = ease(c.phase("tears", 0.3, 0.6))
        outline(dax.text(EYE[0] + 0.1, EYE[1] - 2.05, "REFLEX → tears", color=CYAN, fontsize=24, fontweight="bold",
                         ha="center", va="center", alpha=main * ra * (1 - ease(c.phase("tip", 0.0, 0.2))), zorder=10))

    # tip: snowflake on the onion
    if cold > 0:
        outline(dax.text(ONION[0] - 0.95, ONION[1] + 1.1, "❄", color="#cfefff", fontsize=40, ha="center", va="center",
                         alpha=main * cold, zorder=10), w=4)
        outline(dax.text(EYE[0] + 0.1, EYE[1] - 2.05, "cold → less gas", color="#cfefff", fontsize=24,
                         fontweight="bold", ha="center", va="center", alpha=main * ease(c.phase("tip", 0.25, 0.5)) * (1 - ma), zorder=10))

    c.steps([("cut cells → new substance + gas", 0.05, WHITE),
             ("gas in eyes → reflex → TEARS", 0.45, GOLD)], ys=(0.352, 0.290))


HINDI = {
    "title": "प्याज़ काटने पर आँसू क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":  ("प्याज़ काटते ही आँसू क्यों आते हैं? एक अभिक्रिया से समझिए।",
                  "प्याज़ काटते ही आँसू क्यों? एक अभिक्रिया से समझिए।"),
        "cell":  ("प्याज़ की हर कोशिका, सल्फ़र यौगिक और एंज़ाइम को अलग-अलग रखती है।",
                  "हर कोशिका में सल्फ़र यौगिक और एंज़ाइम, अलग-अलग।"),
        "cut":   ("चाकू कोशिकाओं को फाड़ देता है। दोनों मिलते हैं, और अभिक्रिया करते हैं।",
                  "चाकू कोशिकाएँ फाड़ता है → दोनों मिलते हैं → अभिक्रिया!"),
        "gas":   ("एक नई, वाष्पशील सल्फ़र गैस बनती है, जो उड़कर आँखों तक पहुँचती है।",
                  "नया पदार्थ: वाष्पशील सल्फ़र गैस C₃H₆OS, उड़कर आँखों तक।"),
        "eye":   ("यह आँख के तंत्रिका सिरों को उत्तेजित करती है।",
                  "यह आँख के तंत्रिका सिरों को उत्तेजित करती है।"),
        "tears": ("अश्रु ग्रंथियाँ अपने आप सक्रिय हो जाती हैं। प्रतिवर्ती क्रिया। आँसू गैस को धो देते हैं।",
                  "अश्रु ग्रंथियाँ अपने आप सक्रिय — प्रतिवर्ती क्रिया! आँसू गैस धो देते हैं।"),
        "tip":   ("टिप: प्याज़ को पहले ठंडा कर लीजिए। ठंड में अभिक्रिया धीमी, तो गैस कम।",
                  "टिप: प्याज़ पहले ठंडा करें। ठंड = धीमी अभिक्रिया = कम गैस।"),
        "math":  ("नया पदार्थ और गैस, यानी रासायनिक अभिक्रिया। और आँसू, प्रतिवर्ती क्रिया।",
                  "नया पदार्थ + गैस = रासायनिक अभिक्रिया। आँसू = प्रतिवर्ती क्रिया।"),
        "end":   ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧅 WHY? (हिंदी) — प्याज़ काटने पर आँसू क्यों आते हैं?

प्याज़ की हर कोशिका में एक सल्फ़र यौगिक और एक एंज़ाइम अलग-अलग रखे रहते हैं।
🔪 काटने पर कोशिकाएँ फटती हैं → दोनों मिलते हैं और अभिक्रिया करते हैं
→ एक नई वाष्पशील सल्फ़र गैस बनती है (C₃H₆OS) 💨
→ यह आँख के तंत्रिका सिरों को उत्तेजित करती है → अश्रु ग्रंथियाँ प्रतिवर्ती क्रिया से आँसू बहाती हैं → गैस धुल जाती है 💧

❄️ टिप: प्याज़ को पहले ठंडा कर लें (ठंड में अभिक्रिया धीमी) और तेज़ चाकू इस्तेमाल करें।

रासायनिक अभिक्रियाएँ एवं समीकरण + नियंत्रण एवं समन्वय — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #KitchenChemistry #ChemicalReactions #ReflexAction #Class10Science #BoardExams""",
}
