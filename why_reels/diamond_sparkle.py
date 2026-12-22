"""WHY? — Why do diamonds sparkle so brilliantly?  (Class 12 Ray Optics — total internal reflection, sin C = 1/μ)"""
import numpy as np
from matplotlib.patches import Polygon, Arc, Circle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

TITLE = "Why do DIAMONDS sparkle so much?"
TAGS = "Class 12 Physics"
PLAN_RANK = 21

MU_D, MU_G = 2.42, 1.5                                  # refractive indices (NCERT Table: diamond 2.42, crown glass ≈ 1.5)
C_D = float(np.degrees(np.arcsin(1 / MU_D)))            # ≈ 24.4°
C_G = float(np.degrees(np.arcsin(1 / MU_G)))            # ≈ 41.8°
PAV = 40.75                                             # pavilion angle of an ideal brilliant cut (degrees)

# cross-section of a brilliant cut: girdle (±1, 0), table (±0.57, 0.32), culet (0, -h)
_H = float(np.tan(np.radians(PAV)))
SHAPE = np.array([(-1, 0), (-0.57, 0.32), (0.57, 0.32), (1, 0), (0, -_H)], float)
TOP = 0.32


def trace(x0, mu):
    """A vertical ray entering the table at x0: reflect while the angle of incidence exceeds C, refract out otherwise.
    Returns (points inside the stone, list of (kind, incidence°), exit direction)."""
    p, d = np.array([x0, TOP]), np.array([0.0, -1.0])
    pts, ev = [p], []
    for _ in range(6):
        best = None
        for i in range(len(SHAPE)):
            a, b = SHAPE[i], SHAPE[(i + 1) % len(SHAPE)]
            e = b - a
            try:
                t, s = np.linalg.solve(np.array([d, -e]).T, a - p)
            except np.linalg.LinAlgError:
                continue
            if t > 1e-6 and -1e-9 <= s <= 1 + 1e-9 and (best is None or t < best[0]):
                best = (t, e)
        t, e = best
        q = p + t * d
        n = np.array([e[1], -e[0]]) / np.linalg.norm(e)
        if np.dot(n, d) < 0:
            n = -n                                      # outward normal
        ci = float(np.dot(d, n))
        inc = float(np.degrees(np.arccos(ci)))
        pts.append(q)
        s = mu * np.sin(np.radians(inc))
        if s < 1:
            r = np.arcsin(s)
            tg = d - ci * n
            tg /= np.linalg.norm(tg)
            ev.append(("out", inc))
            return pts, ev, np.cos(r) * n + np.sin(r) * tg
        ev.append(("tir", inc))
        d = d - 2 * ci * n
        p = q
    return pts, ev, None


X0 = -0.40
D_PTS, D_EV, D_OUT = trace(X0, MU_D)        # diamond: TIR, TIR, out through the crown
G_PTS, G_EV, G_OUT = trace(X0, MU_G)        # glass: leaks out of the first bottom face
assert [k for k, _ in D_EV] == ["tir", "tir", "out"] and G_EV[0][0] == "out"
assert C_D < PAV < C_G
INC1 = D_EV[0][1]                            # 40.75°

BEATS = [
    ("hook",     "Why does a diamond sparkle more than glass? One picture explains it.",
                 "Why does a diamond sparkle more than glass? One picture explains it.", 3.6),
    ("enter",    "A cut diamond, from the side. Light enters through the top.",
                 "A cut diamond, seen from the side. Light enters through the top.", 3.6),
    ("hit",      "It hits the bottom face at about forty one degrees.",
                 "It hits the bottom face at ≈ 41° to the normal.", 3.4),
    ("critical", "Diamond's refractive index is huge, so its critical angle is just twenty four degrees.",
                 "Diamond: μ = 2.42 → critical angle C = 24.4° only!", 5.0),
    ("tir",      "Forty one beats twenty four. The light can't escape. It reflects again and again.",
                 "41° > 24.4° → light can't escape. TOTAL internal reflection, again and again.", 5.0),
    ("out",      "Then it flashes out of the top, into your eyes.",
                 "Then it flashes OUT of the top, into your eyes.", 3.4),
    ("glass",    "In glass, the critical angle is almost forty two. So light leaks out the bottom.",
                 "Same cut in GLASS: C = 41.8° > 41° → light LEAKS out the bottom. Dull.", 5.0),
    ("math",     "Sine C equals one by mu. Bigger mu, smaller critical angle, more sparkle.",
                 "sin C = 1/μ: bigger μ → smaller C → more TIR → more sparkle.", 5.0),
    ("end",      "Follow C B S E Mock for more why videos.",
                 "Follow @cbsemock for more WHY? videos.", 3.0),
]

CAPTION = f"""💎 WHY? — Why do diamonds sparkle so brilliantly?

Diamond's refractive index μ = 2.42 → critical angle C = {C_D:.1f}° (glass: {C_G:.1f}°)
Light entering the top hits the bottom faces at ≈ 41°
41° > {C_D:.1f}° → TOTAL internal reflection, again and again 🔁
…then it flashes back out of the top, into your eyes ✨

Same cut in glass? 41° < {C_G:.1f}° → light leaks out the bottom. Dull.
sin C = 1/μ → bigger μ, smaller C, more sparkle 💎

Ray Optics (Total Internal Reflection) — Class 12 Physics. 📗

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #TotalInternalReflection #CriticalAngle #RayOptics #Class12Physics #CBSE #BoardExam2027"""


STEP = "bigger μ → smaller C → more sparkle"

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
HI_LABELS = {
    f"DIAMOND  μ = {MU_D}": f"हीरा  μ = {MU_D}", f"GLASS  μ = {MU_G}": f"काँच  μ = {MU_G}",
    "normal": "अभिलंब", "(diamond)": "(हीरा)", "light comes\nBACK OUT": "प्रकाश\nबाहर निकला",
    "leaks\nout": "बाहर\nनिकला", f"diamond  μ = {MU_D}  →  C = {C_D:.1f}°": f"हीरा  μ = {MU_D}  →  C = {C_D:.1f}°",
    f"glass  μ = {MU_G}  →  C = {C_G:.1f}°": f"काँच  μ = {MU_G}  →  C = {C_G:.1f}°",
    STEP: "μ बड़ा → C छोटा → ज़्यादा चमक",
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


def poly_upto(pts, f):
    """Points of the polyline pts up to fraction f of its length."""
    pts = [np.asarray(p) for p in pts]
    seg = [np.linalg.norm(pts[i + 1] - pts[i]) for i in range(len(pts) - 1)]
    L, out, acc = sum(seg) * f, [pts[0]], 0.0
    for i, s in enumerate(seg):
        if acc + s <= L:
            out.append(pts[i + 1]); acc += s
        else:
            out.append(pts[i] + (pts[i + 1] - pts[i]) * (L - acc) / max(s, 1e-9))
            break
    return np.array(out)


def arrow(dax, p, d, col, a, z=9):
    d = np.asarray(d) / np.linalg.norm(d)
    dax.annotate("", xy=(p[0] + 0.12 * d[0], p[1] + 0.12 * d[1]), xytext=(p[0], p[1]),
                 arrowprops=dict(arrowstyle="-|>", color=col, lw=4, alpha=a, mutation_scale=26), zorder=z)


def sparkle(dax, x, y, s, a):
    for ang in range(0, 180, 45):
        r = np.radians(ang)
        k = 1.0 if ang % 90 == 0 else 0.55
        dax.plot([x - s * k * np.cos(r), x + s * k * np.cos(r)], [y - s * k * np.sin(r), y + s * k * np.sin(r)],
                 color=WHITE, lw=3, alpha=a, zorder=10, solid_capstyle="round")
    dax.add_patch(Circle((x, y), s * 0.18, color=WHITE, alpha=a, zorder=10))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    ma = ease(c.phase("math", 0.0, 0.3))
    dax = c.area(0.0, -0.22, 2.95)
    a0 = ease(c.phase("hook", 0.05, 0.4)) * (1 - ma)
    gl = ease(c.phase("glass", 0.0, 0.2))            # 0 = diamond, 1 = glass
    if a0 > 0.01:
        fill = "#5fd6ff" if gl < 0.5 else "#9fb3a8"
        dax.add_patch(Polygon(SHAPE, closed=True, facecolor=fill, edgecolor=WHITE, lw=3, alpha=0.22 * a0, zorder=2))
        dax.add_patch(Polygon(SHAPE, closed=True, facecolor="none", edgecolor=CYAN if gl < 0.5 else LTGREY, lw=3.5,
                              alpha=a0, zorder=3))
        for v in (SHAPE[1], SHAPE[2]):               # faint facet lines
            dax.plot([v[0], SHAPE[4][0]], [v[1], SHAPE[4][1]], color=WHITE, lw=1.2, alpha=0.25 * a0, zorder=2)
        dax.plot([-1, 1], [0, 0], color=WHITE, lw=1.2, alpha=0.25 * a0, zorder=2)
        name = (f"DIAMOND  μ = {MU_D}", CYAN) if gl < 0.5 else (f"GLASS  μ = {MU_G}", LTGREY)
        outline(dax.text(0, -1.25, L(name[0]), ha="center", fontsize=26, color=name[1], fontweight="bold",
                         alpha=a0, zorder=9))
        if c.at("hook") and not c.at("hit"):         # sparkles on the stone in the hook
            for (x, y, k) in [(-0.45, 0.42, 0.0), (0.62, 0.15, 0.33), (0.1, -0.45, 0.66)]:
                tw = 0.5 + 0.5 * np.sin(2 * np.pi * (c.t * 0.9 + k))
                sparkle(dax, x, y, 0.13, a0 * tw * (1 - ease(c.phase("enter", 0.0, 0.3))))

    if a0 > 0.01 and not c.at("glass"):
        d = a0
        p0 = D_PTS[0]
        # incoming ray from above
        en = ease(c.phase("enter", 0.25, 0.75))
        if en > 0:
            top = np.array([X0, 0.78])
            q = poly_upto([top, p0, D_PTS[1]], en)
            dax.plot(q[:, 0], q[:, 1], color=GOLD, lw=4, alpha=d, zorder=7, solid_capstyle="round")
            arrow(dax, (X0, 0.62), (0, -1), GOLD, d)
        # angle at the first bottom face
        ha = ease(c.phase("hit", 0.1, 0.5)) * (1 - ease(c.phase("out", 0.0, 0.3)))
        p1 = D_PTS[1]
        if ha > 0:
            nin = np.array([np.sin(np.radians(PAV)), np.cos(np.radians(PAV))])   # inward normal at the left face
            dax.plot([p1[0] - 0.42 * nin[0], p1[0] + 0.62 * nin[0]], [p1[1] - 0.42 * nin[1], p1[1] + 0.62 * nin[1]],
                     color=WHITE, lw=2, ls=(0, (4, 3)), alpha=ha * d, zorder=6)
            dax.add_patch(Arc(p1, 0.55, 0.55, theta1=90 - PAV, theta2=90, color=GOLD, lw=3, alpha=ha * d, zorder=8))
            mid = np.radians(90 - PAV / 2)
            outline(dax.text(p1[0] + 0.48 * np.cos(mid), p1[1] + 0.48 * np.sin(mid), f"{INC1:.1f}°", ha="left", va="bottom", fontsize=22, color=GOLD,
                             fontweight="bold", alpha=ha * d, zorder=9))
            outline(dax.text(p1[0] - 0.42 * nin[0] - 0.05, p1[1] - 0.42 * nin[1], L("normal"), ha="right",
                             fontsize=18, color=LTGREY, fontweight="bold", alpha=ha * d, zorder=9))
        ca = ease(c.phase("critical", 0.2, 0.5)) * (1 - ease(c.phase("out", 0.0, 0.3)))
        if ca > 0:
            outline(dax.text(1.05, 0.58, f"C = {C_D:.1f}°", ha="center", fontsize=30, color=PINK, fontweight="bold",
                             alpha=ca * d, zorder=9))
            outline(dax.text(1.05, 0.42, L("(diamond)"), ha="center", fontsize=19, color=PINK, fontweight="bold",
                             alpha=ca * d, zorder=9))
        # bounces inside
        ta = ease(c.phase("tir", 0.15, 0.9))
        if ta > 0:
            q = poly_upto(D_PTS[1:], ta)
            dax.plot(q[:, 0], q[:, 1], color=GOLD, lw=4, alpha=d, zorder=7, solid_capstyle="round")
            for i in (1, 2):
                if ta * (len(D_PTS) - 2) > i - 0.05:
                    dax.add_patch(Circle(D_PTS[i], 0.045, color=GREEN, alpha=d, zorder=9))
            outline(dax.text(1.05, -0.62, f"{INC1:.0f}° > {C_D:.1f}°", ha="center", fontsize=24, color=GREEN,
                             fontweight="bold", alpha=d * ease(c.phase("tir", 0.0, 0.25)) * (1 - ease(c.phase("out", 0, 0.3))),
                             zorder=9))
            outline(dax.text(-1.05, 0.55, "TIR!", ha="center", fontsize=30, color=GREEN, fontweight="bold",
                             alpha=d * ease(c.phase("tir", 0.35, 0.6)), zorder=9))
        # exit through the crown
        oa = ease(c.phase("out", 0.05, 0.6))
        if oa > 0:
            pe_ = D_PTS[-1]
            end = pe_ + D_OUT * 0.5 * oa
            dax.plot([pe_[0], end[0]], [pe_[1], end[1]], color=GOLD, lw=5, alpha=d, zorder=7, solid_capstyle="round")
            if oa > 0.6:
                arrow(dax, pe_ + D_OUT * 0.22, D_OUT, GOLD, d)
            sp = ease(c.phase("out", 0.4, 0.8))
            tw = 0.75 + 0.25 * np.sin(2 * np.pi * c.t * 1.5)
            sparkle(dax, end[0], end[1], 0.2 * back_out(sp), d * sp * tw)
            outline(dax.text(-1.05, -0.62, L("light comes\nBACK OUT"), ha="center", va="center", fontsize=22, color=GOLD,
                             fontweight="bold", alpha=d * sp, zorder=9))

    if a0 > 0.01 and c.at("glass"):
        d = a0 * gl
        g = ease(c.phase("glass", 0.15, 0.55))
        top = np.array([X0, 0.78])
        q = poly_upto([top, G_PTS[0], G_PTS[1]], g)
        dax.plot(q[:, 0], q[:, 1], color=GOLD, lw=4, alpha=d, zorder=7, solid_capstyle="round")
        arrow(dax, (X0, 0.62), (0, -1), GOLD, d)
        la = ease(c.phase("glass", 0.5, 0.8))
        if la > 0:
            p1 = G_PTS[1]
            end = p1 + G_OUT * 0.6 * la
            dax.plot([p1[0], end[0]], [p1[1], end[1]], color=PINK, lw=5, alpha=d, zorder=7, solid_capstyle="round")
            if la > 0.5:
                arrow(dax, p1 + G_OUT * 0.3, G_OUT, PINK, d)
            outline(dax.text(-1.0, -0.75, L("leaks\nout"), ha="center", va="center", fontsize=24, color=PINK,
                             fontweight="bold", alpha=d * la, zorder=9))
        outline(dax.text(1.05, 0.58, f"C = {C_G:.1f}°", ha="center", fontsize=30, color=PINK, fontweight="bold",
                         alpha=d * ease(c.phase("glass", 0.2, 0.45)), zorder=9))
        outline(dax.text(1.05, -0.62, f"{INC1:.0f}° < {C_G:.1f}°", ha="center", fontsize=24, color=PINK,
                         fontweight="bold", alpha=d * ease(c.phase("glass", 0.35, 0.6)), zorder=9))

    if ma > 0.01:
        outline(dax.text(0, 0.42, r"$\sin C = \dfrac{1}{\mu}$", ha="center", va="center", fontsize=54, color=GOLD,
                         alpha=ma, zorder=8))
        r1 = ease(c.phase("math", 0.25, 0.5))
        r2 = ease(c.phase("math", 0.4, 0.65))
        outline(dax.text(0, -0.2, L(f"diamond  μ = {MU_D}  →  C = {C_D:.1f}°"), ha="center", fontsize=27, color=CYAN,
                         fontweight="bold", alpha=r1, zorder=8))
        outline(dax.text(0, -0.62, L(f"glass  μ = {MU_G}  →  C = {C_G:.1f}°"), ha="center", fontsize=27, color=LTGREY,
                         fontweight="bold", alpha=r2, zorder=8))
    c.steps([(L(STEP), 0.55, GOLD)], ys=(0.335,))


# ── Hindi version (posted in the 8 PM slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "हीरा इतना क्यों चमकता है?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":     ("हीरा काँच से कहीं ज़्यादा क्यों चमकता है? एक तस्वीर से समझिए।",
                     "हीरा काँच से कहीं ज़्यादा क्यों चमकता है? एक तस्वीर से समझिए।"),
        "enter":    ("यह तराशा हुआ हीरा है, बगल से। प्रकाश ऊपर की सतह से अंदर जाता है।",
                     "तराशा हुआ हीरा, बगल से। प्रकाश ऊपर की सपाट सतह से अंदर जाता है।"),
        "hit":      ("यह नीचे की सतह से, अभिलंब से लगभग इकतालीस डिग्री पर टकराता है।",
                     "नीचे की सतह पर आपतन कोण ≈ 41° (अभिलंब से)"),
        "critical": ("हीरे का अपवर्तनांक बहुत बड़ा है, इसलिए इसका क्रांतिक कोण सिर्फ़ चौबीस डिग्री है।",
                     "हीरा: μ = 2.42 → क्रांतिक कोण C = 24.4° सिर्फ़!"),
        "tir":      ("इकतालीस, चौबीस से बड़ा है। प्रकाश बाहर नहीं निकल पाता, बार बार परावर्तित होता है।",
                     "41° > 24.4° → प्रकाश बाहर नहीं निकलता। बार-बार पूर्ण आंतरिक परावर्तन!"),
        "out":      ("फिर यह ऊपर से चमकता हुआ निकलता है, सीधे आपकी आँखों में।",
                     "फिर प्रकाश ऊपर से चमककर निकलता है, सीधे आपकी आँखों में।"),
        "glass":    ("काँच का क्रांतिक कोण लगभग बयालीस डिग्री है। इसलिए प्रकाश नीचे से निकल जाता है।",
                     "यही कटाई काँच में: C = 41.8° > 41° → प्रकाश नीचे से निकल जाता है।"),
        "math":     ("साइन सी बराबर एक बटा म्यू। म्यू बड़ा, तो क्रांतिक कोण छोटा, और चमक ज़्यादा।",
                     "sin C = 1/μ: μ बड़ा → C छोटा → ज़्यादा TIR → ज़्यादा चमक"),
        "end":      ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""💎 WHY? (हिंदी) — हीरा इतना ज़्यादा क्यों चमकता है?

हीरे का अपवर्तनांक μ = 2.42 → क्रांतिक कोण C = {C_D:.1f}° (काँच: {C_G:.1f}°)
ऊपर से गया प्रकाश नीचे की सतहों पर ≈ 41° पर टकराता है
41° > {C_D:.1f}° → बार-बार पूर्ण आंतरिक परावर्तन 🔁
…फिर प्रकाश ऊपर से चमककर बाहर, सीधे आपकी आँखों में ✨

यही कटाई काँच में? 41° < {C_G:.1f}° → प्रकाश नीचे से निकल जाता है, चमक कम।
sin C = 1/μ → μ बड़ा, C छोटा, चमक ज़्यादा 💎

किरण प्रकाशिकी (पूर्ण आंतरिक परावर्तन) — कक्षा 12 भौतिकी। 📗

💾 सेव करें · 📤 अपने दोस्तों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #TotalInternalReflection #RayOptics #Class12Physics #CriticalAngle #BoardExam2027""",
}
