"""WHY? — Why does a galvanic cell stop if you remove the salt bridge?  (Class 12 Chemistry · Electrochemistry)
Follows NCERT Class 12 Chemistry, Electrochemistry (Galvanic cells / Daniell cell): Zn(s)|Zn²⁺(aq)||Cu²⁺(aq)|Cu(s),
E° = 1.10 V. The salt bridge (U-tube with a saturated KCl or NH₄NO₃ solution set in agar-agar) completes the inner
circuit and keeps both solutions electrically neutral; without it the voltage drops to zero. At the anode Zn → Zn²⁺,
so the left solution would gain + charge; at the cathode Cu²⁺ → Cu, so the right solution is left with excess SO₄²⁻.
Through the bridge, anions (Cl⁻) move towards the anode compartment and cations (K⁺) towards the cathode compartment."""
import numpy as np
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why does a CELL die without the SALT BRIDGE?"
TAGS = "Class 12 Chemistry"
PLAN_RANK = 22
END_Y = 0.228

E_CU, E_ZN = 0.34, -0.76                        # standard reduction potentials (V), NCERT table
E_CELL = round(E_CU - E_ZN, 2)                  # E°cell = E°cathode − E°anode
assert abs(E_CELL - 1.10) < 1e-9                # spoken as "one point one volts"

BEATS = [
    ("hook",   "Remove the salt bridge, and a galvanic cell stops dead. Why?",
               "Remove the SALT BRIDGE → the cell stops dead. Why?", 4.4),
    ("cell",   "A Daniell cell: zinc and copper in their sulphate solutions. One point one volts.",
               f"Daniell cell: Zn in ZnSO₄, Cu in CuSO₄ → E° = {E_CELL:.2f} V", 5.0),
    ("flow",   "Zinc gives up electrons. They flow through the wire to the copper ions.",
               "Zn → Zn²⁺ + 2e⁻ · electrons flow through the wire · Cu²⁺ + 2e⁻ → Cu", 4.8),
    ("pull",   "Now remove the salt bridge.",
               "Now REMOVE the salt bridge…", 3.0),
    ("build",  "Zinc ions pile up on the left: positive. Extra sulphate on the right: negative.",
               "LEFT: extra Zn²⁺ → turns +   RIGHT: Cu²⁺ used up, extra SO₄²⁻ → turns −", 5.6),
    ("stop",   "Plus pulls electrons back, minus pushes them away. The flow stops at once.",
               "+ side pulls electrons BACK, − side pushes them AWAY → flow stops: 0 V", 5.2),
    ("bridge", "Bridge back: chloride ions go left, potassium ions go right. Both stay neutral.",
               "Bridge back: Cl⁻ → left, K⁺ → right → both solutions stay NEUTRAL", 5.0),
    ("math",   "The salt bridge completes the circuit and keeps both solutions neutral.",
               "Salt bridge = completes the circuit + keeps solutions neutral", 4.6),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""🔋 WHY? — Why does a galvanic cell STOP if you remove the salt bridge?

Daniell cell: Zn | ZnSO₄ ‖ CuSO₄ | Cu → E° = {E_CELL:.2f} V
Zn → Zn²⁺ + 2e⁻ (anode) · Cu²⁺ + 2e⁻ → Cu (cathode)

❌ No bridge: Zn²⁺ piles up on the left (+), extra SO₄²⁻ on the right (−)
→ electrons are pulled back & pushed away → current stops, voltage = 0
✅ Bridge (KCl in agar-agar): Cl⁻ → anode side, K⁺ → cathode side
→ completes the circuit + keeps both solutions electrically neutral ⚡

Electrochemistry — Class 12 Chemistry. A sure 2-mark board question! 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Electrochemistry #SaltBridge #Class12Chemistry #GalvanicCell #CBSE #BoardExam2027"""

ZNC, CUC = "#b8c4d6", "#e08a4c"                 # zinc grey, copper colour
SOL_L, SOL_R = "#6f7f99", "#1f6fd1"              # ZnSO₄ (colourless → drawn pale), CuSO₄ (blue)
XL, XR = -1.9, 1.9                               # beaker centres
WIRE_Y = 1.75
rng = np.random.default_rng(22)
ION_L = np.array([p for p in rng.uniform([-2.85, -1.75], [-1.3, -1.05], (40, 2)) if abs(p[0] - XL) > 0.3][:9])   # extra Zn²⁺ that pile up on the left
ION_R = np.array([p for p in rng.uniform([1.3, -1.75], [2.85, -0.8], (40, 2)) if abs(p[0] - XR) > 0.3][:9])     # Cu²⁺ on the right (used up when bridge is out)


# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
NO_STEP, YES_STEP = "No bridge → charge builds → current stops", "Salt bridge: completes circuit + keeps neutral"
HI_LABELS = {
    "anode (−)": "ऐनोड (−)", "cathode (+)": "कैथोड (+)", "salt bridge (KCl)": "लवण सेतु (KCl)",
    "← pulled back": "← वापस खिंचे", "pushed away →": "दूर धकेले →",
    NO_STEP: "सेतु नहीं → आवेश जमा → धारा बंद", YES_STEP: "लवण सेतु: परिपथ पूरा + विलयन उदासीन",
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


def lab(dax, x, y, s, col, a, size):
    if a > 0:
        size = size * 1.15 if _lang() == "hi" else size          # Devanagari reads smaller at the same point size
        outline(dax.text(x, y, L(s), ha="center", va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=9))


def bridge_in(c):
    """1 = salt bridge in place, 0 = removed."""
    out = ease(c.phase("pull", 0.15, 0.75))
    back = ease(c.phase("bridge", 0.0, 0.35))
    return 1 - out + back


def charge(c):
    """0..1 how much charge has piled up in the two solutions."""
    return ease(c.phase("build", 0.15, 0.9)) * (1 - ease(c.phase("bridge", 0.3, 0.75)))


def current(c):
    """0..1 electron flow in the wire."""
    on = ease(c.phase("flow", 0.0, 0.25))
    off = ease(c.phase("stop", 0.25, 0.7))
    back = ease(c.phase("bridge", 0.45, 0.8))
    return on * (1 - off) + back


def along(path, f):
    """Point at fraction f along a polyline."""
    p = np.array(path, float)
    seg = np.linalg.norm(np.diff(p, axis=0), axis=1)
    s = f * seg.sum()
    for i, L in enumerate(seg):
        if s <= L:
            return p[i] + (p[i + 1] - p[i]) * (s / L)
        s -= L
    return p[-1]


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    t = c.t
    dax = c.area(0.0, 0.0, 7.0)
    a0 = ease(c.phase("hook", 0.05, 0.4))
    ma = ease(c.phase("math", 0.0, 0.3))
    sc = a0 * (1 - 0.65 * ma)
    br = bridge_in(c)
    q = charge(c)
    cur = current(c)

    # beakers + solutions
    for x, sol in ((XL, SOL_L), (XR, SOL_R)):
        dax.add_patch(Rectangle((x - 1.05, -2.35), 2.1, 1.85, facecolor=sol, edgecolor="none",
                                alpha=sc * (0.35 if sol == SOL_L else 0.55), zorder=2))
        dax.plot([x - 1.1, x - 1.1, x + 1.1, x + 1.1], [-0.2, -2.4, -2.4, -0.2], color=LTGREY, lw=4,
                 alpha=sc, zorder=6, solid_joinstyle="round")
    # electrodes
    for x, col, sym in ((XL, ZNC, "Zn"), (XR, CUC, "Cu")):
        dax.add_patch(Rectangle((x - 0.16, -1.95), 0.32, 2.95, facecolor=col, edgecolor="#20262f", lw=1.5,
                                alpha=sc, zorder=7))
        outline(dax.text(x + (-0.55 if x < 0 else 0.55), 0.55, sym, ha="center", va="center", fontsize=30,
                         color=col, fontweight="bold", alpha=sc, zorder=9))
    sa = ease(c.phase("cell", 0.15, 0.45)) * (1 - ma)
    if sa > 0:
        outline(dax.text(XL, -2.18, "ZnSO₄", ha="center", va="center", fontsize=20, color=WHITE,
                         fontweight="bold", alpha=sa, zorder=9))
        outline(dax.text(XR, -2.18, "CuSO₄", ha="center", va="center", fontsize=20, color=WHITE,
                         fontweight="bold", alpha=sa, zorder=9))
        lab(dax, XL, -2.62, "anode (−)", CYAN, sa, 19)
        lab(dax, XR, -2.62, "cathode (+)", PINK, sa, 19)

    # wire + voltmeter
    wire = [(XL, 1.0), (XL, WIRE_Y), (XR, WIRE_Y), (XR, 1.0)]
    dax.plot(*zip(*wire), color=GOLD, lw=3.5, alpha=sc * 0.8, zorder=4)
    dax.add_patch(Circle((0, WIRE_Y), 0.5, facecolor="#0b1630", edgecolor=WHITE, lw=3, alpha=sc, zorder=8))
    volts = E_CELL * (1 - ease(c.phase("stop", 0.25, 0.7)) + ease(c.phase("bridge", 0.45, 0.8)))
    vcol = GREEN if volts > 0.05 else PINK
    outline(dax.text(0, WIRE_Y + 0.06, f"{volts:.2f}", ha="center", va="center", fontsize=26, color=vcol,
                     fontweight="bold", alpha=sc, zorder=9))
    outline(dax.text(0, WIRE_Y - 0.28, "V", ha="center", va="center", fontsize=18, color=LTGREY,
                     fontweight="bold", alpha=sc, zorder=9))
    # electrons in the wire (fade out when the flow stops)
    ea = sc * cur * ease(c.phase("flow", 0.1, 0.35))
    if ea > 0.01:
        for k in range(10):
            p = along(wire, (k / 10 + 0.22 * t) % 1.0)
            if abs(p[0]) < 0.55 and abs(p[1] - WIRE_Y) < 0.1:
                continue                                  # hidden behind the meter
            dax.add_patch(Circle(p, 0.09, color=GOLD, alpha=ea, zorder=9))
        if c.at("flow") and not c.at("pull"):
            outline(dax.text(-1.0, WIRE_Y + 0.38, "e⁻ →", ha="center", va="center", fontsize=24, color=GOLD,
                             fontweight="bold", alpha=ea, zorder=9))

    # salt bridge (inverted U), lifted out when removed
    lift = (1 - br) * 0.6
    ba = sc * br
    tube = [(-1.2, -1.25 + lift), (-1.2, 0.25 + lift), (1.2, 0.25 + lift), (1.2, -1.25 + lift)]
    if ba > 0.02:
        dax.plot(*zip(*tube), color="#d9e3f0", lw=30, alpha=ba * 0.9, zorder=5, solid_joinstyle="round",
                 solid_capstyle="butt")
        dax.plot(*zip(*tube), color="#f2e6b8", lw=22, alpha=ba, zorder=5, solid_joinstyle="round",
                 solid_capstyle="butt")
        la = ease(c.phase("hook", 0.4, 0.8)) * (1 - ease(c.phase("cell", 0.0, 0.2))) \
            + ease(c.phase("pull", 0.0, 0.2)) * (1 - ease(c.phase("pull", 0.5, 0.8)))
        if la > 0:
            lab(dax, 0, 0.62, "salt bridge (KCl)", "#f2e6b8", sc * min(1, la), 21)
    # ions through the bridge
    ia = sc * ease(c.phase("bridge", 0.3, 0.55)) * (1 - ma)
    if ia > 0.01:
        for k in range(4):
            f = (k / 4 + 0.18 * t) % 1.0
            pk = along(tube, f)                      # K⁺: left end → right end
            pc = along(tube[::-1], f)                # Cl⁻: right end → left end
            fade = min(1, f / 0.12, (1 - f) / 0.12)
            dax.add_patch(Circle(pk, 0.1, color=PURPLE, alpha=ia * fade, zorder=7))
            dax.add_patch(Circle(pc, 0.1, color=GREEN, alpha=ia * fade, zorder=7))
        outline(dax.text(-0.62, 0.66, "← Cl⁻", ha="center", va="center", fontsize=23, color=GREEN,
                         fontweight="bold", alpha=ia, zorder=9))
        outline(dax.text(0.62, 0.66, "K⁺ →", ha="center", va="center", fontsize=23, color=PURPLE,
                         fontweight="bold", alpha=ia, zorder=9))

    # charge build-up when the bridge is out
    if q > 0.01:
        n = int(round(q * len(ION_L)))
        for (x, y) in ION_L[:n]:
            dax.add_patch(Circle((x, y), 0.1, color=ZNC, alpha=sc, zorder=3))
        for (x, y) in ION_R[n:]:
            dax.add_patch(Circle((x, y), 0.1, color=CYAN, alpha=sc * 0.9, zorder=3))
        outline(dax.text(XL - 0.6, -0.7, "+ +", ha="center", va="center", fontsize=44, color=PINK,
                         fontweight="bold", alpha=sc * q, zorder=9))
        outline(dax.text(XR + 0.6, -0.7, "− −", ha="center", va="center", fontsize=44, color=CYAN,
                         fontweight="bold", alpha=sc * q, zorder=9))
    elif not c.at("pull") or c.at("bridge"):
        for (x, y) in ION_R:
            dax.add_patch(Circle((x, y), 0.1, color=CYAN, alpha=sc * 0.9 * ease(c.phase("cell", 0.2, 0.5)),
                                 zorder=3))
    # "stopped" arrows: electrons pulled back / pushed away
    sa2 = ease(c.phase("stop", 0.05, 0.3)) * (1 - ease(c.phase("bridge", 0.0, 0.3)))
    if sa2 > 0:
        lab(dax, -1.0, WIRE_Y + 0.42, "← pulled back", PINK, sc * sa2, 19)
        lab(dax, 1.2, WIRE_Y - 0.42, "pushed away →", CYAN, sc * sa2, 19)

    c.steps([(L(NO_STEP), 0.0, WHITE), (L(YES_STEP), 0.35, GOLD)], ys=(0.352, 0.290))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "लवण सेतु बिना सेल बंद क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("लवण सेतु हटाते ही गैल्वेनी सेल एकदम रुक जाता है। क्यों?",
                   "लवण सेतु हटाया → सेल एकदम बंद! क्यों?"),
        "cell":   ("डेनियल सेल: ज़िंक और कॉपर, अपने सल्फेट विलयनों में। एक दशमलव एक वोल्ट।",
                   f"डेनियल सेल: ZnSO₄ में Zn, CuSO₄ में Cu → E° = {E_CELL:.2f} V"),
        "flow":   ("ज़िंक इलेक्ट्रॉन छोड़ता है। ये तार से होकर कॉपर आयनों तक पहुँचते हैं।",
                   "Zn → Zn²⁺ + 2e⁻ · इलेक्ट्रॉन तार से बहते हैं · Cu²⁺ + 2e⁻ → Cu"),
        "pull":   ("अब लवण सेतु हटा दीजिए।",
                   "अब लवण सेतु हटाइए…"),
        "build":  ("बाईं ओर ज़िंक आयन जमा, यानी धनावेश। दाईं ओर बचे सल्फेट, यानी ऋणावेश।",
                   "बाएँ: Zn²⁺ जमा → धनावेश +   दाएँ: Cu²⁺ खत्म, SO₄²⁻ बचे → ऋणावेश −"),
        "stop":   ("धन भाग इलेक्ट्रॉन वापस खींचता है, ऋण भाग धकेलता है। बहाव तुरंत रुक जाता है।",
                   "+ भाग इलेक्ट्रॉन वापस खींचे, − भाग धकेले → बहाव बंद: 0 V"),
        "bridge": ("सेतु वापस लगाइए। क्लोराइड आयन बाएँ, पोटैशियम आयन दाएँ। दोनों विलयन उदासीन।",
                   "सेतु वापस: Cl⁻ → बाएँ, K⁺ → दाएँ → दोनों विलयन उदासीन"),
        "math":   ("लवण सेतु परिपथ पूरा करता है और दोनों विलयन उदासीन रखता है।",
                   "लवण सेतु = परिपथ पूरा + विलयन उदासीन"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""🔋 WHY? (हिंदी) — लवण सेतु हटाने पर गैल्वेनी सेल काम करना क्यों बंद कर देता है?

डेनियल सेल: Zn | ZnSO₄ ‖ CuSO₄ | Cu → E° = {E_CELL:.2f} V
Zn → Zn²⁺ + 2e⁻ (ऐनोड) · Cu²⁺ + 2e⁻ → Cu (कैथोड)

❌ सेतु नहीं: बाएँ Zn²⁺ जमा (+), दाएँ SO₄²⁻ बचे (−)
→ इलेक्ट्रॉन वापस खिंचते और धकेले जाते हैं → धारा बंद, वोल्टता = 0
✅ सेतु (अगर-अगर में KCl): Cl⁻ → ऐनोड की ओर, K⁺ → कैथोड की ओर
→ परिपथ पूरा + दोनों विलयन विद्युत उदासीन ⚡

वैद्युत रसायन — कक्षा 12 रसायन विज्ञान। बोर्ड का पक्का 2 अंक का प्रश्न! 📘

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Electrochemistry #SaltBridge #Class12Chemistry #BoardExam2027""",
}
