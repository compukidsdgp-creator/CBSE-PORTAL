"""NEET WHY? — Why is DNA replication semi-conservative?  (Molecular Basis of Inheritance)"""
import math

import numpy as np
from matplotlib.patches import FancyBboxPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "NEET"
COMP_ID = 292
TITLE = "Why is DNA copying SEMI-conservative?"
TAGS = "NEET Biology · Molecular Basis of Inheritance"
BEATS = [
    ("challenge", "NEET aspirants, can you answer this?",
                 "NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Every time a cell divides, its DNA is copied. Why is this copying called semi conservative?",
                 "Every cell division copies the DNA. Why is it called SEMI-conservative?", 4.4),
    ("unzip",    "First, helicase unzips the double helix, breaking the hydrogen bonds between bases.",
                 "Helicase UNZIPS the helix — hydrogen bonds between bases break", 4.2),
    ("template", "Each old strand becomes a template. New bases pair by the rule: A with T, G with C.",
                 "Each OLD strand = template.  A pairs with T,  G pairs with C", 4.8),
    ("result",   "The result is two DNA molecules. Each has one old strand and one new strand.",
                 "Two molecules — each = 1 OLD strand + 1 NEW strand", 4.2),
    ("name",     "Half of the parent is kept in each daughter. Semi means half.",
                 "Half of the parent is CONSERVED in each → SEMI-conservative", 3.6),
    ("proof",    "Meselson and Stahl proved it with heavy nitrogen. After one generation, all DNA was hybrid. "
                 "After two, half hybrid, half light.",
                 "Meselson & Stahl (¹⁵N → ¹⁴N):  Gen 1 → all hybrid;  Gen 2 → ½ hybrid + ½ light", 6.4),
    ("math",     "One old strand, one new strand. Every time.",
                 "1 old + 1 new = semi-conservative", 3.0),
    ("end",      "Follow C B S E Mock for more NEET why videos.",
                 "Follow @cbsemock for more NEET WHY? videos.", 3.0),
]
END_TEXT = "Follow for more NEET WHY? videos"
CAPTION = """🧬 NEET WHY? — Why is DNA replication called SEMI-conservative?

1️⃣ Helicase unzips the double helix (H-bonds between bases break)
2️⃣ Each OLD strand acts as a template — A pairs with T, G with C
3️⃣ Result: 2 DNA molecules, each = 1 old strand + 1 new strand

➡️ Half of the parent is conserved in each daughter → SEMI-conservative

🔬 Proof — Meselson & Stahl (E. coli, ¹⁵N → ¹⁴N, CsCl density gradient):
Gen 1 → all hybrid (¹⁵N/¹⁴N) · Gen 2 → ½ hybrid + ½ light

Molecular Basis of Inheritance — NEET Biology. 📘

💾 Save it · 📤 Share with your NEET batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #NEET #NEET2027 #DNAReplication #MolecularBiology #Biology"""

OLD, NEW = "#4da3ff", "#ffd23f"
BASE = {"A": "#3ddc97", "T": "#ff5fa2", "G": "#2ad4ff", "C": "#ff9f43"}
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}
SEQ = "ATGCGTACCGATTGCAGTCA"
X0, X1, R, K = -1.35, 1.35, 0.30, 2 * math.pi / 0.95
XS = np.linspace(X0, X1, 220)
RUNGS = np.linspace(X0 + 0.06, X1 - 0.06, len(SEQ))


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def strand_pos(xs, phase, rot, zc=0.0, r=R, sep=0.0, sign=1, f=None):
    y = r * np.cos(K * xs + phase + rot)
    z = zc + r * np.sin(K * xs + phase + rot)
    if f is not None:
        y = (1 - f) * y
        z = (1 - f) * z + f * (zc + sign * sep)
    return xs, y, z


def helix(a3, rot, zc, r, colA, colB, a, lw=5):
    for ph, col in ((0.0, colA), (0.8 * math.pi, colB)):
        x, y, z = strand_pos(XS, ph, rot, zc, r)
        a3.plot(x, y, z, color=col, lw=lw, alpha=a, solid_capstyle="round")
    for xr, b in zip(RUNGS, SEQ):
        _, ya, za = strand_pos(np.array([xr]), 0.0, rot, zc, r)
        _, yb, zb = strand_pos(np.array([xr]), 0.8 * math.pi, rot, zc, r)
        ym, zm = (ya + yb) / 2, (za + zb) / 2
        a3.plot([xr, xr], [ya[0], ym[0]], [za[0], zm[0]], color=BASE[b], lw=lw * 0.7, alpha=a * 0.9)
        a3.plot([xr, xr], [ym[0], yb[0]], [zm[0], zb[0]], color=BASE[PAIR[b]], lw=lw * 0.7, alpha=a * 0.9)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("result", 0.0, 0.15)))
    B = ease(c.phase("result", 0.05, 0.25)) * (1 - ease(c.phase("proof", 0.0, 0.15)))
    Pf = ease(c.phase("proof", 0.08, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.25)))
    D = ease(c.phase("math", 0.1, 0.4))

    if A > 0.01:
        u = ease(c.phase("unzip", 0.05, 0.95)) if c.at("unzip") else 0.0
        tp = ease(c.phase("template", 0.05, 0.95)) if c.at("template") else 0.0
        rot = 0.9 * t * (1 - u)
        a3 = P.axes3d(c, elev=12, azim=-90 + 8 * math.sin(t * 0.4), lim=1.45, zoom=1.85)
        xcut = lerp(X0 - 0.3, X1 + 0.3, u)
        f = smooth((xcut - XS) / 0.45)
        sep = 0.62
        for ph, sign in ((0.0, 1), (0.8 * math.pi, -1)):
            x, y, z = strand_pos(XS, ph, rot, 0, R, sep, sign, f)
            ln = a3.plot(x, y, z, color=OLD, lw=6, alpha=A, solid_capstyle="round")[0]
            P.glow(ln, OLD, widths=(14, 8), alpha=0.18)
        xnew = lerp(X0 - 0.1, X1 + 0.1, tp)
        for xr, b in zip(RUNGS, SEQ):
            fr = float(smooth((xcut - xr) / 0.45))
            _, ya, za = strand_pos(np.array([xr]), 0.0, rot, 0, R, sep, 1, np.array([fr]))
            _, yb, zb = strand_pos(np.array([xr]), 0.8 * math.pi, rot, 0, R, sep, -1, np.array([fr]))
            if fr < 0.5:          # still paired
                ym, zm = (ya + yb) / 2, (za + zb) / 2
                gap = 0.0 if fr < 0.25 else (fr - 0.25) * 0.5
                a3.plot([xr, xr], [ya[0], ym[0]], [za[0], zm[0] + gap], color=BASE[b], lw=4, alpha=A * 0.9)
                a3.plot([xr, xr], [ym[0], yb[0]], [zm[0] - gap, zb[0]], color=BASE[PAIR[b]], lw=4, alpha=A * 0.9)
            else:                 # unzipped: bases stick inward; new partners arrive during "template"
                a3.plot([xr, xr], [0, 0], [sep, sep - 0.17], color=BASE[b], lw=4, alpha=A)
                a3.plot([xr, xr], [0, 0], [-sep, -sep + 0.17], color=BASE[PAIR[b]], lw=4, alpha=A)
                if xr < xnew:
                    a3.plot([xr, xr], [0, 0], [sep - 0.19, sep - 0.36], color=BASE[PAIR[b]], lw=4, alpha=A)
                    a3.plot([xr, xr], [0, 0], [-sep + 0.19, -sep + 0.36], color=BASE[b], lw=4, alpha=A)
        if tp > 0:
            xs = XS[XS < xnew]
            if len(xs) > 1:
                for zz in (sep - 0.38, -sep + 0.38):
                    ln = a3.plot(xs, np.zeros_like(xs), np.full_like(xs, zz), color=NEW, lw=6, alpha=A,
                                 solid_capstyle="round")[0]
                    P.glow(ln, NEW, widths=(14, 8), alpha=0.22)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("unzip") and not c.at("template"):
            hx = lerp(-2.6, 2.6, u)
            P.label(dax, hx, 0.0, "✂", PINK, 34, A * (1 if 0.02 < u < 0.98 else 0))
            P.label(dax, 0, 1.85, "helicase breaks H-bonds", PINK, 26, A * ease(c.phase("unzip", 0.1, 0.35)))
        if c.at("template"):
            P.label(dax, -1.6, 1.85, "old = template", OLD, 26, A * ease(c.phase("template", 0.05, 0.3)), glow_col=OLD)
            P.label(dax, 1.6, 1.85, "new strand", NEW, 26, A * ease(c.phase("template", 0.3, 0.55)), glow_col=NEW)
            P.label(dax, 0, -1.9, "A–T    G–C", WHITE, 28, A * ease(c.phase("template", 0.45, 0.7)))
        if c.at("hook") and not c.at("unzip"):
            P.label(dax, 0, 1.85, "parent DNA", OLD, 28, A * ease(c.phase("hook", 0.2, 0.5)), glow_col=OLD)

    if B > 0.01:
        sp = ease(c.phase("result", 0.0, 0.5))
        a3 = P.axes3d(c, elev=12, azim=-90, lim=1.45, zoom=1.85)
        rot = 0.9 * t
        helix(a3, rot, lerp(0.25, 0.62, sp), 0.24, OLD, NEW, B)
        helix(a3, rot + 1.3, lerp(-0.25, -0.62, sp), 0.24, NEW, OLD, B)
        dax = c.area(0.0, 0.0, 6.0)
        la = ease(c.phase("result", 0.4, 0.7)) * B
        P.label(dax, 0, 0.0, "each:  1 old + 1 new", WHITE, 28, la * (0 if c.at("name") else 1))
        if c.at("name"):
            na = ease(c.phase("name", 0.1, 0.45)) * B
            P.label(dax, 0, 0.02, "SEMI = HALF", GOLD, 40, na, glow_col=GOLD)
        P.label(dax, -1.0, 1.95, "■ old", OLD, 26, la)
        P.label(dax, 1.0, 1.95, "■ new", NEW, 26, la)

    if Pf > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.95, "CsCl density gradient", LTGREY, 26, Pf)
        tubes = (("Gen 0\n¹⁵N", [(-0.95, "heavy", "#ff5fa2")]),
                 ("Gen 1\nin ¹⁴N", [(-0.25, "hybrid", PURPLE)]),
                 ("Gen 2\nin ¹⁴N", [(-0.25, "hybrid", PURPLE), (0.45, "light", CYAN)]))
        for k, (name, bands) in enumerate(tubes):
            x = -1.9 + 1.9 * k
            ta = ease(c.phase("proof", 0.05 + 0.25 * k, 0.25 + 0.25 * k)) * Pf
            if ta <= 0.01:
                continue
            P.shadow(dax, x + 0.05, -1.6, 0.9, 0.16, alpha=0.5 * ta)
            dax.add_patch(FancyBboxPatch((x - 0.32, -1.45), 0.64, 2.75, boxstyle="round,pad=0,rounding_size=0.3",
                                         facecolor="#13213f", edgecolor="#9fb3d1", lw=2.5, alpha=0.9 * ta, zorder=5))
            dax.add_patch(FancyBboxPatch((x - 0.22, -1.35), 0.07, 2.5, boxstyle="round,pad=0,rounding_size=0.03",
                                         facecolor="white", edgecolor="none", alpha=0.15 * ta, zorder=6))
            for y, lab, col in bands:
                b = dax.plot([x - 0.26, x + 0.26], [y, y], color=col, lw=9, alpha=ta, solid_capstyle="round", zorder=7)[0]
                P.glow(b, col, widths=(20, 12), alpha=0.3)
                P.label(dax, x + 0.4, y + 0.22, lab, col, 20, ta, ha="left")
            P.label(dax, x, -1.95, name, WHITE, 24, ta)
        P.label(dax, -2.6, 1.15, "light", LTGREY, 15, Pf * 0.8)
        P.label(dax, -2.6, -1.1, "heavy", LTGREY, 15, Pf * 0.8)
        dax.annotate("", xy=(-2.6, -0.9), xytext=(-2.6, 0.95), arrowprops=dict(arrowstyle="-|>", color=LTGREY, lw=2,
                                                                                 alpha=Pf * 0.8), zorder=6)

    if D > 0.01:
        a3 = P.axes3d(c, elev=12, azim=-90, lim=1.45, zoom=1.85)
        helix(a3, 0.9 * t, 0.15, 0.3, OLD, NEW, D)
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.75, "1 old  +  1 new", GOLD, 40, D, glow_col=GOLD)
        P.label(dax, 0, -1.35, "every time", WHITE, 30, ease(c.phase("math", 0.3, 0.6)))

    c.steps([("each daughter = 1 old + 1 new", 0.0, WHITE),
             ("semi-conservative", 0.35, GOLD)], ys=(0.352, 0.292))

HINDI = {
    "title": "DNA प्रतिकृति अर्ध-संरक्षी क्यों?",
    "end_text": "और NEET WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("हर कोशिका विभाजन में डी एन ए की प्रतिलिपि बनती है। इसे अर्ध संरक्षी क्यों कहते हैं?",
                     "हर कोशिका विभाजन में DNA की प्रतिलिपि बनती है। इसे अर्ध-संरक्षी क्यों कहते हैं?"),
        "unzip":    ("पहले हेलिकेस द्विकुंडली को खोलता है, क्षारकों के बीच हाइड्रोजन बंध टूटते हैं।",
                     "हेलिकेस द्विकुंडली खोलता है — क्षारकों के बीच H-बंध टूटते हैं"),
        "template": ("हर पुराना रज्जुक साँचा बनता है। नए क्षारक जुड़ते हैं, ए के साथ टी, जी के साथ सी।",
                     "हर पुराना रज्जुक = साँचा।  A–T,  G–C जोड़ी बनाते हैं"),
        "result":   ("नतीजा, दो डी एन ए अणु। हर एक में एक पुराना और एक नया रज्जुक।",
                     "दो अणु — हर एक = 1 पुराना + 1 नया रज्जुक"),
        "name":     ("जनक का आधा हिस्सा हर संतति में बचा रहता है। अर्ध का मतलब आधा।",
                     "जनक का आधा हिस्सा हर संतति में संरक्षित → अर्ध-संरक्षी"),
        "proof":    ("मेसेल्सन और स्टाल ने भारी नाइट्रोजन से साबित किया। पहली पीढ़ी में सब संकर, दूसरी में आधा संकर, आधा हल्का।",
                     "मेसेल्सन–स्टाल (¹⁵N → ¹⁴N): पीढ़ी 1 → सब संकर; पीढ़ी 2 → ½ संकर + ½ हल्का"),
        "math":     ("एक पुराना, एक नया रज्जुक। हर बार।",
                     "1 पुराना + 1 नया = अर्ध-संरक्षी"),
        "end":      ("और ऐसे ही नीट व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और NEET WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 NEET WHY? (हिंदी) — DNA प्रतिकृति को अर्ध-संरक्षी क्यों कहते हैं?

1️⃣ हेलिकेस द्विकुंडली खोलता है (क्षारकों के बीच H-बंध टूटते हैं)
2️⃣ हर पुराना रज्जुक साँचा बनता है — A के साथ T, G के साथ C
3️⃣ नतीजा: 2 DNA अणु, हर एक = 1 पुराना + 1 नया रज्जुक

➡️ जनक का आधा हिस्सा हर संतति में संरक्षित → अर्ध-संरक्षी

🔬 प्रमाण — मेसेल्सन और स्टाल (E. coli, ¹⁵N → ¹⁴N, CsCl घनत्व प्रवणता):
पीढ़ी 1 → सब संकर (¹⁵N/¹⁴N) · पीढ़ी 2 → ½ संकर + ½ हल्का

वंशागति का आणविक आधार — NEET जीवविज्ञान। 📘

💾 सेव करें · 📤 अपने NEET ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#NEETWhy #WhySeries #CBSEMock #HindiMedium #NEET #NEET2027 #DNAReplication #Biology""",
}
