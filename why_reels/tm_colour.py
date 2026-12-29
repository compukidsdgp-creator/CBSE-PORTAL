"""WHY? — Why are transition metal compounds brightly coloured?  (Class 12 Chemistry · d- and f-Block / Coordination)
Follows NCERT Class 12 Chemistry, The d- and f-Block Elements ("Formation of Coloured Ions") and Coordination
Compounds ("Colour in Coordination Compounds", crystal field theory): ligands such as H₂O split the five d orbitals
of the metal ion into a lower t₂g set (3) and an upper e_g set (2) separated by Δo. An electron excited from a lower
to a higher d orbital absorbs light whose frequency lies in the visible region; the colour seen is the complementary
colour of the light absorbed. Cu²⁺ (3d⁹) in water absorbs in the orange–red end and looks blue; Zn²⁺ (3d¹⁰) and
Sc³⁺ (3d⁰) have no possible d–d jump, so they are colourless (NCERT Table 4.5)."""
import numpy as np
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why are TRANSITION metal compounds COLOURED?"
TAGS = "Class 12 Chemistry"
PLAN_RANK = 30
END_Y = 0.228

# d-electron counts from atomic numbers: M(n+) = [Ar] 3d^(Z − 18 − n) for these first-row ions (4s leaves first)
Z = {"Sc": 21, "Cu": 29, "Zn": 30}
D_CU, D_ZN, D_SC = Z["Cu"] - 18 - 2, Z["Zn"] - 18 - 2, Z["Sc"] - 18 - 3
assert (D_CU, D_ZN, D_SC) == (9, 10, 0)


def fill(n, slots):
    """Aufbau / Hund filling of n electrons into `slots` degenerate orbitals → electrons per orbital."""
    occ = [0] * slots
    for i in range(n):
        occ[i % slots] += 1
    return occ


def split_fill(n):
    """Octahedral filling for the cases shown (strong pairing irrelevant for d⁹/d¹⁰): t₂g first (6), then e_g."""
    return fill(min(n, 6), 3), fill(max(0, n - 6), 2)


FREE_CU = fill(D_CU, 5)                         # [2, 2, 2, 2, 1]
T_CU, E_CU = split_fill(D_CU)                   # [2, 2, 2], [2, 1]
T_ZN, E_ZN = split_fill(D_ZN)                   # [2, 2, 2], [2, 2]
assert sum(FREE_CU) == sum(T_CU) + sum(E_CU) == 9 and E_CU == [2, 1] and E_ZN == [2, 2]

# visible spectrum strip; Cu²⁺(aq) absorbs at the orange–red end (broad band peaking near 800 nm)
LAM0, LAM1 = 380, 750
ABS0 = 590                                      # absorbed from ~590 nm to the red end of the strip
CU_BLUE = "#2f86e0"

BEATS = [
    ("hook",   "Copper sulphate is blue. Zinc sulphate is colourless. Why are transition metal compounds coloured?",
               "CuSO₄ is BLUE. ZnSO₄ is COLOURLESS. Why are transition metal compounds coloured?", 4.6),
    ("dorb",   "It's the d orbitals. In a free copper ion, all five have equal energy.",
               "It's the d ORBITALS: in a free Cu²⁺ ion, all five have EQUAL energy.", 4.6),
    ("split",  "Water ligands surround the ion, and split the d orbitals: three lower, two higher.",
               "Water ligands surround the ion → d orbitals SPLIT: 3 lower (t₂g), 2 higher (eg).", 5.2),
    ("absorb", "Light falls on it. An electron jumps the gap, absorbing light of that energy.",
               "Light falls on it → an electron JUMPS the gap Δo, absorbing that energy.", 4.8),
    ("see",    "Copper absorbs orange red light. The rest reaches our eyes, so we see blue.",
               "Cu²⁺ absorbs ORANGE–RED → the rest reaches our eyes → we see BLUE.", 4.6),
    ("zinc",   "Zinc ion has ten d electrons. All orbitals full: no jump, no colour.",
               "Zn²⁺ = 3d¹⁰: all d orbitals FULL → no jump → no colour.", 4.6),
    ("math",   "Partly filled d orbitals give colour. We see the complement of the colour absorbed.",
               "Partly filled d orbitals → COLOUR. We see the complement of the colour absorbed.", 5.0),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🌈 WHY? — Why are transition metal compounds so brightly coloured?

CuSO₄ solution is blue 💙 … ZnSO₄ solution is colourless. Why?
Water ligands split the five d orbitals: 3 lower (t₂g) + 2 higher (eg) ⚡
An electron jumps the gap Δo → it absorbs visible light of that energy.
Cu²⁺ (3d⁹) absorbs orange–red → we see the complementary colour: BLUE ✨
Zn²⁺ (3d¹⁰) and Sc³⁺ (3d⁰): no d–d jump possible → colourless.

The d- and f-Block Elements + Coordination Compounds — Class 12 Chemistry. 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #TransitionElements #CrystalFieldTheory #CoordinationCompounds #Class12Chemistry #CBSE #BoardExams"""


def lam_rgb(l):
    """Approximate visible colour of wavelength l (nm), for the spectrum strip."""
    if l < 440:
        r, g, b = (440 - l) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, (510 - l) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, (645 - l) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 0.35 + 0.65 * (l - 380) / 40 if l < 420 else (0.35 + 0.65 * (750 - l) / 50 if l > 700 else 1.0)
    return (r * f, g * f, b * f)


# geometry (drawing units; area width 7 → height ≈ 5.3, y in about −2.65…2.65)
FREE_X = [-3.0 + 0.62 * i for i in range(5)]    # five equal-energy lines
FREE_Y = 1.15
T_X, T_Y = [1.15, 1.95, 2.75], 0.35
E_X, E_Y = [1.55, 2.35], 2.0
LW = 0.5                                        # half … line length 0.5


def level(dax, x, y, occ, a, col=WHITE, w=0.5):
    dax.plot([x - w / 2, x + w / 2], [y, y], color=col, lw=4, alpha=a, zorder=5, solid_capstyle="round")
    if occ >= 1:
        arrow(dax, x - 0.09, y, +1, a)
    if occ >= 2:
        arrow(dax, x + 0.09, y, -1, a)


def arrow(dax, x, y, d, a, col=GOLD):
    y0, y1 = (y + 0.04, y + 0.40) if d > 0 else (y + 0.40, y + 0.04)
    dax.annotate("", xy=(x, y1), xytext=(x, y0),
                 arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25", color=col, lw=3, alpha=a), zorder=7)


def beaker(dax, cx, liquid, la, a, label, sub, subcol):
    dax.add_patch(Rectangle((cx - 0.95, -1.3), 1.9, 1.9, facecolor=liquid, edgecolor="none", alpha=la * a, zorder=3))
    dax.plot([cx - 1.05, cx - 1.05, cx + 1.05, cx + 1.05], [1.4, -1.4, -1.4, 1.4], color=LTGREY, lw=4, alpha=a, zorder=4)
    outline(dax.text(cx, 1.85, label, ha="center", va="center", fontsize=30, color=WHITE, fontweight="bold",
                     alpha=a, zorder=9))
    outline(dax.text(cx, -1.95, sub, ha="center", va="center", fontsize=26, color=subcol, fontweight="bold",
                     alpha=a, zorder=9))


def draw(c):
    dax = c.area(0.0, 0.0, 7.0)
    t = c.t
    # scene 1: two beakers
    b_in = ease(c.phase("hook", 0.05, 0.35))
    b_out = ease(c.phase("dorb", 0.0, 0.25))
    ba = b_in * (1 - b_out)
    if ba > 0.01:
        beaker(dax, -1.6, CU_BLUE, 0.85, ba, "CuSO₄", "blue", CYAN)
        beaker(dax, 1.6, "#dfe8f0", 0.22, ba * ease(c.phase("hook", 0.25, 0.55)), "ZnSO₄", "colourless", LTGREY)

    # scene 2: the d-orbital energy diagram
    da = ease(c.phase("dorb", 0.2, 0.5))
    if da <= 0.01:
        return
    zn = ease(c.phase("zinc", 0.0, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.3)))
    sp = ease(c.phase("split", 0.35, 0.75))
    jump = ease(c.phase("absorb", 0.35, 0.8)) * (1 - zn) * (1 - ease(c.phase("math", 0.0, 0.3)))

    # ion label (top left)
    fr = ease(c.phase("split", 0.0, 0.25))
    outline(dax.text(-1.76, 2.35, "free Cu²⁺ · 3d⁹", ha="center", va="center", fontsize=26, color=CYAN,
                     fontweight="bold", alpha=da * (1 - fr), zorder=9))
    outline(dax.text(-1.76, 2.35, "Cu²⁺ · 3d⁹", ha="center", va="center", fontsize=26, color=CYAN,
                     fontweight="bold", alpha=da * fr * (1 - zn), zorder=9))
    if zn > 0:
        outline(dax.text(-1.76, 2.35, "Zn²⁺ · 3d¹⁰", ha="center", va="center", fontsize=26, color=LTGREY,
                         fontweight="bold", alpha=da * zn, zorder=9))
    # energy axis
    dax.annotate("", xy=(-3.35, 2.55), xytext=(-3.35, -0.2),
                 arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2.5, alpha=da), zorder=4)
    outline(dax.text(-3.25, -0.45, "energy", ha="left", va="center", fontsize=19, color=GREY, alpha=da, zorder=9))
    # five equal lines
    for x, occ in zip(FREE_X, FREE_CU):
        level(dax, x, FREE_Y, occ, da * (1 - 0.45 * sp), CYAN, w=0.48)

    # water ligands around the ion, drawn under the free-ion lines
    wa = ease(c.phase("split", 0.0, 0.3)) * (1 - ease(c.phase("absorb", 0.0, 0.3)))
    if wa > 0.01:
        cx, cy = -1.5, -1.45
        dax.add_patch(Circle((cx, cy), 0.32, color=CU_BLUE, alpha=wa, zorder=6))
        outline(dax.text(cx, cy, "Cu²⁺", ha="center", va="center", fontsize=19, color=WHITE, fontweight="bold",
                         alpha=wa, zorder=8))
        for k in range(6):
            ang = k * np.pi / 3 + 0.3 * np.sin(1.5 * t + k)
            r = lerp(1.6, 0.85, ease(c.phase("split", 0.05, 0.35)))
            dax.add_patch(Circle((cx + r * np.cos(ang) * 1.25, cy + r * np.sin(ang) * 0.95), 0.17, color="#9fd8ff",
                                 alpha=wa, zorder=6))
        outline(dax.text(cx, -2.45, "6 H₂O ligands", ha="center", va="center", fontsize=21, color="#9fd8ff",
                         fontweight="bold", alpha=wa, zorder=9))

    # split levels
    if sp > 0.01:
        for y in (T_Y, E_Y):
            dax.plot([FREE_X[-1] + 0.3, (T_X[0] if y == T_Y else E_X[0]) - 0.3], [FREE_Y, y], color=GREY, lw=1.8,
                     ls=(0, (4, 3)), alpha=da * sp, zorder=4)
        t_occ = T_CU[:]; e_occ = E_CU[:]
        if zn > 0.5:
            t_occ, e_occ = T_ZN[:], E_ZN[:]
        elif jump >= 1.0:
            t_occ, e_occ = [2, 2, 1], [2, 2]          # electron now up in e_g
        elif jump > 0:
            t_occ = [2, 2, 1]                         # moving electron drawn separately
        for x, occ in zip(T_X, t_occ):
            level(dax, x, lerp(FREE_Y, T_Y, sp), occ, da * sp)
        for x, occ in zip(E_X, e_occ):
            level(dax, x, lerp(FREE_Y, E_Y, sp), occ, da * sp)
        if 0 < jump < 1.0:
            x = lerp(T_X[2] + 0.09, E_X[1] + 0.09, jump)
            y = lerp(T_Y, E_Y, jump)
            arrow(dax, x, y, -1, 1.0, ORANGE)
        la = ease(c.phase("split", 0.6, 0.9))
        outline(dax.text(T_X[0], T_Y - 0.33, r"$t_{2g}$", ha="center", va="center", fontsize=26, color=WHITE,
                         alpha=da * la, zorder=9))
        outline(dax.text(E_X[0] - 0.65, E_Y + 0.2, r"$e_{g}$", ha="center", va="center", fontsize=26, color=WHITE,
                         alpha=da * la, zorder=9))
        # Δo arrow
        dax.annotate("", xy=(3.3, E_Y - 0.02), xytext=(3.3, T_Y + 0.02),
                     arrowprops=dict(arrowstyle="<|-|>", color=PINK, lw=3, alpha=da * la), zorder=6)
        outline(dax.text(3.22, (T_Y + E_Y) / 2, r"$\Delta_o$", ha="right", va="center", fontsize=28, color=PINK,
                         alpha=da * la, zorder=9))

    # incoming light (photon wave) during the jump
    pa = ease(c.phase("absorb", 0.05, 0.35)) * (1 - ease(c.phase("absorb", 0.8, 1.0))) * (1 - zn)
    if pa > 0.01:
        s = np.linspace(0, 1, 120)
        head = ease(c.phase("absorb", 0.05, 0.4))
        s = s[s <= head]
        x0, y0, x1, y1 = 0.2, -1.2, T_X[2] + 0.1, T_Y + 0.15
        xs = lerp(x0, x1, s) + 0.12 * np.sin(2 * np.pi * 7 * s - 8 * t) * 0.7
        ys = lerp(y0, y1, s) + 0.12 * np.sin(2 * np.pi * 7 * s - 8 * t)
        dax.plot(xs, ys, color=ORANGE, lw=3.5, alpha=pa, zorder=6)
        outline(dax.text(x0 - 0.1, y0 - 0.35, "light", ha="center", va="center", fontsize=21, color=ORANGE,
                         fontweight="bold", alpha=pa, zorder=9))
    if zn > 0.01:
        # crossed-out jump: no empty place above
        outline(dax.text(2.35, (T_Y + E_Y) / 2, "✕", ha="center", va="center", fontsize=44,
                         color=PINK, fontweight="bold", alpha=da * zn, zorder=9))
        outline(dax.text(-1.76, 0.25, "all full:\nno jump", ha="center", va="center", fontsize=23, color=PINK,
                         fontweight="bold", alpha=da * zn, zorder=9))

    # spectrum strip + what we see
    sa = ease(c.phase("see", 0.0, 0.3))
    if sa > 0.01:
        xs0, xs1, ys, hh = -3.3, 1.3, -1.55, 0.45
        lam = np.linspace(LAM0, LAM1, 80)
        cu = 1 - zn
        dim = ease(c.phase("see", 0.25, 0.55)) * cu
        for i, l in enumerate(lam[:-1]):
            x = lerp(xs0, xs1, (l - LAM0) / (LAM1 - LAM0))
            wdt = (xs1 - xs0) / (len(lam) - 1) + 0.005
            dax.add_patch(Rectangle((x, ys - hh / 2), wdt, hh, facecolor=lam_rgb(l), edgecolor="none",
                                    alpha=sa, zorder=5))
            if l >= ABS0 and dim > 0:
                dax.add_patch(Rectangle((x, ys - hh / 2), wdt, hh, facecolor=NAVY, edgecolor="none",
                                        alpha=0.82 * dim * sa, zorder=6))
        xa = lerp(xs0, xs1, (ABS0 - LAM0) / (LAM1 - LAM0))
        outline(dax.text((xs0 + xa) / 2, ys + 0.5, "white light", ha="center", va="center", fontsize=21, color=WHITE,
                         fontweight="bold", alpha=sa, zorder=9))
        outline(dax.text((xa + xs1) / 2, ys - 0.5, "absorbed", ha="center", va="center", fontsize=21, color=ORANGE,
                         fontweight="bold", alpha=sa * dim, zorder=9))
        # swatch
        sw = ease(c.phase("see", 0.45, 0.75))
        if sw > 0.01:
            dax.add_patch(Circle((2.55, -1.45), 0.5, facecolor=CU_BLUE, edgecolor="none", alpha=sw * cu, zorder=6))
            dax.add_patch(Circle((2.55, -1.45), 0.5, facecolor="none", edgecolor=LTGREY, lw=2.5, alpha=sw, zorder=7))
            dax.annotate("", xy=(1.95, -1.45), xytext=(1.4, -1.45),
                         arrowprops=dict(arrowstyle="-|>", color=WHITE, lw=2.5, alpha=sw), zorder=7)
            outline(dax.text(2.55, -0.65, "we see", ha="center", va="center", fontsize=20, color=WHITE,
                             fontweight="bold", alpha=sw, zorder=9))
            outline(dax.text(2.55, -2.2, "BLUE", ha="center", va="center", fontsize=24, color=CYAN,
                             fontweight="bold", alpha=sw * cu, zorder=9))
            outline(dax.text(2.55, -2.2, "colourless", ha="center", va="center", fontsize=22, color=LTGREY,
                             fontweight="bold", alpha=sw * zn, zorder=9))

    c.steps([("colour seen = complement of colour absorbed", 0.05, WHITE),
             ("partly filled d orbitals → COLOUR", 0.4, GOLD)], ys=(0.352, 0.290))


HINDI = {
    "title": "d-ब्लॉक यौगिक रंगीन क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("कॉपर सल्फेट का विलयन नीला होता है, पर ज़िंक सल्फेट रंगहीन। संक्रमण धातुओं के यौगिक रंगीन क्यों?",
                   "CuSO₄ नीला… ZnSO₄ रंगहीन। संक्रमण धातुओं के यौगिक रंगीन क्यों?"),
        "dorb":   ("जवाब डी कक्षकों में छिपा है। मुक्त कॉपर आयन में पाँचों की ऊर्जा बराबर होती है।",
                   "राज़ है d कक्षक: मुक्त Cu²⁺ आयन में पाँचों की ऊर्जा बराबर।"),
        "split":  ("पानी के अणु लिगन्ड बनकर आयन को घेरते हैं। डी कक्षक बँट जाते हैं: तीन नीचे, दो ऊपर।",
                   "जल लिगन्ड आयन को घेरते हैं → d कक्षक बँटे: 3 नीचे (t₂g), 2 ऊपर (eg)"),
        "absorb": ("सफ़ेद प्रकाश पड़ता है। एक इलेक्ट्रॉन ऊर्जा का अंतर लाँघता है, और उतनी ऊर्जा का प्रकाश सोखता है।",
                   "सफ़ेद प्रकाश → इलेक्ट्रॉन अंतर Δo लाँघता है, उतनी ऊर्जा अवशोषित"),
        "see":    ("कॉपर आयन नारंगी-लाल प्रकाश सोख लेते हैं। बाकी प्रकाश आँखों तक पहुँचता है, इसलिए नीला दिखता है।",
                   "Cu²⁺ नारंगी-लाल सोखे → बाकी प्रकाश आँखों तक → दिखता है नीला"),
        "zinc":   ("ज़िंक आयन में दस डी इलेक्ट्रॉन हैं। हर कक्षक भरा है, तो कोई छलाँग नहीं, कोई रंग नहीं।",
                   "Zn²⁺ = 3d¹⁰: हर d कक्षक भरा → कोई छलाँग नहीं → रंगहीन"),
        "math":   ("तो आंशिक भरे डी कक्षक रंग देते हैं। हमें अवशोषित प्रकाश का पूरक रंग दिखता है।",
                   "आंशिक भरे d कक्षक → रंग। दिखने वाला रंग = अवशोषित रंग का पूरक"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🌈 WHY? (हिंदी) — संक्रमण धातुओं के यौगिक इतने रंगीन क्यों होते हैं?

CuSO₄ विलयन नीला 💙 … ZnSO₄ विलयन रंगहीन। क्यों?
जल लिगन्ड पाँच d कक्षकों को बाँट देते हैं: 3 नीचे (t₂g) + 2 ऊपर (eg) ⚡
इलेक्ट्रॉन अंतर Δo लाँघता है → उतनी ऊर्जा का दृश्य प्रकाश अवशोषित करता है।
Cu²⁺ (3d⁹) नारंगी-लाल सोखता है → हमें पूरक रंग दिखता है: नीला ✨
Zn²⁺ (3d¹⁰) और Sc³⁺ (3d⁰): d–d छलाँग संभव नहीं → रंगहीन।

d- एवं f-ब्लॉक के तत्व + उपसहसंयोजन यौगिक — कक्षा 12 रसायन विज्ञान। 📘

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #TransitionElements #CrystalFieldTheory #Class12Chemistry #BoardExams""",
}
