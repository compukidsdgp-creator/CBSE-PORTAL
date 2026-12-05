"""WHY? — Why don't birds sitting on ONE electric wire get electrocuted?  (Class 10 Science · Electricity)
Follows NCERT Class 10 Science, Ch. 'Electricity': current flows through a conductor only when there is a potential
difference across it (I = V/R, Ohm's law); R = ρl/A with ρ(aluminium) = 2.63 × 10⁻⁸ Ω m (NCERT resistivity table).
Both feet touch the same wire a few cm apart, so the potential difference across the bird is tiny and almost no current
flows through it. If a wing touches the earthed pole (or another wire), the potential difference is huge → shock.
Numbers: 4 cm of aluminium conductor of radius 7 mm carrying 100 A (all computed below)."""
import math
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

# ── the numbers (computed, not typed) ──
RHO_AL = 2.63e-8                      # Ω m, NCERT Class 10 resistivity table
GAP = 0.04                            # m between the feet
RADIUS = 0.007                        # m, thick overhead aluminium conductor
I_LINE = 100                          # A in the line
R_GAP = RHO_AL * GAP / (math.pi * RADIUS ** 2)
V_GAP = I_LINE * R_GAP
assert V_GAP < 1e-3                   # narration says "under a millivolt"
V_TXT = f"{V_GAP:.4f}"                # 0.0007

TITLE = "Why don't BIRDS on wires get SHOCKED?"
TAGS = "Class 10 Science"
PLAN_RANK = 9
END_Y = 0.228
BEATS = [
    ("hook",   "This power line is at thousands of volts. A bird sits on it, perfectly fine. Why?",
               "This line is at THOUSANDS of volts… the bird is perfectly FINE. Why?", 3.8),
    ("rule",   "Current flows through anything only when there's a potential difference across it.",
               "Current flows ONLY if there's a POTENTIAL DIFFERENCE across it.", 3.8),
    ("feet",   "Both feet are on the same wire, a few centimetres apart. Same potential.",
               "Both feet on the SAME wire, a few cm apart → SAME potential.", 3.8),
    ("tiny",   "Even with a hundred amperes, four centimetres of thick wire has under a millivolt across it.",
               f"Even at {I_LINE} A, 4 cm of thick wire: V = IR ≈ {V_TXT} V", 4.4),
    ("path",   "So almost no current goes through the bird. It stays in the wire.",
               "So almost NO current goes through the bird. It stays in the wire.", 3.8),
    ("danger", "But if a wing touches the pole, thousands of volts lie across its body. Current rushes through!",
               "Wing touches the POLE → thousands of volts across its body → current rushes through!", 4.6),
    ("math",   "No potential difference, no current. A classic board exam question.",
               "No potential difference → no current. A classic board question!", 3.6),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""🐦 WHY? — Why don't birds sitting on ONE electric wire get electrocuted?

The line is at thousands of volts ⚡… but BOTH feet are on the same wire → same potential.
Current flows only when there is a potential difference.

4 cm of thick aluminium wire, even at {I_LINE} A: V = IR ≈ {V_TXT} V 🤏
→ almost no current through the bird. It stays in the wire.

❗ Wing touches the pole or another wire → thousands of volts across the body → shock.
(That's why you must NEVER touch a fallen or low-hanging wire.)

Electricity — Class 10 Science. 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Electricity #PotentialDifference #OhmsLaw #Class10Science #BoardExam2027 #CBSE"""

# ── geometry (drawing units; c.area(0.35, 0.18, 5.6) shows x −2.45…3.15, y −1.94…2.30) ──
WIRE_Y = 0.0
GROUND = -1.70
PX = 2.75                       # pole
INS = (PX - 0.62, PX - 0.09)    # insulator between the wire and the pole
X_SAFE, X_POLE = -0.55, 1.05    # where the bird sits: middle of the span, then next to the pole
FOOT = 0.32                     # half the foot spacing (drawing units)
RED = "#ff3b5c"


def label(dax, x, y, s, col, a, size=22, ha="center", va="center"):
    if a > 0.01:
        outline(dax.text(x, y, s, color=col, fontsize=size, fontweight="bold", ha=ha, va=va,
                         alpha=min(1, a), zorder=14, linespacing=1.1))


def arrow(dax, p, q, col, a, lw=3, z=9, ms=22):
    if a > 0.01:
        dax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                      alpha=min(1, a), zorder=z))


def bird_parts(x):
    """Key points of the bird (faces left) standing on the wire at x."""
    return {"shoulder": (x + 0.15, 0.95), "body": (x, 0.80), "head": (x - 0.62, 1.22),
            "feet": ((x - FOOT, WIRE_Y), (x + FOOT, WIRE_Y))}


def bird(dax, x, a, wing=0.0, zap=0.0, t=0.0):
    """A small bird facing left; `wing` 0..1 stretches the right wing out to the pole."""
    if a <= 0.01:
        return
    body = "#5aa9e6" if zap < 0.5 else ("#ffe08a" if math.sin(t * 40) > 0 else "#5aa9e6")
    dark = "#2f6fa8"
    P = bird_parts(x)
    # legs + feet gripping the wire
    for sx in (-1, 1):
        dax.plot([x + sx * 0.12, x + sx * FOOT], [0.50, WIRE_Y + 0.06], color=ORANGE, lw=4, alpha=a, zorder=7,
                 solid_capstyle="round")
        fx = x + sx * FOOT
        dax.plot([fx - 0.09, fx, fx + 0.09], [WIRE_Y + 0.03, WIRE_Y + 0.08, WIRE_Y + 0.03], color=ORANGE, lw=4,
                 alpha=a, zorder=7, solid_capstyle="round")
    # tail
    dax.add_patch(Polygon([(x + 0.50, 0.78), (x + 1.10, 0.52), (x + 1.05, 0.72), (x + 0.48, 0.95)], closed=True,
                          facecolor=dark, edgecolor="none", alpha=a, zorder=6))
    dax.add_patch(Ellipse(P["body"], 1.25, 0.78, angle=12, facecolor=body, edgecolor="none", alpha=a, zorder=8))
    dax.add_patch(Ellipse((x - 0.12, 0.68), 0.70, 0.42, angle=8, facecolor="#e8f4ff", edgecolor="none",
                          alpha=a, zorder=8))                                          # belly
    hx, hy = P["head"]
    dax.add_patch(Circle((hx, hy), 0.30, facecolor=body, edgecolor="none", alpha=a, zorder=9))
    dax.add_patch(Polygon([(hx - 0.25, hy + 0.06), (hx - 0.52, hy - 0.04), (hx - 0.24, hy - 0.10)], closed=True,
                          facecolor=GOLD, edgecolor="none", alpha=a, zorder=9))       # beak
    dax.add_patch(Circle((hx - 0.08, hy + 0.07), 0.06, color="#0b1020", alpha=a, zorder=10))
    dax.add_patch(Circle((hx - 0.095, hy + 0.09), 0.02, color="white", alpha=a, zorder=11))
    # wing: folded on the body → stretched out to the pole
    sx_, sy_ = P["shoulder"]
    tip = (lerp(x + 0.55, PX - 0.07, wing), lerp(0.88, 1.20, wing))
    mid_up = (lerp(x + 0.30, (sx_ + tip[0]) / 2, wing), lerp(1.05, 1.62, wing))
    dax.add_patch(Polygon([(sx_ - 0.30, sy_ + 0.02), mid_up, tip, (lerp(x + 0.35, (sx_ + tip[0]) / 2, wing),
                           lerp(0.70, 1.10, wing))], closed=True, facecolor=dark, edgecolor="#1d4d7a", lw=2,
                          alpha=a, zorder=9))


def wire(dax, a, glow=0.0):
    dax.plot([-3.6, INS[0]], [WIRE_Y, WIRE_Y], color="#c9a46a", lw=7, alpha=a, zorder=4, solid_capstyle="butt")
    if glow > 0.01:
        dax.plot([-3.6, INS[0]], [WIRE_Y, WIRE_Y], color=GOLD, lw=16, alpha=0.22 * glow, zorder=3)
    # insulator (white discs) + pole + far side of the line
    for k in range(4):
        xk = INS[0] + 0.07 + k * 0.13
        dax.add_patch(Ellipse((xk, WIRE_Y), 0.09, 0.30, facecolor="#e9eef5", edgecolor="#9aa7b8", lw=1.5,
                              alpha=a, zorder=6))
    dax.plot([INS[0], INS[1]], [WIRE_Y, WIRE_Y], color="#9aa7b8", lw=3, alpha=a, zorder=5)
    dax.add_patch(Rectangle((PX - 0.09, GROUND), 0.18, 1.85 - GROUND, facecolor="#7b6a55", edgecolor="#4f4436",
                            lw=2, alpha=a, zorder=5))
    dax.add_patch(Rectangle((PX - 0.55, 1.55), 1.10, 0.14, facecolor="#7b6a55", edgecolor="#4f4436", lw=2,
                            alpha=a, zorder=5))                                       # cross-arm
    dax.plot([PX + 0.09, 3.6], [WIRE_Y, WIRE_Y], color="#9aa7b8", lw=3, alpha=a, zorder=5)
    dax.plot([-3.6, 3.6], [GROUND, GROUND], color="#6b5a3a", lw=5, alpha=a, zorder=2)


def draw(c):
    dax = c.area(0.35, 0.18, 5.6)
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.35))
    back = ease(c.phase("math", 0.15, 0.55))                  # after the zap: wing folds, bird hops back
    move = ease(c.phase("danger", 0.0, 0.25)) * (1 - back)
    bx = lerp(X_SAFE, X_POLE, move)
    wing = ease(c.phase("danger", 0.22, 0.42)) * (1 - ease(c.phase("math", 0.0, 0.3)))
    zap = 1.0 if (c.at("danger") and c.phase("danger", 0.45, 1.0) > 0 and not c.at("math")) else 0.0

    wire(dax, a0, glow=ease(c.phase("hook", 0.3, 0.6)) * (1 - ease(c.phase("rule", 0.0, 0.3))))
    hv = ease(c.phase("hook", 0.3, 0.6)) * (1 - ease(c.phase("rule", 0.0, 0.3)))
    label(dax, -1.25, -0.55, "THOUSANDS of volts", GOLD, hv, size=24)
    bird(dax, bx, ease(c.phase("hook", 0.2, 0.5)), wing=wing, zap=zap, t=t)

    # beat 2: the rule, as a little picture (high V → low V, current flows)
    ra = ease(c.phase("rule", 0.1, 0.35)) * (1 - ease(c.phase("feet", 0.0, 0.25)))
    if ra > 0.01:
        label(dax, -1.95, 1.95, "high V", GOLD, ra, size=22)
        label(dax, 2.25, 1.95, "low V", CYAN, ra, size=22)
        arrow(dax, (-1.35, 1.95), (1.65, 1.95), GREEN, ra * ease(c.phase("rule", 0.3, 0.6)), lw=4, ms=28)
        label(dax, 0.30, 1.62, "current flows", GREEN, ra * ease(c.phase("rule", 0.3, 0.6)), size=21)

    # beat 3: both feet at the same potential
    fa = ease(c.phase("feet", 0.15, 0.45)) * (1 - ease(c.phase("danger", 0.0, 0.15)))
    if fa > 0.01:
        for sx in (-1, 1):
            fx = X_SAFE + sx * FOOT
            dax.add_patch(Circle((fx, WIRE_Y), 0.10, color=GOLD, alpha=fa, zorder=12))
            label(dax, fx + sx * 0.12, -0.42, "V", GOLD, fa, size=26)
        sa = ease(c.phase("feet", 0.45, 0.75)) * (1 - ease(c.phase("tiny", 0.0, 0.2)))
        label(dax, X_SAFE, -0.95, "same potential", GOLD, sa, size=22)

    # beat 4: zoom on the 4 cm of wire between the feet
    za = ease(c.phase("tiny", 0.0, 0.25)) * (1 - ease(c.phase("path", 0.0, 0.2)))
    if za > 0.01:
        y = -0.80
        x0, x1 = X_SAFE - FOOT, X_SAFE + FOOT
        dax.plot([x0, x1], [y, y], color=WHITE, lw=2.5, alpha=za, zorder=12)
        for xx in (x0, x1):
            dax.plot([xx, xx], [y - 0.1, y + 0.1], color=WHITE, lw=2.5, alpha=za, zorder=12)
        label(dax, X_SAFE, y - 0.33, "4 cm", WHITE, za, size=22)
    ta = ease(c.phase("tiny", 0.15, 0.4)) * (1 - ease(c.phase("danger", 0.0, 0.2)))
    if ta > 0.01:
        c.text(0.5, 0.352, f"R = ρl/A ≈ {R_GAP * 1e6:.1f} millionths of an ohm", size=30, color=WHITE, alpha=ta,
               max_w=0.9)
        c.text(0.5, 0.300, f"V = IR = {I_LINE} × {R_GAP * 1e6:.1f}×10⁻⁶ ≈ {V_TXT} V", size=34, color=GOLD,
               alpha=ease(c.phase("tiny", 0.35, 0.6)) * (1 - ease(c.phase("danger", 0.0, 0.2))), max_w=0.9)

    # beat 5: current stays in the wire; ≈ 0 through the bird
    pa = ease(c.phase("path", 0.05, 0.3)) * (1 - ease(c.phase("danger", 0.0, 0.15)))
    if pa > 0.01:
        for k in range(16):
            f = (k / 16 + 0.18 * (t - c.beat("path")["start"])) % 1.0
            xx = lerp(-2.5, INS[0] - 0.1, f)
            dax.add_patch(Circle((xx, WIRE_Y), 0.075, color=CYAN, alpha=pa, zorder=11))
        label(dax, -1.75, -0.50, "current →", CYAN, pa, size=22)
        oa = ease(c.phase("path", 0.3, 0.55)) * pa
        label(dax, X_SAFE + 0.15, 1.95, "through the bird ≈ 0 A", GREEN, oa, size=22)

    # beat 6: wing touches the earthed pole → big potential difference → current through the body
    da = ease(c.phase("danger", 0.4, 0.55)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    if da > 0.01:
        P = bird_parts(bx)
        path = [(bx - FOOT, WIRE_Y + 0.05), (bx - 0.10, 0.55), P["body"], (bx + 0.85, 1.25), (PX, 1.20),
                (PX, GROUND + 0.05)]
        xs, ys = zip(*path)
        fl = 0.7 + 0.3 * math.sin(t * 37)
        dax.plot(xs, ys, color=RED, lw=14, alpha=0.25 * da * fl, zorder=12, solid_joinstyle="round")
        dax.plot(xs, ys, color="#ffd0d8", lw=4, alpha=da * fl, zorder=13, solid_joinstyle="round")
        label(dax, bx - FOOT - 0.15, -0.42, "V", GOLD, da, size=26)
        label(dax, PX - 0.75, GROUND + 0.30, "0 V (earth)", CYAN, da, size=22)
    dl = ease(c.phase("danger", 0.45, 0.6)) * (1 - ease(c.phase("math", 0.0, 0.15)))
    label(dax, -1.05, 1.95, "thousands of volts\nacross the body!", RED, dl, size=23)

    # beat 7: the rule
    ma = ease(c.phase("math", 0.45, 0.7)) * (1 - ease(c.phase("end", 0.0, 0.3)))
    label(dax, -1.05, 1.95, "ΔV = 0  →  I = 0", GREEN, ma, size=28)
    c.steps([("same wire → same potential", 0.05, WHITE),
             ("No potential difference, no current", 0.35, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "तार पर चिड़िया सुरक्षित क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("इस बिजली के तार पर हज़ारों वोल्ट हैं। फिर भी चिड़िया आराम से बैठी है। क्यों?",
                   "तार पर हज़ारों वोल्ट… फिर भी चिड़िया आराम से! क्यों?"),
        "rule":   ("विद्युत धारा तभी बहती है, जब दो बिंदुओं के बीच विभवांतर हो।",
                   "धारा तभी बहती है, जब विभवांतर हो।"),
        "feet":   ("चिड़िया के दोनों पैर एक ही तार पर हैं, कुछ सेंटीमीटर दूर। दोनों का विभव बराबर।",
                   "दोनों पैर एक ही तार पर, कुछ cm दूर → विभव बराबर"),
        "tiny":   ("सौ एम्पियर धारा हो, तब भी चार सेंटीमीटर मोटे तार पर एक मिलीवोल्ट से कम विभवांतर है।",
                   f"{I_LINE} A पर भी, 4 cm मोटा तार: V = IR ≈ {V_TXT} V"),
        "path":   ("इसलिए चिड़िया के शरीर से लगभग कोई धारा नहीं बहती। धारा तार में ही रहती है।",
                   "चिड़िया से लगभग कोई धारा नहीं। धारा तार में ही रहती है।"),
        "danger": ("पर अगर पंख खंभे को छू जाए, तो शरीर पर हज़ारों वोल्ट का विभवांतर। धारा बह निकलती है!",
                   "पंख खंभे से छुआ → शरीर पर हज़ारों वोल्ट → धारा बह निकली!"),
        "math":   ("विभवांतर नहीं, तो धारा नहीं। बोर्ड परीक्षा का पसंदीदा प्रश्न।",
                   "विभवांतर नहीं → धारा नहीं। बोर्ड का पसंदीदा प्रश्न!"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""🐦 WHY? (हिंदी) — बिजली के एक तार पर बैठी चिड़िया को करंट क्यों नहीं लगता?

तार पर हज़ारों वोल्ट हैं ⚡… पर चिड़िया के दोनों पैर एक ही तार पर → दोनों का विभव बराबर।
विद्युत धारा तभी बहती है, जब विभवांतर हो।

4 cm मोटा एल्युमिनियम तार, {I_LINE} A धारा पर भी: V = IR ≈ {V_TXT} V 🤏
→ चिड़िया के शरीर से लगभग कोई धारा नहीं। धारा तार में ही रहती है।

❗ पंख खंभे या दूसरे तार को छू जाए → शरीर पर हज़ारों वोल्ट → करंट।
(इसीलिए गिरे हुए या नीचे लटकते तार को कभी न छुएँ।)

विद्युत — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने दोस्तों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Science #Electricity #BoardExam2027""",
}
