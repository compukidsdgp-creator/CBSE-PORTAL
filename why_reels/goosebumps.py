"""WHY? — Why do we get goosebumps when cold or scared?  (Class 10 Science · Control and Coordination)

Facts used (NCERT): smooth muscles are INVOLUNTARY — we cannot move them at will (Class 9, Tissues); in an emergency
or fright the body releases ADRENALINE (Class 10, Control and Coordination — "the squirrel"); AIR is a poor conductor
of heat, so a trapped air layer keeps warmth in (Class 7, Heat — why wool keeps us warm).
Biology: each hair follicle has a tiny smooth muscle (arrector pili); cold or fright makes it contract, the hair is
pulled upright and the skin around it rises into a bump. In furry mammals the raised coat traps a thicker air layer
(and makes the animal look bigger); humans have little body hair, so the reflex is a leftover.
"""
import math
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why do we get GOOSEBUMPS?"
TAGS = "Class 10 Science"
PLAN_RANK = 20
BEATS = [
    ("hook",     "Cold or scared? Goosebumps! But why?",
                 "Cold or scared → GOOSEBUMPS! But WHY?", 3.0),
    ("follicle", "Every hair grows from a pit in your skin, with a tiny muscle attached at a slant.",
                 "Every hair grows from a pit in the skin, with a TINY MUSCLE attached at a slant.", 4.4),
    ("contract", "Cold makes it contract. The hair is pulled upright, and the skin around it rises into a bump.",
                 "COLD → muscle CONTRACTS → hair stands UP, skin rises into a BUMP.", 5.4),
    ("auto",     "You can't do this on purpose. It's smooth muscle, which is involuntary.",
                 "You can't do it on purpose: it's SMOOTH muscle, which is INVOLUNTARY.", 4.2),
    ("fear",     "When you're scared, the same emergency response that releases adrenaline fires these muscles too.",
                 "SCARED? The emergency response that releases ADRENALINE fires them too.", 4.8),
    ("fur",      "In furry animals, raised fur traps thick air. Air conducts heat poorly, so warmth stays in.",
                 "Furry animals: raised fur traps a THICK AIR layer. Air is a poor conductor → heat stays IN.", 6.4),
    ("math",     "We have lost most of our fur, so goosebumps are just a leftover of that old trick.",
                 "We lost most of our fur → goosebumps are a LEFTOVER of that old trick.", 4.6),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🥶 WHY? — Why do we get GOOSEBUMPS when we're cold or scared?

Every hair sits in a pit in the skin, with a TINY MUSCLE attached at a slant (arrector pili).
❄️ Cold → the muscle contracts → hair pulled upright → skin rises into a bump = goosebump!
😱 Scared → the emergency response that releases ADRENALINE fires the same muscles.

You can't do it on purpose — it's SMOOTH muscle, which is INVOLUNTARY.

🐈 Furry animals: raised fur traps a thick layer of AIR, a poor conductor of heat → warmth stays in.
We've lost most of our fur, so goosebumps are just a leftover of that old trick.

Control and Coordination — Class 10 Science (smooth muscle: Class 9 Tissues). 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Goosebumps #ControlAndCoordination #Adrenaline #Class10Science #CBSE #BoardExams"""

STEP1 = "cold / fear → tiny muscle pulls the hair UP"
STEP2 = "goosebumps = an INVOLUNTARY action"

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "hair": "बाल", "tiny muscle": "नन्ही पेशी", "COLD": "ठंड", "SCARED": "डर",
    "bump = GOOSEBUMP": "उभार = रोंगटे", "SMOOTH muscle = INVOLUNTARY": "चिकनी पेशी = अनैच्छिक",
    "ADRENALINE alarm": "एड्रिनलीन अलार्म", "flat fur: heat escapes": "बैठे बाल: गरमी निकलती",
    "raised fur: THICK air layer": "खड़े बाल: हवा की मोटी परत", "trapped air": "रुकी हवा",
    "air = poor conductor → heat stays IN": "हवा कुचालक → गरमी अंदर",
    "little hair → little warmth": "कम बाल → कम गरमी", "just a LEFTOVER": "बस एक निशानी",
    STEP1: "ठंड / डर → नन्ही पेशी बाल को खड़ा करती है",
    STEP2: "रोंगटे खड़े होना = अनैच्छिक क्रिया",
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
    """Devanagari fallback after the house Latin font (matplotlib >= 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    f = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(f))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


def lab(dax, x, y, s, col, a, size=22, ha="center"):
    if a > 0.01:
        size = size * 1.1 if _lang() == "hi" else size          # Devanagari reads smaller at the same point size
        outline(dax.text(x, y, L(s), ha=ha, va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=12))


# ── geometry (drawing units; camera width 7.0 → y spans about ±2.65) ──
SURF, DERM = 0.30, -2.00                 # skin surface, bottom of the dermis
XS = (-2.2, 0.0, 2.2)                    # where the three hairs leave the skin
FOLL, HAIR = 1.40, 1.25                  # follicle depth, visible hair length
TILT_REST, TILT_UP = 50.0, 8.0           # hair angle from the vertical: resting vs pulled up
BUMP = 0.32                              # how far the skin rises round a raised hair
NERVE_Y = -1.72
SKIN_TOP, SKIN_COL, DERM_COL = "#e8b48a", "#c98a63", "#5b2e3a"
HAIR_COL, FOLL_COL = "#d8b27a", "#2a1712"


def surface(x, up):
    """Skin surface height: flat at rest, a bump round each hair as it is raised."""
    y = np.full_like(np.asarray(x, float), SURF)
    for x0 in XS:
        y = y + BUMP * up * np.exp(-((np.asarray(x, float) - x0 - 0.05) / 0.42) ** 2)
    return y


def follicle_geom(x0, up):
    a = math.radians(lerp(TILT_REST, TILT_UP, up))
    top = np.array([x0, float(surface([x0], up)[0])])
    down = np.array([-math.sin(a), -math.cos(a)])
    bulb = top + FOLL * down
    tip = top + HAIR * np.array([math.sin(a), math.cos(a)])
    grip = top + 0.62 * FOLL * down                       # where the muscle grips the follicle
    anchor = np.array([x0 + 0.85, SURF - 0.32])           # upper dermis, under the slant of the hair
    return top, bulb, tip, grip, anchor


def hair_up(c):
    """0 = hairs lying flat, 1 = standing up. Up with cold, relax, up again with fear."""
    u = ease(c.phase("contract", 0.15, 0.6))
    if c.at("fear"):
        u = max(1 - ease(c.phase("fear", 0.0, 0.18)), ease(c.phase("fear", 0.42, 0.75)))
    return u


def skin_scene(c, dax, a):
    up = hair_up(c)
    xs = np.linspace(-3.6, 3.6, 240)
    ys = surface(xs, up)
    # dermis + epidermis
    dax.add_patch(Polygon(np.c_[np.r_[xs, xs[::-1]], np.r_[ys, np.full_like(xs, DERM)]], closed=True,
                          facecolor=DERM_COL, edgecolor="none", alpha=a * 0.85, zorder=2))
    dax.add_patch(Polygon(np.c_[np.r_[xs, xs[::-1]], np.r_[ys, ys[::-1] - 0.22]], closed=True,
                          facecolor=SKIN_COL, edgecolor="none", alpha=a, zorder=3))
    dax.plot(xs, ys, color=SKIN_TOP, lw=3.5, alpha=a, zorder=4)

    # nerve along the bottom, branching to each muscle; pulses carry the signal
    sig_c = c.phase("contract", 0.0, 0.22)
    sig_f = c.phase("fear", 0.18, 0.45)
    dax.plot([-3.6, 3.6], [NERVE_Y, NERVE_Y], color=PURPLE, lw=2.5, alpha=a * 0.55, zorder=4)
    for x0 in XS:
        top, bulb, tip, grip, anchor = follicle_geom(x0, up)
        mid = (grip + anchor) / 2
        dax.plot([mid[0], mid[0]], [NERVE_Y, mid[1]], color=PURPLE, lw=2, alpha=a * 0.55, zorder=4)
        for f, col in ((sig_c, CYAN), (sig_f, PINK)):
            if 0 < f < 1:
                py = lerp(NERVE_Y, mid[1], f)
                dax.add_patch(Circle((mid[0], py), 0.14, color=col, alpha=a * 0.35, zorder=9))
                dax.add_patch(Circle((mid[0], py), 0.07, color=WHITE, alpha=a, zorder=10))

        # follicle (pit) + hair
        dax.plot([top[0], bulb[0]], [top[1], bulb[1]], color=FOLL_COL, lw=16, alpha=a, zorder=5,
                 solid_capstyle="round")
        dax.add_patch(Circle(bulb, 0.16, color=FOLL_COL, alpha=a, zorder=5))
        dax.plot([bulb[0], tip[0]], [bulb[1], tip[1]], color=HAIR_COL, lw=4.5, alpha=a, zorder=6,
                 solid_capstyle="round")
        # the tiny muscle: thicker and brighter as it contracts
        glow = ease(c.phase("auto", 0.1, 0.35)) * (1 - ease(c.phase("auto", 0.85, 1.0)))
        dax.plot([grip[0], anchor[0]], [grip[1], anchor[1]], color=GOLD if glow > 0.5 else PINK,
                 lw=9 + 6 * up, alpha=a, zorder=7, solid_capstyle="round")

    # labels, each in its own beat
    fa = ease(c.phase("follicle", 0.1, 0.35)) * (1 - ease(c.phase("contract", 0.0, 0.2)))
    lab(dax, 0.75, 1.55, "hair", HAIR_COL, a * fa)
    ma = ease(c.phase("follicle", 0.4, 0.7)) * (1 - ease(c.phase("fear", 0.0, 0.2)))
    lab(dax, 1.55, -1.18, "tiny muscle", PINK, a * ma)
    ga = ease(c.phase("contract", 0.55, 0.8)) * (1 - ease(c.phase("fear", 0.0, 0.2)))
    lab(dax, 0.0, 2.25, "bump = GOOSEBUMP", GOLD, a * ga, size=24)
    ia = ease(c.phase("auto", 0.15, 0.4)) * (1 - ease(c.phase("fear", 0.0, 0.2)))
    lab(dax, 0.0, -2.35, "SMOOTH muscle = INVOLUNTARY", GOLD, a * ia, size=22)

    # cold / fear badges (top-left)
    ca = ease(c.phase("contract", 0.0, 0.15)) * (1 - ease(c.phase("auto", 0.8, 1.0)))
    if ca > 0.01:
        cx, cy = -2.75, 2.15
        for k in range(3):
            ang = k * math.pi / 3
            dax.plot([cx - 0.3 * math.cos(ang), cx + 0.3 * math.cos(ang)],
                     [cy - 0.3 * math.sin(ang), cy + 0.3 * math.sin(ang)], color=CYAN, lw=4, alpha=a * ca, zorder=11)
        lab(dax, cx + 0.48, cy, "COLD", CYAN, a * ca, size=24, ha="left")
    sa = ease(c.phase("fear", 0.05, 0.2)) * (1 - ease(c.phase("fur", 0.0, 0.15)))
    if sa > 0.01:
        cx, cy = -2.75, 2.15
        dax.add_patch(Circle((cx, cy), 0.3, color=PINK, alpha=a * sa, zorder=11))
        dax.text(cx, cy - 0.02, "!", ha="center", va="center", fontsize=26, color=NAVY, fontweight="bold",
                 alpha=a * sa, zorder=12)
        lab(dax, cx + 0.48, cy, "SCARED", PINK, a * sa, size=24, ha="left")
        lab(dax, 0.0, -2.35, "ADRENALINE alarm", PINK, a * ease(c.phase("fear", 0.2, 0.4)), size=22)
    la = ease(c.phase("math", 0.2, 0.45))
    if la > 0.01:
        lab(dax, 0.0, 2.25, "little hair → little warmth", CYAN, a * la, size=23)
        lab(dax, 0.0, -2.35, "just a LEFTOVER", GOLD,
            a * ease(c.phase("math", 0.45, 0.65)) * (1 - ease(c.phase("end", 0.0, 0.15))), size=24)


FUR_X = np.linspace(-3.1, 3.1, 14)       # roots of the hairs on the furry strip
FUR_Y, FUR_LEN = -0.95, 1.65
FUR_FLAT, FUR_UP = 72.0, 10.0            # hair angle from the vertical


def fur_scene(c, dax, a):
    t = c.t
    r = ease(c.phase("fur", 0.38, 0.6))                     # fur rises
    ang = math.radians(lerp(FUR_FLAT, FUR_UP, r))
    layer = FUR_LEN * math.cos(ang)                          # air-layer thickness = height of the hair tips
    top = FUR_Y + layer
    dax.add_patch(Rectangle((-3.5, FUR_Y - 0.55), 7.0, 0.55, facecolor=SKIN_COL, edgecolor="none", alpha=a, zorder=3))
    dax.plot([-3.5, 3.5], [FUR_Y, FUR_Y], color=SKIN_TOP, lw=3.5, alpha=a, zorder=4)
    # trapped-air layer
    dax.add_patch(Rectangle((-3.5, FUR_Y), 7.0, layer, facecolor=CYAN, edgecolor="none", alpha=a * 0.16, zorder=2))
    for x0 in FUR_X:
        dax.plot([x0, x0 + FUR_LEN * math.sin(ang)], [FUR_Y, top], color=HAIR_COL, lw=4.5, alpha=a, zorder=6,
                 solid_capstyle="round")
    # heat: orange dots rising from the skin; they escape when the fur is flat, stay in when it is raised
    ceil_y = lerp(1.85, top - 0.12, r)
    for k in range(10):
        f = (k / 10 + 0.45 * t) % 1.0
        x = -3.0 + 6.0 * ((k * 0.618) % 1.0)
        y = lerp(FUR_Y + 0.12, 1.85, f)
        if y > ceil_y:                                       # held back under the raised fur
            y = ceil_y - 0.25 * ((f * 7 + k) % 1.0)
        fade = 1 - ease((y - 1.45) / 0.4) if r < 0.5 else 1.0          # escaping heat fades out under the label
        dax.add_patch(Circle((x, y), 0.09, color="#ff9f43", alpha=a * 0.9 * fade, zorder=7))
    fa = ease(c.phase("fur", 0.12, 0.3)) * (1 - ease(c.phase("fur", 0.38, 0.5)))
    lab(dax, 0.0, 2.25, "flat fur: heat escapes", "#ff9f43", a * fa, size=23)
    ra = ease(c.phase("fur", 0.55, 0.7))
    lab(dax, 0.0, 2.25, "raised fur: THICK air layer", CYAN, a * ra, size=23)
    lab(dax, 0.0, -1.85, "air = poor conductor → heat stays IN", GOLD, a * ease(c.phase("fur", 0.7, 0.85)), size=21)


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.0, 7.0)
    a0 = ease(c.phase("hook", 0.05, 0.4))
    fin = ease(c.phase("fur", 0.0, 0.12))
    fout = ease(c.phase("math", 0.0, 0.15))
    s1 = a0 * max(1 - fin, fout)
    s2 = fin * (1 - fout)
    if s1 > 0.01:
        skin_scene(c, dax, s1)
    if s2 > 0.01:
        fur_scene(c, dax, s2)
    c.steps([(L(STEP1), 0.05, WHITE), (L(STEP2), 0.4, GOLD)], ys=(0.345, 0.285))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "रोंगटे खड़े क्यों होते हैं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("ठंड लगी या डर लगा, और रोंगटे खड़े हो गए! पर क्यों?",
                     "ठंड या डर → रोंगटे खड़े! पर क्यों?"),
        "follicle": ("हर बाल त्वचा के छोटे गड्ढे से निकलता है, जिससे एक नन्ही पेशी तिरछी जुड़ी होती है।",
                     "हर बाल त्वचा के गड्ढे से निकलता है, उससे तिरछी जुड़ी होती है एक नन्ही पेशी।"),
        "contract": ("ठंड में यह पेशी सिकुड़ती है। बाल सीधा खड़ा होता है, और आसपास की त्वचा उभर आती है।",
                     "ठंड → पेशी सिकुड़ी → बाल खड़ा, त्वचा पर उभार!"),
        "auto":     ("यह आप जानबूझकर नहीं कर सकते। यह चिकनी पेशी है, जो अनैच्छिक होती है।",
                     "जानबूझकर नहीं कर सकते: यह चिकनी पेशी है, जो अनैच्छिक है।"),
        "fear":     ("डर लगने पर, एड्रिनलीन छोड़ने वाला शरीर का आपातकालीन तंत्र, इन पेशियों को भी सिकोड़ देता है।",
                     "डर? एड्रिनलीन छोड़ने वाला आपातकालीन तंत्र इन्हें भी सिकोड़ता है।"),
        "fur":      ("रोएँदार जानवरों के खड़े बाल हवा की मोटी परत रोकते हैं। हवा कुचालक है, गरमी अंदर रहती है।",
                     "रोएँदार जानवर: खड़े बाल → हवा की मोटी परत। हवा कुचालक → गरमी अंदर।"),
        "math":     ("हमारे शरीर के ज़्यादातर बाल अब नहीं रहे, इसलिए रोंगटे उसी पुरानी तरकीब की बस एक निशानी हैं।",
                     "हमारे बाल कम → रोंगटे उसी पुरानी तरकीब की बस एक निशानी हैं।"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🥶 WHY? (हिंदी) — ठंड या डर में रोंगटे खड़े क्यों हो जाते हैं?

हर बाल त्वचा के एक गड्ढे से निकलता है, और उससे एक नन्ही पेशी तिरछी जुड़ी होती है।
❄️ ठंड → पेशी सिकुड़ती है → बाल सीधा खड़ा → त्वचा पर उभार = रोंगटे!
😱 डर → एड्रिनलीन छोड़ने वाला आपातकालीन तंत्र इन्हीं पेशियों को सिकोड़ता है।

यह जानबूझकर नहीं होता — यह चिकनी पेशी है, जो अनैच्छिक होती है।

🐈 रोएँदार जानवर: खड़े बाल हवा की मोटी परत रोकते हैं; हवा ऊष्मा की कुचालक है → गरमी अंदर रहती है।
हमारे ज़्यादातर बाल अब नहीं रहे, इसलिए रोंगटे उसी पुरानी तरकीब की बस एक निशानी हैं।

कक्षा 10 विज्ञान — नियंत्रण एवं समन्वय (चिकनी पेशी: कक्षा 9, ऊतक)। 📘

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Goosebumps #ControlAndCoordination #Class10Science #BoardExams""",
}
