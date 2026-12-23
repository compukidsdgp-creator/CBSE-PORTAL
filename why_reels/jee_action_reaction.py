"""JEE WHY? — Why don't action and reaction cancel each other?  (Laws of Motion · Newton's third law)

Two skaters on ice push each other: the pair is equal and opposite but acts on DIFFERENT bodies, so each body
accelerates (F = 120 N → a = 2 and 3 m/s²). Trap beat: a book's weight and normal force do cancel — both act on the
book, and they are not a third-law pair. System view: the pair is internal, momentum stays zero, CM stays put.
"""
import math

import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 138
TITLE = "Why don't action and reaction CANCEL?"
TAGS = "JEE Physics · Laws of Motion"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                 "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",    "Action and reaction are equal and opposite. So why don't they cancel out?",
                "Action = reaction, opposite directions… so why don't they CANCEL?", 4.4),
    ("push",    "Skater A pushes skater B. At the same instant, B pushes A back, equally hard.",
                "A pushes B → B pushes A back with an EQUAL, opposite force", 4.6),
    ("bodies",  "Now look where they act. One force is on B, the other is on A.",
                "F(on B, by A) acts on B · F(on A, by B) acts on A → DIFFERENT bodies", 4.4),
    ("accel",   "Each skater feels just one force, so each one accelerates. They glide apart.",
                "F = 120 N each:  a(A) = 120/60 = 2 m/s²,  a(B) = 120/40 = 3 m/s²", 5.2),
    ("book",    "Careful! A book's weight and the table's push do cancel. Both act on the book.",
                "Book: W and N both act on the BOOK → they cancel (not a pair!)", 5.4),
    ("system",  "As one system, the pair is internal, so the centre of mass stays put.",
                "Both skaters = one system → the pair is INTERNAL → momentum stays 0", 5.4),
    ("math",    "Forces cancel only on the same body. Action and reaction never are.",
                "Add forces on ONE body. Action–reaction act on TWO bodies.", 4.4),
    ("end",     "Follow C B S E Mock for more J E E why videos.",
                "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
END_Y = 0.229                                    # below the steps, clear of the ice
CAPTION = """⛸️ JEE WHY? — Action and reaction are equal and opposite… so why don't they CANCEL?

🤝 Skater A pushes skater B → B pushes A back with an equal, opposite force (Newton's 3rd law)

🎯 But one force acts on B, the other on A — DIFFERENT bodies.
Forces cancel only when they act on the SAME body.

📐 F = 120 N on each:  a(A) = 120/60 = 2 m/s²,  a(B) = 120/40 = 3 m/s² → they glide apart

⚠️ Trap: a book's weight W and the table's normal force N cancel — both act on the BOOK, so they are NOT a 3rd-law pair.
🔁 Both skaters as one system: the pair is internal → total momentum stays 0 (60 × 1 = 40 × 1.5).

Laws of Motion — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #LawsOfMotion #NewtonsThirdLaw #Physics #JEE2027"""

A_COL, B_COL, ICE = CYAN, PINK, "#9fd8ff"
F_N, M_A, M_B = 120.0, 60.0, 40.0
ACC_A, ACC_B = F_N / M_A, F_N / M_B            # 2.0 and 3.0 m/s²
T_PUSH = 0.5                                     # s of contact
V_A, V_B = ACC_A * T_PUSH, ACC_B * T_PUSH        # 1.0 and 1.5 m/s → momentum 60 = 60
X_A0, X_B0, YF = -0.62, 0.62, -0.95              # start positions, ice level
K = 0.16                                         # drawing units per (m/s² · unit time)
BOX = [0.0, 0.375, 1.0, 0.455]                   # taller drawing area (steps sit below 0.375)
BANNER = -1.6                                    # rule banners go under the ice
CM0 = (M_A * X_A0 + M_B * X_B0) / (M_A + M_B)
assert abs(M_A * V_A - M_B * V_B) < 1e-9


def motion(p):
    """Displacement factor: accelerate while in contact (p < 0.35), then glide at constant speed."""
    pc = 0.35
    return p * p / (2 * pc) if p < pc else pc / 2 + (p - pc)


def thick(dax, xs, ys, w_units, col, a, ppu, z):
    ln = dax.plot(xs, ys, color=col, lw=max(1, w_units * ppu), alpha=a, solid_capstyle="round", zorder=z)[0]
    return ln


def skater(dax, x, s, col, a, face, hand_x, ppu, t, z=8, lean=0.0):
    """Stylised skater on the ice at x, size s, facing +1 (right) / -1 (left); arms reach to hand_x."""
    if a <= 0.01:
        return
    y0 = YF
    hip = (x - face * lean * 0.1 * s, y0 + 0.95 * s)
    sh = (x + face * (0.06 + lean * 0.12) * s, y0 + 1.62 * s)
    # shadow + reflection glow on the ice
    P.shadow(dax, x, y0 - 0.02, 0.95 * s, 0.14 * s, alpha=0.6 * a, zorder=3)
    # skates
    for dx in (-0.13, 0.13):
        fx = x + dx * s
        thick(dax, [fx - 0.13 * s, fx + 0.15 * s], [y0 + 0.02, y0 + 0.02], 0.025, "#e8eef8", a, ppu, z)
        thick(dax, [fx, fx], [y0 + 0.03, y0 + 0.13 * s], 0.07 * s, "#2b3a55", a, ppu, z)
    # legs
    for dx in (-0.13, 0.13):
        thick(dax, [x + dx * s, hip[0] + dx * 0.4 * s], [y0 + 0.13 * s, hip[1]], 0.13 * s, "#24324f", a, ppu, z)
    # torso
    tor = thick(dax, [hip[0], sh[0]], [hip[1] + 0.05 * s, sh[1] - 0.05 * s], 0.34 * s, col, a, ppu, z + 0.5)
    P.glow(tor, col, widths=(16, 8), alpha=0.18 * a)
    # arms to the hands
    hy = y0 + 1.42 * s
    reach = abs(hand_x - sh[0])
    elbow = ((sh[0] + hand_x) / 2, (sh[1] + hy) / 2 - max(0.0, 0.62 * s - reach) * 0.5)
    thick(dax, [sh[0], elbow[0], hand_x], [sh[1] - 0.04 * s, elbow[1], hy], 0.1 * s, col, a, ppu, z + 0.6)
    dax.add_patch(Ellipse((hand_x, hy), 0.13 * s, 0.13 * s, color="#ffd9b8", alpha=a, lw=0, zorder=z + 0.7))
    # head (lit sphere)
    P.sphere(dax, sh[0] + face * 0.03 * s, sh[1] + 0.3 * s, 0.2 * s, "#ffcfa3", alpha=a, zorder=z + 1)
    dax.add_patch(Ellipse((sh[0] - face * 0.02 * s, sh[1] + 0.42 * s), 0.4 * s, 0.17 * s, color="#2a1a12", alpha=a,
                          lw=0, zorder=z + 1.1))


def arrow(dax, x0, y0, x1, y1, col, a, lw=6, z=14, ms=30):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.04:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.6,head_width=0.38", mutation_scale=ms,
                         color=col, lw=lw, alpha=min(1, a), zorder=z, shrinkA=0, shrinkB=0)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(16, 9), alpha=0.28)


def ice(dax, a, cx, w):
    """Perspective ice sheet with a soft sheen."""
    if a <= 0.01:
        return
    top, bot = YF + 0.35, YF - 0.55
    poly = Polygon([[cx - w * 0.42, top], [cx + w * 0.42, top], [cx + w * 0.6, bot], [cx - w * 0.6, bot]],
                   closed=True, facecolor="#1b3d63", edgecolor=ICE, lw=2, alpha=0.75 * a, zorder=2)
    dax.add_patch(poly)
    P.glow(poly, ICE, widths=(14, 7), alpha=0.15 * a)
    for k, yy in enumerate(np.linspace(bot + 0.12, top - 0.08, 4)):
        f = (yy - bot) / (top - bot)
        hw = w * lerp(0.6, 0.42, f) * 0.85
        dax.plot([cx - hw, cx + hw], [yy, yy], color="white", lw=1.2, alpha=0.08 * a, zorder=2.2)
    dax.add_patch(Ellipse((cx - 0.6, YF - 0.1), 1.8, 0.22, color="white", alpha=0.06 * a, lw=0, zorder=2.3))


def book_scene(dax, a, c, ppu):
    yt = -0.45                                    # table top
    P.shadow(dax, 0, -1.5, 3.4, 0.3, alpha=0.5 * a)
    top = FancyBboxPatch((-1.7, yt - 0.18), 3.4, 0.18, boxstyle="round,pad=0,rounding_size=0.04",
                         facecolor="#8a5a3c", edgecolor="#d9a47a", lw=2, alpha=a, zorder=5)
    dax.add_patch(top)
    for lx in (-1.45, 1.45):
        dax.add_patch(FancyBboxPatch((lx - 0.08, -1.5), 0.16, yt - 0.18 + 1.5, boxstyle="round,pad=0,rounding_size=0.03",
                                     facecolor="#6b4630", edgecolor="none", alpha=a, zorder=4))
    bk = FancyBboxPatch((-0.6, yt), 1.2, 0.36, boxstyle="round,pad=0,rounding_size=0.05",
                        facecolor="#3d5afe", edgecolor="#b3c1ff", lw=2.5, alpha=a, zorder=7)
    dax.add_patch(bk)
    P.glow(bk, "#7b8cff", widths=(16, 8), alpha=0.2 * a)
    dax.add_patch(FancyBboxPatch((-0.56, yt + 0.05), 1.12, 0.07, boxstyle="round,pad=0,rounding_size=0.02",
                                 facecolor="#f2f5fb", edgecolor="none", alpha=0.85 * a, zorder=7.2))
    wa = ease(c.phase("book", 0.08, 0.3)) * a
    na = ease(c.phase("book", 0.22, 0.44)) * a
    ca = ease(c.phase("book", 0.5, 0.72)) * a
    arrow(dax, 0.25, yt + 0.18, 0.25, yt - 0.85, PINK, wa)
    P.label(dax, 0.6, yt - 0.55, "W", PINK, 30, wa)
    P.label(dax, 1.0, yt - 0.85, "Earth pulls book", PINK, 20, wa)
    arrow(dax, -0.25, yt + 0.18, -0.25, yt + 1.2, GREEN, na)
    P.label(dax, -0.6, yt + 0.95, "N", GREEN, 30, na)
    P.label(dax, -1.05, yt + 1.4, "table pushes book", GREEN, 20, na)
    P.label(dax, 0, 1.55, "both act on the BOOK → cancel", GOLD, 26, ca, glow_col=GOLD)
    P.label(dax, 0, BANNER, "W and N are NOT a 3rd-law pair", WHITE, 22, ease(c.phase("book", 0.7, 0.9)) * a)


def draw(c):
    t = c.t
    # slow camera: drift in during the push, back out as the skaters glide apart
    zin = ease(c.phase("push", 0.0, 1.0)) * (1 - ease(c.phase("accel", 0.0, 0.8)))
    width = lerp(4.5, 4.2, zin)
    cx = lerp(0.0, 0.1, ease(c.phase("accel", 0.0, 1.0)))
    dax = c.area(cx, 0.0, width, box=BOX)
    ppu = 1080 / width * 0.72                       # points per drawing unit

    A = ease(c.phase("hook", 0.0, 0.25)) * (1 - ease(c.phase("book", 0.0, 0.15)))
    A += ease(c.phase("system", 0.0, 0.2))           # skaters come back for the system view
    A = min(1.0, A)
    Bk = ease(c.phase("book", 0.08, 0.25)) * (1 - ease(c.phase("system", 0.0, 0.15)))

    if A > 0.01:
        ice(dax, A, 0.0, 6.0)
        p = c.phase("accel", 0.0, 1.0)
        s = motion(p)
        contact = p < 0.35
        xa = X_A0 - ACC_A * K * s
        xb = X_B0 + ACC_B * K * s
        sa, sb = 1.0, 0.86
        if contact:
            ha = hb = (xa + 0.55 * sa + xb - 0.55 * sb) / 2
        else:
            ha, hb = xa + 0.62 * sa, xb - 0.62 * sb
        lean = 0.6 * (1 - ease(c.phase("accel", 0.3, 0.6))) * ease(c.phase("push", 0.0, 0.3))
        skater(dax, xa, sa, A_COL, A, +1, ha, ppu, t, lean=lean)
        skater(dax, xb, sb, B_COL, A, -1, hb, ppu, t, lean=lean)
        la = A * ease(c.phase("hook", 0.1, 0.4))
        P.label(dax, xa, YF - 0.33, "A · 60 kg", A_COL, 22, la)
        P.label(dax, xb, YF - 0.33, "B · 40 kg", B_COL, 22, la)

        fy = YF + 1.42 * 0.93
        # hook: two equal, opposite arrows meeting at the hands — "they cancel?"
        hk = ease(c.phase("hook", 0.25, 0.5)) * (1 - ease(c.phase("push", 0.0, 0.25))) * A
        if hk > 0.01:
            arrow(dax, ha, 1.32, ha + 0.8, 1.32, GOLD, hk)
            arrow(dax, ha, 1.32, ha - 0.8, 1.32, GOLD, hk)
            P.label(dax, ha, BANNER, "equal + opposite  →  0 ?", GOLD, 28, ease(c.phase("hook", 0.5, 0.75)) * hk,
                    glow_col=GOLD)
        # push → bodies → accel: each force drawn ON the body it acts on
        fa = ease(c.phase("push", 0.15, 0.4)) * (1 - ease(c.phase("accel", 0.3, 0.45))) * A
        if fa > 0.01:
            bxy, axy = (xb + 0.05, YF + 1.25 * sb), (xa - 0.05, YF + 1.25 * sa)
            arrow(dax, bxy[0] - 0.35, bxy[1], bxy[0] + 0.75, bxy[1], WHITE, fa, z=15)
            arrow(dax, axy[0] + 0.35, axy[1], axy[0] - 0.75, axy[1], WHITE, fa, z=15)
            fl = ease(c.phase("push", 0.35, 0.6)) * fa * (1 - ease(c.phase("accel", 0.0, 0.15)))
            P.label(dax, xb + 0.55, YF + 2.12, "F on B", B_COL, 26, fl, glow_col=B_COL)
            P.label(dax, xa - 0.55, YF + 2.38, "F on A", A_COL, 26, fl, glow_col=A_COL)
            P.label(dax, xb + 0.55, YF + 1.85, "(by A)", LTGREY, 20, fl)
            P.label(dax, xa - 0.55, YF + 2.11, "(by B)", LTGREY, 20, fl)
            if c.at("push") and not c.at("bodies"):
                fl2 = ease(c.phase("push", 0.55, 0.8)) * fa
                P.label(dax, cx, BANNER, "equal size,  opposite direction", WHITE, 24, fl2)
        # bodies: a dashed glowing ring around each skater — separate free-body diagrams
        ra = ease(c.phase("bodies", 0.1, 0.35)) * (1 - ease(c.phase("accel", 0.2, 0.4))) * A
        ra = max(ra, ease(c.phase("math", 0.1, 0.35)) * A)
        if ra > 0.01:
            for x, sz, col in ((xa, sa, A_COL), (xb, sb, B_COL)):
                e = Ellipse((x, YF + 1.0 * sz), 1.25 * sz, 2.55 * sz, fill=False, edgecolor=col, lw=3, ls=(0, (5, 4)),
                            alpha=ra, zorder=13)
                dax.add_patch(e)
                P.glow(e, col, widths=(14, 7), alpha=0.2)
            if not c.at("math"):
                P.label(dax, cx, BANNER, "DIFFERENT bodies", GOLD, 32, ease(c.phase("bodies", 0.4, 0.65)) * A, glow_col=GOLD)
            else:
                P.label(dax, cx, 1.55, "cancel only on the SAME body", GOLD, 28, ra, glow_col=GOLD)
        # accel: acceleration arrows 2 : 3 while in contact, then they glide apart
        aa = ease(c.phase("accel", 0.05, 0.25)) * (1 - ease(c.phase("book", 0.0, 0.1))) * A
        if aa > 0.01 and not c.at("book"):
            y = YF + 0.5
            arrow(dax, xa - 0.35, y + 1.55, xa - 0.35 - 0.25 * ACC_A, y + 1.55, GREEN, aa, z=15)
            arrow(dax, xb + 0.35, y + 1.55, xb + 0.35 + 0.25 * ACC_B, y + 1.55, GREEN, aa, z=15)
            al = aa * ease(c.phase("accel", 0.18, 0.35))
            P.label(dax, xa - 0.35 - 0.125 * ACC_A, y + 1.95, f"a = {ACC_A:.0f} m/s²", GREEN, 24, al)
            P.label(dax, xb + 0.35 + 0.125 * ACC_B, y + 1.95, f"a = {ACC_B:.0f} m/s²", GREEN, 24, al)
        # system: one dashed box around both, the centre of mass never moves
        sy = ease(c.phase("system", 0.15, 0.4)) * (1 - ease(c.phase("math", 0.0, 0.2)))
        if sy > 0.01:
            bx = FancyBboxPatch((xa - 0.7, YF - 0.5), (xb + 0.6) - (xa - 0.7), 2.45, boxstyle="round,pad=0,rounding_size=0.2",
                                fill=False, edgecolor=GOLD, lw=3, ls=(0, (6, 4)), alpha=sy, zorder=13)
            dax.add_patch(bx)
            P.glow(bx, GOLD, widths=(14, 7), alpha=0.18)
            P.label(dax, cx, 1.55, "one system → pair is INTERNAL", GOLD, 26, sy, glow_col=GOLD)
            cm = ease(c.phase("system", 0.4, 0.6))
            dax.add_patch(Polygon([[CM0, YF + 0.16], [CM0 + 0.1, YF], [CM0, YF - 0.16], [CM0 - 0.1, YF]],
                                  closed=True, color=GOLD, alpha=cm, zorder=14))
            P.label(dax, CM0 + 0.12, YF + 0.42, "CM stays put", GOLD, 20, cm)
            va = ease(c.phase("system", 0.6, 0.8))
            pv = va * (1 - ease(c.phase("math", 0.0, 0.2)))
            arrow(dax, xa - 0.3, YF + 0.55, xa - 0.3 - 0.45 * V_A, YF + 0.55, A_COL, va, z=15)
            arrow(dax, xb + 0.3, YF + 0.55, xb + 0.3 + 0.45 * V_B, YF + 0.55, B_COL, va, z=15)
            P.label(dax, cx, BANNER, f"p:  60 × {V_A:g}  =  40 × {V_B:g}", WHITE, 24, pv)

    if Bk > 0.01:
        book_scene(dax, Bk, c, ppu)

    c.steps([("F(A on B) = − F(B on A)", 0.0, WHITE),
             ("they act on DIFFERENT bodies", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "बराबर-उलटे बल रद्द क्यों नहीं?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":    ("क्रिया और प्रतिक्रिया बराबर और विपरीत होती हैं। तो ये एक दूसरे को रद्द क्यों नहीं करतीं?",
                    "क्रिया = प्रतिक्रिया, दिशा उलटी… फिर ये रद्द क्यों नहीं होतीं?"),
        "push":    ("स्केटर ए, बी को धकेलता है। उसी पल बी भी ए को उतने ही ज़ोर से धकेलता है।",
                    "A ने B को धकेला → B ने A को बराबर, उलटा बल लगाया"),
        "bodies":  ("अब देखो बल कहाँ लगे हैं। एक बल बी पर है, दूसरा ए पर।",
                    "एक बल B पर, दूसरा A पर → अलग-अलग पिंड"),
        "accel":   ("हर स्केटर पर सिर्फ़ एक बल है, इसलिए दोनों त्वरित होते हैं और दूर फिसल जाते हैं।",
                    "F = 120 N: a(A) = 120/60 = 2 m/s², a(B) = 120/40 = 3 m/s²"),
        "book":    ("सावधान! किताब का भार और मेज़ का धक्का रद्द होते हैं, क्योंकि दोनों किताब पर लगते हैं।",
                    "किताब: भार W और अभिलंब बल N दोनों किताब पर → रद्द (ये जोड़ा नहीं!)"),
        "system":  ("दोनों स्केटरों को एक निकाय मानो। ये जोड़ा आंतरिक है, द्रव्यमान केंद्र वहीं रहता है।",
                    "दोनों = एक निकाय → जोड़ा आंतरिक → कुल संवेग = 0"),
        "math":    ("बल तभी रद्द होते हैं जब एक ही पिंड पर लगें। क्रिया प्रतिक्रिया कभी नहीं लगतीं।",
                    "एक ही पिंड के बल जोड़ो। क्रिया–प्रतिक्रिया हमेशा दो पिंडों पर।"),
        "end":     ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """⛸️ JEE WHY? (हिंदी) — क्रिया और प्रतिक्रिया बराबर और विपरीत हैं… फिर ये रद्द क्यों नहीं होतीं?

🤝 स्केटर A, स्केटर B को धकेलता है → B भी A को बराबर और उलटा बल लगाता है (न्यूटन का तीसरा नियम)

🎯 पर एक बल B पर लगता है, दूसरा A पर — अलग-अलग पिंड।
बल तभी रद्द होते हैं जब वे एक ही पिंड पर लगें।

📐 हर एक पर F = 120 N:  a(A) = 120/60 = 2 m/s²,  a(B) = 120/40 = 3 m/s² → दोनों दूर फिसलते हैं

⚠️ जाल: किताब का भार W और मेज़ का अभिलंब बल N रद्द होते हैं — दोनों किताब पर हैं, इसलिए ये तीसरे नियम का जोड़ा नहीं।
🔁 दोनों स्केटर एक निकाय: जोड़ा आंतरिक → कुल संवेग 0 ही रहता है (60 × 1 = 40 × 1.5)

गति के नियम — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #LawsOfMotion #Physics #JEE2027""",
}
