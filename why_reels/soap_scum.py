"""WHY? — Why do soaps form scum in hard water but detergents do not?  (Class 10 Science · Carbon and its Compounds,
4.5 Soaps and Detergents)"""
import math
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, ORANGE, NAVY, WHITE, LTGREY, GREY

# ── the numbers, computed ──
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
CA_CHARGE, MG_CHARGE, HEAD_CHARGE = 2, 2, -1             # Ca²⁺, Mg²⁺, carboxylate RCOO⁻ / sulphonate RSO₃⁻
PER_ION = CA_CHARGE // abs(HEAD_CHARGE)                   # soap heads one Ca²⁺ needs to be neutral
assert PER_ION == 2 and MG_CHARGE // abs(HEAD_CHARGE) == PER_ION
N_C = 17                                                  # stearic acid C₁₇H₃₅COOH (saturated chain CₙH₂ₙ₊₁)
STEARATE = f"C{N_C}H{2 * N_C + 1}COONa".translate(SUB)    # sodium stearate, a typical soap
CA_STEARATE = f"(C{N_C}H{2 * N_C + 1}COO){PER_ION}Ca".translate(SUB)
assert STEARATE == "C₁₇H₃₅COONa" and CA_STEARATE == "(C₁₇H₃₅COO)₂Ca"
N_MOL = 4 * PER_ION                                       # molecules in each micelle (4 pairs)
SOAP_STEP = f"Soap: Ca²⁺ + {PER_ION} RCOO⁻ → (RCOO){str(PER_ION).translate(SUB)}Ca ↓ scum"
DET_STEP = "Detergent: Ca²⁺ + RSO₃⁻ → no precipitate ✓"

TITLE = "Why does SOAP fail in HARD water?"
TAGS = "Class 10 Science"
PLAN_RANK = 8
END_Y = 0.418
BEATS = [
    ("hook",      "Soap in hard water forms scum. Detergent doesn't. Why?",
                  "Soap in HARD water → white SCUM. Detergent → none. Why?", 3.6),
    ("soap",      "Soap has a hydrocarbon tail that hates water, and an ionic head that loves it.",
                  "SOAP: hydrocarbon TAIL hates water, ionic HEAD (–COO⁻ Na⁺) loves it.", 4.6),
    ("micelle",   "The tails hold the oil, the heads face the water. This is a micelle.",
                  "Tails hold the OIL, heads face the WATER → a MICELLE.", 4.8),
    ("hard",      "Hard water carries calcium and magnesium ions.",
                  "HARD water carries Ca²⁺ and Mg²⁺ ions.", 3.2),
    ("scum",      "Each calcium ion grabs two soap heads, forming an insoluble salt: scum.",
                  "Each Ca²⁺ grabs 2 soap heads → INSOLUBLE salt = SCUM. Soap wasted!", 6.2),
    ("detergent", "Detergent heads are usually sulphonate. Their calcium salts stay dissolved. No scum.",
                  "DETERGENT head: usually –SO₃⁻ → Ca²⁺ salt stays DISSOLVED → no scum ✓", 5.8),
    ("math",      "Soap in hard water: scum. Detergent: still cleans.",
                  "Soap in hard water = scum. Detergent = still cleans.", 3.8),
    ("exam",      "Board tip: hard water wastes soap, so you need more of it.",
                  "Board tip: hard water WASTES soap → more soap needed.", 4.0),
    ("end",       "Follow C B S E Mock for more why videos.",
                  "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""🧼 WHY? — Why does SOAP form scum in HARD water, but DETERGENT doesn't?

Soap = sodium salt of a long-chain carboxylic acid (e.g. sodium stearate {STEARATE}).
Hydrocarbon tail grabs the oil, ionic head (–COO⁻) faces the water → MICELLE → dirt rinses away ✨

💧 Hard water has Ca²⁺ and Mg²⁺ ions.
❌ Soap: each Ca²⁺ grabs {PER_ION} soap heads → insoluble salt, e.g. {CA_STEARATE} → SCUM (soap wasted)
✅ Detergent: sulphonate head (–SO₃⁻) → its Ca²⁺/Mg²⁺ salts stay dissolved → no scum, keeps cleaning

Board tip: hard water needs MORE soap — the scum uses it up.
Carbon and its Compounds — Class 10 Science. 📘

💾 Save it · 📤 Share with your science group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #SoapsAndDetergents #HardWater #CarbonAndItsCompounds #Class10Science #BoardExam2027 #CBSE"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    "SOAP": "साबुन", "DETERGENT": "अपमार्जक", "hard water": "कठोर जल",
    "scum ✗": "स्कम ✗", "lather ✓": "झाग ✓",
    "soap molecule": "साबुन का अणु", "hydrocarbon tail": "हाइड्रोकार्बन पूँछ", "ionic head": "आयनिक सिरा",
    "hates water": "जलविरागी", "loves water": "जलरागी",
    "oil": "तेल", "micelle": "मिसेल", "water": "जल",
    "–COO⁻ head": "–COO⁻ सिरा", "–SO₃⁻ head": "–SO₃⁻ सिरा",
    "SCUM (insoluble)": "स्कम (अविलेय)", "no scum ✓": "स्कम नहीं ✓", "soap wasted": "साबुन बर्बाद",
    "hard water wastes soap → use more": "कठोर जल साबुन बर्बाद करता है → ज़्यादा साबुन",
    SOAP_STEP: SOAP_STEP.replace("Soap", "साबुन").replace("scum", "स्कम"),
    DET_STEP: DET_STEP.replace("Detergent", "अपमार्जक").replace("no precipitate", "अवक्षेप नहीं"),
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
C1, C2 = np.array([-2.0, 0.55]), np.array([2.0, 0.55])   # soap panel, detergent panel (micelle centres)
R_M, L_M, S_M = 1.05, 0.62, 0.80                           # micelle: head radius, tail length, line scale
OIL_R = 0.55
THETA = [math.radians(22.5 + 360 / N_MOL * i) for i in range(N_MOL)]
PAIRS = [(2 * p, 2 * p + 1) for p in range(N_MOL // PER_ION)]
MID = [math.radians(45 + 90 * p) for p in range(len(PAIRS))]
ORDER = [2, 3, 1, 0]                                       # lower pairs drop first
CLUMP = {2: (-2.95, -2.05), 3: (-1.05, -2.05), 1: (-2.95, -1.4), 0: (-1.05, -1.4)}
GAP, L_CLUMP = 0.36, 0.45                                  # head offset from the ion, tail length in the scum
ION_KIND = {0: "Ca²⁺", 1: "Ca²⁺", 2: "Ca²⁺", 3: "Mg²⁺"}
DET_KIND = {0: "Mg²⁺", 1: "Ca²⁺", 2: "Ca²⁺", 3: "Mg²⁺"}
SCUM_COL = "#c9ced6"
rng = np.random.default_rng(5)
CURDS = rng.uniform([-0.95, -1.2], [0.95, 0.85], (26, 2))


def u(a):
    return np.array([math.cos(a), math.sin(a)])


def mix(c1, c2, f):
    a, b = np.array(to_rgb(c1)), np.array(to_rgb(c2))
    return tuple(a + (b - a) * max(0, min(1, f)))


def label(dax, x, y, s, col, a, size=22):
    if a > 0.01:
        size = size * 1.12 if _lang() == "hi" else size
        outline(dax.text(x, y, L(s), ha="center", va="center", fontsize=size, fontweight="bold", color=col,
                         alpha=min(1, a), zorder=14))


def molecule(dax, head, ang, a, Lt=L_M, s=S_M, hcol=PINK, tcol=LTGREY, z=6, sign=False):
    """Zig-zag hydrocarbon tail starting at the head and running in direction `ang`; round ionic head."""
    if a <= 0.01:
        return
    head = np.asarray(head, float)
    d, n = u(ang), u(ang + math.pi / 2)
    r0 = 0.13 * s
    k = max(4, int(round(Lt / (0.11 * s))))
    pts = np.array([head + d * (r0 + Lt * i / k) + n * (0.055 * s * (1 if i % 2 else -1) if 0 < i < k else 0)
                    for i in range(k + 1)])
    dax.plot(pts[:, 0], pts[:, 1], color=tcol, lw=3.2 * s, alpha=a, zorder=z, solid_capstyle="round",
             solid_joinstyle="round")
    dax.add_patch(Circle(head, r0, facecolor=hcol, edgecolor=NAVY, lw=1.5, alpha=a, zorder=z + 0.2))
    if sign:
        dax.text(head[0], head[1], "−", ha="center", va="center", fontsize=26 * s, fontweight="bold", color=NAVY,
                 alpha=a, zorder=z + 0.3)


def ion(dax, p, kind, a, z=13):
    if a <= 0.01:
        return
    col = GREEN if kind.startswith("Ca") else PURPLE
    dax.add_patch(Circle(p, 0.36, color=col, alpha=0.22 * a, zorder=z - 1, lw=0))
    dax.add_patch(Circle(p, 0.29, facecolor=col, edgecolor=NAVY, lw=2, alpha=a, zorder=z))
    dax.text(p[0], p[1], kind, ha="center", va="center", fontsize=19, fontweight="bold", color=NAVY, alpha=a,
             zorder=z + 0.5)


def oil(dax, cen, a, r=OIL_R):
    if a > 0.01:
        dax.add_patch(Circle(cen, r * 1.18, color=ORANGE, alpha=0.18 * a, zorder=3, lw=0))
        dax.add_patch(Circle(cen, r, facecolor="#e0a43a", edgecolor=ORANGE, lw=2, alpha=0.75 * a, zorder=4))


def micelle(dax, cen, sc, a, hcol, form=1.0, skip=(), spin=0.0):
    """N_MOL molecules, heads on a ring, tails pointing into the oil drop; `form` 0→1 flies them in."""
    for i, th in enumerate(THETA):
        if i in skip:
            continue
        th2 = th + spin + (1 - form) * 0.9
        r = R_M * sc * lerp(2.3, 1.0, form)
        molecule(dax, cen + r * u(th2), th2 + math.pi, a * min(1, form * 1.6), L_M * sc, S_M * sc, hcol=hcol)


def beaker(dax, cx, a, soap, t):
    """Macroscopic view for the hook: hard water + soap (curdy scum, little lather) vs + detergent (lather)."""
    if a <= 0.01:
        return
    x0, x1, y0, y1, wy = cx - 1.3, cx + 1.3, -1.55, 1.9, 1.05
    water = "#7fa7c9" if soap else "#3a8fd9"
    dax.add_patch(Polygon([(x0, wy), (x1, wy), (x1, y0), (x0, y0)], closed=True, facecolor=water,
                          edgecolor="none", alpha=0.35 * a, zorder=3))
    dax.plot([x0 - 0.12, x0, x0, x1, x1, x1 + 0.12], [y1 + 0.1, y1, y0, y0, y1, y1 + 0.1], color=LTGREY, lw=3.5,
             alpha=a, zorder=6, solid_joinstyle="round")
    if soap:
        for k, (x, y) in enumerate(CURDS):          # curdy white scum floating in cloudy water
            yy = y + 0.05 * math.sin(t * 1.3 + k)
            dax.add_patch(Ellipse((cx + x, yy), 0.24, 0.13, angle=25 * math.sin(k), facecolor=SCUM_COL,
                                  edgecolor="none", alpha=0.85 * a, zorder=4))
        dax.add_patch(FancyBboxPatch((x0 + 0.08, wy - 0.05), x1 - x0 - 0.16, 0.13,
                                     boxstyle="round,pad=0,rounding_size=0.05", facecolor=SCUM_COL,
                                     edgecolor="none", alpha=0.9 * a, zorder=4))
        for k in range(3):
            dax.add_patch(Circle((cx - 0.6 + 0.6 * k, wy + 0.16), 0.11, facecolor="white", edgecolor=LTGREY, lw=1,
                                 alpha=0.8 * a, zorder=5))
    else:
        for row in range(4):                         # thick lather on clear water
            for k in range(8 - row):
                x = x0 + 0.22 + (k + 0.5 * row) * 0.31
                if x > x1 - 0.15:
                    continue
                r = 0.17 + 0.03 * math.sin(k * 2.1 + row)
                dax.add_patch(Circle((x, wy + 0.1 + row * 0.24 + 0.02 * math.sin(t * 2 + k)), r, facecolor="white",
                                     edgecolor="#bcd7f0", lw=1.2, alpha=0.92 * a, zorder=5))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.0, 8.0)
    t = c.t
    h0 = ease(c.phase("hook", 0.05, 0.3))
    hook_out = 1 - ease(c.phase("soap", 0.0, 0.2))
    big = ease(c.phase("soap", 0.15, 0.45)) * (1 - ease(c.phase("micelle", 0.0, 0.2)))
    form = ease(c.phase("micelle", 0.1, 0.6))
    hard = ease(c.phase("hard", 0.0, 0.45))
    det = ease(c.phase("detergent", 0.0, 0.35))
    endf = 1 - ease(c.phase("end", 0.0, 0.2))
    ex = ease(c.phase("exam", 0.0, 0.25)) * endf

    # ── hook: the two beakers ──
    hk = h0 * hook_out
    if hk > 0.01:
        sc = back_out(min(1, ease(c.phase("hook", 0.05, 0.4))))
        beaker(dax, C1[0], hk * min(1, sc), True, t)
        beaker(dax, C2[0], hk * min(1, sc), False, t)
        label(dax, C1[0], -2.05, "hard water", CYAN, hk, 21)
        label(dax, C2[0], -2.05, "hard water", CYAN, hk, 21)
        label(dax, C1[0], -2.6, "scum ✗", PINK, hk * ease(c.phase("hook", 0.4, 0.7)), 25)
        label(dax, C2[0], -2.6, "lather ✓", GREEN, hk * ease(c.phase("hook", 0.55, 0.85)), 25)

    # panel headers: during the hook, then again from the hard-water comparison
    label(dax, C1[0], 2.62, "SOAP", PINK, max(hk, hard) * endf, 28)
    label(dax, C2[0], 2.62, "DETERGENT", CYAN, max(hk, det) * endf, 28)

    # ── one soap molecule, big ──
    if big > 0.01:
        hp = np.array([2.1, 0.75])
        molecule(dax, hp, math.pi, big, Lt=4.3, s=2.2, z=7, sign=True)
        dax.add_patch(Circle((3.25, 0.75), 0.26, facecolor="#9aa3b2", edgecolor=NAVY, lw=2, alpha=big, zorder=8))
        dax.text(3.25, 0.75, "Na⁺", ha="center", va="center", fontsize=19, fontweight="bold", color=NAVY, alpha=big,
                 zorder=9)
        label(dax, 0.0, 2.35, "soap molecule", WHITE, big, 26)
        ta = big * ease(c.phase("soap", 0.35, 0.6))
        label(dax, -0.3, -0.15, "hydrocarbon tail", LTGREY, ta, 24)
        label(dax, -0.3, -0.75, "hates water", LTGREY, ta, 20)
        ha = big * ease(c.phase("soap", 0.55, 0.8))
        label(dax, 2.45, 1.65, "ionic head", PINK, ha, 24)
        label(dax, 2.45, -0.15, "–COO⁻ Na⁺", PINK, ha, 22)
        label(dax, 2.45, -0.75, "loves water", PINK, ha, 20)

    # ── the soap micelle: forms in the centre, then slides into the SOAP panel ──
    if form > 0.01:
        cen = lerp(np.array([0.0, 0.3]), C1, hard)
        sc = lerp(1.45, 1.0, hard)
        oil(dax, cen, form, OIL_R * sc)
        gone = set()
        for p in ORDER:
            if c.phase("scum", *_win(p)) > 0:
                gone.update(PAIRS[p])
        micelle(dax, cen, sc, 1.0, PINK, form=form, skip=gone)
        ml = ease(c.phase("micelle", 0.55, 0.85)) * (1 - hard)
        label(dax, 0.0, -2.35, "micelle", GOLD, ml, 28)
        label(dax, 0.0, 0.3, "oil", WHITE, ml, 24)
        label(dax, -2.75, 2.1, "water", CYAN, ml, 22)
        label(dax, 2.75, 2.1, "water", CYAN, ml, 22)
        label(dax, C1[0], 2.05, "–COO⁻ head", PINK, ease(c.phase("hard", 0.4, 0.8)) * (1 - ease(c.phase("scum", 0.6, 0.8))), 20)
        label(dax, C1[0], 1.75, "soap wasted", PINK, ease(c.phase("scum", 0.85, 1.0)) * endf, 22)

    # ── hard water: Ca²⁺ / Mg²⁺ around the soap micelle; each grabs 2 heads and drops out as scum ──
    if hard > 0.01:
        for p in range(len(PAIRS)):
            start = C1 + (R_M + 0.78) * u(MID[p]) + 0.08 * np.array([math.sin(t * 2 + p), math.cos(t * 1.7 + p)])
            a0 = ease(c.phase("hard", 0.25 + 0.1 * p, 0.5 + 0.1 * p))
            sp = c.phase("scum", *_win(p))
            i, j = PAIRS[p]
            hi, hj = C1 + R_M * u(THETA[i]), C1 + R_M * u(THETA[j])
            mid = (hi + hj) / 2
            if sp <= 0:
                ion(dax, start, ION_KIND[p], a0)
                continue
            grab = ease(min(1, sp / 0.35))
            fall = ease(max(0, (sp - 0.35) / 0.65))
            ca = lerp(lerp(start, mid + 0.2 * u(MID[p]), grab), np.array(CLUMP[p]), fall)
            tgt = {i: (np.array(CLUMP[p]) + np.array([GAP, 0]), 0.0), j: (np.array(CLUMP[p]) - np.array([GAP, 0]), math.pi)}
            col = mix(PINK, SCUM_COL, fall)
            tcol = mix(LTGREY, SCUM_COL, fall)
            for m, h0p in ((i, hi), (j, hj)):
                th_in = THETA[m] + math.pi
                hp = lerp(h0p + grab * 0.12 * (ca - h0p) / (np.linalg.norm(ca - h0p) + 1e-9), tgt[m][0], fall)
                d = (tgt[m][1] - th_in + math.pi) % (2 * math.pi) - math.pi
                molecule(dax, hp, th_in + d * fall, 1.0, Lt=lerp(L_M, L_CLUMP, fall), s=S_M, hcol=col, tcol=tcol, z=9)
            ion(dax, ca, ION_KIND[p], 1.0, z=12)
        sa = ease(c.phase("scum", 0.75, 0.95))
        if sa > 0.01:
            dax.add_patch(FancyBboxPatch((-3.95, -2.4), 3.9, 1.35, boxstyle="round,pad=0,rounding_size=0.15",
                                         facecolor=SCUM_COL, edgecolor="none", alpha=0.16 * sa, zorder=2))
            label(dax, C1[0], -2.72, "SCUM (insoluble)", PINK, sa * endf * (1 - ex), 22)

    # ── detergent: same micelle, sulphonate heads; Ca²⁺/Mg²⁺ just drift past ──
    if det > 0.01:
        oil(dax, C2, det)
        micelle(dax, C2, 1.0, 1.0, CYAN, form=det, spin=0.05 * math.sin(t))
        label(dax, C2[0], 2.05, "–SO₃⁻ head", CYAN, ease(c.phase("detergent", 0.3, 0.6)), 20)
        for p in range(len(PAIRS)):
            a0 = ease(c.phase("detergent", 0.2 + 0.08 * p, 0.45 + 0.08 * p))
            wob = MID[p] + 0.14 * math.sin(t * 1.4 + 2 * p)
            ion(dax, C2 + (R_M + 0.72 + 0.08 * math.sin(t * 2.2 + p)) * u(wob), DET_KIND[p], a0)
        label(dax, C2[0], -2.0, "no scum ✓", GREEN, ease(c.phase("detergent", 0.55, 0.85)) * endf * (1 - ex), 25)

    if ex > 0.01:
        c.text(0.5, 0.408, L("hard water wastes soap → use more"), size=30, color=GOLD, alpha=ex, max_w=0.92)

    c.steps([(L(SOAP_STEP), 0.05, WHITE), (L(DET_STEP), 0.45, GOLD)], ys=(0.352, 0.290))


def _win(p):
    """Window of beat 'scum' in which pair p is grabbed and drops out."""
    k = ORDER.index(p)
    return 0.05 + 0.17 * k, 0.40 + 0.17 * k


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "कठोर जल में साबुन बेकार क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":      ("कठोर जल में साबुन स्कम बनाता है, पर अपमार्जक नहीं। क्यों?",
                      "कठोर जल में साबुन → सफ़ेद स्कम, अपमार्जक → नहीं। क्यों?"),
        "soap":      ("साबुन की हाइड्रोकार्बन पूँछ जल से दूर भागती है, और आयनिक सिरा जल को पसंद करता है।",
                      "साबुन: हाइड्रोकार्बन पूँछ जलविरागी, आयनिक सिरा (–COO⁻ Na⁺) जलरागी"),
        "micelle":   ("पूँछें तेल को पकड़ती हैं, सिरे जल की ओर रहते हैं। इसे मिसेल कहते हैं।",
                      "पूँछें तेल में, सिरे जल की ओर → मिसेल"),
        "hard":      ("कठोर जल में कैल्सियम और मैग्नीशियम आयन होते हैं।",
                      "कठोर जल: Ca²⁺ और Mg²⁺ आयन"),
        "scum":      ("हर कैल्सियम आयन साबुन के दो सिरे पकड़कर अविलेय लवण बनाता है, यही स्कम है।",
                      "हर Ca²⁺ साबुन के 2 सिरे पकड़ता है → अविलेय लवण = स्कम। साबुन बर्बाद!"),
        "detergent": ("अपमार्जक का सिरा प्रायः सल्फ़ोनेट होता है। इसके कैल्सियम लवण घुले रहते हैं। स्कम नहीं बनता।",
                      "अपमार्जक का सिरा: प्रायः –SO₃⁻ → Ca²⁺ लवण घुला रहता है → स्कम नहीं ✓"),
        "math":      ("कठोर जल में साबुन, यानी स्कम। अपमार्जक, सफ़ाई जारी।",
                      "कठोर जल में साबुन = स्कम। अपमार्जक = सफ़ाई जारी"),
        "exam":      ("बोर्ड टिप: कठोर जल साबुन बर्बाद करता है, इसलिए साबुन ज़्यादा लगता है।",
                      "बोर्ड टिप: कठोर जल साबुन बर्बाद करता है → ज़्यादा साबुन लगता है"),
        "end":       ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                      "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""🧼 WHY? (हिंदी) — कठोर जल में साबुन स्कम बनाता है, पर अपमार्जक नहीं — क्यों?

साबुन = लंबी शृंखला वाले कार्बोक्सिलिक अम्ल का सोडियम लवण (जैसे सोडियम स्टीयरेट {STEARATE})।
हाइड्रोकार्बन पूँछ तेल को पकड़ती है, आयनिक सिरा (–COO⁻) जल की ओर → मिसेल → मैल धुल जाता है ✨

💧 कठोर जल में Ca²⁺ और Mg²⁺ आयन होते हैं।
❌ साबुन: हर Ca²⁺ साबुन के {PER_ION} सिरे पकड़ता है → अविलेय लवण, जैसे {CA_STEARATE} → स्कम (साबुन बर्बाद)
✅ अपमार्जक: सल्फ़ोनेट सिरा (–SO₃⁻) → इसके Ca²⁺/Mg²⁺ लवण घुले रहते हैं → स्कम नहीं, सफ़ाई जारी

बोर्ड टिप: कठोर जल में ज़्यादा साबुन लगता है — स्कम उसे बर्बाद कर देता है।
कार्बन एवं उसके यौगिक — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने साइंस ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Class10Science #SoapsAndDetergents #BoardExam2027""",
}
assert list(HINDI["beats"]) == [b[0] for b in BEATS]
assert len(HINDI["title"]) <= 30
