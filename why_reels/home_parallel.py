"""WHY? — Why are household appliances connected in PARALLEL and never in series?  (Class 10 Electricity)

NCERT Class 10 Science, Ch. Electricity, "Resistors in parallel": a bulb and a heater need very different currents,
so series is impractical; in series one failure breaks the circuit and nothing works; in parallel every gadget gets
the full supply voltage and draws its own current. Indian household supply: 220 V (NCERT).
"""
import numpy as np
from matplotlib.patches import Circle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

# ── every number on screen, computed (ratings: 100 W bulb, 1000 W heater, both made for 220 V) ──
V = 220
P_BULB, P_HEAT = 100, 1000
R_BULB, R_HEAT = V ** 2 / P_BULB, V ** 2 / P_HEAT              # 484 Ω, 48.4 Ω
I_SER = V / (R_BULB + R_HEAT)                                    # 0.413 A through both
V_BULB_S, V_HEAT_S = I_SER * R_BULB, I_SER * R_HEAT            # 200 V and 20 V (they SHARE 220 V)
I_BULB_P, I_HEAT_P = V / R_BULB, V / R_HEAT                     # 0.45 A and 4.5 A in parallel
HEAT_FRAC_S = (V_HEAT_S / V) ** 2                                # heater power in series / rated (≈ 1 %)
assert round(V_BULB_S) + round(V_HEAT_S) == V

TITLE = "Why is home wiring always PARALLEL?"
TAGS = "Class 10 Science"
PLAN_RANK = 25
BEATS = [
    ("hook",     "Why is home wiring parallel, never series? One picture shows why.",
                 "Why is home wiring PARALLEL, never series? One picture shows why.", 3.6),
    ("series",   "Try series: a bulb and a heater, one after the other, on two twenty volts.",
                 f"Try SERIES: a bulb and a heater, one after the other, on {V} V.", 4.4),
    ("share",    "They share the voltage. The bulb takes about two hundred volts, the heater just twenty.",
                 f"They SHARE the voltage: bulb ≈ {V_BULB_S:.0f} V, heater just ≈ {V_HEAT_S:.0f} V. It stays cold!", 5.4),
    ("fail",     "Worse, if the bulb fuses, the only path breaks. Everything goes off.",
                 "Worse: if the bulb fuses, the only path breaks → EVERYTHING goes off.", 4.4),
    ("parallel", "Now parallel. Each appliance gets its own path across the supply.",
                 "Now PARALLEL: each appliance gets its OWN path across the supply.", 4.4),
    ("full",     "Each gets the full two twenty volts, and draws the current it needs.",
                 f"Each gets the FULL {V} V and draws the current it needs.", 4.8),
    ("fault",    "Now if the bulb fuses, only its branch breaks. The heater keeps working.",
                 "Bulb fuses? Only ITS branch breaks. The heater keeps working!", 4.4),
    ("math",     "Parallel: the same voltage for all, and one fault never stops the rest.",
                 f"Parallel = same {V} V for all + one fault never stops the rest.", 4.8),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""⚡ WHY? — Why are household appliances connected in PARALLEL, never in series?

Put a {P_BULB} W bulb and a {P_HEAT} W heater in SERIES on {V} V…
They SHARE the voltage: bulb ≈ {V_BULB_S:.0f} V, heater only ≈ {V_HEAT_S:.0f} V → heater stays cold ❄️
And if the bulb fuses, the only path breaks → EVERYTHING goes off ❌

In PARALLEL each appliance gets the full {V} V and draws its own current
(bulb ≈ {I_BULB_P:.2f} A, heater ≈ {I_HEAT_P:.1f} A) — one fault never stops the rest ✅
That's also why each one can have its own switch.

Electricity — Class 10 Science. A favourite board question! 📘

💾 Save it · 📤 Share with your physics group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Electricity #ParallelCircuit #Class10Science #BoardExam2027 #CBSE #PhysicsMadeEasy"""

SX = -3.2                     # supply (AC source) x
XB_S, XH_S, YT_S, YB_S = -0.9, 1.7, 1.6, -1.6          # series layout
XB_P, XH_P, YT_P, YB_P = -0.7, 2.0, 1.85, -1.85        # parallel layout
RED = "#ff4d4d"


STEP1 = "Series: voltage shared, 1 fault → all OFF"
STEP2 = f"Parallel: full {V} V each, works alone"

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "SERIES": "श्रेणीक्रम", "PARALLEL": "पार्श्वक्रम", "bulb": "बल्ब", "heater": "हीटर",
    "heater stays COLD": "हीटर ठंडा रहा", "fused": "फ्यूज़", "path broken": "रास्ता टूटा",
    "→ EVERYTHING OFF": "→ सब कुछ बंद", "heater still ON ✓": "हीटर अब भी चालू ✓",
    STEP1: "श्रेणीक्रम: वोल्टेज बँटा, 1 खराबी → सब बंद",
    STEP2: f"पार्श्वक्रम: हर एक को पूरे {V} V",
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


def path_pts(pts, f):
    """Point at fraction f (0..1) of the arc length along a polyline."""
    pts = np.asarray(pts, float)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = (f % 1.0) * seg.sum()
    k = int(np.searchsorted(np.cumsum(seg), s, side="right"))
    k = min(k, len(seg) - 1)
    s0 = np.cumsum(seg)[k] - seg[k]
    u = (s - s0) / seg[k]
    return pts[k] + (pts[k + 1] - pts[k]) * u


def dots(dax, pts, t, n, speed, alpha, color=CYAN):
    if alpha <= 0:
        return
    for q in range(n):
        x, y = path_pts(pts, t * speed + q / n)
        dax.add_patch(Circle((x, y), 0.09, color=color, alpha=alpha, zorder=5))


def wire(dax, xs, ys, alpha, color=LTGREY):
    dax.plot(xs, ys, color=color, lw=4, alpha=alpha, zorder=3, solid_capstyle="round", solid_joinstyle="round")


def supply(dax, a, label_y=0.0):
    dax.add_patch(Circle((SX, 0), 0.5, facecolor="#0e1d3f", edgecolor=WHITE, lw=3.5, alpha=a, zorder=6))
    xs = np.linspace(-0.28, 0.28, 40)
    dax.plot(SX + xs, 0.13 * np.sin(xs / 0.28 * np.pi), color=WHITE, lw=3.5, alpha=a, zorder=7)
    outline(dax.text(SX + 0.62, label_y, f"{V} V", ha="left", va="center", fontsize=24, fontweight="bold",
                     color=WHITE, alpha=a, zorder=9))


def bulb(dax, x, y, a, glow, fused=0.0):
    if glow > 0:
        for r, ga in ((0.95, 0.10), (0.72, 0.18), (0.55, 0.30)):
            dax.add_patch(Circle((x, y), r, color=GOLD, alpha=a * ga * glow, zorder=4, lw=0))
    dax.add_patch(Circle((x, y), 0.42, facecolor="#3a3000" if glow < 0.3 else "#ffe680",
                         edgecolor=WHITE, lw=3.5, alpha=a, zorder=6))
    d = 0.42 * 0.707
    for s in (1, -1):
        dax.plot([x - d, x + d], [y - s * d, y + s * d], color=NAVY if glow >= 0.3 else WHITE, lw=3, alpha=a, zorder=7)
    if fused > 0:
        r = 0.62 * back_out(fused)
        for s in (1, -1):
            dax.plot([x - r, x + r], [y - s * r, y + s * r], color=RED, lw=7, alpha=a * min(1, fused), zorder=8,
                     solid_capstyle="round")


def heater(dax, x, y, a, glow, vertical=False):
    k = np.arange(11)
    u = np.linspace(-0.6, 0.6, 11)
    v = np.where((k == 0) | (k == 10), 0, np.where(k % 2, 0.28, -0.28))
    xs, ys = (x + v, y + u) if vertical else (x + u, y + v)
    if glow > 0:
        dax.plot(xs, ys, color=ORANGE, lw=18, alpha=a * 0.35 * glow, zorder=4, solid_joinstyle="round")
        dax.plot(xs, ys, color=RED, lw=10, alpha=a * 0.45 * glow, zorder=4, solid_joinstyle="round")
    dax.plot(xs, ys, color=ORANGE if glow > 0.3 else LTGREY, lw=4.5, alpha=a, zorder=6,
             solid_joinstyle="round")


def label(dax, x, y, s, a, color=WHITE, size=22, ha="center"):
    if a > 0:
        size = size * 1.1 if _lang() == "hi" else size          # Devanagari reads smaller at the same point size
        outline(dax.text(x, y, L(s), ha=ha, va="center", fontsize=size, fontweight="bold", color=color, alpha=min(1, a),
                         zorder=9))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(-0.15, 0.3, 7.6)
    t = c.t

    # ── SERIES scene (hook → fail) ──
    s_a = ease(c.phase("hook", 0.1, 0.5)) * (1 - ease(c.phase("parallel", 0.0, 0.25)))
    if s_a > 0.01:
        fuse_s = ease(c.phase("fail", 0.15, 0.4))
        live = c.at("series") and fuse_s < 0.5
        on = ease(c.phase("series", 0.2, 0.5)) * (1 - fuse_s)
        heat_glow = on * max(0.12, HEAT_FRAC_S * 4)            # visibly barely warm (≈ 1 % of rated power)
        xl, xr = SX, 3.2
        # loop: supply top → top wire (bulb, heater) → right → bottom → supply bottom
        wire(dax, [SX, SX, XB_S - 0.42], [0.5, YT_S, YT_S], s_a)
        wire(dax, [XB_S + 0.42, XH_S - 0.6], [YT_S, YT_S], s_a)
        wire(dax, [XH_S + 0.6, xr, xr, xl, SX], [YT_S, YT_S, YB_S, YB_S, -0.5], s_a)
        supply(dax, s_a)
        bulb(dax, XB_S, YT_S, s_a, on, fused=c.phase("fail", 0.1, 0.3) * 1.0)
        heater(dax, XH_S, YT_S, s_a, heat_glow)
        label(dax, XB_S, YT_S - 0.75, "bulb", s_a * ease(c.phase("series", 0.1, 0.4)), GOLD)
        label(dax, XH_S, YT_S - 0.75, "heater", s_a * ease(c.phase("series", 0.25, 0.55)), ORANGE)
        loop = [(SX, 0.5), (SX, YT_S), (xr, YT_S), (xr, YB_S), (xl, YB_S), (SX, -0.5)]
        if live:
            dots(dax, loop, t, 14, 0.06, s_a * 0.9)
        label(dax, SX - 0.4, 2.55, "SERIES", s_a * ease(c.phase("series", 0.0, 0.3)), PINK, size=30, ha="left")
        # the voltage is shared
        sh = ease(c.phase("share", 0.1, 0.4)) * (1 - ease(c.phase("fail", 0.0, 0.2)))
        label(dax, XB_S, YT_S + 0.72, f"≈ {V_BULB_S:.0f} V", sh * s_a, GOLD, size=24)
        label(dax, XH_S, YT_S + 0.72, f"≈ {V_HEAT_S:.0f} V", ease(c.phase("share", 0.35, 0.6)) * s_a * (1 - fuse_s),
              ORANGE, size=24)
        label(dax, 0.55, -0.35, "heater stays COLD", ease(c.phase("share", 0.6, 0.8)) * s_a * (1 - fuse_s), CYAN, 26)
        # one fault → all off
        fa = ease(c.phase("fail", 0.35, 0.6))
        label(dax, XB_S, YT_S + 0.72, "fused", fa * s_a, RED, size=24)
        label(dax, 0.55, -0.15, "path broken", fa * s_a, RED, 26)
        label(dax, 0.55, -0.75, "→ EVERYTHING OFF", ease(c.phase("fail", 0.5, 0.75)) * s_a, RED, 26)

    # ── PARALLEL scene (parallel → end) ──
    p_a = ease(c.phase("parallel", 0.2, 0.5))
    if p_a > 0.01:
        fuse_p = ease(c.phase("fault", 0.1, 0.35))
        flow = ease(c.phase("parallel", 0.5, 0.8))
        b_on = flow * (1 - fuse_p)
        wire(dax, [SX, SX, XH_P, XH_P], [0.5, YT_P, YT_P, 0.6], p_a)               # top rail → heater
        wire(dax, [XH_P, XH_P, SX, SX], [-0.6, YB_P, YB_P, -0.5], p_a)             # heater → bottom rail
        wire(dax, [XB_P, XB_P], [YT_P, 0.42], p_a)                                  # bulb branch
        wire(dax, [XB_P, XB_P], [-0.42, YB_P], p_a)
        for x in (XB_P, XH_P):                                                      # junctions
            for y in (YT_P, YB_P):
                dax.add_patch(Circle((x, y), 0.1, color=LTGREY, alpha=p_a, zorder=4))
        supply(dax, p_a, label_y=-0.95)
        bulb(dax, XB_P, 0, p_a, b_on, fused=c.phase("fault", 0.05, 0.25))
        heater(dax, XH_P, 0, p_a, flow, vertical=True)
        br_b = [(SX, 0.5), (SX, YT_P), (XB_P, YT_P), (XB_P, YB_P), (SX, YB_P), (SX, -0.5)]
        br_h = [(SX, 0.5), (SX, YT_P), (XH_P, YT_P), (XH_P, YB_P), (SX, YB_P), (SX, -0.5)]
        if c.phase("parallel", 0.5) > 0:
            if fuse_p < 0.5:
                dots(dax, br_b, t, 8, 0.05, p_a * flow * 0.9, GOLD)
            dots(dax, br_h, t, 16, 0.11, p_a * flow * 0.9)                         # 10× the current → busier
        label(dax, SX - 0.4, 2.55, "PARALLEL", p_a, GREEN, size=30, ha="left")
        label(dax, XB_P - 0.5, 0.8, "bulb", p_a, GOLD, ha="right")
        label(dax, XH_P - 0.45, 0.8, "heater", p_a, ORANGE, ha="right")
        fu = ease(c.phase("full", 0.1, 0.35))
        label(dax, XB_P + 0.58, 0.32, f"{V} V", fu * p_a, WHITE, 24, ha="left")
        label(dax, XB_P + 0.58, -0.22, f"{I_BULB_P:.2f} A", ease(c.phase("full", 0.4, 0.6)) * p_a * (1 - fuse_p),
              GOLD, 22, ha="left")
        label(dax, XH_P + 0.45, 0.32, f"{V} V", fu * p_a, WHITE, 24, ha="left")
        label(dax, XH_P + 0.45, -0.22, f"{I_HEAT_P:.1f} A", ease(c.phase("full", 0.5, 0.7)) * p_a, ORANGE, 22, ha="left")
        fl = ease(c.phase("fault", 0.3, 0.55))
        label(dax, XB_P + 0.58, -0.22, "fused", fl * p_a, RED, 22, ha="left")
        label(dax, 0.65, -2.45, "heater still ON ✓", ease(c.phase("fault", 0.45, 0.7)) * p_a * (1 - ease(c.phase("end", 0.0, 0.2))), GREEN, 26)

    c.steps([(L(STEP1), 0.0, WHITE), (L(STEP2), 0.35, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "घर की वायरिंग पार्श्वक्रम में क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("घर के सारे उपकरण पार्श्वक्रम में क्यों जोड़े जाते हैं, श्रेणीक्रम में क्यों नहीं? एक तस्वीर से समझिए।",
                     "घर के उपकरण पार्श्वक्रम में क्यों, श्रेणीक्रम में क्यों नहीं? एक तस्वीर से समझिए।"),
        "series":   ("पहले श्रेणीक्रम आज़माइए। एक बल्ब और एक हीटर, एक के बाद एक, दो सौ बीस वोल्ट पर।",
                     f"पहले श्रेणीक्रम: बल्ब और हीटर एक के बाद एक, {V} V सप्लाई पर।"),
        "share":    ("श्रेणीक्रम में वोल्टेज बँट जाता है। बल्ब को लगभग दो सौ वोल्ट, हीटर को सिर्फ़ बीस।",
                     f"वोल्टेज बँट गया: बल्ब ≈ {V_BULB_S:.0f} V, हीटर सिर्फ़ ≈ {V_HEAT_S:.0f} V. हीटर ठंडा!"),
        "fail":     ("और अगर बल्ब फ्यूज़ हो जाए, तो इकलौता रास्ता टूट जाता है। सब कुछ बंद।",
                     "बल्ब फ्यूज़ → इकलौता रास्ता टूटा → सब कुछ बंद!"),
        "parallel": ("अब इन्हें पार्श्वक्रम में जोड़िए। हर उपकरण को सप्लाई से अपना अलग रास्ता मिलता है।",
                     "अब पार्श्वक्रम: हर उपकरण का अपना अलग रास्ता।"),
        "full":     ("हर एक को पूरे दो सौ बीस वोल्ट मिलते हैं, और वह अपनी ज़रूरत की धारा लेता है।",
                     f"हर एक को पूरे {V} V, और अपनी ज़रूरत की धारा।"),
        "fault":    ("अब बल्ब फ्यूज़ हो, तो सिर्फ़ उसकी शाखा टूटती है। हीटर चलता रहता है।",
                     "बल्ब फ्यूज़? सिर्फ़ उसकी शाखा टूटी। हीटर चालू है!"),
        "math":     ("पार्श्वक्रम यानी हर उपकरण को बराबर वोल्टेज, और एक की खराबी बाकी को बंद नहीं करती।",
                     f"पार्श्वक्रम = सबको पूरे {V} V + एक खराबी से बाकी बंद नहीं"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""⚡ WHY? (हिंदी) — घर के उपकरण पार्श्वक्रम (पैरेलल) में क्यों जोड़े जाते हैं, श्रेणीक्रम में क्यों नहीं?

{P_BULB} W का बल्ब और {P_HEAT} W का हीटर श्रेणीक्रम में {V} V पर लगाइए…
वोल्टेज बँट जाता है: बल्ब ≈ {V_BULB_S:.0f} V, हीटर सिर्फ़ ≈ {V_HEAT_S:.0f} V → हीटर ठंडा ❄️
और बल्ब फ्यूज़ हुआ तो इकलौता रास्ता टूटा → सब कुछ बंद ❌

पार्श्वक्रम में हर उपकरण को पूरे {V} V मिलते हैं और वह अपनी ज़रूरत की धारा लेता है
(बल्ब ≈ {I_BULB_P:.2f} A, हीटर ≈ {I_HEAT_P:.1f} A) — एक की खराबी से बाकी बंद नहीं होते ✅
इसीलिए हर उपकरण का अपना अलग स्विच भी हो सकता है।

विद्युत — कक्षा 10 विज्ञान। बोर्ड परीक्षा का पसंदीदा प्रश्न! 📘

💾 सेव करें · 📤 अपने फ़िज़िक्स ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Electricity #ParallelCircuit #Class10Science #BoardExam2027""",
}
