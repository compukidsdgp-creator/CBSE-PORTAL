"""JEE WHY? — Why did Bohr's model fail for multi-electron atoms?  (Atomic Structure)"""
import functools
import math

import numpy as np
from matplotlib.patches import FancyBboxPatch
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 190
TITLE = "Why did BOHR's model fail for many electrons?"
TAGS = "JEE Chemistry · Atomic Structure"

# every number on screen, computed
RYD = 13.6                                   # eV, Bohr energy of H (n = 1)
E_BOHR_HE = 2 * (-RYD * 2 ** 2 / 1 ** 2)     # two electrons, Z = 2, n = 1, repulsion ignored → −108.8 eV
IE1_HE, IE2_HE = 24.587, 54.418              # eV, measured ionisation energies of He
E_REAL_HE = -(IE1_HE + IE2_HE)               # −79.0 eV
GAP = E_REAL_HE - E_BOHR_HE                  # +29.8 eV, the e⁻–e⁻ repulsion Bohr leaves out

BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                 "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",    "Bohr's model nails hydrogen. So why does it fail for helium, with just two electrons?",
                "Bohr: PERFECT for hydrogen, but FAILS for helium (just 2 e⁻). Why?", 4.6),
    ("one",     "Bohr's atom has one force: the nucleus pulling a single electron.",
                "Bohr: ONE electron, ONE force — the nucleus pulls it round a fixed orbit", 3.6),
    ("works",   "That works for hydrogen, H e plus and L i two plus.",
                "Works for 1-electron species: H, He⁺, Li²⁺", 3.8),
    ("repel",   "A second electron brings repulsion that changes every instant. Bohr has no term for it.",
                "2nd e⁻ → e⁻–e⁻ REPULSION, changing every instant. Bohr ignores it", 5.0),
    ("numbers", "For helium, Bohr predicts minus one oh nine electron volts. Experiment: minus seventy nine.",
                f"He: Bohr {E_BOHR_HE:.1f} eV vs experiment {E_REAL_HE:.1f} eV → ~{GAP:.0f} eV off!", 5.4),
    ("orbital", "Exact orbits also break Heisenberg's principle. Electrons occupy orbitals: probability clouds.",
                "Exact orbits violate Heisenberg → electrons occupy ORBITALS (clouds)", 5.0),
    ("math",    "One electron, Bohr works. Many electrons need orbitals.",
                "Bohr = 1 electron only. Many electrons → orbitals.", 3.2),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = f"""⚛️ JEE WHY? — Why did Bohr's model fail for multi-electron atoms?

Bohr's model has ONE force: the nucleus attracting ONE electron in a fixed circular orbit.
✅ Works for 1-electron species (H, He⁺, Li²⁺): E = −13.6 Z²/n² eV

⚡ Add a 2nd electron → electron–electron REPULSION, changing every instant. Bohr has no term for it.
📊 Helium: Bohr (no repulsion) → {E_BOHR_HE:.1f} eV · Experiment → {E_REAL_HE:.1f} eV (~{GAP:.0f} eV off!)

🌫️ Exact orbits also violate Heisenberg's uncertainty principle → electrons occupy ORBITALS (probability clouds).
Other limitations: fine structure, Zeeman & Stark effects.

Atomic Structure — JEE Main / NEET Chemistry. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #AtomicStructure #BohrModel #Chemistry #JEE2027"""

NUC, ELEC = "#ff4d5e", "#2ad4ff"
R_ORB = 1.05
BOX = [0.0, 0.27, 1.0, 0.56]          # taller drawing area (no step lines until the "math" beat)


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def basis(normal):
    n = np.asarray(normal, float); n /= np.linalg.norm(n)
    tmp = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = np.cross(n, tmp); e1 /= np.linalg.norm(e1)
    return e1, np.cross(n, e1)


ORBITS = [basis([0.12, -0.18, 1.0]), basis([-0.9, 0.5, 0.55])]


def pos(k, th):
    e1, e2 = ORBITS[k]
    return R_ORB * (math.cos(th) * e1 + math.sin(th) * e2)


@functools.lru_cache(maxsize=1)
def cloud_pts():
    """1s orbital: radial probability ∝ r² e^(−2r/a₀) → r ~ Gamma(3, a₀/2); uniform directions."""
    rng = np.random.default_rng(3)
    n, a0 = 2600, 0.42
    r = np.minimum(rng.gamma(3.0, a0 / 2, n), 1.55)
    v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    return v * r[:, None]


def ring(a3, k, vv, alpha, lw=2.6, col="#9fb3d1"):
    """Orbit split into the half behind the nucleus (zorder 5) and the half in front (zorder 30)."""
    th = np.linspace(0, 2 * np.pi, 181)
    pts = np.array([pos(k, x) for x in th])
    d = pts @ vv
    for front in (False, True):
        m = (d >= 0) if front else (d < 0)
        seg = np.where(m, 0, np.nan)
        P.glow(a3.plot(pts[:, 0] + seg, pts[:, 1] + seg, pts[:, 2] + seg, color=col, lw=lw, alpha=alpha,
                       zorder=30 if front else 5)[0], col, widths=(10, 5), alpha=0.18)


def electron(a3, p, vv, a, trail_th=None, k=0):
    z = 31 if p @ vv >= 0 else 6
    if trail_th is not None:
        for j in range(1, 9):
            q = pos(k, trail_th - 0.07 * j)
            a3.scatter(*q, s=110 - 10 * j, color=ELEC, alpha=a * 0.35 * (1 - j / 9), depthshade=False, zorder=z - 0.5)
    a3.scatter(*p, s=900, color=ELEC, alpha=a * 0.12, depthshade=False, zorder=z - 0.2)
    P.ball3d(a3, *p, 0.12, ELEC, alpha=a, n=16, zorder=z)


def arrow3(a3, p, d, col, a, z=40):
    a3.quiver(*p, *d, color=col, lw=4, alpha=a, arrow_length_ratio=0.35, zorder=z)


def atom(c, a, two, rep, cloud, azim, t):
    elev = 26
    a3 = P.axes3d(c, elev=elev, azim=azim, lim=0.84, box=BOX)
    vv = view_vec(elev, azim)
    orbit_a = a * (1 - cloud)
    th1 = 1.6 * t
    th2 = 1.6 * t + 2.705          # same speed, phase chosen so they never touch (gap 1.7–2.1)
    if orbit_a > 0.01:
        ring(a3, 0, vv, orbit_a * 0.8)
        if two > 0.01:
            ring(a3, 1, vv, orbit_a * 0.8 * two, col="#c3a8ff")
    # nucleus (Z = 1 → 2): a small cluster that grows
    rn = 0.22 + 0.06 * two
    for k in range(5):
        a3.scatter(0, 0, 0, s=(2600 + 900 * two) * (1 + k * 0.6), color=NUC, alpha=a * 0.035, depthshade=False, zorder=10)
    P.ball3d(a3, 0, 0, 0, rn, NUC, alpha=a, zorder=12)
    p1, p2 = pos(0, th1), pos(1, th2)
    if orbit_a > 0.01:
        electron(a3, p1, vv, orbit_a, th1, 0)
        if two > 0.01:
            electron(a3, p2, vv, orbit_a * two, th2, 1)
    if rep > 0.01 and orbit_a > 0.01:
        ln = a3.plot(*np.c_[p1, p2], color=PINK, lw=3, ls=(0, (4, 3)), alpha=rep * orbit_a, zorder=41)[0]
        P.glow(ln, PINK, widths=(12, 6), alpha=0.25)
        u = (p1 - p2) / np.linalg.norm(p1 - p2)
        arrow3(a3, p1, u * 0.22, PINK, rep * orbit_a)
        arrow3(a3, p2, -u * 0.22, PINK, rep * orbit_a)
    if cloud > 0.01:
        pts = cloud_pts()
        d = pts @ vv
        o = np.argsort(d)
        n = int(len(pts) * min(1, cloud * 1.3))
        sel = o[np.sort(np.random.default_rng(5).permutation(len(pts))[:n])] if n < len(pts) else o
        sel = np.sort(sel)
        q = pts[sel]
        dep = q @ vv
        a3.scatter(q[dep < 0, 0], q[dep < 0, 1], q[dep < 0, 2], s=9, color=ELEC, alpha=0.30 * cloud * a,
                   depthshade=False, linewidths=0, zorder=8)
        a3.scatter(q[dep >= 0, 0], q[dep >= 0, 1], q[dep >= 0, 2], s=11, color="#9fe8ff", alpha=0.42 * cloud * a,
                   depthshade=False, linewidths=0, zorder=32)
    return a3, p1, p2


def bar(dax, x, top, bottom, col, a, w=1.3):
    dax.add_patch(FancyBboxPatch((x - w / 2, bottom), w, top - bottom, boxstyle="round,pad=0,rounding_size=0.08",
                                 facecolor=col, edgecolor="white", lw=1.5, alpha=0.85 * a, zorder=6))
    P.glow(dax.patches[-1], col, widths=(14, 7), alpha=0.22)
    dax.add_patch(FancyBboxPatch((x - w / 2 + 0.08, bottom + 0.06), 0.16, max(0.01, top - bottom - 0.12),
                                 boxstyle="round,pad=0,rounding_size=0.06", facecolor="white", edgecolor="none",
                                 alpha=0.22 * a, zorder=7))


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("numbers", 0.0, 0.15))) \
        + ease(c.phase("orbital", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    B = ease(c.phase("numbers", 0.08, 0.25)) * (1 - ease(c.phase("orbital", 0.0, 0.18)))
    D = ease(c.phase("math", 0.1, 0.35))

    if A > 0.01:
        orb_phase = c.at("orbital")
        # hook: H (1 e⁻) then "He?" teaser; repel: a 2nd electron joins
        two = ease(c.phase("repel", 0.0, 0.25)) if not orb_phase else 0.0
        rep = ease(c.phase("repel", 0.25, 0.5)) * (0.75 + 0.25 * math.sin(t * 8)) if not orb_phase else 0.0
        cloud = ease(c.phase("orbital", 0.25, 0.7)) if orb_phase else 0.0
        azim = -60 + 9 * t                      # slow camera orbit
        a3, p1, _ = atom(c, A, two, rep, cloud, azim, t)
        if c.at("one") and not c.at("repel"):     # the only force in Bohr's atom: attraction to the nucleus
            fa = ease(c.phase("one", 0.1, 0.35)) * A * (1 - cloud)
            arrow3(a3, p1, -p1 * 0.55, GOLD, fa)
        dax = c.area(0.0, 0.0, 6.0, box=BOX)
        if c.at("hook") and not c.at("one"):
            ha = ease(c.phase("hook", 0.1, 0.3)) * A
            P.label(dax, -1.9, 2.6, "Hydrogen ✓", GREEN, 30, ha, glow_col=GREEN)
            P.label(dax, 1.9, 2.6, "Helium ✗", PINK, 30, ease(c.phase("hook", 0.5, 0.7)) * A, glow_col=PINK)
        if c.at("one") and not c.at("works"):
            P.label(dax, 0, 2.6, "only force: nucleus ⟶ electron", WHITE, 28, ease(c.phase("one", 0.15, 0.4)) * A)
            P.label(dax, -1.9, -1.35, "fixed orbit", "#9fb3d1", 26, ease(c.phase("one", 0.4, 0.6)) * A)
        if c.at("works") and not c.at("repel"):
            for k, s in enumerate(("H", "He⁺", "Li²⁺")):
                P.label(dax, -1.7 + 1.7 * k, 2.6, s + " ✓", GREEN, 32,
                        ease(c.phase("works", 0.15 + 0.15 * k, 0.3 + 0.15 * k)) * A)
            P.label(dax, 0, -2.4, "E = −13.6 Z²/n² eV", GOLD, 34, ease(c.phase("works", 0.5, 0.75)) * A, glow_col=GOLD)
        if c.at("repel") and not c.at("numbers"):
            P.label(dax, -2.0, 2.78, "He: 2 e⁻", "#c3a8ff", 30, ease(c.phase("repel", 0.1, 0.35)) * A)
            P.label(dax, 0, -2.4, "e⁻ ⟷ e⁻  repel", PINK, 34, ease(c.phase("repel", 0.3, 0.5)) * A, glow_col=PINK)
        if c.at("repel") and not c.at("numbers"):
            P.label(dax, 1.85, 2.78, "Bohr: no term!", GOLD, 30, ease(c.phase("repel", 0.7, 0.85)) * A, glow_col=GOLD)
        if orb_phase:
            oa = (1 - ease(c.phase("orbital", 0.3, 0.55))) * A
            ca = ease(c.phase("orbital", 0.5, 0.75)) * A
            P.label(dax, 0, 2.6, "orbit = exact path ✗", PINK, 30, oa)
            P.label(dax, 0, 2.6, "orbital = probability cloud ✓", CYAN, 30, ca, glow_col=CYAN)
            P.label(dax, 0, -2.45, "Δx · Δp ≥ h/4π", GOLD, 32, ease(c.phase("orbital", 0.15, 0.35)) * A, glow_col=GOLD)

    if B > 0.01:
        dax = c.area(0.0, 0.0, 6.0, box=BOX)
        y0, k = 1.85, 3.75 / abs(E_BOHR_HE)
        dax.plot([-2.6, 2.6], [y0, y0], color=LTGREY, lw=2, alpha=B * 0.8, zorder=5)
        P.label(dax, 2.62, y0 + 0.3, "0 eV", LTGREY, 20, B, ha="right")
        ba = ease(c.phase("numbers", 0.12, 0.4))
        ra = ease(c.phase("numbers", 0.45, 0.7))
        yb = y0 + E_BOHR_HE * k * ba
        yr = y0 + E_REAL_HE * k * ra
        if ba > 0.01:
            bar(dax, -1.25, y0, yb, CYAN, B)
            P.label(dax, -1.25, y0 + 0.75, "Bohr\n(no repulsion)", CYAN, 24, B * ba)
            P.label(dax, -1.25, yb - 0.32, f"{E_BOHR_HE:.1f} eV", WHITE, 28, B * ba)
        if ra > 0.01:
            bar(dax, 1.05, y0, yr, GOLD, B)
            P.label(dax, 1.05, y0 + 0.55, "Experiment", GOLD, 24, B * ra)
            P.label(dax, 1.05, yr - 0.32, f"{E_REAL_HE:.1f} eV", WHITE, 28, B * ra)
        ga = ease(c.phase("numbers", 0.72, 0.9)) * B
        if ga > 0.01:
            yb_f, yr_f = y0 + E_BOHR_HE * k, y0 + E_REAL_HE * k
            dax.plot([-0.6, 2.2], [yb_f, yb_f], color=CYAN, lw=1.5, ls=(0, (4, 3)), alpha=ga, zorder=5)
            x = 2.05
            ln = dax.plot([x, x], [yb_f + 0.05, yr_f - 0.05], color=PINK, lw=4, alpha=ga, zorder=8)[0]
            P.glow(ln, PINK, widths=(12, 6), alpha=0.25)
            for yy in (yb_f + 0.05, yr_f - 0.05):
                dax.plot([x - 0.12, x + 0.12], [yy, yy], color=PINK, lw=4, alpha=ga, zorder=8)
            P.label(dax, 1.15, yb_f - 0.5, f"+{GAP:.1f} eV = repulsion", PINK, 26, ga, glow_col=PINK)

    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.0, "1 electron → Bohr ✓", GREEN, 40, D, glow_col=GREEN)
        P.label(dax, 0, -0.1, "many electrons", PINK, 40, ease(c.phase("math", 0.25, 0.5)), glow_col=PINK)
        P.label(dax, 0, -1.0, "→ repulsion → orbitals", CYAN, 36, ease(c.phase("math", 0.4, 0.65)), glow_col=CYAN)
    c.steps([("Bohr: only nucleus–electron attraction", 0.0, WHITE),
             ("Many e⁻ → repulsion → orbitals", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "बोर मॉडल हीलियम पर फ़ेल क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("बोर मॉडल हाइड्रोजन को पूरी तरह समझाता है। फिर सिर्फ़ दो इलेक्ट्रॉन वाले हीलियम पर फ़ेल क्यों?",
                    "बोर: हाइड्रोजन के लिए सही, पर हीलियम (सिर्फ़ 2 e⁻) पर फ़ेल। क्यों?"),
        "one":     ("बोर के परमाणु में एक ही बल है, नाभिक एक इलेक्ट्रॉन को अपनी ओर खींचता है।",
                    "बोर: एक इलेक्ट्रॉन, एक बल — नाभिक उसे निश्चित कक्षा में घुमाता है"),
        "works":   ("इसलिए यह हाइड्रोजन, एच ई प्लस और एल आई टू प्लस पर सही बैठता है।",
                    "एक-इलेक्ट्रॉन स्पीशीज़ पर सही: H, He⁺, Li²⁺"),
        "repel":   ("दूसरा इलेक्ट्रॉन आते ही प्रतिकर्षण आता है, जो हर पल बदलता है। बोर मॉडल इसे गिनता ही नहीं।",
                    "दूसरा e⁻ → e⁻–e⁻ प्रतिकर्षण, हर पल बदलता। बोर इसे नहीं गिनता"),
        "numbers": ("हीलियम के लिए बोर लगभग माइनस एक सौ नौ इलेक्ट्रॉन वोल्ट बताता है। प्रयोग में माइनस उन्यासी।",
                    f"He: बोर {E_BOHR_HE:.1f} eV, प्रयोग {E_REAL_HE:.1f} eV → ~{GAP:.0f} eV का अंतर!"),
        "orbital": ("निश्चित कक्षाएँ हाइज़ेनबर्ग का अनिश्चितता सिद्धांत तोड़ती हैं। इलेक्ट्रॉन कक्षकों में रहते हैं, यानी प्रायिकता के बादल।",
                    "निश्चित कक्षा हाइज़ेनबर्ग के विरुद्ध → इलेक्ट्रॉन कक्षकों (बादल) में"),
        "math":    ("एक इलेक्ट्रॉन हो तो बोर सही। कई इलेक्ट्रॉन हों तो कक्षक चाहिए।",
                    "बोर = सिर्फ़ 1 इलेक्ट्रॉन। कई इलेक्ट्रॉन → कक्षक"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""⚛️ JEE WHY? (हिंदी) — बोर मॉडल कई इलेक्ट्रॉन वाले परमाणुओं पर फ़ेल क्यों हुआ?

बोर मॉडल में सिर्फ़ एक बल: नाभिक का एक इलेक्ट्रॉन पर आकर्षण, निश्चित वृत्तीय कक्षा में।
✅ एक-इलेक्ट्रॉन स्पीशीज़ (H, He⁺, Li²⁺) पर सही: E = −13.6 Z²/n² eV

⚡ दूसरा इलेक्ट्रॉन → इलेक्ट्रॉन–इलेक्ट्रॉन प्रतिकर्षण, जो हर पल बदलता है। बोर मॉडल इसे नहीं गिनता।
📊 हीलियम: बोर (प्रतिकर्षण के बिना) → {E_BOHR_HE:.1f} eV · प्रयोग → {E_REAL_HE:.1f} eV (~{GAP:.0f} eV का अंतर!)

🌫️ निश्चित कक्षाएँ हाइज़ेनबर्ग के अनिश्चितता सिद्धांत के विरुद्ध → इलेक्ट्रॉन कक्षकों (प्रायिकता के बादल) में रहते हैं।
अन्य सीमाएँ: सूक्ष्म संरचना, ज़ीमान और स्टार्क प्रभाव।

परमाणु की संरचना — JEE Main / NEET रसायन। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #AtomicStructure #BohrModel #JEE2027""",
}
