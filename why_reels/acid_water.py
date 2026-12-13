"""WHY? — Why should you ALWAYS add acid to water, never water to acid?  (Class 10 Science · Acids, Bases and Salts)
Follows NCERT Class 10 Science Ch. 2: dissolving an acid in water is highly exothermic; the acid must always be added
slowly to water with constant stirring; if water is added to a concentrated acid, the heat generated may cause the
mixture to splash out and cause burns, and the glass container may break due to excessive local heating (dilution)."""
import math
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why add ACID to WATER, never water to acid?"
TAGS = "Class 10 Science"
PLAN_RANK = 18
END_Y = 0.228

# one drop of acid against a beaker of water (a dropper gives ~20 drops per mL)
DROP_ML, WATER_ML = 0.05, 100
RATIO = round(WATER_ML / DROP_ML)
assert RATIO == 2000                                       # spoken as "two thousand" below

BEATS = [
    ("hook",  "Why add acid to water, but never water to acid?",
              "Acid → water ✓   Water → acid ✗   Why?", 3.2),
    ("heat",  "Mixing a concentrated acid with water is highly exothermic. Lots of heat.",
              "Mixing conc. acid with water is highly EXOTHERMIC → lots of HEAT!", 3.8),
    ("wrong", "Wrong way: pour water into acid. The first drops land on a pool of acid.",
              "WRONG way: water → acid. The first drops land on a pool of acid.", 4.0),
    ("boil",  "All the heat goes into those drops. They boil and spit hot acid. Glass can crack.",
              "All the heat → those few drops → they BOIL → hot acid SPLASHES out. Glass can crack!", 5.0),
    ("right", "Right way: add acid slowly to water, stirring all the time.",
              "RIGHT way: add acid SLOWLY to water, stirring all the time.", 4.0),
    ("share", "Each acid drop meets two thousand times more water. The heat spreads out.",
              f"Each acid drop meets ~{RATIO}× more water → heat spreads out → just WARM.", 4.6),
    ("math",  "Always add acid to water. This is dilution, a favourite board question.",
              "ALWAYS add acid to water. This is DILUTION — a board favourite!", 4.4),
    ("end",   "Follow C B S E Mock for more why videos.",
              "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""🧪 WHY? — Why should you ALWAYS add acid to water, never water to acid?

Mixing a concentrated acid with water is highly EXOTHERMIC 🔥

❌ Water → acid: the first few drops land on a pool of acid
→ all the heat goes into those drops → they BOIL → hot acid splashes out (burns!) and the glass may crack

✅ Acid → water, slowly, with constant stirring:
each drop of acid meets ~{RATIO}× more water ({WATER_ML} mL vs a {DROP_ML} mL drop) → the heat spreads out → it only gets warm 🌡️

This is DILUTION — Acids, Bases and Salts, Class 10 Science. 📘

💾 Save it · 📤 Share with your lab partner

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #AcidsBasesSalts #Dilution #LabSafety #Class10Science #CBSE #BoardExams"""

# ── geometry (drawing units; c.area(0, 0, 6.4) shows x −3.2…3.2, y −2.42…2.42) ──
LX, RX = -1.72, 1.72                 # beaker centres: left = wrong way, right = right way
HW, BOT, TOP = 1.0, -2.0, 0.55       # beaker half-width, bottom, rim
LEVEL = -0.25                        # liquid surface
ACID_COL, WATER_COL, HOT_COL = "#ff9f43", "#2ad4ff", "#ff3b3b"
RED, OK = "#ff5c6c", "#3ddc97"


def label(dax, x, y, s, col, a, size=22, ha="center", va="center"):
    if a > 0.01:
        outline(dax.text(x, y, s, color=col, fontsize=size, fontweight="bold", ha=ha, va=va,
                         alpha=min(1, a), zorder=14))


def beaker(dax, cx, a, edge=LTGREY):
    xs = [cx - HW - 0.12, cx - HW, cx - HW, cx + HW, cx + HW, cx + HW + 0.12]
    ys = [TOP + 0.06, TOP, BOT, BOT, TOP, TOP + 0.06]
    dax.plot(xs, ys, color=edge, lw=4, alpha=a, zorder=8, solid_joinstyle="round")
    for k in range(4):                                   # graduation marks
        y = BOT + 0.45 + 0.45 * k
        dax.plot([cx - HW, cx - HW + 0.22], [y, y], color=edge, lw=2, alpha=0.6 * a, zorder=8)


def liquid(dax, cx, top, col, a, alpha=0.38):
    dax.add_patch(Rectangle((cx - HW + 0.04, BOT + 0.04), 2 * HW - 0.08, top - BOT - 0.04, facecolor=col,
                            edgecolor="none", alpha=alpha * a, zorder=5))


def bottle(dax, x, y, col, a, tilt):
    """A small flask tilted towards the beaker; returns its spout point."""
    pts = np.array([(-0.28, -0.42), (0.28, -0.42), (0.28, 0.12), (0.10, 0.30), (0.10, 0.52), (-0.10, 0.52),
                    (-0.10, 0.30), (-0.28, 0.12)])
    th = math.radians(tilt)
    rot = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    p = pts @ rot.T + (x, y)
    dax.add_patch(Polygon(p, closed=True, facecolor=col, edgecolor=WHITE, lw=2.5, alpha=a, zorder=11))
    return (np.array([0.0, 0.55]) @ rot.T) + (x, y)


def drops(dax, spout, y_end, col, a, t, n=4, speed=1.4, r=0.075):
    for k in range(n):
        f = (t * speed + k / n) % 1.0
        y = spout[1] - (spout[1] - y_end) * f
        dax.add_patch(Circle((spout[0], y), r, color=col, alpha=a, zorder=10))


def draw(c):
    dax = c.area(0.0, 0.0, 6.4)
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.35))
    # which side is in focus: wrong (left) during wrong/boil, right during right/share, both otherwise
    fl = 1 - 0.7 * ease(c.phase("right", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    fr = 1 - 0.7 * ease(c.phase("wrong", 0.0, 0.2)) * (1 - ease(c.phase("right", 0.0, 0.2)))
    al, ar = a0 * fl, a0 * fr

    # ── headers over the two beakers ──
    ma = ease(c.phase("hook", 0.4, 0.7))
    label(dax, LX, 2.18, "✗  water → acid", RED, al, size=24)
    label(dax, RX, 2.18, "✓  acid → water", OK, ar, size=24)

    # ── left beaker: concentrated acid, water poured on top ──
    wl = ease(c.phase("wrong", 0.35, 0.95))              # thin water layer grows on the surface
    hot = ease(c.phase("boil", 0.0, 0.35))
    shake = 0.025 * math.sin(t * 60) * hot * (1 - ease(c.phase("right", 0.0, 0.3)))
    liquid(dax, LX + shake, LEVEL, ACID_COL, al)
    label(dax, LX, -1.15, "conc.\nacid", ACID_COL, al, size=21)
    if wl > 0:
        lay = 0.16 * wl
        col = WATER_COL if hot < 0.5 else HOT_COL
        dax.add_patch(Rectangle((LX - HW + 0.04 + shake, LEVEL), 2 * HW - 0.08, lay, facecolor=col,
                                edgecolor="none", alpha=(0.7 + 0.3 * hot) * al, zorder=6))
        if hot > 0:                                      # glow of the over-heated layer
            dax.add_patch(Rectangle((LX - HW + 0.04, LEVEL - 0.05), 2 * HW - 0.08, lay + 0.12, facecolor=GOLD,
                                    edgecolor="none", alpha=0.25 * hot * al * (0.7 + 0.3 * math.sin(t * 20)), zorder=6))
    beaker(dax, LX + shake, al)
    pw = ease(c.phase("wrong", 0.0, 0.25)) * (1 - ease(c.phase("boil", 0.15, 0.4)))
    if pw > 0.01:
        sp = bottle(dax, LX + 0.55, 1.35, WATER_COL, pw, 35)
        drops(dax, sp, LEVEL + 0.12, WATER_COL, pw * ease(c.phase("wrong", 0.2, 0.35)), t)
        label(dax, LX + 1.05, 1.75, "water", WATER_COL, pw, size=20)
    if hot > 0.01 and c.at("boil"):
        bf = 1 - ease(c.phase("right", 0.0, 0.3))
        rng = np.random.default_rng(3)
        for k in range(22):                               # spatter: hot droplets on parabolas
            x0 = LX + rng.uniform(-0.85, 0.85)
            vx = rng.uniform(-1.6, 1.6)
            vy = rng.uniform(2.2, 3.4)
            ph = (t * 0.9 + k / 22) % 1.0
            x, y = x0 + vx * ph, LEVEL + 0.15 + vy * ph - 3.2 * ph * ph
            if y > LEVEL + 0.1 and -3.45 < x < 0.6:
                dax.add_patch(Circle((x, y), 0.065, color=[ACID_COL, HOT_COL, GOLD][k % 3],
                                     alpha=al * hot * bf, zorder=12))
        for k in range(8):                                # bubbles in the hot layer
            dax.add_patch(Circle((LX - 0.8 + 0.23 * k, LEVEL + 0.1 + 0.05 * math.sin(t * 25 + k)), 0.05,
                                 color=WHITE, alpha=0.8 * al * hot * bf, zorder=7))
        ca = ease(c.phase("boil", 0.6, 0.85)) * bf
        if ca > 0:                                        # crack in the glass
            cx = LX + HW
            dax.plot([cx, cx - 0.16, cx - 0.02, cx - 0.2, cx - 0.06], [-0.55, -0.85, -1.05, -1.35, -1.6],
                     color=WHITE, lw=3, alpha=al * ca, zorder=13)
        label(dax, LX, 1.35, "BOILS!", HOT_COL, al * ease(c.phase("boil", 0.15, 0.35)) * bf, size=28)
        label(dax, LX, -2.25, "hot acid splashes", HOT_COL, al * ease(c.phase("boil", 0.35, 0.6)) * bf, size=21)

    # ── right beaker: water, acid added slowly with stirring ──
    warm = ease(c.phase("share", 0.3, 0.9))
    liquid(dax, RX, LEVEL, WATER_COL, ar)
    if warm > 0:
        liquid(dax, RX, LEVEL, ACID_COL, ar * warm, alpha=0.22)
    label(dax, RX, -1.15, "water", WATER_COL, ar * (1 - ease(c.phase("share", 0.0, 0.2))), size=22)
    beaker(dax, RX, ar)
    pr = ease(c.phase("right", 0.1, 0.35)) * (1 - ease(c.phase("share", 0.6, 0.85)))
    if pr > 0.01:
        sp = bottle(dax, RX - 0.45, 1.35, ACID_COL, pr, -35)
        drops(dax, sp, LEVEL + 0.02, ACID_COL, pr * ease(c.phase("right", 0.3, 0.45)), t, n=2, speed=0.7)
        label(dax, RX - 1.05, 1.75, "acid", ACID_COL, pr, size=20)
        # stirring rod sweeping in the beaker
        sw = 0.55 * math.sin(t * 4.0)
        dax.plot([RX + 0.35 + 0.25 * sw, RX + sw], [1.05, BOT + 0.18], color="#d9e6ff", lw=5,
                 alpha=pr, zorder=9, solid_capstyle="round")
        # acid dissolving in swirls
        for k in range(10):
            f = (t * 0.5 + k / 10) % 1.0
            ang = 6.0 * f + k
            x = RX + 0.65 * f * math.cos(ang)
            y = LEVEL - 0.15 - 1.4 * f
            dax.add_patch(Circle((x, y), 0.06 * (1 - f) + 0.02, color=ACID_COL, alpha=0.7 * pr * (1 - f), zorder=7))
        label(dax, RX, -2.25, "slowly + stir", OK, pr * ease(c.phase("right", 0.4, 0.7)) * (1 - ease(c.phase("share", 0.0, 0.15))), size=21)
    if c.at("share"):
        sa = ease(c.phase("share", 0.05, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.3)))
        label(dax, RX, -2.25, f"1 drop : {RATIO} drops of water", WHITE, ar * sa, size=19)
        label(dax, RX, -1.15, "just WARM", GOLD, ar * ease(c.phase("share", 0.55, 0.8)), size=26)
        gl = ease(c.phase("share", 0.55, 0.8))
        for k in range(3):                               # gentle heat wisps
            xx = RX - 0.4 + 0.4 * k
            yy = np.linspace(0.65, 1.05, 20)
            dax.plot(xx + 0.07 * np.sin(yy * 14 + t * 5 + k), yy, color=GOLD, lw=2.5, alpha=0.7 * gl * ar, zorder=9)

    # ── heat beat: the reaction gives out heat (shown between the beakers) ──
    ha = ease(c.phase("heat", 0.1, 0.4)) * (1 - ease(c.phase("wrong", 0.0, 0.25)))
    if ha > 0.01:
        fx, fy = 0.0, 0.0
        for s, col in ((0.62, HOT_COL), (0.42, ORANGE), (0.24, GOLD)):
            fl_pts = [(fx - s * 0.6, fy - s * 0.9), (fx + s * 0.6, fy - s * 0.9), (fx + s * 0.45, fy),
                      (fx, fy + s * (1.3 + 0.12 * math.sin(t * 18)))]
            fl_pts.insert(3, (fx + s * 0.15, fy + s * 0.4))
            fl_pts.append((fx - s * 0.45, fy))
            dax.add_patch(Polygon(fl_pts, closed=True, facecolor=col, edgecolor="none", alpha=0.9 * ha, zorder=13))
        label(dax, 0.0, 1.15, "HEAT", HOT_COL, ha, size=26)
        label(dax, 0.0, -1.05, "exothermic", GOLD, ha, size=20)

    # ── result / board beats ──
    da = ease(c.phase("math", 0.35, 0.6))
    if da > 0.01:
        dax.add_patch(Rectangle((-1.15, 1.12), 2.3, 0.62, facecolor="#2a2000", edgecolor=GOLD, lw=2.5,
                                alpha=0.92 * da, zorder=13))
        label(dax, 0.0, 1.43, "DILUTION", GOLD, da, size=28)

    c.steps([("water → acid: heat in a few drops → SPLASH", 0.0, WHITE),
             ("Always add ACID to WATER", 0.35, GOLD)], ys=(0.352, 0.292))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "अम्ल पानी में ही क्यों डालें?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":  ("अम्ल को पानी में डालते हैं, पर पानी को अम्ल में कभी नहीं। क्यों?",
                  "अम्ल → पानी ✓   पानी → अम्ल ✗   क्यों?"),
        "heat":  ("सांद्र अम्ल को पानी में मिलाना अत्यधिक ऊष्माक्षेपी है। बहुत ऊष्मा निकलती है।",
                  "सांद्र अम्ल + पानी → अत्यधिक ऊष्माक्षेपी → बहुत ऊष्मा!"),
        "wrong": ("गलत तरीका: अम्ल में पानी डालना। पहली बूँदें ढेर सारे अम्ल पर गिरती हैं।",
                  "गलत तरीका: पानी → अम्ल। पहली बूँदें ढेर सारे अम्ल पर।"),
        "boil":  ("सारी ऊष्मा इन्हीं बूँदों में जाती है। वे उबलकर गरम अम्ल उछालती हैं। काँच टूट सकता है।",
                  "सारी ऊष्मा कुछ बूँदों में → वे उबलती हैं → गरम अम्ल के छींटे! काँच टूट सकता है"),
        "right": ("सही तरीका: अम्ल को धीरे-धीरे पानी में डालिए, लगातार हिलाते हुए।",
                  "सही तरीका: अम्ल को धीरे-धीरे पानी में, लगातार हिलाते हुए"),
        "share": ("अम्ल की हर बूँद को दो हज़ार गुना ज़्यादा पानी मिलता है। ऊष्मा फैल जाती है।",
                  f"हर बूँद को ~{RATIO}× ज़्यादा पानी → ऊष्मा फैल जाती है → बस हल्का गरम"),
        "math":  ("हमेशा अम्ल को पानी में डालिए। इसे तनुकरण कहते हैं, बोर्ड का पसंदीदा प्रश्न।",
                  "हमेशा अम्ल → पानी में। यही है तनुकरण — बोर्ड का पसंदीदा प्रश्न!"),
        "end":   ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""🧪 WHY? (हिंदी) — अम्ल को हमेशा पानी में क्यों डालते हैं, पानी को अम्ल में क्यों नहीं?

सांद्र अम्ल को पानी में मिलाना अत्यधिक ऊष्माक्षेपी प्रक्रम है 🔥

❌ पानी → अम्ल: पहली कुछ बूँदें ढेर सारे अम्ल पर गिरती हैं
→ सारी ऊष्मा उन्हीं बूँदों में → वे उबलती हैं → गरम अम्ल के छींटे (जलने का खतरा!) और काँच का बर्तन टूट सकता है

✅ अम्ल → पानी, धीरे-धीरे, लगातार हिलाते हुए:
अम्ल की हर बूँद को ~{RATIO}× ज़्यादा पानी मिलता है ({WATER_ML} mL बनाम {DROP_ML} mL की एक बूँद) → ऊष्मा फैल जाती है → घोल बस हल्का गरम होता है 🌡️

यही है तनुकरण — अम्ल, क्षारक एवं लवण, कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने लैब पार्टनर के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Science #AcidsBasesSalts #LabSafety""",
}
