"""JEE WHY? — Why is the bond angle in water less than 109.5°?  (Chemical Bonding · VSEPR)"""
import math

import numpy as np
from matplotlib.patches import Arc, Ellipse
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 195
TITLE = r"Why is water's angle LESS than 109.5°?"
TAGS = "JEE Chemistry · Chemical Bonding"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                 "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",    "Four electron pairs should give a perfect one oh nine point five degree angle. Water's is one oh four point five. Why?",
                "4 electron pairs → perfect tetrahedron = 109.5°. But water's H–O–H is only 104.5°. Why?", 4.6),
    ("pairs",   "Oxygen has two bond pairs and two lone pairs.",
                "Oxygen: 2 BOND pairs (to H) + 2 LONE pairs → sp³, tetrahedral arrangement", 3.2),
    ("lone",    "A lone pair is held by just one nucleus, so it's bulkier.",
                "A LONE pair is held by ONE nucleus → it's fatter and sits closer to O", 3.4),
    ("repel",   "Two lone pairs repel the most, then a lone pair and a bond pair, then two bond pairs.",
                "Repulsion:  LP–LP  >  LP–BP  >  BP–BP", 4.4),
    ("squeeze", "So the lone pairs squeeze the bonds to one oh four point five.",
                "The lone pairs SQUEEZE the O–H bonds together → 104.5°", 4.0),
    ("compare", "Methane, one oh nine point five. Ammonia, one lone pair, one oh seven. Water, two, one oh four point five.",
                "CH₄ (0 LP) 109.5°  →  NH₃ (1 LP) 107°  →  H₂O (2 LP) 104.5°", 5.2),
    ("math",    "More lone pairs, smaller bond angle.",
                "More lone pairs → smaller bond angle.", 3.0),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """💧 JEE WHY? — Why is the bond angle in water 104.5°, not 109.5°?

Oxygen in H₂O: 2 bond pairs + 2 lone pairs → sp³ → tetrahedral arrangement (ideal 109.5°)

🟣 A lone pair is held by only ONE nucleus → bulkier, closer to O
⚡ Repulsion: LP–LP > LP–BP > BP–BP
➡️ The two lone pairs squeeze the O–H bonds → 104.5°

📊 CH₄ (0 LP) 109.5° → NH₃ (1 LP) 107° → H₂O (2 LP) 104.5°
More lone pairs → smaller bond angle.

Chemical Bonding (VSEPR) — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #ChemicalBonding #VSEPR #Chemistry #JEE2027"""

O_COL, H_COL, LP_COL = "#ff4d5e", "#f2f5fb", "#a98bff"
TET = math.degrees(math.acos(-1 / 3))   # 109.47°


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def ellipsoid(a3, c, d, length, width, color, alpha, z, n=18):
    """A lone-pair lobe: ellipsoid centred at c, long axis along unit vector d."""
    d = d / np.linalg.norm(d)
    tmp = np.array([1.0, 0, 0]) if abs(d[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = np.cross(d, tmp); e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    u, v = np.mgrid[0:2 * np.pi:n * 1j, 0:np.pi:(n // 2 + 2) * 1j]
    X = (length * np.cos(v))[..., None] * d + (width * np.sin(v) * np.cos(u))[..., None] * e1 + \
        (width * np.sin(v) * np.sin(u))[..., None] * e2
    a3.plot_surface(c[0] + X[..., 0], c[1] + X[..., 1], c[2] + X[..., 2], color=color, alpha=alpha, linewidth=0,
                    shade=True, zorder=z)


def molecule3d(c, a, bond_deg, lp_show, lp_glow, azim, show_ghost=0.0, show_angle=1.0):
    elev = 14
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=0.95)
    vv = view_vec(elev, azim)
    hb = math.radians(bond_deg / 2)
    lpa = math.radians((TET + (TET - bond_deg) * 1.6) / 2)   # lone pairs open up as the bonds close
    Hs = [np.array([s * math.sin(hb), 0, -math.cos(hb)]) for s in (-1, 1)]
    Ls = [np.array([0, s * math.sin(lpa), math.cos(lpa)]) for s in (-1, 1)]
    items = []   # (depth, draw-fn)
    for h in Hs:
        p = h * 1.05
        items.append((p @ vv, lambda p=p: P.ball3d(a3, *p, 0.28, H_COL, alpha=a, zorder=20 + p @ vv * 5)))
        items.append(((p / 2) @ vv, lambda p=p: a3.plot([0, p[0]], [0, p[1]], [0, p[2]], color="#c9d3e6", lw=9,
                                                      alpha=a, solid_capstyle="round", zorder=20 + (p / 2) @ vv * 5)))
    if lp_show > 0.01:
        for L in Ls:
            ctr = L * 0.62
            items.append((ctr @ vv, lambda ctr=ctr, L=L: ellipsoid(a3, ctr, L, 0.55, 0.36 + 0.04 * lp_glow, LP_COL,
                                                                   a * lp_show * 0.42, 20 + ctr @ vv * 5)))
            for s in (-1, 1):
                q = ctr + s * 0.12 * np.cross(L, [1, 0, 0])
                items.append((q @ vv + 0.01, lambda q=q: a3.scatter(*q, s=60, color="white", alpha=a * lp_show,
                                                                     depthshade=False, zorder=21 + q @ vv * 5)))
    items.append((0.0, lambda: P.ball3d(a3, 0, 0, 0, 0.42, O_COL, alpha=a, zorder=20)))
    if show_ghost > 0.01:
        for s in (-1, 1):
            g = np.array([s * math.sin(math.radians(TET / 2)), 0, -math.cos(math.radians(TET / 2))]) * 1.05
            a3.plot([0, g[0]], [0, g[1]], [0, g[2]], color=WHITE, lw=2, ls=(0, (3, 3)), alpha=a * show_ghost * 0.8,
                    zorder=40)
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    if show_angle > 0.01:
        ang = np.linspace(-hb, hb, 30)
        r = 0.55
        a3.plot(r * np.sin(ang), np.zeros_like(ang), -r * np.cos(ang), color=GOLD, lw=3, alpha=a * show_angle, zorder=45)
        lab = c.area(0.0, 0.0, 6.0)
        P.label(lab, 0, -1.8, f"H–O–H  {bond_deg:.1f}°", GOLD, 34, a * show_angle, glow_col=GOLD)
    return a3


def mini(dax, x, n_lp, name, angle, a, hl):
    """2.5D side view of CH4 / NH3 / H2O for the comparison row."""
    n_b = 4 - n_lp
    base = {0: 109.5, 1: 107.0, 2: 104.5}[n_lp]
    P.shadow(dax, x, -0.95, 1.2, 0.18, alpha=0.5 * a)
    hb = math.radians(base / 2)
    bonds = [(-math.sin(hb), -math.cos(hb)), (math.sin(hb), -math.cos(hb))]
    ups = [(-0.55, 0.62), (0.55, 0.62)]
    for k, (ux, uy) in enumerate(ups):
        if k < n_lp:
            dax.add_patch(Ellipse((x + ux * 0.62, uy * 0.62 + 0.05), 0.42, 0.62, angle=math.degrees(math.atan2(-ux, uy)),
                                  color=LP_COL, alpha=0.45 * a, lw=0, zorder=4))
        elif n_b > 2:
            dax.plot([x, x + ux * 0.75], [0, uy * 0.75], color="#c9d3e6", lw=6, alpha=a, zorder=5)
            P.sphere(dax, x + ux * 0.8, uy * 0.8, 0.17, H_COL, alpha=a, zorder=6)
    for bx, by in bonds:
        dax.plot([x, x + bx * 0.75], [0, by * 0.75], color="#c9d3e6", lw=6, alpha=a, zorder=5)
        P.sphere(dax, x + bx * 0.8, by * 0.8, 0.17, H_COL, alpha=a, zorder=6)
    col = {"CH₄": "#4f5d75", "NH₃": "#4da3ff", "H₂O": O_COL}[name]
    P.sphere(dax, x, 0, 0.3, col, alpha=a, zorder=7)
    P.label(dax, x, 1.35, name, WHITE, 28, a)
    P.label(dax, x, -1.35, angle, GOLD if hl else LTGREY, 28 if hl else 24, a, glow_col=GOLD if hl else None)
    P.label(dax, x, -1.75, f"{n_lp} lone pair" + ("s" if n_lp != 1 else ""), LP_COL, 18, a)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("compare", 0.0, 0.18)))
    Cm = ease(c.phase("compare", 0.08, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.25)))
    D = ease(c.phase("math", 0.1, 0.4))
    if A > 0.01:
        sq = ease(c.phase("squeeze", 0.1, 0.7))
        hook_ideal = 1 - ease(c.phase("hook", 0.45, 0.75))
        bond = lerp(TET, 104.5, sq) if c.at("squeeze") else (TET if hook_ideal > 0.5 else 104.5)
        if c.at("pairs") and not c.at("squeeze"):
            bond = TET
        lp = ease(c.phase("pairs", 0.35, 0.7)) if c.at("pairs") else 0.0
        glow = 0.5 + 0.5 * math.sin(t * 6) if c.at("lone") and not c.at("repel") else 0.0
        azim = -70 + 14 * t
        molecule3d(c, A, bond, lp, glow, azim, show_ghost=sq if c.at("squeeze") else 0.0)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("pairs") and not c.at("lone"):
            pa = ease(c.phase("pairs", 0.2, 0.5)) * A
            P.label(dax, -2.1, -0.9, "bond pairs", "#c9d3e6", 28, pa)
            P.label(dax, 2.0, 1.6, "lone pairs", LP_COL, 28, ease(c.phase("pairs", 0.45, 0.75)) * A, glow_col=LP_COL)
        if c.at("lone") and not c.at("repel"):
            P.label(dax, 0, 1.95, "held by ONE nucleus → bulkier", LP_COL, 28, ease(c.phase("lone", 0.2, 0.5)) * A,
                    glow_col=LP_COL)
        if c.at("repel") and not c.at("squeeze"):
            for k, (s, col) in enumerate((("LP–LP", PINK), ("LP–BP", GOLD), ("BP–BP", CYAN))):
                ra = ease(c.phase("repel", 0.15 + 0.2 * k, 0.35 + 0.2 * k)) * A
                P.label(dax, -2.0, 1.6 - 0.7 * k, s, col, 36 - 3 * k, ra, glow_col=col if k == 0 else None)
            P.label(dax, -2.0, -0.6, "strongest\n→ weakest", LTGREY, 20, ease(c.phase("repel", 0.7, 0.9)) * A)
        if c.at("squeeze"):
            P.label(dax, 2.05, 1.7, "109.5°", WHITE, 26, ease(c.phase("squeeze", 0.0, 0.2)) * A * 0.8)
            P.label(dax, 2.05, 1.3, "dashed = ideal", LTGREY, 19, ease(c.phase("squeeze", 0.0, 0.2)) * A * 0.8)
        if c.at("hook") and not c.at("pairs"):
            P.label(dax, 0, 1.95, "ideal tetrahedron?", WHITE, 30, ease(c.phase("hook", 0.1, 0.3)) * A * hook_ideal)
    if Cm > 0.01:
        dax = c.area(0.0, 0.0, 6.6)
        for k, (x, n, name, ang) in enumerate(((-2.2, 0, "CH₄", "109.5°"), (0, 1, "NH₃", "107°"), (2.2, 2, "H₂O", "104.5°"))):
            ma = ease(c.phase("compare", 0.12 + 0.25 * k, 0.32 + 0.25 * k)) * Cm
            if ma > 0.01:
                mini(dax, x, n, name, ang, ma, hl=(k == 2))
    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 0.75, "more lone pairs", LP_COL, 44, D, glow_col=LP_COL)
        P.label(dax, 0, -0.35, "↓", WHITE, 40, D)
        P.label(dax, 0, -1.3, "smaller angle", GOLD, 44, ease(c.phase("math", 0.3, 0.6)), glow_col=GOLD)
    c.steps([("LP–LP > LP–BP > BP–BP", 0.0, WHITE),
             ("109.5° → 107° → 104.5°", 0.35, GOLD)], ys=(0.352, 0.292))

HINDI = {
    "title": "पानी का कोण 109.5° से कम क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("चार इलेक्ट्रॉन युग्म हों तो कोण एक सौ नौ दशमलव पाँच डिग्री होना चाहिए। पानी में एक सौ चार दशमलव पाँच क्यों?",
                    "4 इलेक्ट्रॉन युग्म → 109.5°. पर पानी में H–O–H सिर्फ़ 104.5° क्यों?"),
        "pairs":   ("ऑक्सीजन पर दो आबंध युग्म और दो एकाकी युग्म होते हैं।",
                    "ऑक्सीजन: 2 आबंध युग्म + 2 एकाकी युग्म → sp³, चतुष्फलकीय"),
        "lone":    ("एकाकी युग्म को सिर्फ़ एक नाभिक पकड़ता है, इसलिए वह ज़्यादा जगह घेरता है।",
                    "एकाकी युग्म: सिर्फ़ एक नाभिक → ज़्यादा फैला हुआ"),
        "repel":   ("सबसे ज़्यादा प्रतिकर्षण दो एकाकी युग्मों में, फिर एकाकी और आबंध युग्म में, फिर दो आबंध युग्मों में।",
                    "प्रतिकर्षण:  LP–LP  >  LP–BP  >  BP–BP"),
        "squeeze": ("इसलिए एकाकी युग्म आबंधों को दबाकर कोण एक सौ चार दशमलव पाँच कर देते हैं।",
                    "एकाकी युग्म O–H आबंधों को दबाते हैं → 104.5°"),
        "compare": ("मीथेन एक सौ नौ दशमलव पाँच, अमोनिया एक सौ सात, और पानी एक सौ चार दशमलव पाँच।",
                    "CH₄ (0 LP) 109.5°  →  NH₃ (1 LP) 107°  →  H₂O (2 LP) 104.5°"),
        "math":    ("जितने ज़्यादा एकाकी युग्म, उतना छोटा आबंध कोण।",
                    "ज़्यादा एकाकी युग्म → छोटा आबंध कोण"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """💧 JEE WHY? (हिंदी) — पानी में आबंध कोण 109.5° नहीं, 104.5° क्यों?

H₂O में ऑक्सीजन: 2 आबंध युग्म + 2 एकाकी युग्म → sp³ → चतुष्फलकीय व्यवस्था (आदर्श 109.5°)

🟣 एकाकी युग्म को सिर्फ़ एक नाभिक पकड़ता है → ज़्यादा फैला हुआ
⚡ प्रतिकर्षण: LP–LP > LP–BP > BP–BP
➡️ दोनों एकाकी युग्म O–H आबंधों को दबाते हैं → 104.5°

📊 CH₄ (0 LP) 109.5° → NH₃ (1 LP) 107° → H₂O (2 LP) 104.5°

रासायनिक आबंधन (VSEPR) — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #ChemicalBonding #VSEPR #JEE2027""",
}
