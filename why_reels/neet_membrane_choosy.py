"""NEET WHY? — Why is the plasma membrane selectively permeable?  (Cell: The Unit of Life · cell membrane)"""
import functools
import math

import numpy as np
import matplotlib.patheffects as pe
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 262
TITLE = "Why is the cell membrane so CHOOSY?"
TAGS = "NEET Biology · Cell: The Unit of Life"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                  "NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Oxygen walks into a cell, but glucose and ions are stopped. Why?",
                 "O₂ walks in, but glucose and ions are stopped. Why so CHOOSY?", 4.2),
    ("bilayer",  "The membrane is a lipid bilayer: water loving heads outside, oily tails inside.",
                 "Lipid BILAYER: polar heads outside, non-polar oily tails inside", 4.4),
    ("pass",     "Small non polar molecules, like oxygen and carbon dioxide, slip through the oily core.",
                 "Small, non-polar O₂ and CO₂ slip through → simple diffusion", 5.0),
    ("block",    "Ions and polar glucose are repelled by the oily core. They cannot cross.",
                 "Ions and polar glucose can't cross the oily core → BLOCKED", 4.6),
    ("carrier",  "So proteins help. A carrier protein moves glucose down its gradient, without A T P.",
                 "CARRIER protein: glucose crosses, no ATP (facilitated diffusion)", 5.0),
    ("pump",     "The sodium potassium pump uses A T P to push ions against the gradient.",
                 "Na⁺/K⁺ PUMP uses ATP: 3 Na⁺ out, 2 K⁺ in (active transport)", 5.4),
    ("math",     "Lipids filter by size and polarity, proteins choose the rest. Selectively permeable!",
                 "Lipids filter + proteins choose = SELECTIVELY permeable", 4.6),
    ("end",      "Follow C B S E Mock for more NEET why videos.",
                 "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why is the plasma membrane SELECTIVELY permeable?

🧱 It is a lipid bilayer: polar (hydrophilic) heads face the water, non-polar (hydrophobic) tails form an oily core

✅ Small, non-polar O₂ and CO₂ dissolve in the core → simple diffusion
❌ Ions (Na⁺, K⁺) and polar glucose can't cross the hydrophobic core

🚪 Proteins are the special doors:
• Carrier protein → glucose crosses down its gradient, no ATP (facilitated diffusion)
• Na⁺/K⁺ pump → 3 Na⁺ out, 2 K⁺ in, uses ATP (active transport)

➡️ Lipids filter by size & polarity + proteins pick the rest = selectively permeable (fluid mosaic model)

Cell: The Unit of Life — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #CellMembrane #CellBiology #Biology"""

HEAD, TAIL, PROT, PUMP_C = "#3ddc97", "#ffd23f", "#a98bff", "#ff9f43"
O_COL, C_COL, NA_COL, K_COL, GLU = "#ff4d5e", "#3a3f4b", "#2ad4ff", "#ff5fa2", "#ffd23f"
ZH = 0.46                     # head height of each leaflet
YF = -0.62                    # front (cut) face of the membrane patch
YM = YF - 0.10                # molecules travel in this plane, just in front of the cut face
CARR_X, PUMP_X = 0.95, -0.95
ZT, ZB = 1.08, -0.98          # start / end heights of travelling molecules (outside / inside)


@functools.lru_cache(maxsize=1)
def lipids():
    xs = np.arange(-1.62, 1.63, 0.18)
    ys = np.arange(YF, YF + 1.45, 0.18)
    X, Y = np.meshgrid(xs, ys)
    X, Y = X.ravel(), Y.ravel()
    X = X + 0.04 * np.sin((Y - YF) * 17)    # slight jitter: a fluid, not a crystal
    return X, Y


def keep(X, Y, prot):
    """Lipids are pushed aside where a protein sits."""
    m = np.ones_like(X, dtype=bool)
    for px, s in prot:
        if s > 0.05:
            m &= ~((np.abs(X - px) < 0.42 * s) & (Y < YF + 0.40 * s))
    return m


def label3(a3, x, y, z, s, col, size, a, ha="center", glow=False):
    if a <= 0.01:
        return
    t = a3.text(x, y, z, s, ha=ha, va="center", fontsize=size, color=col, fontweight="bold", alpha=min(1, a),
                zorder=60)
    fx = [pe.withStroke(linewidth=7, foreground=P.NAVY)]
    if glow:
        fx = [pe.Stroke(linewidth=14, foreground=col, alpha=0.2 * a)] + fx
    t.set_path_effects(fx + [pe.Normal()])


def membrane(a3, a, t, prot, tail_glow=0.0):
    X, Y = lipids()
    m = keep(X, Y, prot)
    X, Y = X[m], Y[m]
    wob = 0.015 * np.sin(t * 2.2 + X * 5 + Y * 3)
    segs = []
    front = Y < YF + 0.4                    # rows further back are hidden behind these
    for x, y, w in zip(X[front], Y[front], wob[front]):
        for dx in (-0.035, 0.035):
            zz = np.linspace(ZH - 0.06, 0.05, 7)
            segs.append(np.c_[x + dx + 0.018 * np.sin(zz * 22 + dx * 40), np.full_like(zz, y), zz + w])
            segs.append(np.c_[x + dx + 0.018 * np.sin(-zz * 22 + dx * 40), np.full_like(zz, y), -zz + w])
    a3.add_collection3d(Line3DCollection(segs, colors=TAIL, linewidths=2.2 + 1.2 * tail_glow,
                                         alpha=a * (0.75 + 0.25 * tail_glow), zorder=3))
    if tail_glow > 0.01:
        a3.add_collection3d(Line3DCollection(segs, colors=TAIL, linewidths=9, alpha=a * 0.12 * tail_glow, zorder=2.9))
    a3.scatter(X[front], Y[front], -ZH + wob[front], s=230, color="#2bb07a", alpha=a, depthshade=False,
               edgecolors="#0d4a33", linewidths=0.8, zorder=3.5)
    a3.scatter(X, Y, ZH + wob, s=230, color=HEAD, alpha=a, depthshade=False, edgecolors="#0d4a33", linewidths=0.8,
               zorder=4)
    a3.scatter(X - 0.025, Y - 0.02, ZH + wob + 0.03, s=40, color="white", alpha=a * 0.55, depthshade=False,
               linewidths=0, zorder=4.1)


def lobe(a3, x, col, alpha, s, tilt=0.0):
    u, v = np.mgrid[0:2 * np.pi:22j, 0:np.pi:14j]
    rx, ry, rz = 0.17 * s, 0.26 * s, 0.68 * s
    Xs = rx * np.cos(u) * np.sin(v)
    Zs = rz * np.cos(v)
    Xs = Xs + tilt * Zs                         # lobes lean to open / close the gate
    from matplotlib.colors import LightSource
    a3.plot_surface(x + Xs, YF + 0.08 + ry * np.sin(u) * np.sin(v), Zs, color=col, alpha=alpha, shade=True,
                    lightsource=LightSource(315, 50), linewidth=0, antialiased=True, zorder=5)


def protein(a3, x, s, col, a, open_=0.0):
    """A transport protein = two lobes with a gate between them; open_ (0..1) widens the gap as a molecule passes."""
    if s <= 0.02 or a <= 0.01:
        return
    g = (0.16 + 0.07 * open_) * s
    lobe(a3, x - g, col, a, s, tilt=-0.08 * open_)
    lobe(a3, x + g, col, a, s, tilt=0.08 * open_)


def o2(a3, x, z, a):
    P.ball3d(a3, x - 0.06, YM, z, 0.075, O_COL, alpha=a, n=14, zorder=20)
    P.ball3d(a3, x + 0.06, YM, z, 0.075, O_COL, alpha=a, n=14, zorder=20)


def co2(a3, x, z, a):
    P.ball3d(a3, x, YM, z, 0.075, C_COL, alpha=a, n=14, zorder=20)
    P.ball3d(a3, x - 0.13, YM, z, 0.07, O_COL, alpha=a, n=14, zorder=20)
    P.ball3d(a3, x + 0.13, YM, z, 0.07, O_COL, alpha=a, n=14, zorder=20)


def ion(a3, x, z, col, a):
    P.ball3d(a3, x, YM, z, 0.085, col, alpha=a, n=14, zorder=20)


def glucose(a3, x, z, a, sc=1.0):
    th = np.linspace(0, 2 * np.pi, 7)[:-1] + np.pi / 6
    r = 0.15 * sc
    pts = [(x + r * math.cos(q), YM, z + r * math.sin(q)) for q in th]
    a3.add_collection3d(Poly3DCollection([pts], facecolors=GLU, edgecolors="#fff1a8", linewidths=2.5,
                                         alpha=a * 0.95, zorder=20))


def through(p, x0, off, z0, z1):
    """Funnels into the gate at x0, crosses, spreads out again. Returns (x, z, how-deep-in-the-gate)."""
    q = P.ease_io(p)
    z = lerp(z0, z1, q)
    x = x0 + off * abs(2 * q - 1) ** 0.8
    inside = max(0.0, 1 - abs(z) / 0.7) if 0 < p < 1 else 0.0
    return x, z, inside


def bounce(p, z_far=ZT, z_hit=0.66):
    """Comes in, hits the head layer, goes back out."""
    if p < 0.5:
        return lerp(z_far, z_hit, P.ease_io(p / 0.5))
    return lerp(z_hit, z_far * 0.92, P.ease_io((p - 0.5) / 0.5))


def steps(c):
    c.steps([("lipids: small + non-polar pass", 0.0, WHITE),
             ("proteins choose the rest", 0.35, GOLD)], ys=(0.352, 0.292))


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2))
    if A <= 0.01:
        return
    # slow camera: drift round, lean in for the bilayer close-up
    zin = ease(c.phase("bilayer", 0.0, 0.4)) * (1 - ease(c.phase("pass", 0.0, 0.3)))
    azim = -92 + 7 * math.sin(t * 0.16) - 5 * ease(c.phase("math", 0.0, 1.0))
    a3 = P.axes3d(c, elev=15 + 5 * zin, azim=azim, lim=1.6, zoom=1.6 + 0.1 * zin)

    cs = P.spring(c.phase("carrier", 0.0, 0.3))
    ps = P.spring(c.phase("pump", 0.0, 0.3))
    tg = ease(c.phase("bilayer", 0.4, 0.7)) * (1 - ease(c.phase("pass", 0.0, 0.2)))
    membrane(a3, A, t, [(CARR_X, cs), (PUMP_X, ps)], tail_glow=tg)
    c_open, p_open = 0.0, 0.0

    # OUTSIDE / INSIDE (until the proteins arrive)
    la = ease(c.phase("hook", 0.15, 0.4)) * (1 - ease(c.phase("pass", 0.0, 0.12)))
    label3(a3, -1.5, YM, 1.12, "OUTSIDE", LTGREY, 21, A * la, ha="left")
    label3(a3, -1.5, YM, -1.16, "INSIDE (cytoplasm)", LTGREY, 21, A * la, ha="left")

    # ---- hook: O2 walks in, glucose + Na+ are stopped
    if not c.at("bilayer"):
        p = c.phase("hook", 0.2, 0.85)
        o2(a3, -0.1, lerp(ZT, ZB, P.ease_io(p)), A)
        glucose(a3, 0.6, bounce(p), A)
        ion(a3, 1.3, bounce(min(1, p * 1.1)), NA_COL, A)
        ra = ease(c.phase("hook", 0.7, 0.9))
        label3(a3, 0.1, YM, ZB, "O₂ ✓", GREEN, 26, A * ra, ha="left", glow=True)
        label3(a3, 0.6, YM, 1.3, "glucose ✗", PINK, 24, A * ra)
        label3(a3, 1.35, YM, 1.3, "Na⁺ ✗", PINK, 24, A * ra)

    # ---- bilayer: name the parts
    if c.at("bilayer") and not c.at("pass"):
        ba = ease(c.phase("bilayer", 0.1, 0.35)) * A
        label3(a3, 0.0, YM, 0.86, "polar heads (love water)", HEAD, 26, ba, glow=True)
        label3(a3, 0.0, YM, -0.86, "polar heads", HEAD, 24, ba)
        label3(a3, 0.0, YM - 0.2, 0.0, "non-polar oily tails", TAIL, 28,
               ease(c.phase("bilayer", 0.45, 0.7)) * A, glow=True)

    # ---- pass: O2 and CO2 diffuse straight through the lipid
    if c.at("pass") and not c.at("block"):
        lanes = ((-1.2, "o", 0.0), (-0.5, "c", 0.12), (0.2, "o", 0.24), (0.85, "c", 0.36), (1.4, "o", 0.48))
        for x, kind, d in lanes:
            p = c.phase("pass", 0.05 + d * 0.8, 0.55 + d * 0.8)
            (o2 if kind == "o" else co2)(a3, x, lerp(ZT, ZB, P.ease_io(p)), A)
        fa = ease(c.phase("pass", 0.12, 0.3)) * A
        label3(a3, -1.2, YM, 1.26, "O₂", O_COL, 24, fa)
        label3(a3, -0.5, YM, 1.26, "CO₂", WHITE, 24, fa)
        label3(a3, 0.3, YM, -1.25, "simple diffusion ✓", GREEN, 26, ease(c.phase("pass", 0.55, 0.8)) * A, glow=True)

    # ---- block: ions and glucose bounce off the oily core
    if c.at("block") and not c.at("carrier"):
        items = ((-1.2, "na", 0.0), (-0.45, "glu", 0.12), (0.3, "k", 0.24), (1.1, "glu", 0.36))
        for x, kind, d in items:
            p = c.phase("block", 0.05 + d * 0.9, 0.55 + d * 0.9)
            z = bounce(p)
            if kind == "glu":
                glucose(a3, x, z, A)
            else:
                ion(a3, x, z, NA_COL if kind == "na" else K_COL, A)
            hit = math.exp(-((p - 0.5) / 0.08) ** 2)
            label3(a3, x, YM, 0.72, "✗", PINK, 36, A * hit)
            label3(a3, x, YM, 1.28, {"na": "Na⁺", "k": "K⁺", "glu": "glucose"}[kind],
                   {"na": NA_COL, "k": K_COL, "glu": GLU}[kind], 22, A * ease(c.phase("block", d, d + 0.12)))
        label3(a3, 0.0, YM - 0.2, -0.86, "repelled by the oily core", PINK, 26,
               ease(c.phase("block", 0.55, 0.8)) * A, glow=True)

    # ---- carrier: glucose goes through the protein, down its gradient
    if c.at("carrier") and not c.at("pump"):
        for k in range(2):
            p = c.phase("carrier", 0.25 + 0.3 * k, 0.65 + 0.3 * k)
            x, z, ins = through(p, CARR_X, (-0.35, 0.3)[k], ZT, ZB)
            c_open = max(c_open, ins)
            glucose(a3, x, z, A)
        for gx in (-0.6, -0.15, 0.3):             # more glucose waiting outside = the gradient
            glucose(a3, gx, 1.0, A * 0.65, 0.8)
        ca = ease(c.phase("carrier", 0.1, 0.3)) * A
        label3(a3, CARR_X - 0.5, YM - 0.2, 0.0, "carrier\nprotein", PROT, 26, ca, ha="right", glow=True)
        label3(a3, CARR_X, YM, -1.28, "no ATP", WHITE, 24, ease(c.phase("carrier", 0.5, 0.7)) * A)
        label3(a3, 0.0, YM, 1.3, "more outside", LTGREY, 20, ca)

    # ---- pump: 3 Na+ out, 2 K+ in, using ATP
    if c.at("pump") and not c.at("math"):
        for k in range(3):
            p = c.phase("pump", 0.28 + 0.1 * k, 0.58 + 0.1 * k)
            x, z, ins = through(p, PUMP_X, (k - 1) * 0.3, ZB, ZT)
            p_open = max(p_open, ins)
            ion(a3, x, z, NA_COL, A)
        for k in range(2):
            p = c.phase("pump", 0.5 + 0.12 * k, 0.8 + 0.12 * k)
            x, z, ins = through(p, PUMP_X, (k - 0.5) * 0.4, ZT, ZB)
            p_open = max(p_open, ins)
            ion(a3, x, z, K_COL, A)
        pa = ease(c.phase("pump", 0.1, 0.3)) * A
        sp = math.exp(-((c.phase("pump", 0, 1) - 0.3) / 0.07) ** 2)
        label3(a3, PUMP_X + 0.5, YM - 0.2, 0.0, "Na⁺/K⁺\npump", PUMP_C, 26, pa, ha="left", glow=True)
        label3(a3, PUMP_X + 0.38, YM, -0.86, "ATP ⚡", GOLD, 28 + 8 * sp, A * ease(c.phase("pump", 0.18, 0.3)),
               ha="left", glow=True)
        label3(a3, PUMP_X + 0.38, YM, 1.2, "3 Na⁺ out", NA_COL, 22, ease(c.phase("pump", 0.55, 0.7)) * A, ha="left")
        label3(a3, PUMP_X + 0.38, YM, -1.26, "2 K⁺ in", K_COL, 22, ease(c.phase("pump", 0.8, 0.95)) * A, ha="left")

    # ---- summary: lipid filter + protein doors
    if c.at("math"):
        ma = ease(c.phase("math", 0.05, 0.3)) * A
        p = ((t - c.beat("math")["start"]) / 2.4) % 1.0
        o2(a3, 0.0, lerp(ZT, ZB, P.ease_io(p)), A)
        label3(a3, 0.0, YM, 1.26, "lipid: size + polarity", TAIL, 24, ma, glow=True)
        label3(a3, 0.0, YM, -1.26, "proteins: chosen ones", PROT, 24,
               ease(c.phase("math", 0.3, 0.55)) * (1 - ease(c.phase("end", 0.0, 0.15))) * A, glow=True)

    protein(a3, CARR_X, cs, PROT, A, c_open)
    protein(a3, PUMP_X, ps, PUMP_C, A, p_open)
    steps(c)


HINDI = {
    "title": "कोशिका झिल्ली चुनिंदा क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("ऑक्सीजन सीधे कोशिका में चली जाती है, पर ग्लूकोज़ और आयन दरवाज़े पर रुक जाते हैं। क्यों?",
                     "O₂ सीधे अंदर… पर ग्लूकोज़ और आयन रुक जाते हैं। झिल्ली इतनी चुनिंदा क्यों?"),
        "bilayer":  ("झिल्ली एक लिपिड द्विस्तर है। पानी पसंद सिर बाहर की ओर, तैलीय पूँछें अंदर की ओर।",
                     "लिपिड द्विस्तर: ध्रुवीय सिर पानी की ओर, अध्रुवीय तैलीय पूँछें अंदर"),
        "pass":     ("ऑक्सीजन और कार्बन डाइऑक्साइड जैसे छोटे अध्रुवीय अणु तैलीय भाग में घुलकर निकल जाते हैं।",
                     "छोटे अध्रुवीय O₂, CO₂ तैलीय भाग में घुलकर पार → सरल विसरण"),
        "block":    ("आयन और ग्लूकोज़ जैसे ध्रुवीय अणुओं को तैलीय भाग पीछे धकेल देता है। वे पार नहीं कर पाते।",
                     "आयन (Na⁺, K⁺) और ध्रुवीय ग्लूकोज़ जलविरागी भाग पार नहीं कर पाते → रुके"),
        "carrier":  ("इसलिए झिल्ली में प्रोटीन होते हैं। वाहक प्रोटीन ग्लूकोज़ को सांद्रता के अनुसार, बिना ए टी पी के, पार कराता है।",
                     "वाहक प्रोटीन: ग्लूकोज़ प्रवणता के साथ, बिना ATP (सुसाध्य विसरण)"),
        "pump":     ("कुछ प्रोटीन पंप हैं। सोडियम पोटैशियम पंप ए टी पी खर्च करके आयनों को प्रवणता के विरुद्ध ले जाता है।",
                     "पंप ATP खर्च करता है: 3 Na⁺ बाहर, 2 K⁺ अंदर, प्रवणता के विरुद्ध (सक्रिय परिवहन)"),
        "math":     ("लिपिड आकार और ध्रुवता से छाँटते हैं, बाकी प्रोटीन चुनते हैं। इसलिए झिल्ली वरणात्मक पारगम्य है।",
                     "लिपिड: आकार व ध्रुवता + प्रोटीन: बाकी चुनते हैं = वरणात्मक पारगम्य"),
        "end":      ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — प्लाज़्मा झिल्ली वरणात्मक पारगम्य क्यों होती है?

🧱 यह लिपिड द्विस्तर है: ध्रुवीय (जलरागी) सिर पानी की ओर, अध्रुवीय (जलविरागी) पूँछें अंदर तैलीय भाग बनाती हैं

✅ छोटे अध्रुवीय O₂ और CO₂ तैलीय भाग में घुलकर पार → सरल विसरण
❌ आयन (Na⁺, K⁺) और ध्रुवीय ग्लूकोज़ जलविरागी भाग पार नहीं कर पाते

🚪 प्रोटीन खास दरवाज़े हैं:
• वाहक प्रोटीन → ग्लूकोज़ प्रवणता के साथ, बिना ATP (सुसाध्य विसरण)
• Na⁺/K⁺ पंप → 3 Na⁺ बाहर, 2 K⁺ अंदर, ATP से (सक्रिय परिवहन)

➡️ लिपिड आकार व ध्रुवता से छाँटते हैं + बाकी प्रोटीन चुनते हैं = वरणात्मक पारगम्य (तरल किर्मीर मॉडल)

कोशिका: जीवन की इकाई — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #CellMembrane #Biology""",
}
