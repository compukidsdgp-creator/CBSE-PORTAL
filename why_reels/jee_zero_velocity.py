"""JEE WHY? — Why can an object have zero velocity but non-zero acceleration?  (Kinematics · a = dv/dt)"""
import math

import numpy as np
from matplotlib.patches import FancyArrowPatch, Ellipse, Polygon
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 134
G_ACC = 9.8                      # m/s²
U0 = 19.6                        # launch speed, m/s
T_TOP = U0 / G_ACC               # 2.0 s
H_MAX = U0 ** 2 / (2 * G_ACC)    # 19.6 m
DT = 0.25                        # look a quarter second either side of the top
V_BEFORE = U0 - G_ACC * (T_TOP - DT)     # +2.45 m/s
V_AFTER = U0 - G_ACC * (T_TOP + DT)      # −2.45 m/s
DV = V_AFTER - V_BEFORE                  # −4.9 m/s
A_AVG = DV / (2 * DT)                    # −9.8 m/s²
THETA0 = 30.0                            # pendulum amplitude, degrees
A_EXT = G_ACC * math.sin(math.radians(THETA0))   # 4.9 m/s² at the extreme

TITLE = "Why ZERO velocity but still accelerating?"
TAGS = "JEE Physics · Kinematics"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",     "At the top, a thrown ball stops for an instant. So why isn't acceleration zero?",
                 "At the top the ball STOPS: v = 0. So why is a ≠ 0?", 4.6),
    ("define",   "Acceleration isn't velocity. It's how fast velocity changes.",
                 "a = Δv / Δt → the RATE OF CHANGE of velocity, not velocity itself", 4.2),
    ("snap",     "Just before the top, two point four five up. Just after, two point four five down.",
                 "0.25 s before top: v = 2.45 m/s ↑ ;  0.25 s after: v = 2.45 m/s ↓", 5.6),
    ("change",   "A change of four point nine in half a second. That's nine point eight. Still g!",
                 "Δv = 4.9 m/s ↓ in 0.5 s  →  a = 4.9 / 0.5 = 9.8 m/s² ↓ = g", 5.4),
    ("instant",  "Velocity is zero for just one instant. It passes through zero.",
                 "v = 0 for just ONE instant — v passes THROUGH zero, still changing", 4.8),
    ("pendulum", "Same at a pendulum's extreme: zero velocity, maximum acceleration.",
                 "Pendulum at its EXTREME: v = 0, but a is MAXIMUM (pulls it back)", 5.4),
    ("math",     "Acceleration is the slope of the v t graph. At v equals zero, it's still minus g.",
                 "a = dv/dt = slope of v–t graph → at v = 0, slope = −g", 5.4),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — How can velocity be ZERO while acceleration is NOT?

⚾ Ball thrown up at 19.6 m/s → at the top (t = 2 s) it stops for an instant: v = 0
📐 But acceleration is not velocity — a = Δv/Δt, the RATE OF CHANGE of velocity

⏱️ 0.25 s before the top: v = 2.45 m/s ↑
⏱️ 0.25 s after the top: v = 2.45 m/s ↓
➡️ Δv = 4.9 m/s ↓ in 0.5 s → a = 9.8 m/s² ↓ = g (never zero!)

🔁 v passes THROUGH zero for one instant — it is still changing
🕰️ Pendulum at its extreme: v = 0, but acceleration is MAXIMUM

📈 a = dv/dt = slope of the v–t graph → at v = 0 the slope is still −g

Kinematics (motion in a straight line) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Kinematics #Acceleration #Physics #JEE2027"""

BALL = "#ff9f43"
GROUND_Y, TOP_Y = -2.35, 2.05           # scene y of launch point and of H_MAX
SCENE_BOX = [0.0, 0.235, 1.0, 0.60]     # taller than the default: step lines only appear in "math"
SC = (TOP_Y - GROUND_Y) / H_MAX
BX = -1.35                              # the ball's vertical line
VX = 1.45                               # the velocity-arrow panel
V_SC = 1.6 / 4.9                        # scene units per m/s for the panel arrows


def y_of(tau):
    return U0 * tau - 0.5 * G_ACC * tau ** 2


def v_of(tau):
    return U0 - G_ACC * tau


def arrow(dax, x0, y0, x1, y1, col, a, lw=5, z=11, ms=28):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.05:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.38", mutation_scale=ms,
                         color=col, lw=lw, alpha=min(1, a), zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(14, 8), alpha=0.25)


def ground(dax, a):
    dax.add_patch(Ellipse((BX, GROUND_Y - 0.28), 2.6, 0.38, facecolor="#1b2d52", edgecolor="#4da3ff", lw=1.5,
                          alpha=0.75 * a, zorder=3))
    dax.add_patch(Ellipse((BX, GROUND_Y - 0.26), 1.9, 0.22, facecolor="#24406f", edgecolor="none",
                          alpha=0.55 * a, zorder=3.1))


def ball(dax, tau, a, ghosts=()):
    h = y_of(tau)
    y = GROUND_Y + h * SC
    for gt in ghosts:
        P.sphere(dax, BX, GROUND_Y + y_of(gt) * SC, 0.24, "#ffc58a", alpha=0.3 * a, zorder=5)
    s = 1 - 0.55 * h / H_MAX
    P.shadow(dax, BX, GROUND_Y - 0.26, 0.75 * s, 0.14 * s, alpha=0.8 * a, zorder=3.2)
    P.sphere(dax, BX, y, 0.3, BALL, alpha=a, zorder=8)
    return y


def ball_scene(c, A, tau, cam_w):
    dax = c.area(0.0, 0.0, cam_w, box=SCENE_BOX)
    ground(dax, A)
    # faint track of the flight
    dax.plot([BX, BX], [GROUND_Y, TOP_Y], color=WHITE, lw=1.5, ls=(0, (2, 4)), alpha=0.25 * A, zorder=4)
    P.label(dax, BX + 1.05, TOP_Y + 0.05, "top", LTGREY, 22, 0.8 * A)
    return dax


def pendulum3d(c, a, t):
    """A real-3D pendulum on a stand; the camera orbits slowly. Arrows: v (green) and a (pink, tangential)."""
    azim = -75 + 9 * (t - c.beat("pendulum")["start"])
    a3 = P.axes3d(c, elev=12, azim=azim, lim=0.95, box=SCENE_BOX)
    L = 1.45
    top = np.array([0.0, 0.0, 0.95])
    w = 2 * math.pi / 2.6                                       # one swing every 2.6 s (slowed for viewing)
    tt = t - c.beat("pendulum")["start"]
    th = math.radians(THETA0) * math.cos(w * tt)
    om = -math.radians(THETA0) * w * math.sin(w * tt)
    bob = top + L * np.array([math.sin(th), 0, -math.cos(th)])
    tang = np.array([math.cos(th), 0, math.sin(th)])            # direction of increasing θ
    # stand
    for x in (-0.9, 0.9):
        a3.plot([x, x], [0, 0], [-1.0, 0.95], color="#8fa3c7", lw=5, alpha=a, zorder=2)
    a3.plot([-0.9, 0.9], [0, 0], [0.95, 0.95], color="#8fa3c7", lw=5, alpha=a, zorder=2)
    u = np.linspace(0, 2 * np.pi, 40)
    a3.plot(1.1 * np.cos(u), 0.55 * np.sin(u), -1.0 + 0 * u, color="#4da3ff", lw=2, alpha=0.6 * a, zorder=1)
    # swing arc + the two extremes
    arc = np.linspace(-math.radians(THETA0), math.radians(THETA0), 40)
    a3.plot(top[0] + L * np.sin(arc), 0 * arc, top[2] - L * np.cos(arc), color=WHITE, lw=1.5, ls=(0, (2, 3)),
            alpha=0.45 * a, zorder=3)
    for s in (-1, 1):
        e = top + L * np.array([s * math.sin(math.radians(THETA0)), 0, -math.cos(math.radians(THETA0))])
        P.ball3d(a3, *e, 0.11, "#ffc58a", alpha=0.25 * a, zorder=4)
    a3.plot([top[0], bob[0]], [0, 0], [top[2], bob[2]], color="#dfe7f5", lw=2.5, alpha=a, zorder=6)
    P.ball3d(a3, *bob, 0.15, BALL, alpha=a, zorder=8)
    v = L * om                                   # tangential velocity (scene units / s)
    acc = -G_ACC * math.sin(th)                  # tangential acceleration, m/s²
    vlen = 0.7 * v / (L * math.radians(THETA0) * w)
    alen = 0.7 * acc / A_EXT
    if abs(vlen) > 0.04:
        q = a3.quiver(*bob, *(tang * vlen), color=GREEN, lw=4, arrow_length_ratio=0.35, alpha=a, zorder=10)
    if abs(alen) > 0.04:
        q = a3.quiver(*(bob + np.array([0, 0, -0.2])), *(tang * alen), color=PINK, lw=4, arrow_length_ratio=0.35,
                      alpha=a, zorder=10)
    return th, vlen, alen


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("pendulum", 0.0, 0.15)))
    Pd = ease(c.phase("pendulum", 0.08, 0.25)) * (1 - ease(c.phase("math", 0.0, 0.18)))
    D = ease(c.phase("math", 0.1, 0.35))

    if A > 0.01:
        # flight time for each beat
        if c.at("instant"):
            ph = c.phase("instant", 0.05, 0.9)
            tau = lerp(T_TOP - 0.6, T_TOP + 0.6, ph)              # slow-motion pass through the top
        elif c.at("snap"):
            tau = T_TOP - DT if c.phase("snap") < 0.5 else T_TOP + DT
        elif c.at("define"):
            tau = T_TOP
        else:
            tau = T_TOP * ease(c.phase("hook", 0.1, 0.6))
        cam = lerp(5.9, 5.55, ease(c.phase("hook", 0.0, 1.0))) if not c.at("define") else \
            lerp(5.55, 5.3, ease((t - c.beat("define")["start"]) / 20))
        dax = ball_scene(c, A, tau, cam)
        ghosts = (T_TOP - DT, T_TOP + DT) if c.at("snap") and not c.at("instant") else ()
        y = ball(dax, tau, A, ghosts)
        v = v_of(tau)

        # velocity arrow on the ball (green up, cyan down)
        vcol = GREEN if v > 0.05 else (CYAN if v < -0.05 else GOLD)
        if not (c.at("snap") and not c.at("instant")):
            arrow(dax, BX + 0.5, y, BX + 0.5, y + v * 0.075, vcol, A)
        # gravity / acceleration arrow: constant, always there
        ga = A * (ease(c.phase("hook", 0.55, 0.8)))
        arrow(dax, BX - 0.5, y + 0.25, BX - 0.5, y - 0.75, PINK, ga)
        P.label(dax, BX - 0.95, y - 0.3, "a", PINK, 36, ga, glow_col=PINK)

        if c.at("hook") and not c.at("define"):
            ha = ease(c.phase("hook", 0.5, 0.7)) * A
            P.label(dax, VX, 0.9, "v = 0", GOLD, 46, ha, glow_col=GOLD)
            P.label(dax, VX, -0.1, "a = 0 ?", WHITE, 42, ease(c.phase("hook", 0.65, 0.85)) * A)
        if c.at("define") and not c.at("snap"):
            da = ease(c.phase("define", 0.1, 0.35)) * A
            P.label(dax, VX, 1.25, "a  =", WHITE, 40, da)
            P.label(dax, VX, 0.45, "Δv", GOLD, 52, da, glow_col=GOLD)
            dax.plot([VX - 0.5, VX + 0.5], [0.05, 0.05], color=WHITE, lw=4, alpha=da, zorder=9)
            P.label(dax, VX, -0.4, "Δt", WHITE, 46, da)
            P.label(dax, VX, -1.3, "change in v,\nnot v itself", WHITE, 28, ease(c.phase("define", 0.45, 0.7)) * A)

        # velocity vectors panel: before (green ↑), after (cyan ↓), then Δv (pink) joining their tips
        if c.at("snap") and not c.at("instant"):
            pa = A * ease(c.phase("snap", 0.05, 0.25))
            qa = A * ease(c.phase("snap", 0.55, 0.75))
            O = 0.25
            x1, x2 = VX - 0.7, VX + 0.7
            if not c.at("change"):
                arrow(dax, x1, O, x1, O + V_BEFORE * V_SC, GREEN, pa)
                P.label(dax, x1, O + V_BEFORE * V_SC + 0.45, f"+{V_BEFORE:.2f}", GREEN, 30, pa)
                P.label(dax, x1, O - 0.35, "t = 1.75 s", LTGREY, 22, pa)
                arrow(dax, x2, O, x2, O + V_AFTER * V_SC, CYAN, qa)
                P.label(dax, x2, O + V_AFTER * V_SC - 0.4, f"−{-V_AFTER:.2f}", CYAN, 30, qa)
                P.label(dax, x2, O + 0.35, "t = 2.25 s", LTGREY, 22, qa)
                P.label(dax, VX, 1.95, "v  (m/s)", WHITE, 26, pa)
            else:
                ca = ease(c.phase("change", 0.05, 0.3)) * A
                da = ease(c.phase("change", 0.3, 0.55)) * A
                x0 = VX - 0.35
                arrow(dax, x0, O, x0, O + V_BEFORE * V_SC, GREEN, ca)
                P.label(dax, x0 - 0.5, O + V_BEFORE * V_SC * 0.5, "v₁", GREEN, 32, ca)
                arrow(dax, x0, O, x0, O + V_AFTER * V_SC, CYAN, ca)
                P.label(dax, x0 - 0.5, O + V_AFTER * V_SC * 0.5, "v₂", CYAN, 32, ca)
                xd = x0 + 0.55
                arrow(dax, xd, O + V_BEFORE * V_SC, xd, O + V_AFTER * V_SC, PINK, da, lw=6)
                dax.plot([x0, xd], [O + V_BEFORE * V_SC] * 2, color=PINK, lw=1.5, ls=(0, (2, 3)), alpha=da * 0.7)
                dax.plot([x0, xd], [O + V_AFTER * V_SC] * 2, color=PINK, lw=1.5, ls=(0, (2, 3)), alpha=da * 0.7)
                P.label(dax, xd + 0.55, O + 0.15, "Δv", PINK, 36, da, glow_col=PINK)
                P.label(dax, xd + 0.55, O - 0.35, f"{-DV:.1f} ↓", PINK, 28, da)
                ra = ease(c.phase("change", 0.6, 0.8)) * A
                P.label(dax, VX, -1.7, f"a = {-DV:.1f} / {2 * DT:.1f} = {-A_AVG:.1f}", GOLD, 32, ra, glow_col=GOLD)

        # slow motion: live readouts as v sweeps through zero, a never changes
        if c.at("instant"):
            ia = ease(c.phase("instant", 0.0, 0.15)) * A
            P.label(dax, VX, 1.95, "SLOW-MO ×0.1", LTGREY, 22, ia)
            P.label(dax, VX, 1.25, (f"v = {v:+.2f}".replace("-", "−") if abs(v) >= 0.005 else "v = 0.00"), vcol, 38, ia, glow_col=vcol)
            P.label(dax, VX, 0.45, f"a = −{G_ACC:.1f}", PINK, 38, ia, glow_col=PINK)
            # a mini v-bar: a number line that the v marker slides along
            bx0, bx1, by = VX - 1.1, VX + 1.1, -0.65
            dax.plot([bx0, bx1], [by, by], color=WHITE, lw=3, alpha=0.7 * ia, zorder=9)
            for k, s in ((-1, "−"), (0, "0"), (1, "+")):
                xk = VX + k * 1.0
                dax.plot([xk, xk], [by - 0.1, by + 0.1], color=WHITE, lw=2, alpha=0.7 * ia, zorder=9)
                P.label(dax, xk, by - 0.42, s, GOLD if k == 0 else LTGREY, 24, ia)
            mx = VX + max(-1.05, min(1.05, v / 5.9))
            P.sphere(dax, mx, by, 0.14, vcol, alpha=ia, zorder=10)
            P.label(dax, VX, -1.65, "passes THROUGH 0", WHITE, 30, ease(c.phase("instant", 0.45, 0.65)) * A)

    if Pd > 0.01:
        th, vlen, alen = pendulum3d(c, Pd, t)
        lab = c.area(0.0, 0.0, 6.0, box=SCENE_BOX)
        la = Pd * ease(c.phase("pendulum", 0.25, 0.45))
        P.label(lab, -2.0, 2.75, "v", GREEN, 34, la, glow_col=GREEN)
        P.label(lab, -1.6, 2.75, "velocity", GREEN, 26, la, ha="left")
        P.label(lab, -2.0, 2.2, "a", PINK, 34, la, glow_col=PINK)
        P.label(lab, -1.6, 2.2, "acceleration", PINK, 26, la, ha="left")
        near = max(0.0, (abs(th) / math.radians(THETA0) - 0.93) / 0.07)
        P.label(lab, 0, -2.75, "extreme:  v = 0,  a = MAX", GOLD, 32, la * max(0.6, near), glow_col=GOLD)

    if D > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        X0, XW, YH = -2.1, 4.3, 1.5               # t from 0..4 s, v from −19.6..19.6
        tx = lambda tt: X0 + XW * tt / (2 * T_TOP)
        vy = lambda vv: YH * vv / U0
        arrow(dax, X0, 0, X0 + XW + 0.3, 0, WHITE, D * 0.8, lw=2.5, ms=20)
        arrow(dax, X0, -YH - 0.15, X0, YH + 0.35, WHITE, D * 0.8, lw=2.5, ms=20)
        P.label(dax, X0 + XW + 0.2, -0.32, "t", LTGREY, 26, D)
        P.label(dax, X0 + 0.35, YH + 0.3, "v", LTGREY, 26, D)
        pr = ease(c.phase("math", 0.12, 0.45))
        tt = np.linspace(0, 2 * T_TOP * pr, 60)
        if pr > 0.01:
            ln = dax.plot(tx(tt), vy(v_of(tt)), color=GOLD, lw=5, alpha=D, solid_capstyle="round", zorder=8)[0]
            P.glow(ln, GOLD, widths=(16, 8), alpha=0.25)
        # slope triangle centred on the zero crossing (Δt = 0.5 s → Δv = −4.9), drawn enlarged ×2 for clarity
        sa = D * ease(c.phase("math", 0.45, 0.65))
        if sa > 0.01:
            k = 2.0
            p1 = (tx(T_TOP - k * DT), vy(k * V_BEFORE))
            p2 = (tx(T_TOP + k * DT), vy(k * V_BEFORE))
            p3 = (tx(T_TOP + k * DT), vy(k * V_AFTER))
            dax.add_patch(Polygon([p1, p2, p3], closed=True, facecolor=PINK, edgecolor=PINK, alpha=0.18 * sa, lw=0,
                                  zorder=7))
            dax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color=PINK, lw=3, alpha=sa, zorder=9)
            P.label(dax, p2[0] + 0.1, p2[1] + 0.35, "slope = −g", PINK, 28, sa, ha="left", glow_col=PINK)
        za = D * ease(c.phase("math", 0.35, 0.5))
        P.sphere(dax, tx(T_TOP), 0, 0.12, GOLD, alpha=za, zorder=10)
        P.label(dax, tx(T_TOP) - 1.0, -0.42, "v = 0 here", GOLD, 26, za)

    c.steps([("a = dv/dt  (rate of change of v)", 0.0, WHITE),
             ("v = 0  but  a = −g = −9.8 m/s²", 0.4, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "वेग शून्य, फिर भी त्वरण क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("ऊपर फेंकी गेंद सबसे ऊपर एक पल के लिए रुकती है। फिर उसका त्वरण शून्य क्यों नहीं?",
                     "शिखर पर गेंद रुकती है: v = 0. फिर a ≠ 0 क्यों?"),
        "define":   ("त्वरण वेग नहीं है। त्वरण बताता है कि वेग कितनी तेज़ी से बदल रहा है।",
                     "a = Δv / Δt → वेग में बदलाव की दर, वेग ख़ुद नहीं"),
        "snap":     ("शिखर से चौथाई सेकंड पहले वेग दो दशमलव चार पाँच ऊपर, चौथाई सेकंड बाद उतना ही नीचे।",
                     "0.25 s पहले: v = 2.45 m/s ↑ ;  0.25 s बाद: v = 2.45 m/s ↓"),
        "change":   ("यानी आधे सेकंड में वेग चार दशमलव नौ बदला। यह नौ दशमलव आठ है, यानी जी!",
                     "Δv = 4.9 m/s ↓, 0.5 s में → a = 4.9 / 0.5 = 9.8 m/s² = g"),
        "instant":  ("वेग सिर्फ़ एक पल के लिए शून्य होता है। वह शून्य से होकर गुज़रता है, रुकता नहीं।",
                     "v = 0 सिर्फ़ एक पल — v शून्य से होकर गुज़रता है, बदलता रहता है"),
        "pendulum": ("लोलक अपनी चरम स्थिति पर: वेग शून्य, पर त्वरण अधिकतम, जो उसे वापस खींचता है।",
                     "लोलक की चरम स्थिति: v = 0, पर a अधिकतम (वापस खींचता है)"),
        "math":     ("वेग समय ग्राफ़ का ढाल ही त्वरण है। वी शून्य होने पर भी ढाल माइनस जी है।",
                     "a = dv/dt = v–t ग्राफ़ का ढाल → v = 0 पर भी ढाल = −g"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — वेग शून्य हो, फिर भी त्वरण शून्य क्यों नहीं?

⚾ 19.6 m/s से ऊपर फेंकी गेंद → शिखर पर (t = 2 s) एक पल के लिए रुकती है: v = 0
📐 पर त्वरण वेग नहीं है — a = Δv/Δt, यानी वेग में बदलाव की दर

⏱️ शिखर से 0.25 s पहले: v = 2.45 m/s ↑
⏱️ शिखर से 0.25 s बाद: v = 2.45 m/s ↓
➡️ Δv = 4.9 m/s ↓, 0.5 s में → a = 9.8 m/s² ↓ = g (कभी शून्य नहीं!)

🔁 v सिर्फ़ एक पल के लिए शून्य से होकर गुज़रता है — बदलता रहता है
🕰️ लोलक की चरम स्थिति: v = 0, पर त्वरण अधिकतम

📈 a = dv/dt = v–t ग्राफ़ का ढाल → v = 0 पर भी ढाल = −g

शुद्धगतिकी (सरल रेखा में गति) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Kinematics #Physics #JEE2027""",
}
