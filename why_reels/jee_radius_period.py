"""JEE WHY? — Why does atomic radius decrease across a period?  (Classification of Elements · Periodicity)"""
import math

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, FancyBboxPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 193
TITLE = "Why do atoms SHRINK across a period?"
TAGS = "JEE Chemistry · Periodicity"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",   "From lithium to fluorine, electrons are added, yet the atom gets smaller. Why?",
               "Li → F: MORE electrons… yet a SMALLER atom. Why?", 4.6),
    ("shell",  "Across period two, every new electron enters the same shell, n equals two.",
               "Li to F: every new electron enters the SAME shell (n = 2)", 4.4),
    ("charge", "But each step also adds a proton. Nuclear charge rises from three to nine.",
               "Each step: +1 proton → nuclear charge Z = 3 → 9", 5.6),
    ("shield", "Inner electrons shield well, but electrons in the same shell shield each other poorly.",
               "1s core shields well · same-shell electrons shield only ≈ 0.35 each", 4.8),
    ("zeff",   "So the effective nuclear charge climbs, from about one point three to five point two.",
               "Zeff = Z − shielding:  ≈ 1.3 (Li) → 5.2 (F)", 5.0),
    ("data",   "Stronger pull, closer shell. Radius falls from one fifty two to sixty four picometres.",
               "Li 152 → Be 111 → B 88 → C 77 → N 74 → O 66 → F 64 pm", 5.4),
    ("math",   "Same shell, stronger pull, smaller atom. That's the period trend.",
               "Same shell + higher Zeff → smaller atom", 3.4),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """⚛️ JEE WHY? — Why does atomic radius DECREASE across a period?

Li → F: 6 more electrons… yet the atom gets SMALLER!

🔵 Every new electron enters the SAME shell (n = 2) — no new shell
➕ Each step adds a proton → nuclear charge Z = 3 → 9
🛡️ Same-shell electrons shield each other poorly (≈ 0.35 each, Slater)
⚡ Zeff = Z − shielding rises ≈ 1.3 (Li) → 5.2 (F) → outer shell pulled IN

📊 Li 152 → Be 111 → B 88 → C 77 → N 74 → O 66 → F 64 pm (NCERT)

Same shell + higher Zeff → smaller atom.

Classification of Elements & Periodicity — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #PeriodicTable #AtomicRadius #Chemistry #JEE2027"""

# Period 2: symbol, Z, atomic radius / pm (NCERT Class 11, Table 3.6)
EL = [("Li", 3, 152), ("Be", 4, 111), ("B", 5, 88), ("C", 6, 77), ("N", 7, 74), ("O", 8, 66), ("F", 9, 64)]


def zeff(z):
    """Slater's rules for a 2s/2p electron: 1s pair shields 0.85 each, other n = 2 electrons 0.35 each."""
    return z - (2 * 0.85 + (z - 3) * 0.35)


ZEFF = [zeff(z) for _, z, _ in EL]          # 1.30, 1.95, 2.60, 3.25, 3.90, 4.55, 5.20
NUC, CORE, VAL, SHELL = "#ff5e6c", "#2ad4ff", "#ffd23f", "#4da3ff"
R_LI = 1.30                                # 3D units for Li's 152 pm (to scale for all seven)


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def fib_dirs(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]


DIRS = fib_dirs(7)[[3, 0, 5, 2, 6, 1, 4]]   # order the valence electrons appear in


def rotz(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], v[2]])


def ring_pts(r, tilt, spin):
    th = np.linspace(0, 2 * np.pi, 160)
    p = np.c_[r * np.cos(th), r * np.sin(th) * math.cos(tilt), r * np.sin(th) * math.sin(tilt)]
    return np.array([rotz(q, spin) for q in p])


def atom3d(c, a, r_shell, z, n_val, new_a, lim, azim, core_glow=0.0, pull=0.0, t=0.0):
    elev = 16
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=lim, zoom=1.45)
    vv = view_vec(elev, azim)
    # faint volume of the n = 2 shell
    u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:16j]
    a3.plot_surface(r_shell * np.cos(u) * np.sin(v), r_shell * np.sin(u) * np.sin(v), r_shell * np.cos(v),
                    color=SHELL, alpha=0.06 * a, linewidth=0, shade=False, zorder=1)
    # three orbit rings, front half bright, back half dim
    for tilt, spin in ((0.0, 0.0), (1.05, 0.6), (-1.05, 2.2)):
        p = ring_pts(r_shell, tilt, spin + 0.15 * t)
        d = p @ vv
        for front, al, zo in ((False, 0.22, 2), (True, 0.65, 30)):
            q = p.copy()
            q[(d > 0) != front] = np.nan
            a3.plot(q[:, 0], q[:, 1], q[:, 2], color=SHELL, lw=2.2, alpha=al * a, zorder=zo)
    items = []
    # 1s core: two electrons close to the nucleus
    for s in (-1, 1):
        q = rotz(np.array([0.24 * s, 0, 0.06 * s]), 1.8 * t)
        items.append((q @ vv, lambda q=q: P.ball3d(a3, *q, 0.065, CORE, alpha=a, n=14, zorder=10 + q @ vv * 8)))
    # valence electrons on the shell
    for k in range(n_val):
        q = rotz(DIRS[k] * r_shell, 0.5 * t)
        al = a * (new_a if k == n_val - 1 else 1.0)
        items.append((q @ vv, lambda q=q, al=al: P.ball3d(a3, *q, 0.09, VAL, alpha=al, n=22, zorder=10 + q @ vv * 8)))
        if pull > 0.01:
            items.append((q @ vv - 0.01, lambda q=q: a3.quiver(*q, *(-0.45 * q), color=PINK, lw=2.5, alpha=a * pull,
                                                               arrow_length_ratio=0.35, zorder=10 + q @ vv * 8)))
    items.append((0.0, lambda: P.ball3d(a3, 0, 0, 0, 0.13 + 0.008 * z, NUC, alpha=a, n=20, zorder=10)))
    if core_glow > 0.01:
        items.append((-0.3, lambda: P.ball3d(a3, 0, 0, 0, 0.34, CORE, alpha=0.18 * a * core_glow, n=20, zorder=9)))
    for _, fn in sorted(items, key=lambda x: x[0]):
        fn()
    return a3


def element_panel(dax, sym, z, r, a):
    P.label(dax, -2.35, 1.75, sym, WHITE, 50, a, glow_col=SHELL)
    P.label(dax, -2.35, 1.05, f"Z = {z}", NUC, 26, a)
    P.label(dax, 2.2, 1.85, f"r = {r:.0f} pm", GOLD, 28, a, glow_col=GOLD)


def draw(c):
    t = c.t
    H = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("shell", 0.0, 0.18)))
    A = ease(c.phase("shell", 0.08, 0.28)) * (1 - ease(c.phase("zeff", 0.0, 0.15)))
    Z = ease(c.phase("zeff", 0.08, 0.25)) * (1 - ease(c.phase("data", 0.0, 0.15)))
    Dt = ease(c.phase("data", 0.08, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    M = ease(c.phase("math", 0.1, 0.35))

    # ---- hook: lithium vs fluorine, drawn to scale
    if H > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        s = P.spring(c.phase("hook", 0.05, 0.45))
        rl, rf = 1.05 * s, 1.05 * 64 / 152 * s
        for x, r, sym, e, pm, col in ((-1.35, rl, "Li", "3 e⁻", 152, "#c7cdd9"), (1.55, rf, "F", "9 e⁻", 64, "#b7f36b")):
            P.shadow(dax, x, -1.2, r * 2.2, 0.22, alpha=0.5 * H)
            for k in range(4):
                dax.add_patch(plt_circle(x, 0.05, r * (1.05 + 0.06 * k), SHELL, H * 0.06))
            P.sphere(dax, x, 0.05, r, col, alpha=H * 0.95, zorder=6)
            P.label(dax, x, 0.05, sym, WHITE, 44 if r > 0.6 else 32, H * min(1, s), zorder=13)
            P.label(dax, x, 1.55, e, VAL, 30, H * ease(c.phase("hook", 0.3, 0.55)))
            P.label(dax, x, -1.55, f"{pm} pm", GOLD, 28, H * ease(c.phase("hook", 0.4, 0.65)), glow_col=GOLD)
        P.label(dax, 0.15, 0.05, "→", WHITE, 40, H * ease(c.phase("hook", 0.3, 0.5)))
        P.label(dax, 0, -2.05, "more electrons, SMALLER atom?", WHITE, 26, H * ease(c.phase("hook", 0.55, 0.8)))

    # ---- 3D atom: same shell, rising Z, poor shielding
    if A > 0.01:
        k = 6.0 * ease(c.phase("charge", 0.08, 0.92)) if c.at("charge") else 0.0
        i = min(6, int(k + 1e-6))
        f = k - i
        r_now = lerp(EL[i][2], EL[min(6, i + 1)][2], P.ease_io(f))
        j = i + 1 if (i < 6 and f > 0.15) else i          # element shown: switches early in each step
        sym, z, _ = EL[j]
        new_a = ease((f - 0.15) / 0.3) if j == i + 1 else 1.0
        n_val = z - 2
        zoom = ease(c.phase("shield", 0.0, 0.5)) if c.at("shield") else 0.0
        lim = lerp(1.55, 1.05, zoom)
        azim = -60 + 9 * t
        sh = ease(c.phase("shield", 0.15, 0.45)) if c.at("shield") else 0.0
        pull = ease(c.phase("shield", 0.5, 0.8)) if c.at("shield") else 0.0
        atom3d(c, A, R_LI * r_now / 152, z, n_val, new_a, lim, azim, core_glow=sh, pull=pull, t=t)
        dax = c.area(0.0, 0.0, 6.0)
        element_panel(dax, sym, z, r_now, A)
        if not c.at("charge"):
            la = ease(c.phase("shell", 0.3, 0.55)) * A
            P.label(dax, 2.1, -1.1, "n = 2 shell", SHELL, 28, la, glow_col=SHELL)
            P.label(dax, -2.05, -1.55, "1s core\n(2 e⁻)", CORE, 22, ease(c.phase("shell", 0.5, 0.75)) * A)
            P.label(dax, 0, -2.05, "Li → F: no new shell added", WHITE, 26, ease(c.phase("shell", 0.6, 0.85)) * A)
        elif not c.at("shield"):
            P.label(dax, 0, -2.0, "+1 proton  ·  +1 electron  each step", WHITE, 25, ease(c.phase("charge", 0.05, 0.25)) * A)
            P.label(dax, 2.2, 1.35, f"{n_val} e⁻ in n = 2", VAL, 22, A)
        else:
            P.label(dax, -2.2, -1.6, "1s core:\nshields well", CORE, 24, sh * A, glow_col=CORE)
            P.label(dax, 2.2, -1.6, "same shell:\nshields poorly", VAL, 24, ease(c.phase("shield", 0.4, 0.65)) * A,
                    glow_col=VAL)
            P.label(dax, 0, -2.15, "net pull on outer electrons ↑", PINK, 25, pull * A)

    # ---- Zeff bars: what the outer electron actually feels
    if Z > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        base, sc = -1.45, 0.36
        P.label(dax, -1.2, 1.95, "▢ Z  (protons)", LTGREY, 22, Z)
        P.label(dax, 1.35, 1.95, "■ Zeff  (felt)", GOLD, 22, Z, glow_col=GOLD)
        dax.plot([-2.75, 2.75], [base, base], color=LTGREY, lw=2, alpha=0.6 * Z, zorder=4)
        for j, ((sym, z, _), ze) in enumerate(zip(EL, ZEFF)):
            x = -2.4 + 0.8 * j
            g = P.ease_io(c.phase("zeff", 0.1 + 0.08 * j, 0.35 + 0.08 * j))
            if g <= 0:
                P.label(dax, x, base - 0.32, sym, WHITE, 24, Z)
                continue
            dax.add_patch(FancyBboxPatch((x - 0.27, base), 0.54, z * sc * g, boxstyle="square,pad=0",
                                         facecolor="none", edgecolor=LTGREY, lw=1.8, ls=(0, (3, 2)), alpha=0.7 * Z,
                                         zorder=5))
            bar = FancyBboxPatch((x - 0.2, base), 0.4, ze * sc * g, boxstyle="square,pad=0", facecolor=GOLD,
                                 edgecolor="#fff3b0", lw=1.2, alpha=0.92 * Z, zorder=6)
            dax.add_patch(bar)
            P.glow(bar, GOLD, widths=(10, 5), alpha=0.18)
            P.label(dax, x, base + ze * sc * g + 0.2, f"{ze:.2f}", GOLD, 20, Z * g)
            P.label(dax, x, base - 0.32, sym, WHITE, 24, Z)
        P.label(dax, 0, -2.12, "Zeff = Z − shielding", WHITE, 24, Z * ease(c.phase("zeff", 0.6, 0.85)))

    # ---- the data: seven atoms to scale (NCERT radii)
    if Dt > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        sc = 0.55 / 152
        rs = [r * sc * 1.0 for _, _, r in EL]
        gap = 0.13
        total = sum(2 * r for r in rs) + gap * 6
        x = -total / 2
        P.label(dax, 0, 1.95, "atomic radius (pm), to scale", LTGREY, 22, Dt)
        for j, ((sym, z, r), rr) in enumerate(zip(EL, rs)):
            cx = x + rr
            x += 2 * rr + gap
            g = P.spring(c.phase("data", 0.12 + 0.07 * j, 0.4 + 0.07 * j))
            if g <= 0.01:
                continue
            col = tuple(np.array(to_rgb(SHELL)) * (1 - j / 6) + np.array(to_rgb(GOLD)) * (j / 6))
            P.shadow(dax, cx, -0.55, rr * 2.0, 0.12, alpha=0.45 * Dt)
            P.sphere(dax, cx, 0.1, rr * g, col, alpha=Dt, zorder=6)
            P.label(dax, cx, 1.15, sym, WHITE, 24, Dt * min(1, g))
            P.label(dax, cx, -0.95, f"{r}", GOLD, 21, Dt * min(1, g))
        aa = ease(c.phase("data", 0.65, 0.9)) * Dt
        dax.annotate("", xy=(2.5, -1.6), xytext=(-2.5, -1.6),
                     arrowprops=dict(arrowstyle="-|>", color=PINK, lw=3, alpha=aa, mutation_scale=26), zorder=6)
        P.label(dax, 0, -1.95, "across period 2 → radius ↓", PINK, 25, aa)

    # ---- the result
    if M > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.55, "same shell", SHELL, 40, M, glow_col=SHELL)
        P.label(dax, 0, 0.6, "+  higher $Z_{\\rm eff}$", GOLD, 40, ease(c.phase("math", 0.25, 0.5)), glow_col=GOLD)
        P.label(dax, 0, -0.45, "=  smaller atom", PINK, 44, ease(c.phase("math", 0.45, 0.7)), glow_col=PINK)

    c.steps([("same n,  Zeff ↑  →  pull ↑", 0.0, WHITE),
             ("radius ↓ across a period", 0.35, GOLD)], ys=(0.352, 0.292))


def plt_circle(x, y, r, col, a):
    return Circle((x, y), r, color=col, alpha=a, lw=0, zorder=4)


HINDI = {
    "title": "आवर्त में परमाणु छोटा क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":   ("लीथियम से फ़्लोरीन तक इलेक्ट्रॉन बढ़ते हैं, फिर भी परमाणु छोटा होता जाता है। क्यों?",
                   "Li → F: इलेक्ट्रॉन ज़्यादा… फिर भी परमाणु छोटा। क्यों?"),
        "shell":  ("दूसरे आवर्त में हर नया इलेक्ट्रॉन एक ही कोश में जाता है, एन बराबर दो।",
                   "Li से F: हर नया इलेक्ट्रॉन उसी कोश (n = 2) में"),
        "charge": ("पर हर कदम पर एक प्रोटॉन भी जुड़ता है। नाभिकीय आवेश तीन से नौ तक बढ़ता है।",
                   "हर कदम: +1 प्रोटॉन → नाभिकीय आवेश Z = 3 → 9"),
        "shield": ("भीतरी इलेक्ट्रॉन अच्छा परिरक्षण करते हैं, पर एक ही कोश के इलेक्ट्रॉन बहुत कम।",
                   "1s कोर: अच्छा परिरक्षण · उसी कोश के e⁻: सिर्फ़ ≈ 0.35"),
        "zeff":   ("इसलिए प्रभावी नाभिकीय आवेश लगभग एक दशमलव तीन से पाँच दशमलव दो तक बढ़ता है।",
                   "Zeff = Z − परिरक्षण:  ≈ 1.3 (Li) → 5.2 (F)"),
        "data":   ("खिंचाव ज़्यादा, कोश पास। त्रिज्या एक सौ बावन से चौंसठ पिकोमीटर तक घटती है।",
                   "Li 152 → Be 111 → B 88 → C 77 → N 74 → O 66 → F 64 pm"),
        "math":   ("वही कोश, ज़्यादा खिंचाव, छोटा परमाणु। यही आवर्त की प्रवृत्ति है।",
                   "वही कोश + ज़्यादा Zeff → छोटा परमाणु"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⚛️ JEE WHY? (हिंदी) — आवर्त में बाएँ से दाएँ परमाणु त्रिज्या क्यों घटती है?

Li → F: 6 इलेक्ट्रॉन ज़्यादा… फिर भी परमाणु छोटा!

🔵 हर नया इलेक्ट्रॉन उसी कोश (n = 2) में जाता है — नया कोश नहीं जुड़ता
➕ हर कदम पर एक प्रोटॉन जुड़ता है → नाभिकीय आवेश Z = 3 → 9
🛡️ एक ही कोश के इलेक्ट्रॉन एक-दूसरे का परिरक्षण बहुत कम करते हैं (≈ 0.35, स्लेटर)
⚡ प्रभावी नाभिकीय आवेश Zeff ≈ 1.3 (Li) → 5.2 (F) → बाहरी कोश अंदर खिंचता है

📊 Li 152 → Be 111 → B 88 → C 77 → N 74 → O 66 → F 64 pm (NCERT)

वही कोश + ज़्यादा Zeff → छोटा परमाणु।

तत्वों का वर्गीकरण एवं आवर्तिता — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #PeriodicTable #AtomicRadius #JEE2027""",
}
