"""WHY? — Why does graphite conduct electricity but diamond does not?  (Class 10 Science · Carbon and its Compounds;
Metals and Non-metals lists graphite as the non-metal that conducts)"""
import math
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

# ── the numbers, computed ──
VALENCE = 4                                  # carbon 2,4 → 4 valence electrons
BONDS = {"diamond": 4, "graphite": 3}         # NCERT: diamond — each C bonded to 4; graphite — to 3 in the same plane
FREE = {k: VALENCE - v for k, v in BONDS.items()}
assert FREE == {"diamond": 0, "graphite": 1}
TETRA = math.degrees(math.acos(-1 / 3))       # 109.47° between diamond's bonds
HEX = 360 / BONDS["graphite"]                 # 120° between graphite's bonds (flat hexagons)
D_TXT = f"{VALENCE} − {BONDS['diamond']} = {FREE['diamond']} free e⁻"
G_TXT = f"{VALENCE} − {BONDS['graphite']} = {FREE['graphite']} free e⁻"
D_STEP = f"Diamond: {D_TXT} → insulator"
G_STEP = f"Graphite: {G_TXT} → conductor"

TITLE = "Why does GRAPHITE conduct, but not DIAMOND?"
TAGS = "Class 10 Science"
PLAN_RANK = 6
END_Y = 0.418
BEATS = [
    ("hook",     "Diamond and graphite: both pure carbon. Why does only graphite conduct?",
                 "Diamond & graphite: BOTH pure carbon. Why does only GRAPHITE conduct?", 3.6),
    ("four",     "Each carbon atom has four outer electrons for bonding.",
                 "Each carbon atom has 4 VALENCE electrons for bonding.", 3.2),
    ("diamond",  "In diamond, each carbon bonds to four others. All four electrons are locked.",
                 "DIAMOND: each C bonds to 4 others → all 4 electrons LOCKED in bonds.", 4.6),
    ("graphite", "In graphite, each carbon bonds to only three, in flat layers.",
                 "GRAPHITE: each C bonds to only 3 others → flat HEXAGONAL layers.", 4.2),
    ("free",     "So one electron per atom is spare, and free to move across the layer.",
                 "1 SPARE electron per atom → FREE to move across the layer.", 4.6),
    ("battery",  "Add a battery. Graphite's electrons flow and the bulb glows. Diamond stays dark.",
                 "Battery on: graphite's free electrons FLOW → bulb glows. Diamond: dark.", 5.4),
    ("math",     "Zero free electrons in diamond. One per atom in graphite.",
                 "Diamond: 4 − 4 = 0 free e⁻. Graphite: 4 − 3 = 1 free e⁻ per atom.", 3.8),
    ("exam",     "Board tip: graphite is a non-metal that conducts, so it is used for electrodes.",
                 "Board tip: graphite = a NON-METAL that conducts → used as ELECTRODES.", 4.4),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """💎 WHY? — Why does GRAPHITE conduct electricity but DIAMOND doesn't? Both are pure carbon!

Every carbon atom has 4 valence electrons.
💎 Diamond: each C bonds to 4 others (rigid 3-D network) → all 4 electrons locked in bonds → 0 free → insulator ❌
✏️ Graphite: each C bonds to only 3 others (flat hexagonal layers) → 1 spare electron per atom, shared over the whole layer → free to move → conductor ✅
Connect a battery: graphite's free electrons flow, the bulb glows 💡

Board tip: graphite is the non-metal exception that conducts — that's why it's used for electrodes.
Carbon and its Compounds — Class 10 Science. 📘

💾 Save it · 📤 Share with your science group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Allotropes #CarbonAndItsCompounds #Class10Science #Chemistry #BoardExam2027 #CBSE"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "DIAMOND": "हीरा", "GRAPHITE": "ग्रेफ़ाइट", "pure carbon": "शुद्ध कार्बन",
    "4 valence electrons": "4 संयोजकता इलेक्ट्रॉन",
    "4 bonds · all locked": "4 आबंध · सब बंधे", "3 bonds + 1 spare": "3 आबंध + 1 बचा",
    "spare e⁻ free to move": "बचे e⁻ घूमने को मुक्त", "layers": "परतें",
    "bulb glows": "बल्ब जला", "no current": "धारा नहीं",
    "non-metal, yet conducts → electrodes": "अधातु, फिर भी चालक → इलेक्ट्रोड",
    D_STEP: f"हीरा: {D_TXT.replace('free', 'मुक्त')} → कुचालक",
    G_STEP: f"ग्रेफ़ाइट: {G_TXT.replace('free', 'मुक्त')} → चालक",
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
    """Devanagari fallback after the house Latin font (matplotlib ≥ 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    f = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(f))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


# ── geometry ──
DX, GX, PY = -2.0, 2.0, 0.6        # panel centres
BL = 1.25                           # diamond bond length (drawing units)
A = 0.46                            # graphite bond length
WIRE_Y = -2.3
D_ATOM, G_ATOM = "#bfe9ff", "#9aa3b2"

_T = np.array([[0, 0, 1]] + [[math.sqrt(8) / 3 * math.cos(k * 2 * math.pi / 3), math.sqrt(8) / 3 * math.sin(k * 2 * math.pi / 3), -1 / 3]
                               for k in range(3)])          # one bond straight up, three below
assert abs(math.degrees(math.acos(_T[0] @ _T[1])) - TETRA) < 1e-9


def _hex_lattice():
    a1 = np.array([1.5 * A, math.sqrt(3) / 2 * A])
    a2 = np.array([1.5 * A, -math.sqrt(3) / 2 * A])
    pts = []
    for i in range(-8, 9):
        for j in range(-8, 9):
            for b in (np.zeros(2), np.array([A, 0.0])):
                p = i * a1 + j * a2 + b
                if abs(p[0]) <= 1.5 and abs(p[1]) <= 1.2:
                    pts.append(p)
    pts = np.array(pts)
    bonds = [(i, j) for i in range(len(pts)) for j in range(i + 1, len(pts))
             if abs(np.linalg.norm(pts[i] - pts[j]) - A) < 1e-6]
    c = int(np.argmin(np.linalg.norm(pts - np.array([0.05, 0.0]), axis=1)))
    return pts, bonds, c


HP, HB, HC = _hex_lattice()
_cb = [b for b in HB if HC in b]
assert len(_cb) == BONDS["graphite"]            # the centre atom really has 3 bonds
_v = [HP[j if i == HC else i] - HP[HC] for i, j in _cb]
assert abs(math.degrees(math.acos(np.dot(_v[0], _v[1]) / A / A)) - HEX) < 1e-6
XMIN, XMAX = HP[:, 0].min(), HP[:, 0].max()
rng = np.random.default_rng(11)
PH = rng.uniform(0, 2 * math.pi, (len(HP), 2))


def _rot(v, az, el=0.38):
    """Rotate about the vertical axis by az, tilt by el; return screen (x, y) and depth."""
    x, y, z = v
    x, y = x * math.cos(az) - y * math.sin(az), x * math.sin(az) + y * math.cos(az)
    y, z = y * math.cos(el) - z * math.sin(el), y * math.sin(el) + z * math.cos(el)
    return np.array([x, z]), y


def label(dax, x, y, s, col, a, size=22):
    if a > 0:
        size = size * 1.15 if _lang() == "hi" else size          # Devanagari reads smaller at the same point size
        outline(dax.text(x, y, L(s), ha="center", va="center", fontsize=size, fontweight="bold", color=col,
                         alpha=min(1, a), zorder=12))


def edot(dax, x, y, a, col=GOLD, r=0.075, z=11):
    if a > 0:
        dax.add_patch(Circle((x, y), r * 1.9, color=col, alpha=0.25 * a, zorder=z - 1, lw=0))
        dax.add_patch(Circle((x, y), r, facecolor=col, edgecolor=NAVY, lw=1.2, alpha=a, zorder=z))


def atom(dax, x, y, r, col, a, z=8, txt=True, size=20):
    if a <= 0:
        return
    dax.add_patch(Circle((x, y), r, facecolor=col, edgecolor=NAVY, lw=2, alpha=a, zorder=z))
    if txt:
        dax.text(x, y, "C", ha="center", va="center", fontsize=size, fontweight="bold", color=NAVY, alpha=a, zorder=z + 0.5)


def bulb(dax, x, y, glow, a):
    for r, al in ((0.62, 0.12), (0.42, 0.25)):
        dax.add_patch(Circle((x, y), r, color=GOLD, alpha=al * glow * a, zorder=6, lw=0))
    dax.add_patch(Circle((x, y), 0.24, facecolor="#fff3b0" if glow > 0.3 else "#3a3f4b", edgecolor=GOLD if glow > 0.3 else GREY,
                         lw=3, alpha=a, zorder=8))


def circuit(dax, cx, a, glow, t):
    if a <= 0:
        return
    x0, x1 = cx - 1.72, cx + 1.72
    dax.plot([x0, x0, x1, x1], [PY, WIRE_Y, WIRE_Y, PY], color=LTGREY, lw=3, alpha=a, zorder=5, solid_joinstyle="round")
    for x in (x0, x1):                                            # electrodes touching the sample
        dax.add_patch(Rectangle((x - 0.07, PY - 0.8), 0.14, 1.6, color=GREY, alpha=a, zorder=9))
    bulb(dax, cx - 0.55, WIRE_Y, glow, a)
    bx = cx + 0.6                                                # battery: short (−) plate left, long (+) plate right
    dax.add_patch(Rectangle((bx - 0.2, WIRE_Y - 0.25), 0.4, 0.5, color=NAVY, zorder=6))
    dax.plot([bx - 0.12, bx - 0.12], [WIRE_Y - 0.15, WIRE_Y + 0.15], color=WHITE, lw=5, alpha=a, zorder=7)
    dax.plot([bx + 0.12, bx + 0.12], [WIRE_Y - 0.3, WIRE_Y + 0.3], color=WHITE, lw=3, alpha=a, zorder=7)
    outline(dax.text(bx + 0.12, WIRE_Y + 0.5, "+", ha="center", va="center", fontsize=22, color=PINK, fontweight="bold",
                     alpha=a, zorder=9))
    outline(dax.text(bx - 0.12, WIRE_Y + 0.5, "−", ha="center", va="center", fontsize=22, color=CYAN, fontweight="bold",
                     alpha=a, zorder=9))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.0, 8.0)
    t = c.t
    h0 = ease(c.phase("hook", 0.05, 0.3))
    icons = h0 * (1 - ease(c.phase("four", 0.0, 0.25)))
    four = ease(c.phase("four", 0.15, 0.45))
    dm = ease(c.phase("diamond", 0.0, 0.4))
    gr = ease(c.phase("graphite", 0.0, 0.45))
    fr = ease(c.phase("free", 0.1, 0.45))
    bat = ease(c.phase("battery", 0.0, 0.3))
    flow = ease(c.phase("battery", 0.25, 0.45))
    exam = ease(c.phase("exam", 0.0, 0.25))
    endf = 1 - ease(c.phase("end", 0.0, 0.2))

    # panel headers (stay all the way)
    label(dax, DX, 2.62, "DIAMOND", CYAN, h0, 28)
    label(dax, GX, 2.62, "GRAPHITE", LTGREY, h0, 28)

    # hook: a gem and a pencil lead, both "pure carbon"
    if icons > 0:
        s = 1.25 * back_out(min(1, ease(c.phase("hook", 0.05, 0.35))))
        gem = [(DX - 1.0 * s, PY + 0.3 * s), (DX - 0.55 * s, PY + 0.85 * s), (DX + 0.55 * s, PY + 0.85 * s),
               (DX + 1.0 * s, PY + 0.3 * s), (DX, PY - 1.0 * s)]
        dax.add_patch(Polygon(gem, closed=True, facecolor="#9fe3ff", edgecolor=WHITE, lw=3, alpha=0.85 * icons, zorder=6))
        for p, q in (((DX - 1.0 * s, PY + 0.3 * s), (DX + 1.0 * s, PY + 0.3 * s)), ((DX - 0.35 * s, PY + 0.3 * s), (DX, PY - 1.0 * s)),
                     ((DX + 0.35 * s, PY + 0.3 * s), (DX, PY - 1.0 * s)), ((DX - 0.35 * s, PY + 0.3 * s), (DX - 0.55 * s, PY + 0.85 * s)),
                     ((DX + 0.35 * s, PY + 0.3 * s), (DX + 0.55 * s, PY + 0.85 * s))):
            dax.plot([p[0], q[0]], [p[1], q[1]], color=WHITE, lw=2, alpha=0.8 * icons, zorder=7)
        dax.add_patch(Polygon([(GX - 1.2 * s, PY - 0.22 * s), (GX + 0.7 * s, PY - 0.22 * s), (GX + 1.25 * s, PY),
                               (GX + 0.7 * s, PY + 0.22 * s), (GX - 1.2 * s, PY + 0.22 * s)], closed=True,
                              facecolor="#4a505c", edgecolor=LTGREY, lw=3, alpha=icons, zorder=6))
        label(dax, DX, PY - 1.75, "pure carbon", WHITE, icons, 24)
        label(dax, GX, PY - 1.75, "pure carbon", WHITE, icons, 24)

    # one carbon atom with its 4 valence electrons; it slides into the diamond panel
    if four > 0 and dm < 1:
        cx = lerp(0.0, DX, dm)
        a = four * (1 - dm)
        atom(dax, cx, PY, 0.55, D_ATOM, a, z=9, size=36)
        for k in range(VALENCE):
            ang = t * 1.6 + k * math.pi / 2
            edot(dax, cx + 0.98 * math.cos(ang), PY + 0.98 * math.sin(ang), a, r=0.11)
        dax.add_patch(Circle((cx, PY), 0.98, fill=False, edgecolor=GOLD, lw=1.5, ls="--", alpha=0.5 * a, zorder=7))
        label(dax, cx, PY - 1.75, "4 valence electrons", GOLD, a * (1 - dm), 26)

    # diamond: rotating tetrahedral unit — every one of the 4 electrons sits in a bond
    if dm > 0:
        az = math.radians(30 + 12 * math.sin(0.6 * t))        # classic view: one bond up, three spread below
        cen = np.array([DX, PY])
        nb = []
        for v in _T:
            p, d = _rot(v * BL, az)
            nb.append((cen + p * dm, d, v))
        stubs = ease(c.phase("diamond", 0.3, 0.7))
        for p, d, v in nb:                                         # second shell: the 3-D network goes on
            for w in _T:
                if np.allclose(w, v):
                    continue
                q, _ = _rot(-w * BL * 0.55, az)
                dax.plot([p[0], p[0] + q[0]], [p[1], p[1] + q[1]], color=D_ATOM, lw=2.5, alpha=0.35 * stubs, zorder=4)
        for p, d, v in sorted(nb, key=lambda x: x[1]):
            dn = d / BL                                            # depth −1 (back) … +1 (front)
            dax.plot([cen[0], p[0]], [cen[1], p[1]], color=D_ATOM, lw=4, alpha=0.9 * dm, zorder=5 + 0.1 * dn)
            atom(dax, p[0], p[1], 0.27 + 0.05 * dn, D_ATOM, dm * (0.8 + 0.2 * dn), z=6 + dn, size=16)
        atom(dax, cen[0], cen[1], 0.34, D_ATOM, dm, z=8, size=22)
        lk = ease(c.phase("diamond", 0.35, 0.75))
        for p, d, v in nb:                                         # electron pair parked on each bond
            m = (cen + p) / 2
            u = (p - cen) / (np.linalg.norm(p - cen) + 1e-9)
            n = np.array([-u[1], u[0]]) * 0.12
            edot(dax, *(lerp(cen, m + n, lk)), dm, z=12)
            edot(dax, *(m - n), lk, col=D_ATOM, z=12)
        label(dax, DX, PY - 1.75, "4 bonds · all locked", PINK, ease(c.phase("diamond", 0.55, 0.85)) * (1 - bat), 22)

    # graphite: flat hexagonal layer (+ a faint layer behind it)
    if gr > 0:
        off = np.array([GX, PY])
        for sh, al in ((np.array([0.22, -0.26]), 0.28), (np.zeros(2), 1.0)):
            for i, j in HB:
                p, q = HP[i] + off + sh, HP[j] + off + sh
                if (p[0] - off[0] - XMIN) / (XMAX - XMIN) > gr * 1.05:
                    continue
                dax.plot([p[0], q[0]], [p[1], q[1]], color=G_ATOM, lw=3.5 if al == 1 else 2.5, alpha=al * gr, zorder=4 if al < 1 else 5)
            for k, p in enumerate(HP):
                if (p[0] - XMIN) / (XMAX - XMIN) > gr * 1.05:
                    continue
                atom(dax, *(p + off + sh), 0.12 if al == 1 else 0.08, G_ATOM, al * gr, z=4.5 if al < 1 else 6, txt=False)
        label(dax, GX + 1.25, PY - 1.45, "layers", LTGREY, ease(c.phase("graphite", 0.5, 0.8)) * (1 - fr) * 0.9, 18)
        # highlight the centre atom: 3 bonds hold 3 electrons, the 4th is left over
        hl = ease(c.phase("graphite", 0.45, 0.8)) * (1 - ease(c.phase("free", 0.3, 0.6)))
        if hl > 0:
            pc = HP[HC] + off
            dax.add_patch(Circle(pc, 0.34, color=GOLD, alpha=0.18 * hl, zorder=6, lw=0))
            for i, j in _cb:
                q = HP[j if i == HC else i] + off
                dax.plot([pc[0], q[0]], [pc[1], q[1]], color=GOLD, lw=5, alpha=hl, zorder=7)
                edot(dax, *(pc + 0.62 * (q - pc)), hl, z=12)
            atom(dax, *pc, 0.17, WHITE, hl, z=8, size=13)
            edot(dax, pc[0] + 0.3 * math.cos(math.pi / 3), pc[1] + 0.3 * math.sin(math.pi / 3), hl, col=GREEN, r=0.1, z=13)
        label(dax, GX, PY - 1.75, "3 bonds + 1 spare", GREEN, ease(c.phase("graphite", 0.6, 0.9)) * (1 - ease(c.phase("free", 0.05, 0.25))), 22)
        # free electrons: one per atom, smeared over the whole layer
        if fr > 0:
            for k, p in enumerate(HP):
                x = p[0] + 0.12 * math.sin(t * 2.3 + PH[k, 0])
                y = p[1] + 0.1 * math.cos(t * 1.9 + PH[k, 1])
                if flow > 0:                                       # electrons drift towards the + terminal (right)
                    x = XMIN + ((x - XMIN + flow * 0.55 * (t - c.beat("battery")["start"])) % (XMAX - XMIN))
                edot(dax, x + off[0], y + off[1], fr, col=GREEN, r=0.065, z=12)
            label(dax, GX, PY - 1.75, "spare e⁻ free to move", GREEN, ease(c.phase("free", 0.3, 0.55)) * (1 - bat), 22)

    # battery circuits under both samples
    ca = bat * (1 - exam)
    if ca > 0:
        circuit(dax, DX, ca, 0.0, t)
        circuit(dax, GX, ca, flow, t)
        label(dax, GX, PY - 1.75, "bulb glows", GOLD, flow * ca, 20)
        label(dax, DX, PY - 1.75, "no current", PINK, flow * ca, 20)

    if exam > 0:
        c.text(0.5, 0.445, L("non-metal, yet conducts → electrodes"), size=30, color=GREEN, alpha=exam * endf, max_w=0.92)

    c.steps([(L(D_STEP), 0.05, WHITE), (L(G_STEP), 0.45, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "ग्रेफ़ाइट चालक, हीरा क्यों नहीं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("हीरा और ग्रेफ़ाइट, दोनों शुद्ध कार्बन। फिर चालक सिर्फ़ ग्रेफ़ाइट क्यों?",
                     "हीरा और ग्रेफ़ाइट: दोनों शुद्ध कार्बन। फिर चालक सिर्फ़ ग्रेफ़ाइट क्यों?"),
        "four":     ("हर कार्बन परमाणु के पास आबंध के लिए चार संयोजकता इलेक्ट्रॉन होते हैं।",
                     "हर कार्बन परमाणु: 4 संयोजकता इलेक्ट्रॉन"),
        "diamond":  ("हीरे में हर कार्बन चार कार्बन से जुड़ता है। चारों इलेक्ट्रॉन आबंधों में बंध जाते हैं।",
                     "हीरा: हर C चार C से जुड़ा → चारों इलेक्ट्रॉन आबंधों में बंधे"),
        "graphite": ("ग्रेफ़ाइट में हर कार्बन सिर्फ़ तीन से जुड़ता है, समतल षट्कोणीय परतों में।",
                     "ग्रेफ़ाइट: हर C सिर्फ़ तीन C से → समतल षट्कोणीय परतें"),
        "free":     ("तो हर परमाणु का एक इलेक्ट्रॉन बच जाता है, जो परत में घूमने को मुक्त है।",
                     "हर परमाणु का 1 इलेक्ट्रॉन बचा → परत में घूमने को मुक्त"),
        "battery":  ("बैटरी जोड़िए। ग्रेफ़ाइट के इलेक्ट्रॉन बहते हैं और बल्ब जलता है। हीरे का बल्ब बुझा रहता है।",
                     "बैटरी जोड़ी: ग्रेफ़ाइट में इलेक्ट्रॉन बहे → बल्ब जला। हीरा: बल्ब बुझा"),
        "math":     ("हीरे में मुक्त इलेक्ट्रॉन शून्य। ग्रेफ़ाइट में हर परमाणु का एक।",
                     "हीरा: 4 − 4 = 0 मुक्त e⁻। ग्रेफ़ाइट: 4 − 3 = 1 मुक्त e⁻"),
        "exam":     ("बोर्ड टिप: ग्रेफ़ाइट एक अधातु है जो बिजली का चालक है, इसलिए इससे इलेक्ट्रोड बनते हैं।",
                     "बोर्ड टिप: ग्रेफ़ाइट = चालक अधातु → इलेक्ट्रोड में उपयोग"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """💎 WHY? (हिंदी) — ग्रेफ़ाइट बिजली का चालक है, पर हीरा नहीं — क्यों? दोनों शुद्ध कार्बन हैं!

हर कार्बन परमाणु के पास 4 संयोजकता इलेक्ट्रॉन होते हैं।
💎 हीरा: हर C चार C से जुड़ा (कठोर त्रिविमीय जाल) → चारों इलेक्ट्रॉन आबंधों में बंधे → मुक्त इलेक्ट्रॉन 0 → कुचालक ❌
✏️ ग्रेफ़ाइट: हर C सिर्फ़ तीन C से जुड़ा (समतल षट्कोणीय परतें) → हर परमाणु का 1 इलेक्ट्रॉन बचा, पूरी परत में फैला → मुक्त → चालक ✅
बैटरी जोड़ें: ग्रेफ़ाइट में इलेक्ट्रॉन बहते हैं, बल्ब जलता है 💡

बोर्ड टिप: ग्रेफ़ाइट वह अधातु है जो बिजली का चालक है — इसीलिए इससे इलेक्ट्रोड बनते हैं।
कार्बन एवं उसके यौगिक — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने साइंस ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Science #Allotropes #BoardExam2027""",
}
