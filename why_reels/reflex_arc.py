"""WHY? — Why do we pull our hand back BEFORE the brain feels the pain?  (Class 10 Science · Control and Coordination)

NCERT (Class 10, Control and Coordination, 'What happens in reflex actions?'): the heat-detecting nerves connect to the
nerves that move muscles in the SPINAL CORD (receptor → sensory neuron → relay neuron → motor neuron → muscle);
"the information input also goes on to reach the brain" — so the hand moves first and the pain is felt after.
"""
import math
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why does your hand jerk back BEFORE the pain?"
TAGS = "Class 10 Science"
PLAN_RANK = 13
END_Y = 0.400
BEATS = [
    ("hook",    "Touch a hot pan, and your hand jerks back before you even feel the pain. Why?",
                "Touch a hot pan → your hand jerks back BEFORE you feel the pain. Why?", 4.2),
    ("receptor", "Heat receptors in your skin fire a message along a sensory nerve.",
                "Heat RECEPTORS in the skin fire → message runs along a SENSORY nerve.", 4.0),
    ("spinal",  "But the message reaches the spinal cord first, not the brain.",
                "It reaches the SPINAL CORD first… not the brain.", 3.6),
    ("relay",   "There, a relay neuron passes it straight to a motor nerve.",
                "A RELAY neuron passes it straight to a MOTOR nerve.", 3.6),
    ("muscle",  "The motor nerve makes the arm muscle contract. The hand pulls away!",
                "MOTOR nerve → arm MUSCLE contracts → hand pulls away!", 4.0),
    ("brain",   "Meanwhile, the message also travels up to the brain. Only then do you feel the pain.",
                "Meanwhile it ALSO goes UP to the brain → only THEN you feel pain.", 4.8),
    ("why",     "The brain's route is longer, and thinking takes time. The spinal shortcut skips both.",
                "Brain route: longer + thinking takes time. The spinal SHORTCUT skips both!", 4.8),
    ("math",    "This shortcut is the reflex arc. A favourite board exam diagram!",
                "This shortcut = the REFLEX ARC. A favourite board-exam diagram!", 4.4),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
ARC = ["receptor", "sensory neuron", "relay neuron", "motor neuron", "muscle"]   # NCERT's reflex arc, in order
CAPTION = """⚡ WHY? — Why do we pull our hand back BEFORE the brain feels the pain?

🔥 Touch a hot pan → heat receptors in the skin fire
→ message runs along a SENSORY nerve to the SPINAL CORD (not the brain!)
→ a RELAY neuron passes it straight to a MOTOR nerve
→ arm MUSCLE contracts → hand pulls away ✋

🧠 The message ALSO goes up to the brain — only then do you feel the pain.
Brain route = longer + thinking takes time. The spinal shortcut skips both.

This shortcut is the REFLEX ARC:
""" + " → ".join(ARC) + """

Control and Coordination — Class 10 Science. A favourite board-exam diagram! 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #ReflexArc #ReflexAction #SpinalCord #Class10Science #CBSE #BoardExams"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
STEP1 = " → ".join(["receptor", "sensory", "relay", "motor", "muscle"])
STEP2 = "REFLEX ARC: action before pain"
HI_LABELS = {
    "brain": "मस्तिष्क", "spinal\ncord": "मेरु-\nरज्जु", "HOT!": "गरम!", "receptor": "ग्राही",
    "sensory nerve": "संवेदी तंत्रिका", "not the\nbrain (yet)": "अभी मस्तिष्क\nनहीं", "relay neuron": "रिले न्यूरॉन",
    "motor nerve": "प्रेरक तंत्रिका", "muscle contracts": "पेशी सिकुड़ी", "moves": "हाथ हटा", "OUCH!": "दर्द!",
    "shortcut: no thinking": "छोटा रास्ता: सोचना नहीं", "long route\n+ thinking": "लंबा रास्ता\n+ सोचना",
    STEP1: " → ".join(["ग्राही", "संवेदी", "रिले", "प्रेरक", "पेशी"]),
    STEP2: "प्रतिवर्ती चाप: दर्द से पहले क्रिया",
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


# ── geometry (drawing units; camera width 7.0) ──
PIVOT = np.array([0.95, -0.95])                    # shoulder: the arm swings up about this point
SENSORY = [(-2.55, -0.62), (-1.7, -0.42), (-0.2, -0.36), (1.2, -0.36), (1.58, -0.36)]
RELAY = [(1.70, -0.40), (1.86, -0.62), (1.70, -0.86)]
MOTOR = [(1.58, -0.90), (1.2, -1.52), (-0.1, -1.52), (-0.75, -1.20)]
UP = [(1.86, -0.36), (1.86, 0.55), (1.86, 1.15), (1.80, 1.55)]
CORD_X, CORD_W, CORD_Y0, CORD_Y1 = 1.78, 0.52, -2.15, 1.35
BRAIN = (1.80, 1.95)


def lift(c):
    """Arm angle (degrees) — swings up when the muscle contracts."""
    return -16 * ease(c.phase("muscle", 0.45, 0.85))     # negative = hand swings UP, away from the pan


def rot(pts, deg, limit=PIVOT[0]):
    """Rotate the arm-side points (x < shoulder) about the shoulder; leave the cord side fixed."""
    a = math.radians(deg)
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    out = []
    for p in np.atleast_2d(np.asarray(pts, float)):
        out.append(PIVOT + R @ (p - PIVOT) if p[0] < limit else p)
    return np.array(out)


def along(pts, f):
    """Point a fraction f (0..1) of the way along a polyline, by length."""
    pts = np.asarray(pts, float)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = max(0.0, min(1.0, f)) * seg.sum()
    for i, L in enumerate(seg):
        if s <= L or i == len(seg) - 1:
            return pts[i] + (pts[i + 1] - pts[i]) * (s / max(L, 1e-9))
        s -= L


def partial(pts, f):
    """The first fraction f of a polyline (for drawing a nerve 'lighting up')."""
    pts = np.asarray(pts, float)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s, out = max(0.0, min(1.0, f)) * seg.sum(), [pts[0]]
    for i, L in enumerate(seg):
        if s >= L:
            out.append(pts[i + 1]); s -= L
        else:
            out.append(pts[i] + (pts[i + 1] - pts[i]) * (s / max(L, 1e-9))); break
    return np.array(out)


def nerve(dax, pts, col, a, lit):
    pts = np.asarray(pts, float)
    dax.plot(pts[:, 0], pts[:, 1], color=col, lw=3, alpha=0.35 * a, zorder=5, solid_capstyle="round")
    if lit > 0:
        q = partial(pts, lit)
        dax.plot(q[:, 0], q[:, 1], color=col, lw=6, alpha=a, zorder=6, solid_capstyle="round")


def pulse(dax, pts, f, col, a):
    if 0 < f < 1 and a > 0:
        p = along(pts, f)
        dax.add_patch(Circle(p, 0.17, color=col, alpha=0.30 * a, zorder=9))
        dax.add_patch(Circle(p, 0.09, color=WHITE, alpha=a, zorder=10))


def lab(dax, x, y, s, col, a, size=21, ha="center"):
    if a > 0.01:
        size = size * 1.1 if _lang() == "hi" else size          # Devanagari reads smaller at the same point size
        outline(dax.text(x, y, L(s), ha=ha, va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=11))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(-0.15, -0.15, 7.0)
    t = c.t
    a0 = ease(c.phase("hook", 0.0, 0.3))
    deg = lift(c)

    # spinal cord (column) + brain
    hi_cord = ease(c.phase("spinal", 0.0, 0.4))
    dax.add_patch(FancyBboxPatch((CORD_X - CORD_W / 2, CORD_Y0), CORD_W, CORD_Y1 - CORD_Y0,
                                 boxstyle="round,pad=0,rounding_size=0.22", facecolor="#2a2f55",
                                 edgecolor=GOLD if hi_cord > 0.5 else "#6b74b8", lw=2.5 + 1.5 * hi_cord,
                                 alpha=a0, zorder=3))
    brain_on = ease(c.phase("brain", 0.55, 0.8))
    dax.add_patch(Ellipse(BRAIN, 1.9, 1.15, facecolor="#5a3a7a" if brain_on < 0.5 else "#8a4fc0",
                          edgecolor=PURPLE, lw=2.5 + 2 * brain_on, alpha=a0 * (0.55 + 0.45 * brain_on),
                          zorder=3))
    for k in range(3):                                   # brain folds
        xs = np.linspace(-0.7, 0.7, 40)
        dax.plot(BRAIN[0] + xs, BRAIN[1] - 0.3 + 0.3 * k + 0.07 * np.sin(9 * xs + k), color="#2a1a40", lw=2,
                 alpha=a0 * 0.7, zorder=4)
    lab(dax, BRAIN[0], BRAIN[1], "brain", WHITE, a0, size=24)
    lab(dax, CORD_X + 0.42, -1.75, "spinal\ncord", GOLD if hi_cord > 0.5 else LTGREY, a0, size=21, ha="left")

    # hot pan + steam
    dax.add_patch(Polygon([[-3.45, -1.95], [-1.75, -1.95], [-1.95, -2.25], [-3.25, -2.25]], closed=True,
                          facecolor="#55606e", edgecolor="#9aa5b4", lw=2, alpha=a0, zorder=3))
    dax.plot([-1.75, -0.95], [-2.02, -2.1], color="#3a2a1a", lw=7, alpha=a0, zorder=3, solid_capstyle="round")
    for k in range(3):
        ys = np.linspace(-1.85, -1.3, 30)
        x0 = -3.05 + 0.45 * k
        dax.plot(x0 + 0.08 * np.sin(8 * ys + 5 * t + k), ys, color="#ff9f43", lw=2.5,
                 alpha=a0 * 0.75 * (1 - 0.6 * ease(c.phase("muscle", 0.5, 0.9))), zorder=2)
    lab(dax, -3.35, -1.35, "HOT!", "#ff9f43", a0 * (1 - ease(c.phase("receptor", 0.5, 0.9))), size=24, ha="left")

    # arm (forearm + hand), muscle — all rotate together about the shoulder
    arm = rot([[-2.3, -0.80], [PIVOT[0], -0.72], [PIVOT[0], -1.18], [-2.3, -1.10]], deg)
    dax.add_patch(Polygon(arm, closed=True, facecolor="#e0a77a", edgecolor="#a86a42", lw=2.5, alpha=a0, zorder=4))
    hand = rot([[-2.6, -1.0]], deg)[0]
    dax.add_patch(Ellipse(hand, 0.85, 0.5, angle=deg, facecolor="#eab48a", edgecolor="#a86a42", lw=2.5,
                          alpha=a0, zorder=4))
    for k in range(3):                                    # fingers pointing down to the pan
        f0 = rot([[-2.85 + 0.2 * k, -1.15]], deg)[0]
        f1 = rot([[-2.9 + 0.2 * k, -1.55]], deg)[0]
        dax.plot([f0[0], f1[0]], [f0[1], f1[1]], color="#eab48a", lw=9, alpha=a0, zorder=4, solid_capstyle="round")
    flex = ease(c.phase("muscle", 0.3, 0.6))
    mus = rot([[-0.75, -0.95]], deg)[0]
    dax.add_patch(Ellipse(mus, 1.25, 0.42 + 0.2 * flex, angle=deg, facecolor=PINK, edgecolor="#b8336e", lw=2,
                          alpha=a0 * (0.45 + 0.55 * flex), zorder=5))

    # receptor at the fingertip
    ra = ease(c.phase("receptor", 0.0, 0.25))
    tip = rot([[-2.75, -1.45]], deg)[0]
    if ra > 0:
        glow = 0.5 + 0.5 * math.sin(10 * t)
        dax.add_patch(Circle(tip, 0.12 + 0.06 * glow, color=CYAN, alpha=a0 * ra, zorder=8))

    # nerves (light up as the signal passes) + pulses
    sens, mot = rot(SENSORY, deg), rot(MOTOR, deg)
    p_s = c.phase("receptor", 0.25, 0.95)
    p_r = c.phase("relay", 0.15, 0.7)
    p_m = c.phase("muscle", 0.0, 0.45)
    p_u = c.phase("brain", 0.05, 0.6)
    nerve(dax, sens, CYAN, a0, p_s)
    nerve(dax, RELAY, GOLD, a0, p_r)
    nerve(dax, mot, PINK, a0, p_m)
    nerve(dax, UP, PURPLE, a0 * ease(c.phase("brain", 0.0, 0.1)), p_u)
    pulse(dax, sens, p_s, CYAN, a0)
    pulse(dax, RELAY, p_r, GOLD, a0)
    pulse(dax, mot, p_m, PINK, a0)
    pulse(dax, UP, p_u, PURPLE, a0)

    # labels, each in its own beat
    ws = c.phase("why", 0.0, 0.15)
    lab(dax, -1.5, 0.0 + 0.75 * ease(c.phase("muscle", 0.45, 0.85)), "sensory nerve", CYAN, ease(c.phase("receptor", 0.3, 0.6)) * (1 - ease(ws)))
    lab(dax, -2.65, -0.15, "receptor", CYAN, ease(c.phase("receptor", 0.05, 0.3)) * (1 - ease(c.phase("spinal", 0, 0.3))))
    lab(dax, 0.75, 0.75, "not the\nbrain (yet)", WHITE,
        ease(c.phase("spinal", 0.35, 0.65)) * (1 - ease(c.phase("relay", 0.0, 0.3))), size=20)
    lab(dax, 0.75, 0.25, "relay neuron", GOLD, ease(c.phase("relay", 0.05, 0.3)) * (1 - ease(ws)))
    if c.at("relay"):
        dax.annotate("", xy=(1.66, -0.5), xytext=(1.05, 0.08),
                     arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.5, alpha=ease(c.phase("relay", 0.1, 0.3)) * (1 - ease(ws))),
                     zorder=11)
    lab(dax, 0.6, -1.85, "motor nerve", PINK, ease(c.phase("muscle", 0.0, 0.25)) * (1 - ease(ws)))
    lab(dax, -1.1, -1.75, "muscle contracts", PINK, ease(c.phase("muscle", 0.35, 0.6)) * (1 - ease(ws)), size=20)

    # order badges: 1 hand moves, 2 pain felt
    b1 = back_out(c.phase("muscle", 0.75, 0.95))
    if b1 > 0:
        p = rot([[-2.6, -0.2]], deg)[0]
        dax.add_patch(Circle(p + [0, 0.55], 0.26 * min(1, b1), color=GREEN, alpha=a0, zorder=11))
        dax.text(p[0], p[1] + 0.55, "1", ha="center", va="center", fontsize=22, color=NAVY, fontweight="bold", alpha=min(1, b1), zorder=12)
        lab(dax, p[0] + 0.9, p[1] + 0.55, "moves", GREEN, min(1, b1), size=21)
    b2 = back_out(c.phase("brain", 0.65, 0.9))
    if b2 > 0:
        dax.add_patch(Circle((BRAIN[0] - 1.55, BRAIN[1] + 0.35), 0.26 * min(1, b2), color=GOLD, alpha=a0, zorder=11))
        dax.text(BRAIN[0] - 1.55, BRAIN[1] + 0.35, "2", ha="center", va="center", fontsize=22, color=NAVY, fontweight="bold", alpha=min(1, b2), zorder=12)
        lab(dax, BRAIN[0] - 1.55, BRAIN[1] - 0.25, "OUCH!", GOLD, min(1, b2), size=26)

    # "why": short loop vs long route
    if ws > 0:
        wa = ease(ws)
        loop = np.vstack([sens, RELAY, mot])
        dax.plot(loop[:, 0], loop[:, 1], color=GREEN, lw=8, alpha=0.75 * wa, zorder=7, solid_capstyle="round")
        lab(dax, -0.75, -1.8, "shortcut: no thinking", GREEN, wa, size=21)
        uu = np.asarray(UP)
        dax.plot(uu[:, 0] + 0.0, uu[:, 1], color=PURPLE, lw=8, alpha=0.55 * wa, zorder=7)
        lab(dax, 0.2, 1.05, "long route\n+ thinking", PURPLE, ease(c.phase("why", 0.3, 0.5)), size=21)

    c.steps([(L(STEP1), 0.05, WHITE), (L(STEP2), 0.4, GOLD)], ys=(0.345, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "दर्द से पहले हाथ क्यों हटे?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("गरम तवा छुआ, और दर्द महसूस होने से पहले ही हाथ झटके से हट गया। ऐसा क्यों?",
                     "गरम तवा छुआ → दर्द से पहले ही हाथ हट गया। क्यों?"),
        "receptor": ("त्वचा के ग्राही गरमी पहचानते हैं, और संवेदी तंत्रिका से संदेश भेजते हैं।",
                     "त्वचा के ग्राही → संवेदी तंत्रिका से संदेश"),
        "spinal":   ("लेकिन यह संदेश पहले मस्तिष्क तक नहीं, मेरुरज्जु तक पहुँचता है।",
                     "संदेश पहले मेरुरज्जु तक… मस्तिष्क तक नहीं"),
        "relay":    ("वहाँ एक रिले न्यूरॉन उसे सीधे प्रेरक तंत्रिका को दे देता है।",
                     "रिले न्यूरॉन → सीधे प्रेरक तंत्रिका को"),
        "muscle":   ("प्रेरक तंत्रिका बाँह की पेशी को सिकोड़ती है, और हाथ हट जाता है!",
                     "प्रेरक तंत्रिका → पेशी सिकुड़ी → हाथ हटा!"),
        "brain":    ("इसी बीच संदेश ऊपर मस्तिष्क तक भी जाता है। तभी हमें दर्द महसूस होता है।",
                     "संदेश ऊपर मस्तिष्क तक → तभी दर्द महसूस"),
        "why":      ("मस्तिष्क वाला रास्ता लंबा है, और सोचने में समय लगता है। छोटा रास्ता दोनों बचाता है।",
                     "लंबा रास्ता + सोचने में समय। छोटा रास्ता दोनों बचाता है!"),
        "math":     ("इसी छोटे रास्ते को प्रतिवर्ती चाप कहते हैं। बोर्ड परीक्षा का पसंदीदा चित्र!",
                     "यही छोटा रास्ता = प्रतिवर्ती चाप। बोर्ड परीक्षा का पसंदीदा चित्र!"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚡ WHY? (हिंदी) — दर्द महसूस होने से पहले ही हाथ क्यों हट जाता है?

🔥 गरम तवा छुआ → त्वचा के ग्राही गरमी पहचानते हैं
→ संदेश संवेदी तंत्रिका से मेरुरज्जु तक जाता है (मस्तिष्क तक नहीं!)
→ रिले न्यूरॉन उसे सीधे प्रेरक तंत्रिका को देता है
→ बाँह की पेशी सिकुड़ती है → हाथ हट जाता है ✋

🧠 संदेश ऊपर मस्तिष्क तक भी जाता है — तभी दर्द महसूस होता है।
मस्तिष्क का रास्ता लंबा है और सोचने में समय लगता है; मेरुरज्जु का छोटा रास्ता दोनों बचाता है।

यही छोटा रास्ता प्रतिवर्ती चाप है:
ग्राही → संवेदी न्यूरॉन → रिले न्यूरॉन → प्रेरक न्यूरॉन → पेशी

कक्षा 10 विज्ञान — नियंत्रण एवं समन्वय। बोर्ड परीक्षा का पसंदीदा चित्र! 📘

💾 सेव करें · 📤 अपने बायो ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #ReflexArc #Class10Science #CBSE""",
}
