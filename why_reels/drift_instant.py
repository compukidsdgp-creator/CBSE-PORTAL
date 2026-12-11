"""WHY? — Electrons drift at ~1 mm/s, so why does the bulb light instantly?  (Class 12 Physics, Current Electricity)"""
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, FancyArrowPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

# ── numbers (NCERT Class 12, Ch 3, Example 3.1: copper, n = 8.5×10²⁸ m⁻³, A = 1.0×10⁻⁷ m², I = 1.5 A) ──
I_AMP, N_CU, E_CH, AREA = 1.5, 8.5e28, 1.6e-19, 1.0e-7
VD = I_AMP / (N_CU * E_CH * AREA)                  # m/s  → 1.10e-3
VD_MM = VD * 1e3                                   # 1.1 mm/s
WIRE_M = 3.0                                       # switch → bulb
T_MIN = WIRE_M / VD / 60                           # ≈ 45 min
C_LIGHT = 3.0e8
T_NS = WIRE_M / C_LIGHT * 1e9                      # ≈ 10 ns
VD_S, MIN_S, NS_S = f"{VD_MM:.1f}", f"{T_MIN:.0f}", f"{T_NS:.0f}"

TITLE = "Why does the bulb light INSTANTLY?"
TAGS = "Class 12 Physics"
PLAN_RANK = 14
END_Y = 0.228
BEATS = [
    ("hook",     "Electrons crawl slower than an ant. So why does a bulb light instantly?",
                 "Electrons crawl slower than an ANT… so why does the bulb light INSTANTLY?", 3.0),
    ("slow",     "Drift speed in a copper wire? About one millimetre per second.",
                 f"1.5 A in a copper wire (A = 0.1 mm²): v_d = I/(neA) ≈ {VD_S} mm/s", 5.0),
    ("wait",     "From the switch, an electron needs forty five minutes to reach the bulb.",
                 f"Switch → bulb: {WIRE_M:.0f} m at {VD_S} mm/s ≈ {MIN_S} MINUTES!", 5.2),
    ("full",     "The secret: the wire is already full of free electrons, even in the bulb.",
                 "The secret: the wire is ALREADY full of free electrons — even inside the bulb.", 4.6),
    ("field",    "Switch on. The electric field spreads through the circuit at nearly light speed.",
                 "Switch ON → the electric FIELD spreads at nearly the speed of light (≈ 3×10⁸ m/s).", 5.0),
    ("together", "Every electron, even in the filament, starts drifting at once. Glow!",
                 "EVERY electron — even in the filament — starts drifting at once → GLOW!", 5.2),
    ("pipe",     "Like a tube full of marbles: push one in, one pops out at once.",
                 "Like a tube full of marbles: push one IN → one pops OUT at once.", 4.8),
    ("math",     "Slow electrons, fast field. Current starts in about ten nanoseconds.",
                 f"Slow electrons (~{VD_S} mm/s), fast field → current everywhere in ≈ {NS_S} ns.", 5.0),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""💡 WHY? — Electrons crawl at ~1 mm/s… so why does the bulb light INSTANTLY?

Drift speed v_d = I/(neA): 1.5 A in a copper wire → only ≈ {VD_S} mm/s 🐌
At that speed, 3 m of wire would take ≈ {MIN_S} minutes!

The secret: the wire is ALREADY full of free electrons — even inside the bulb 🔁
Switch on → the electric field spreads at nearly the speed of light ⚡
Every electron starts drifting at the same instant → current in ≈ {NS_S} ns ✅

The FIELD travels fast, not the electrons.

Current Electricity — Class 12 Physics (NCERT Example 3.1). 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #DriftVelocity #CurrentElectricity #Class12Physics #Physics #CBSE #BoardExams"""

# ── the circuit: a rectangle; battery on the left side, switch below it, bulb on the right side ──
X0, X1, Y0, Y1 = -2.6, 2.6, -1.6, 1.6
W_, H_ = X1 - X0, Y1 - Y0
PER = 2 * W_ + 2 * H_
S_BULB = 0.5                                       # bulb is exactly opposite the battery
S_SWITCH = 0.85 / PER                              # switch sits just below the battery on the left side
NE = 44                                            # electrons drawn


def on_loop(s):
    """Point at fraction s of the loop, starting at the battery (left middle) and going ANTICLOCKWISE
    (down the left side, along the bottom, up the right side, back along the top) — the electron direction."""
    d = (s % 1.0) * PER
    if d < H_ / 2:
        return X0, -d
    d -= H_ / 2
    if d < W_:
        return X0 + d, Y0
    d -= W_
    if d < H_:
        return X1, Y0 + d
    d -= H_
    if d < W_:
        return X1 - d, Y1
    d -= W_
    return X0, Y1 - d


def speed(c, t):
    """Visual drift speed (loop fractions per second) — exaggerated, but it stops when the switch is open."""
    b = {k: c.beat(k) for k in ("slow", "full", "field", "together")}
    v0 = 0.035
    if t < b["slow"]["start"]:
        return v0
    if t < b["full"]["start"]:                    # slow down to a crawl to make the point
        f = min(1, (t - b["slow"]["start"]) / 1.2)
        return lerp(v0, 0.004, f)
    if t < b["together"]["start"]:                # switch open, then the field is still arriving
        return 0.0
    return v0


def offset(c, t):
    ts = np.linspace(0, max(t, 1e-3), 600)
    return float(np.trapezoid([speed(c, x) for x in ts], ts)) if t > 0 else 0.0


def path_xy(s0, s1, n=80):
    ss = np.linspace(s0, s1, n)
    pts = np.array([on_loop(s) for s in ss])
    return pts[:, 0], pts[:, 1]


def bulb(dax, glow, a):
    for r, al in ((0.85, 0.10), (0.62, 0.18), (0.44, 0.32)):
        dax.add_patch(Circle((X1, 0), r, color=GOLD, alpha=al * glow * a, zorder=4, lw=0))
    face = "#fff3b0" if glow > 0.5 else "#3a3a4a"
    dax.add_patch(Circle((X1, 0), 0.32, facecolor=face, edgecolor=GOLD, lw=3, alpha=a, zorder=8))
    dax.plot([X1 - 0.13, X1 - 0.04, X1 + 0.04, X1 + 0.13], [-0.1, 0.1, -0.1, 0.1], color=PINK if glow > 0.5 else GREY,
             lw=2.5, alpha=a, zorder=9)


def draw(c):
    dax = c.area(0.0, 0.2, 6.4)
    t = c.t
    pipe = ease(c.phase("pipe", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    ca = ease(c.phase("hook", 0.05, 0.35)) * (1 - pipe)
    switch_closed = 1 - ease(c.phase("full", 0.0, 0.15)) + ease(c.phase("field", 0.05, 0.2))
    glow = (1 - ease(c.phase("full", 0.0, 0.15))) + ease(c.phase("together", 0.0, 0.15))
    if ca > 0.01:
        # wires
        dax.add_patch(Rectangle((X0, Y0), W_, H_, fill=False, edgecolor="#5b6b8c", lw=9, alpha=ca, zorder=3))
        # electrons
        off = offset(c, t)
        k0 = S_SWITCH + 0.012 - offset(c, c.beat("slow")["start"])   # the gold one is at the switch when "slow" begins
        ea = ca * (1 - 0.0)
        for k in range(NE):
            s = (k0 + k / NE + off) % 1.0
            x, y = on_loop(s)
            if k == 0 and c.at("slow") and not c.at("full"):
                continue
            dax.add_patch(Circle((x, y), 0.085, color=CYAN, alpha=ea * 0.95, zorder=6, lw=0))
        # the gold electron (slow → wait)
        ga = ease(c.phase("slow", 0.0, 0.2)) * (1 - ease(c.phase("full", 0.0, 0.2))) * ca
        if ga > 0:
            sg = (k0 + off) % 1.0
            if c.at("wait"):
                xs, ys = path_xy(sg, S_BULB)
                dax.plot(xs, ys, color=GOLD, lw=4, ls=(0, (4, 3)), alpha=ga * ease(c.phase("wait", 0.05, 0.35)), zorder=5)
            x, y = on_loop(sg)
            dax.add_patch(Circle((x, y), 0.16, color=GOLD, alpha=ga, zorder=7, lw=0))
            outline(dax.text(x + 0.25, y + 0.35, "e⁻", fontsize=24, color=GOLD, fontweight="bold", alpha=ga, zorder=9))
        # battery (covers the wire under it)
        dax.add_patch(Rectangle((X0 - 0.4, -0.25), 0.8, 0.5, facecolor=NAVY, edgecolor="none", zorder=7, alpha=ca))
        dax.plot([X0 - 0.38, X0 + 0.38], [0.13, 0.13], color=GOLD, lw=5, alpha=ca, zorder=8)
        dax.plot([X0 - 0.2, X0 + 0.2], [-0.13, -0.13], color=GOLD, lw=10, alpha=ca, zorder=8)
        outline(dax.text(X0 + 0.5, 0.42, "+", fontsize=22, color=GOLD, fontweight="bold", ha="center", va="center",
                         alpha=ca, zorder=9))
        outline(dax.text(X0 + 0.5, -0.42, "−", fontsize=22, color=GOLD, fontweight="bold", ha="center", va="center",
                         alpha=ca, zorder=9))
        # switch on the left side, below the battery
        sy0, sy1 = -0.7, -1.15
        dax.add_patch(Rectangle((X0 - 0.3, sy1), 0.6, sy0 - sy1, facecolor=NAVY, edgecolor="none", zorder=7, alpha=ca))
        for yy in (sy0, sy1):
            dax.add_patch(Circle((X0, yy), 0.07, color=WHITE, alpha=ca, zorder=9))
        ang = np.radians(lerp(35, 0, min(1, switch_closed)))
        L = sy0 - sy1
        dax.plot([X0, X0 + L * np.sin(ang)], [sy1, sy1 + L * np.cos(ang)], color=WHITE, lw=4, alpha=ca, zorder=9,
                 solid_capstyle="round")
        sw = ease(c.phase("full", 0.1, 0.4)) * (1 - ease(c.phase("together", 0.0, 0.2)))
        if sw > 0:
            label = "switch ON" if c.at("field") else "switch OFF"
            outline(dax.text(X0 + 0.45, -0.92, label, fontsize=20, color=PINK if not c.at("field") else GREEN,
                             fontweight="bold", ha="left", va="center", alpha=sw * ca, zorder=9))
        bulb(dax, min(1, glow), ca)
        outline(dax.text(X1 - 0.55, 0.0, "bulb", fontsize=20, color=GOLD, fontweight="bold", ha="right", va="center",
                         alpha=ca * (1 - ease(c.phase("slow", 0.0, 0.2))) + ca * ease(c.phase("full", 0.2, 0.5)) *
                         (1 - ease(c.phase("together", 0.0, 0.2))), zorder=9))

        # field front: from the battery both ways round the loop, meeting at the bulb
        fa = ease(c.phase("field", 0.25, 0.6))
        fade = 1 - ease(c.phase("together", 0.3, 0.7))
        if fa > 0 and fade > 0:
            for s0, s1 in ((0.0, S_BULB * fa), (1.0, 1.0 - S_BULB * fa)):
                xs, ys = path_xy(s0, s1)
                dax.plot(xs, ys, color=GOLD, lw=16, alpha=0.30 * fade * ca, zorder=4, solid_capstyle="round")
                dax.plot(xs, ys, color=GOLD, lw=5, alpha=0.85 * fade * ca, zorder=5, solid_capstyle="round")
                fx, fy = on_loop(s1)
                if fa < 1:
                    dax.add_patch(Circle((fx, fy), 0.22, color=WHITE, alpha=0.9 * ca, zorder=8, lw=0))
        # E arrows (clockwise = conventional current) and electron drift (anticlockwise) once all is flowing
        da = ease(c.phase("together", 0.3, 0.6)) * (1 - ease(c.phase("pipe", 0.0, 0.1)))
        if da > 0:
            for (xa, ya, dx) in ((-0.9, Y1 + 0.42, 0.9), (0.9, Y0 - 0.42, -0.9)):
                dax.add_patch(FancyArrowPatch((xa - dx / 2, ya), (xa + dx / 2, ya), arrowstyle="-|>", mutation_scale=28,
                                              color=GOLD, lw=4, alpha=da * ca, zorder=9))
            outline(dax.text(-1.75, Y1 + 0.42, "E", fontsize=26, color=GOLD, fontweight="bold", ha="center",
                             va="center", alpha=da * ca, zorder=9))
            outline(dax.text(1.9, Y0 - 0.42, "E", fontsize=26, color=GOLD, fontweight="bold", ha="center",
                             va="center", alpha=da * ca, zorder=9))
            outline(dax.text(0.9, Y1 + 0.42, "← e⁻ drift", fontsize=21, color=CYAN, fontweight="bold", ha="left",
                             va="center", alpha=da * ca, zorder=9))

        # centre read-outs
        def centre(s1, s2, a, col1=WHITE, col2=GOLD, z1=30, z2=26):
            if a <= 0:
                return
            outline(dax.text(0, 0.38, s1, fontsize=z1, color=col1, fontweight="bold", ha="center", va="center",
                             alpha=a * ca, zorder=9))
            if s2:
                outline(dax.text(0, -0.42, s2, fontsize=z2, color=col2, fontweight="bold", ha="center", va="center",
                                 alpha=a * ca, zorder=9))
        centre("drift speed", f"≈ {VD_S} mm/s", ease(c.phase("slow", 0.2, 0.45)) * (1 - ease(c.phase("wait", 0.0, 0.1))),
               z2=34)
        centre(f"{WIRE_M:.0f} m of wire", f"≈ {MIN_S} minutes!",
               ease(c.phase("wait", 0.1, 0.35)) * (1 - ease(c.phase("full", 0.0, 0.15))), col2=PINK, z2=34)
        centre("free electrons", "everywhere",
               ease(c.phase("full", 0.3, 0.6)) * (1 - ease(c.phase("field", 0.0, 0.15))), col1=CYAN, col2=CYAN)
        centre("electric field", r"≈ $3\times10^{8}$ m/s",
               ease(c.phase("field", 0.3, 0.55)) * (1 - ease(c.phase("together", 0.0, 0.15))), z2=30)
        centre("all start together", f"current in ≈ {NS_S} ns",
               ease(c.phase("together", 0.2, 0.45)) * (1 - ease(c.phase("pipe", 0.0, 0.1))), col1=GREEN)

    # marbles in a tube
    if pipe > 0.01:
        n, sp, r = 9, 0.5, 0.21
        x_left = -(n - 1) * sp / 2
        push = ease(c.phase("pipe", 0.3, 0.6))
        dax.add_patch(FancyBboxPatch((x_left - 0.35, -0.32), (n - 1) * sp + 0.7, 0.64,
                                     boxstyle="round,pad=0,rounding_size=0.3", facecolor="#13264d",
                                     edgecolor=LTGREY, lw=3, alpha=pipe, zorder=4))
        for k in range(n):
            x = x_left + (k + push) * sp
            y = 0.0
            col = CYAN
            if k == n - 1:                                  # the one that pops out
                x = x_left + (n - 1) * sp + push * 0.75
                y = -0.9 * push ** 2 * (push > 0.5)
                col = GREEN
            dax.add_patch(Circle((x, y), r, color=col, alpha=pipe, zorder=6, lw=0))
        xin = lerp(x_left - 0.75, x_left, push)
        dax.add_patch(Circle((xin, 0.0), r, color=GOLD, alpha=pipe, zorder=6, lw=0))
        outline(dax.text(x_left - 0.4, 0.75, "push IN", fontsize=22, color=GOLD, fontweight="bold", ha="center",
                         alpha=pipe, zorder=9))
        outline(dax.text(-x_left + 0.4, 0.75, "pops OUT", fontsize=22, color=GREEN, fontweight="bold", ha="center",
                         alpha=pipe * ease(c.phase("pipe", 0.45, 0.6)), zorder=9))
        outline(dax.text(0, -1.45, "at the SAME instant", fontsize=28, color=WHITE, fontweight="bold", ha="center",
                         alpha=pipe * ease(c.phase("pipe", 0.55, 0.75)), zorder=9))

    c.steps([(rf"drift ≈ {VD_S} mm/s   ·   field ≈ $3\times10^{{8}}$ m/s", 0.0, WHITE),
             ("The FIELD travels fast, not the electrons", 0.3, GOLD)], ys=(0.345, 0.285))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "बल्ब तुरंत क्यों जलता है?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("इलेक्ट्रॉन चींटी से भी धीमे चलते हैं। फिर बल्ब तुरंत क्यों जलता है?",
                     "इलेक्ट्रॉन चींटी से भी धीमे… फिर बल्ब तुरंत क्यों जलता है?"),
        "slow":     ("ताँबे के तार में अपवाह वेग? लगभग एक मिलीमीटर प्रति सेकंड।",
                     f"ताँबे का तार, 1.5 A (A = 0.1 mm²): v_d = I/(neA) ≈ {VD_S} mm/s"),
        "wait":     ("स्विच से बल्ब तक पहुँचने में इलेक्ट्रॉन को पैंतालीस मिनट लगेंगे।",
                     f"स्विच → बल्ब: {WIRE_M:.0f} m, {VD_S} mm/s से ≈ {MIN_S} मिनट!"),
        "full":     ("राज़ यह है: तार में पहले से मुक्त इलेक्ट्रॉन भरे हैं, बल्ब में भी।",
                     "राज़: तार में पहले से मुक्त इलेक्ट्रॉन भरे हैं — बल्ब के अंदर भी।"),
        "field":    ("स्विच ऑन। विद्युत क्षेत्र लगभग प्रकाश की चाल से परिपथ में फैल जाता है।",
                     "स्विच ON → विद्युत क्षेत्र लगभग प्रकाश की चाल से फैलता है (≈ 3×10⁸ m/s)"),
        "together": ("हर इलेक्ट्रॉन, तंतु वाला भी, एक साथ बहने लगता है। बल्ब जल उठा!",
                     "हर इलेक्ट्रॉन — तंतु में भी — एक साथ बहता है → बल्ब जला!"),
        "pipe":     ("जैसे कंचों से भरी नली: एक अंदर धकेलो, एक तुरंत बाहर।",
                     "कंचों से भरी नली: एक अंदर धकेलो → तुरंत एक बाहर"),
        "math":     ("इलेक्ट्रॉन धीमे, क्षेत्र तेज़। धारा लगभग दस नैनोसेकंड में शुरू।",
                     f"इलेक्ट्रॉन धीमे (~{VD_S} mm/s), क्षेत्र तेज़ → धारा ≈ {NS_S} ns में शुरू"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""💡 WHY? (हिंदी) — इलेक्ट्रॉन ~1 mm/s से रेंगते हैं… फिर बल्ब तुरंत क्यों जलता है?

अपवाह वेग v_d = I/(neA): ताँबे के तार में 1.5 A → सिर्फ़ ≈ {VD_S} mm/s 🐌
इस वेग से 3 m तार पार करने में ≈ {MIN_S} मिनट लगेंगे!

राज़: तार में पहले से ही मुक्त इलेक्ट्रॉन भरे हैं — बल्ब के अंदर भी 🔁
स्विच ON → विद्युत क्षेत्र लगभग प्रकाश की चाल से फैलता है ⚡
हर इलेक्ट्रॉन एक ही पल में बहने लगता है → धारा ≈ {NS_S} ns में ✅

तेज़ चलता है क्षेत्र, इलेक्ट्रॉन नहीं।

विद्युत धारा — कक्षा 12 भौतिकी (NCERT उदाहरण 3.1)। 📘

💾 सेव करें · 📤 अपने बैचमेट्स के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #DriftVelocity #CurrentElectricity #Class12Physics #Physics""",
}
