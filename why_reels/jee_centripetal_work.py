"""JEE WHY? — Why is the work done by centripetal force zero?  (Work, Energy and Power · circular motion)"""
import math

import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.patheffects as pe
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 140
TITLE = "Why does CENTRIPETAL force do zero work?"
TAGS = "JEE Physics · Work, Energy and Power"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",   "The string pulls the ball every moment, yet does zero work. Why?",
               "The string pulls the ball EVERY moment… yet does ZERO work. Why?", 4.4),
    ("arrows", "Tension points to the centre. Velocity points along the tangent.",
               "Tension T → towards the CENTRE  ·  velocity v → along the TANGENT", 4.6),
    ("perp",   "Radius and tangent always meet at ninety degrees, at every point.",
               "Radius ⊥ tangent → angle between T and v = 90° at EVERY point", 5.0),
    ("dot",    "Work in a tiny step is T d s cos ninety. That is zero.",
               "Tiny step ds:  dW = T ds cos 90° = 0", 4.6),
    ("sum",    "Zero in every step, so the total work is zero.",
               "Add every step:  W = 0 + 0 + 0 + … = 0  (any arc, any number of rounds)", 4.6),
    ("energy", "So kinetic energy stays constant. Only the direction of velocity turns.",
               "W = ΔK = 0 → speed stays the same; only the DIRECTION of v turns", 4.8),
    ("trap",   "Speeding up? A tangential force does that work. The radial part still does zero.",
               "Speeding up? TANGENTIAL part does the work; radial part still does 0", 5.4),
    ("math",   "A force perpendicular to velocity does no work. Magnetic force too.",
               "F ⊥ v → P = F·v = 0 → W = 0   (magnetic force too!)", 5.0),
    ("end",    "Follow C B S E Mock for more J E E why videos.",
               "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is the work done by CENTRIPETAL force zero?

🪢 Ball whirled on a string: tension T points to the CENTRE, velocity v points along the TANGENT.
📐 Radius ⊥ tangent → the angle between T and v is 90° at every point, every instant.

✏️ Tiny step: dW = T ds cos θ = T ds cos 90° = 0
➕ Add all the steps: W = 0 — for any arc, any number of rounds.
⚡ Work–energy theorem: W = ΔK = 0 → speed stays constant, only the direction of v turns.

⚠️ JEE trap: if the speed changes, a TANGENTIAL force component does that work — the radial (centripetal) part still does zero.
🧲 Same reason the magnetic force qv × B never does work: F ⊥ v → P = F·v = 0.

Work, Energy and Power — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #WorkEnergyPower #CircularMotion #Physics #JEE2027"""

ELEV, R0, OMEGA, ALPHA = 48, 0.92, 1.05, 0.20
T_PUSH = 3.0                                # the tangential push lasts 3 s, then the speed holds
BALL, TABLE = "#ff9f43", "#1d3a66"
BOX3D = [0.0, 0.35, 1.0, 0.46]             # a little taller than the default drawing box
COS90 = math.cos(math.radians(90))          # 6e-17 → 0


def azim_at(t):
    return -64 + 3.2 * t                       # slow camera orbit


def view_vec(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def label3d(a3, p, s, color, size, a, glow_col=None, z=60):
    if a <= 0.01:
        return
    tx = a3.text(p[0], p[1], p[2], s, ha="center", va="center", fontsize=size, color=color, fontweight="bold",
                 alpha=min(1, a), zorder=z)
    fx = [pe.withStroke(linewidth=7, foreground=P.NAVY)]
    if glow_col:
        fx = [pe.Stroke(linewidth=14, foreground=glow_col, alpha=0.18 * a)] + fx
    tx.set_path_effects(fx + [pe.Normal()])


def arrow3d(a3, p0, p1, col, a, vv, lw=6, hl=0.2, hw=0.10, z=40):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    if a <= 0.01 or L < 0.05:
        return
    d /= L
    b = p1 - d * min(hl, 0.6 * L)
    ln = a3.plot([p0[0], b[0]], [p0[1], b[1]], [p0[2], b[2]], color=col, lw=lw, alpha=a, zorder=z,
                 solid_capstyle="round")[0]
    P.glow(ln, col, widths=(16, 9), alpha=0.22 * a)
    e = np.cross(d, vv)
    if np.linalg.norm(e) < 1e-6:
        e = np.array([0, 0, 1.0])
    e /= np.linalg.norm(e)
    tri = Poly3DCollection([[p1, b + e * hw, b - e * hw]], facecolor=col, edgecolor=col, lw=1, alpha=a)
    tri.set_zorder(z + 0.1)
    a3.add_collection3d(tri)


def ring(a3, r, z, col, a, vv, lw=2, ls=(0, (4, 4)), zc=20, th0=0.0, th1=2 * np.pi):
    """Circle (or arc) in the plane z, split into back / front halves so depth looks right."""
    th = np.linspace(th0, th1, max(8, int(abs(th1 - th0) * 40)))
    x, y = r * np.cos(th), r * np.sin(th)
    front = (x * vv[0] + y * vv[1]) > 0
    for mask, zz in ((~front, zc - 2), (front, zc + 2)):
        xm, ym = np.where(mask, x, np.nan), np.where(mask, y, np.nan)
        ln = a3.plot(xm, ym, np.full_like(th, z), color=col, lw=lw, ls=ls, alpha=a, zorder=zz)[0]
        if lw >= 4:
            P.glow(ln, col, widths=(14, 8), alpha=0.25 * a)


def disk(a3, r_in, r_out, z, col, a, zc=2, n=60):
    rr, th = np.meshgrid(np.linspace(r_in, r_out, 6), np.linspace(0, 2 * np.pi, n))
    a3.plot_surface(rr * np.cos(th), rr * np.sin(th), np.full_like(rr, z), color=col, alpha=a, linewidth=0,
                    shade=False, zorder=zc)


def theta_at(c, t):
    """Ball angle: uniform rotation, then speeding up (tangential force) in the 'trap' beat."""
    b = c.beat("trap")
    ts = b["start"] + 0.18 * (b["end"] - b["start"])
    th0 = math.radians(azim_at(c.beat("arrows")["start"])) + 0.35   # ball near the camera when arrows appear
    th0 -= OMEGA * c.beat("arrows")["start"]
    if t < ts:
        return th0 + OMEGA * t, OMEGA
    dt = t - ts
    d1 = min(dt, T_PUSH)
    w1 = OMEGA + ALPHA * d1
    return th0 + OMEGA * ts + OMEGA * d1 + 0.5 * ALPHA * d1 * d1 + w1 * (dt - d1), w1


def right_angle(a3, p, rin, tang, s, col, a, z):
    q = [p + rin * s, p + rin * s + tang * s, p + tang * s]
    a3.plot([q[0][0], q[1][0], q[2][0]], [q[0][1], q[1][1], q[2][1]], [q[0][2], q[1][2], q[2][2]], color=col,
            lw=3.5, alpha=a, zorder=z)


def ball_with_arrows(a3, vv, th, w, a, zs, labels=True, perp=0.0, scale=1.0, tforce=0.0):
    pos = np.array([R0 * math.cos(th), R0 * math.sin(th), 0.09])
    rin = -np.array([math.cos(th), math.sin(th), 0.0])
    tang = np.array([-math.sin(th), math.cos(th), 0.0])
    up = np.array([0, 0, 0.02])
    a3.plot([0, pos[0]], [0, pos[1]], [0.16, pos[2]], color="#e8e3d0", lw=3, alpha=a, zorder=zs - 0.5)
    for k in range(3):
        P.ball3d(a3, *pos, 0.11 + 0.04 * (k + 1), BALL, alpha=a * 0.07, n=12, zorder=zs - 0.2)
    P.ball3d(a3, *pos, 0.12 * scale, BALL, alpha=a, n=18, zorder=zs)
    vlen = 0.55 * w / OMEGA
    arrow3d(a3, pos + up, pos + tang * vlen + up, CYAN, a, vv, lw=5 * scale, z=zs + 1)
    arrow3d(a3, pos + rin * 0.14 + up, pos + rin * 0.62 + up, PINK, a, vv, lw=6 * scale, z=zs + 2)
    if tforce > 0.01:
        ft = tang * 0.42 * tforce
        arrow3d(a3, pos + up * 4, pos + up * 4 + ft, GREEN, a, vv, lw=6, z=zs + 3)
    if labels:
        label3d(a3, pos + rin * 0.40 + np.array([0, 0, -0.20]), "T", PINK, 32, a, glow_col=PINK)
        label3d(a3, pos + tang * (vlen + 0.20), "v", CYAN, 32, a, glow_col=CYAN)
    if perp > 0.01:
        right_angle(a3, pos + up * 2, rin, tang, 0.17, GOLD, a * perp, zs + 3)
    return pos, rin, tang


def ke_bar(c, y, frac, a, col=GOLD, label="KE = ½mv²"):
    """A glass card with a kinetic-energy bar (frame coordinates)."""
    if a <= 0.01:
        return
    P.card(c, 0.5, y, 0.84, 0.072, color=col, alpha=a)
    c.text(0.21, y, label, size=26, color=col, alpha=a)
    x0, w = 0.40, 0.48
    c.ax.add_patch(FancyBboxPatch((x0, y - 0.012), w, 0.024, boxstyle="round,pad=0,rounding_size=0.01",
                                  facecolor="#0a1226", edgecolor="#9fb3d1", lw=1.4, alpha=a, zorder=8,
                                  transform=c.ax.transAxes))
    bar = Rectangle((x0 + 0.004, y - 0.008), (w - 0.008) * max(0.0, min(1.0, frac)), 0.016, facecolor=col,
                    edgecolor="none", alpha=a, zorder=8.5, transform=c.ax.transAxes)
    c.ax.add_patch(bar)
    P.glow(bar, col, widths=(10, 5), alpha=0.25 * a)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("math", 0.0, 0.18)))
    D = ease(c.phase("math", 0.1, 0.35))

    if A > 0.01:
        azim = azim_at(t)
        a3 = P.axes3d(c, elev=ELEV, azim=azim, lim=1.6, zoom=2.35, box=BOX3D)
        vv = view_vec(ELEV, azim)
        disk(a3, 0.0, 1.16, 0.0, TABLE, 0.40 * A)
        ring(a3, 1.16, 0.0, "#7cc4ff", 0.6 * A, vv, lw=2.5, ls="-")
        ring(a3, R0, 0.0, LTGREY, 0.5 * A, vv)
        a3.plot([0, 0], [0, 0], [0, 0.16], color="#c9a227", lw=7, alpha=A, zorder=24)
        P.ball3d(a3, 0, 0, 0.16, 0.06, GOLD, alpha=A, n=12, zorder=25)
        th, w = theta_at(c, t)
        # glowing trail behind the ball
        for k in range(6):
            ring(a3, R0, 0.09, BALL, A * 0.16 * (6 - k) / 6, vv, lw=4, ls="-", zc=21,
                 th0=th - 0.25 * (k + 1), th1=th - 0.25 * k)
        # work counter path: during 'sum' the travelled arc lights up gold
        if c.at("sum") and not c.at("energy"):
            ths = theta_at(c, c.beat("sum")["start"])[0]
            ring(a3, R0, 0.005, GOLD, A * 0.85, vv, lw=5, ls="-", zc=21, th0=ths, th1=th)
        pos = np.array([R0 * math.cos(th), R0 * math.sin(th), 0.09])
        zs = 30 + 6 * (pos @ vv)
        arrows = ease(c.phase("arrows", 0.05, 0.3))
        hooka = A * (1 - arrows)
        if c.at("hook") and arrows < 1:                       # hook: just the string pull, glowing
            p = pos
            rin = -np.array([math.cos(th), math.sin(th), 0.0])
            a3.plot([0, p[0]], [0, p[1]], [0.16, p[2]], color="#e8e3d0", lw=3, alpha=hooka, zorder=zs - 0.5)
            P.ball3d(a3, *p, 0.11, BALL, alpha=hooka, n=18, zorder=zs)
            arrow3d(a3, p + rin * 0.14, p + rin * 0.62, PINK, hooka * ease(c.phase("hook", 0.25, 0.5)), vv, z=zs + 2)
        if arrows > 0.01:
            perp = ease(c.phase("perp", 0.05, 0.3)) if c.at("perp") else 0.0
            tforce = ease(c.phase("trap", 0.05, 0.25)) if c.at("trap") else 0.0
            if c.at("trap"):                                  # the push stops after T_PUSH → speed then holds
                bt = c.beat("trap")
                tforce *= 1 - ease((t - bt["start"] - 0.18 * (bt["end"] - bt["start"]) - T_PUSH) / 0.4)
            pos, rin, tang = ball_with_arrows(a3, vv, th, w, A * arrows, zs, perp=perp, tforce=tforce,
                                              labels=not c.at("trap"))
            if perp > 0.01 and not c.at("dot"):
                la = A * perp * (1 - ease(c.phase("perp", 0.35, 0.45)))
                label3d(a3, pos + (rin + tang) * 0.30 + np.array([0, 0, 0.22]), "90°", GOLD, 30, la, glow_col=GOLD)
                # ghosts: the same right angle at three other points of the circle
                for k in (1, 2, 3):
                    ga = A * ease(c.phase("perp", 0.25 + 0.15 * k, 0.4 + 0.15 * k)) * 0.75
                    if ga > 0.01:
                        thg = th + k * math.pi / 2
                        pg = np.array([R0 * math.cos(thg), R0 * math.sin(thg), 0.09])
                        ball_with_arrows(a3, vv, thg, OMEGA, ga, 30 + 6 * (pg @ vv), labels=False, perp=1.0, scale=0.8)
            if c.at("dot") and not c.at("sum"):
                da = A * ease(c.phase("dot", 0.1, 0.35))
                ring(a3, R0, 0.25, GOLD, da, vv, lw=6, ls="-", zc=zs + 4, th0=th, th1=th + 0.32)
                pe_ = np.array([R0 * math.cos(th + 0.16), R0 * math.sin(th + 0.16), 0.25])
                label3d(a3, pe_ + np.array([0, 0, 0.34]) + tang * 0.12, "ds", GOLD, 28, da, glow_col=GOLD)
                right_angle(a3, pos + np.array([0, 0, 0.04]), rin, tang, 0.17, GOLD, A, zs + 3)
            if c.at("trap"):
                ta = A * ease(c.phase("trap", 0.2, 0.45))
                label3d(a3, pos + tang * 0.42 * tforce + np.array([0, 0, 0.30]), "Fₜ", GREEN, 32, ta * tforce, glow_col=GREEN)
                label3d(a3, pos + rin * 0.40 + np.array([0, 0, -0.20]), "T", PINK, 32, ta, glow_col=PINK)

        for ch in a3.get_children():          # the 3D axes box is narrower than the frame: never clip the scene
            ch.set_clip_on(False)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("hook") and not c.at("arrows"):
            P.label(dax, 0, 1.95, "pulls ALL the time…", PINK, 34, A * ease(c.phase("hook", 0.15, 0.4)), glow_col=PINK)
        if c.at("arrows") and not c.at("perp"):
            P.label(dax, 0, 1.95, "T → centre     v → tangent", WHITE, 30, A * ease(c.phase("arrows", 0.3, 0.55)))
        if c.at("perp") and not c.at("dot"):
            P.label(dax, 0, 1.95, "T ⊥ v  at every point", GOLD, 36, A * ease(c.phase("perp", 0.1, 0.35)), glow_col=GOLD)
        if c.at("dot") and not c.at("sum"):
            P.label(dax, 0, 1.95, "dW = T ds cos 90°", WHITE, 36, A * ease(c.phase("dot", 0.1, 0.35)))
        if c.at("sum") and not c.at("energy"):
            P.label(dax, 0, 1.95, "0 + 0 + 0 + …  =  0", GOLD, 38, A * ease(c.phase("sum", 0.1, 0.35)), glow_col=GOLD)
        if c.at("energy") and not c.at("trap"):
            P.label(dax, 0, 1.95, "same speed, new direction", CYAN, 32, A * ease(c.phase("energy", 0.1, 0.35)),
                    glow_col=CYAN)
        if c.at("trap"):
            P.label(dax, 0, 1.95, "speeding up?", GREEN, 36, A * ease(c.phase("trap", 0.05, 0.25)), glow_col=GREEN)

        # frame-level cards in the strip under the drawing
        if c.at("hook") and not c.at("arrows"):
            ha = A * ease(c.phase("hook", 0.45, 0.7))
            P.card(c, 0.5, 0.315, 0.70, 0.072, color=GOLD, alpha=ha)
            c.text(0.5, 0.315, "…but work done = 0 ?", size=36, color=GOLD, alpha=ha)
        if c.at("dot") and not c.at("sum"):
            ca = A * ease(c.phase("dot", 0.4, 0.6))
            P.card(c, 0.5, 0.315, 0.70, 0.072, color=GOLD, alpha=ca)
            c.text(0.5, 0.315, "cos 90° = 0   →   dW = 0", size=34, color=GOLD, alpha=ca)
        if c.at("sum") and not c.at("energy"):
            ca = A * ease(c.phase("sum", 0.05, 0.25))
            ths = theta_at(c, c.beat("sum")["start"])[0]
            ds = R0 * (th - ths)
            work = 0.0 * ds                                   # T·ds with T ⊥ ds → exactly 0 at every step
            P.card(c, 0.5, 0.315, 0.80, 0.072, color=GOLD, alpha=ca)
            c.text(0.5, 0.315, f"distance {ds:.2f} m    work  {abs(work):.2f} J", size=30, color=GOLD, alpha=ca)
        if c.at("energy"):
            ea = A * ease(c.phase("energy", 0.05, 0.25))
            frac = 0.35 * (w / OMEGA) ** 2                    # KE ∝ v²
            col = GOLD if not c.at("trap") else GREEN
            ke_bar(c, 0.315, frac, ea, col=col, label="KE = ½mv²")
            if not c.at("trap"):
                c.text(0.5, 0.267, "constant", size=22, color=LTGREY, alpha=ea)
            else:
                c.text(0.5, 0.267, "rising → work done by Fₜ", size=24, color=GREEN,
                       alpha=A * ease(c.phase("trap", 0.3, 0.5)))
                c.text(0.5, 0.232, "radial T:  still W = 0", size=24, color=PINK,
                       alpha=A * ease(c.phase("trap", 0.5, 0.7)))

    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.45, "F ⊥ v", GOLD, 64, D, glow_col=GOLD)
        P.label(dax, 0, 0.65, "↓", WHITE, 44, D)
        P.label(dax, 0, -0.15, "W = 0", WHITE, 56, ease(c.phase("math", 0.25, 0.5)), glow_col=CYAN)
        P.label(dax, 0, -1.1, "magnetic force qv × B too", CYAN, 28, ease(c.phase("math", 0.5, 0.75)))

    c.steps([("dW = F ds cos 90° = 0", 0.0, WHITE),
             ("F ⊥ v  →  W = 0", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "अभिकेंद्र बल: कार्य शून्य क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":   ("डोरी गेंद को हर पल खींचती है, फिर भी उसका कार्य शून्य है। क्यों?",
                   "डोरी हर पल खींचती है… फिर भी कार्य = शून्य! क्यों?"),
        "arrows": ("तनाव बल केंद्र की ओर है। वेग स्पर्श रेखा की दिशा में है।",
                   "तनाव T → केंद्र की ओर  ·  वेग v → स्पर्श रेखा के अनुदिश"),
        "perp":   ("त्रिज्या और स्पर्श रेखा हर बिंदु पर नब्बे डिग्री पर मिलती हैं।",
                   "त्रिज्या ⊥ स्पर्श रेखा → T और v के बीच 90°, हर बिंदु पर"),
        "dot":    ("छोटे विस्थापन में कार्य है टी डी एस कॉस नब्बे, यानी शून्य।",
                   "छोटा विस्थापन ds:  dW = T ds cos 90° = 0"),
        "sum":    ("हर कदम में शून्य, इसलिए कुल कार्य भी शून्य।",
                   "सब जोड़ो:  W = 0 + 0 + 0 + … = 0"),
        "energy": ("इसलिए गतिज ऊर्जा स्थिर रहती है। सिर्फ़ वेग की दिशा मुड़ती है।",
                   "W = ΔK = 0 → चाल स्थिर; सिर्फ़ v की दिशा बदलती है"),
        "trap":   ("चाल बढ़ रही है? वह कार्य स्पर्शरेखीय बल करता है। त्रिज्य भाग का कार्य फिर भी शून्य।",
                   "चाल बढ़ रही है? स्पर्शरेखीय भाग कार्य करता है, त्रिज्य भाग 0"),
        "math":   ("वेग के लंबवत बल कोई कार्य नहीं करता। चुंबकीय बल भी नहीं।",
                   "F ⊥ v → P = F·v = 0 → W = 0  (चुंबकीय बल भी!)"),
        "end":    ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — अभिकेंद्र बल द्वारा किया गया कार्य शून्य क्यों होता है?

🪢 डोरी से घुमाई गेंद: तनाव T केंद्र की ओर, वेग v स्पर्श रेखा के अनुदिश।
📐 त्रिज्या ⊥ स्पर्श रेखा → T और v के बीच कोण हर बिंदु पर, हर पल 90°।

✏️ छोटा विस्थापन: dW = T ds cos θ = T ds cos 90° = 0
➕ सब जोड़ो: W = 0 — किसी भी चाप के लिए, कितने भी चक्कर।
⚡ कार्य–ऊर्जा प्रमेय: W = ΔK = 0 → चाल स्थिर, सिर्फ़ v की दिशा बदलती है।

⚠️ JEE ट्रैप: अगर चाल बदल रही है, तो वह कार्य स्पर्शरेखीय घटक करता है — त्रिज्य (अभिकेंद्र) भाग का कार्य फिर भी शून्य।
🧲 इसी कारण चुंबकीय बल qv × B कभी कार्य नहीं करता: F ⊥ v → P = F·v = 0

कार्य, ऊर्जा और शक्ति — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #WorkEnergyPower #Physics #JEE2027""",
}
