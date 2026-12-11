"""JEE WHY? — Why is the area under a v–t graph equal to displacement?  (Kinematics · s = ∫ v dt)"""
import math

import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 135

# ---- every number on screen is computed here
T_END = 4.0                                  # s, every graph runs 0 → 4 s
V_UNI = 10.0                                 # m/s, uniform motion
S_UNI = V_UNI * T_END                        # 40 m  (rectangle)
ACC = 5.0                                    # m/s², uniformly accelerated from rest
V_TOP = ACC * T_END                          # 20 m/s
S_TRI = 0.5 * T_END * V_TOP                  # 40 m  (triangle)
assert abs(S_TRI - 0.5 * ACC * T_END ** 2) < 1e-9          # same as s = ½at²
N_LIST = (8, 16, 64)                         # strips: left-endpoint sums converge to the area
SUMS = [sum(ACC * (k * T_END / n) * (T_END / n) for k in range(n)) for n in N_LIST]   # 35, 37.5, 39.375
V0_BACK = 10.0                               # m/s, then decelerates: v = 10 − 5t (turns back at 2 s)
T_TURN = V0_BACK / ACC                       # 2 s
S_FWD = 0.5 * T_TURN * V0_BACK               # +10 m
S_BCK = -0.5 * (T_END - T_TURN) * ACC * (T_END - T_TURN)   # −10 m
DISP_BACK, DIST_BACK = S_FWD + S_BCK, S_FWD - S_BCK        # 0 m, 20 m


def v_hook(t):
    return 9 + 7 * np.sin(1.4 * t)           # any changing velocity (2 … 16 m/s)


def s_hook(t):
    return 9 * t + 5 * (1 - np.cos(1.4 * t))  # its exact integral


def v_tri(t):
    return ACC * t


def v_back(t):
    return V0_BACK - ACC * t


def s_back(t):
    return V0_BACK * t - 0.5 * ACC * t * t


TITLE = "Why is AREA under v–t = displacement?"
TAGS = "JEE Physics · Kinematics"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",     "Why does the area under a v t graph give the displacement?",
                 "Area under the v–t graph = displacement. But WHY?", 4.4),
    ("uniform",  "Ten metres per second, for four seconds: forty metres.",
                 "v = 10 m/s for 4 s  →  s = v × t = 10 × 4 = 40 m", 4.4),
    ("rect",     "v times t is height times width: the rectangle's area!",
                 "v × t  =  height × width  =  AREA of the rectangle = 40 m", 4.4),
    ("changing", "If v keeps changing, slice time into thin strips.",
                 "v keeps changing? Slice time into thin strips of width Δt", 4.0),
    ("strips",   "In a thin strip v barely changes, so the car moves v delta t.",
                 "In one strip v ≈ constant  →  Δs = v · Δt = area of the strip", 5.0),
    ("sum",      "Add them up. Thinner strips fit exactly: forty metres, which is half a t squared.",
                 "Σ v·Δt → 35 → 37.5 → 39.4 → ½ × 4 × 20 = 40 m  (= ½at²)", 5.8),
    ("negative", "Below the axis v is negative, so area subtracts. Car returns: zero displacement.",
                 "v < 0 → area BELOW the axis is NEGATIVE:  +10 − 10 = 0 m", 5.8),
    ("math",     "So displacement is the integral of v d t: the signed area under the graph.",
                 "s = ∫ v dt  =  signed area under the v–t graph", 5.0),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
END_Y = 0.236
CAPTION = """🎯 JEE WHY? — Why is the AREA under a v–t graph equal to displacement?

🚗 v = 10 m/s for 4 s → s = v × t = 40 m
📐 v × t = height × width = AREA of the rectangle under the graph

🔪 v keeps changing? Slice time into thin strips Δt
➡️ In each strip v ≈ constant → Δs = v·Δt = area of that strip
➕ Add the strips: 35 → 37.5 → 39.4 → exactly ½ × 4 × 20 = 40 m (= ½at² ✓)

⬇️ v < 0 → area below the t-axis counts NEGATIVE
🔁 v = 10 − 5t for 4 s: +10 m − 10 m = 0 displacement, but distance = 20 m

📈 s = ∫ v dt = signed area under the v–t graph

Kinematics (motion in a straight line) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Kinematics #Graphs #Physics #JEE2027"""

# ---- layout (scene units; camera width ≈ 6)
SCENE_BOX = [0.0, 0.235, 1.0, 0.60]
GX0, TX = -2.2, 1.1                     # t → x
GY0, VY = -1.15, 0.13                   # v → y  (v = 0 on the t-axis)
ROAD_Y, SX = 2.30, 4.4 / 40.0           # road line; s (m) → x
CAR = "#ff9f43"
FILL = CYAN


def gx(t):
    return GX0 + TX * t


def gy(v):
    return GY0 + VY * v


def rx(s):
    return GX0 + SX * s


def arrow(dax, x0, y0, x1, y1, col, a, lw=4, z=11, ms=22):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.04:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.55,head_width=0.38", mutation_scale=ms,
                         color=col, lw=lw, alpha=min(1, a), zorder=z)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(12, 6), alpha=0.22)


def road(dax, a, s_max=40, step=10):
    dax.add_patch(FancyBboxPatch((rx(0) - 0.25, ROAD_Y - 0.13), rx(s_max) - rx(0) + 0.5, 0.13,
                                 boxstyle="round,pad=0,rounding_size=0.05", facecolor="#22355e", edgecolor="#4da3ff",
                                 lw=1.5, alpha=0.85 * a, zorder=3))
    for s in range(0, s_max + 1, step):
        dax.plot([rx(s)] * 2, [ROAD_Y - 0.13, ROAD_Y - 0.24], color=LTGREY, lw=2, alpha=0.8 * a, zorder=3)
        P.label(dax, rx(s), ROAD_Y - 0.40, f"{s}", LTGREY, 20, a)
    P.label(dax, rx(s_max) + 0.12, ROAD_Y - 0.40, "  m", LTGREY, 20, a, ha="left")


def car(dax, s, a, col=CAR, k=1.3):
    if a <= 0.01:
        return
    x, y = rx(s), ROAD_Y
    P.shadow(dax, x, y - 0.01, 0.62 * k, 0.07 * k, alpha=0.7 * a, zorder=3.5)
    dax.add_patch(FancyBboxPatch((x - 0.32 * k, y + 0.07 * k), 0.64 * k, 0.17 * k,
                                 boxstyle=f"round,pad=0,rounding_size={0.06 * k}",
                                 facecolor=col, edgecolor="#ffd9b0", lw=1.5, alpha=a, zorder=8))
    dax.add_patch(Polygon([(x - 0.18 * k, y + 0.24 * k), (x - 0.10 * k, y + 0.38 * k), (x + 0.12 * k, y + 0.38 * k),
                           (x + 0.22 * k, y + 0.24 * k)],
                          closed=True, facecolor="#9fd8ff", edgecolor="#ffd9b0", lw=1.5, alpha=a, zorder=8))
    for wx in (-0.18, 0.18):
        P.sphere(dax, x + wx * k, y + 0.07 * k, 0.085 * k, "#3a4458", alpha=a, zorder=9)


def axes(dax, a, vmin=-10, vmax=20):
    arrow(dax, GX0, gy(0), gx(T_END) + 0.35, gy(0), WHITE, 0.85 * a, lw=2.5, ms=18)
    arrow(dax, GX0, gy(vmin) - 0.05, GX0, gy(vmax) + 0.25, WHITE, 0.85 * a, lw=2.5, ms=18)
    for t in range(1, int(T_END) + 1):
        dax.plot([gx(t)] * 2, [gy(0) - 0.07, gy(0) + 0.07], color=WHITE, lw=2, alpha=0.7 * a, zorder=9)
        P.label(dax, gx(t), gy(0) - 0.30, f"{t}", LTGREY, 20, a)
    for v in (10, 20):
        dax.plot([GX0 - 0.07, GX0 + 0.07], [gy(v)] * 2, color=WHITE, lw=2, alpha=0.7 * a, zorder=9)
        P.label(dax, GX0 - 0.30, gy(v), f"{v}", LTGREY, 20, a)
    P.label(dax, gx(T_END) + 0.42, gy(0) - 0.30, "t (s)", LTGREY, 22, a)
    P.label(dax, GX0 + 0.18, gy(vmax), "v (m/s)", LTGREY, 22, a, ha="left")


def curve(dax, f, t1, a, col=GOLD, t0=0.0, z=10):
    if a <= 0.01 or t1 <= t0 + 1e-4:
        return
    tt = np.linspace(t0, t1, 120)
    ln = dax.plot(gx(tt), gy(f(tt)), color=col, lw=5, alpha=a, solid_capstyle="round", zorder=z)[0]
    P.glow(ln, col, widths=(16, 8), alpha=0.25)


def shade(dax, f, t1, a, col=FILL, t0=0.0, z=5, where=None):
    if a <= 0.01 or t1 <= t0 + 1e-4:
        return
    tt = np.linspace(t0, t1, 160)
    vv = f(tt)
    if where == "pos":
        vv = np.clip(vv, 0, None)
    elif where == "neg":
        vv = np.clip(vv, None, 0)
    dax.fill_between(gx(tt), gy(0), gy(vv), color=col, alpha=0.30 * a, lw=0, zorder=z)
    # light sheen near the curve: a second thinner band for depth
    dax.fill_between(gx(tt), gy(vv * 0.88), gy(vv), color="white", alpha=0.07 * a, lw=0, zorder=z + 0.1)


def cursor(dax, t, v, a, col=GOLD):
    if a <= 0.01:
        return
    dax.plot([gx(t)] * 2, [gy(0), gy(v)], color=col, lw=2, ls=(0, (3, 3)), alpha=0.8 * a, zorder=11)
    P.sphere(dax, gx(t), gy(v), 0.11, col, alpha=a, zorder=12)


def bar(dax, t0, t1, v, a, col, z, hi=False):
    """A 2.5D strip: front face + top + side, so the strips read as solid blocks."""
    if a <= 0.01 or abs(v) < 1e-6:
        return
    x0, x1, yb, yt = gx(t0), gx(t1), gy(0), gy(v)
    dx, dy = 0.07, 0.05
    dax.add_patch(Polygon([(x1, yb), (x1 + dx, yb + dy), (x1 + dx, yt + dy), (x1, yt)], closed=True,
                          facecolor=col, edgecolor="none", alpha=0.45 * a, zorder=z))
    dax.add_patch(Polygon([(x0, yt), (x1, yt), (x1 + dx, yt + dy), (x0 + dx, yt + dy)], closed=True,
                          facecolor="white", edgecolor="none", alpha=0.35 * a, zorder=z))
    r = Rectangle((x0, yb), x1 - x0, yt - yb, facecolor=col, edgecolor="white" if hi else "#cfefff",
                  lw=2.5 if hi else 0.8, alpha=(0.95 if hi else 0.62) * a, zorder=z + 0.2)
    dax.add_patch(r)
    if hi:
        P.glow(r, GOLD, widths=(16, 8), alpha=0.3)


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2))
    if A <= 0.01:
        return
    # slow camera push-in over the whole reel; in "math" the road leaves and the graph rises above the steps
    t_hook = c.beat("hook")["start"]
    t_end = c.beat("end")["end"]
    cam_w = lerp(6.3, 6.0, P.ease_io((t - t_hook) / (t_end - t_hook)))
    M = P.ease_io(c.phase("math", 0.0, 0.3))
    dax = c.area(0.0, lerp(0.0, -1.05, M), cam_w, box=SCENE_BOX)

    RA = A * (1 - M)                                  # road visibility
    road(dax, RA)
    axes(dax, A)

    # ---------------- hook: any changing v(t); area sweeps while the car drives
    if not c.at("uniform"):
        p = P.ease_io(c.phase("hook", 0.15, 0.85))
        tn = T_END * p
        shade(dax, v_hook, tn, A)
        curve(dax, v_hook, T_END * ease(c.phase("hook", 0.0, 0.2)), A)
        cursor(dax, tn, float(v_hook(tn)), A * (1 if p > 0.02 else 0))
        car(dax, float(s_hook(tn)), RA)
        qa = A * ease(c.phase("hook", 0.55, 0.8))
        P.label(dax, gx(2.0), gy(4.5), "AREA", WHITE, 34, qa, glow_col=FILL)
        P.label(dax, gx(2.0), gy(-6.5), "= displacement ?", GOLD, 34, qa, glow_col=GOLD)

    # ---------------- uniform + rect: v = 10 m/s rectangle, car in sync
    elif not c.at("changing"):
        ua = A * (1 - ease(c.phase("changing", 0.0, 0.2)))
        p = P.ease_io(c.phase("uniform", 0.1, 0.75))
        tn = T_END * p
        f = lambda tt: V_UNI + 0 * tt
        shade(dax, f, tn, ua)
        curve(dax, f, T_END * ease(c.phase("uniform", 0.0, 0.12)), ua)
        cursor(dax, tn, V_UNI, ua * (0 if c.at("rect") else 1))
        car(dax, V_UNI * tn, RA)
        # live readout on the road
        if not c.at("rect"):
            P.label(dax, gx(2.0), gy(16.5), f"t = {tn:.1f} s    s = {V_UNI * tn:.0f} m", WHITE, 28, ua)
        else:
            ra = ease(c.phase("rect", 0.05, 0.3)) * ua
            # height and width marks
            arrow(dax, gx(T_END) + 0.16, gy(0), gx(T_END) + 0.16, gy(V_UNI), PINK, ra, lw=3, ms=16)
            arrow(dax, gx(T_END) + 0.16, gy(V_UNI), gx(T_END) + 0.16, gy(0), PINK, ra, lw=3, ms=16)
            P.label(dax, gx(T_END) + 0.30, gy(V_UNI) + 0.30, "height = v", PINK, 22, ra, ha="right")
            arrow(dax, gx(0), gy(-3.5), gx(T_END), gy(-3.5), GREEN, ra, lw=3, ms=16)
            arrow(dax, gx(T_END), gy(-3.5), gx(0), gy(-3.5), GREEN, ra, lw=3, ms=16)
            P.label(dax, gx(2.0), gy(-6.0), "width = t = 4 s", GREEN, 24, ra)
            ka = ease(c.phase("rect", 0.35, 0.6)) * ua
            P.label(dax, gx(2.0), gy(5.0), f"10 × 4 = {S_UNI:.0f} m", GOLD, 36, ka, glow_col=GOLD)
            P.label(dax, gx(2.0), gy(16.5), "AREA  =  distance moved", WHITE, 28, ka)
            P.label(dax, rx(S_UNI) - 0.75, ROAD_Y + 0.30, f"{S_UNI:.0f} m", GOLD, 26, ka * (1 - M), glow_col=GOLD)

    # ---------------- changing / strips / sum: v = 5t triangle sliced into 2.5D strips
    elif not c.at("negative"):
        ta = A * (1 - ease(c.phase("negative", 0.0, 0.18)))
        ca = ease(c.phase("changing", 0.0, 0.2)) * ta
        curve(dax, v_tri, T_END * ease(c.phase("changing", 0.0, 0.25)), ca, z=14)
        # which strip set is showing
        if not c.at("sum"):
            n, sa = N_LIST[0], 1.0
        else:
            ps = c.phase("sum")
            k = 0 if ps < 0.18 else (1 if ps < 0.36 else 2)
            n = N_LIST[k]
        dt = T_END / n
        fin = ease(c.phase("sum", 0.55, 0.72))               # strips melt into the exact triangle
        hi_k = 5 if c.at("strips") and not c.at("sum") else -1
        for k in range(n):
            if not c.at("sum"):
                grow = P.spring(c.phase("changing", 0.30 + 0.05 * k, 0.55 + 0.05 * k))
            else:
                grow = 1.0
            a_k = ta * min(1.0, grow * 1.2) * (1 - fin)
            if hi_k >= 0 and k != hi_k:
                a_k *= 0.45
            bar(dax, k * dt, (k + 1) * dt, v_tri(k * dt) * max(0.0, grow), a_k, FILL, 6 + 0.01 * k, hi=(k == hi_k))
        # Δt brackets in "changing"
        if c.at("changing") and not c.at("strips"):
            la = ease(c.phase("changing", 0.55, 0.8)) * ta
            P.label(dax, gx(-0.05), gy(15.5), "thin strips,  width Δt = 0.5 s", WHITE, 26, la, ha="left")
        # one strip, zoomed meaning
        if hi_k >= 0:
            sa = ease(c.phase("strips", 0.1, 0.35)) * ta
            t0, t1 = hi_k * dt, (hi_k + 1) * dt
            vk = v_tri(t0)
            P.label(dax, gx(t0) - 0.25, gy(vk) + 0.22, f"v ≈ {vk:.1f}", GOLD, 24, sa, ha="right", glow_col=GOLD)
            P.label(dax, gx((t0 + t1) / 2), gy(0) + 0.32, "Δt", WHITE, 22, sa, zorder=14)
            ea = ease(c.phase("strips", 0.45, 0.7)) * ta
            P.label(dax, gx(0.1), gy(16.5), "Δs = v · Δt", GOLD, 34, ea, ha="left", glow_col=GOLD)
            P.label(dax, gx(0.1), gy(12.5), "= area of the strip", WHITE, 26, ea, ha="left")
            # the car takes that one small hop on the road
            hop = ease(c.phase("strips", 0.45, 0.85))
            s0 = 0.5 * ACC * t0 ** 2
            s1 = 0.5 * ACC * t1 ** 2
            car(dax, lerp(s0, s1, hop), RA)
            dax.plot([rx(s0), rx(s1)], [ROAD_Y + 0.62] * 2, color=GOLD, lw=3, alpha=ea * (1 - M), zorder=9)
            P.label(dax, rx((s0 + s1) / 2), ROAD_Y + 0.82, "Δs", GOLD, 22, ea * (1 - M))
        elif not c.at("sum"):
            car(dax, 0.0, RA)
        # sum: refine, show Σ, then the exact triangle and the car's full trip
        if c.at("sum"):
            ps = c.phase("sum")
            k = 0 if ps < 0.18 else (1 if ps < 0.36 else 2)
            txt = f"{N_LIST[k]} strips:  Σ = {SUMS[k]:g} m".replace("39.375", "39.4")
            P.label(dax, gx(0.05), gy(16.5), txt, WHITE, 28, ta * (1 - fin), ha="left")
            shade(dax, v_tri, T_END, ta * fin)
            fa = ease(c.phase("sum", 0.65, 0.85)) * ta
            P.label(dax, gx(0.05), gy(16.5), f"½ × 4 × 20 = {S_TRI:.0f} m", GOLD, 34, fa, ha="left", glow_col=GOLD)
            P.label(dax, gx(0.05), gy(12.8), "exact area  (= ½at²)", WHITE, 24, fa, ha="left")
            drive = P.ease_io(c.phase("sum", 0.55, 1.0))
            tn = T_END * drive
            car(dax, 0.5 * ACC * tn ** 2, RA)
            if drive > 0.01:
                cursor(dax, tn, v_tri(tn), ta * fin)

    # ---------------- negative: v = 10 − 5t, area above (+) and below (−) the axis
    else:
        na = A * ease(c.phase("negative", 0.0, 0.2))
        p = P.ease_io(c.phase("negative", 0.12, 0.75)) if not c.at("math") else 1.0
        tn = T_END * p
        shade(dax, v_back, min(tn, T_TURN), na, col=GREEN, where="pos")
        if tn > T_TURN:
            shade(dax, v_back, tn, na, col=PINK, t0=T_TURN, where="neg")
        curve(dax, v_back, T_END * ease(c.phase("negative", 0.0, 0.15)), na)
        if not c.at("math"):
            cursor(dax, tn, float(v_back(tn)), na * (1 if p > 0.02 else 0))
        car(dax, float(s_back(tn)), RA * na)
        pa = na * ease((tn - 0.6) / 0.6)
        P.label(dax, gx(0.8), gy(3.2), f"+{S_FWD:.0f} m", GREEN, 30, pa, glow_col=GREEN)
        ma = na * ease((tn - 2.8) / 0.6)
        P.label(dax, gx(3.5), gy(-5.3), f"−{-S_BCK:.0f} m", PINK, 30, ma, glow_col=PINK)
        P.label(dax, gx(3.0), gy(11.0), "v < 0 : moving BACK", PINK, 24, ma * (1 - M))
        ra = na * ease(c.phase("negative", 0.75, 0.92)) if not c.at("math") else na
        P.label(dax, gx(2.05), gy(17.5), f"displacement = {DISP_BACK:+.0f} m".replace("+0", "0"), GOLD, 32, ra,
                glow_col=GOLD)
        P.label(dax, gx(2.05), gy(14.3), f"distance = {DIST_BACK:.0f} m", WHITE, 26, ra)

    c.steps([("s = ∫ v dt  =  Σ v · Δt", 0.15, WHITE),
             ("displacement = signed area under v–t", 0.45, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "क्षेत्रफल = विस्थापन क्यों?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("वेग समय ग्राफ़ के नीचे का क्षेत्रफल विस्थापन क्यों देता है?",
                     "v–t ग्राफ़ के नीचे का क्षेत्रफल = विस्थापन। पर क्यों?"),
        "uniform":  ("दस मीटर प्रति सेकंड से चार सेकंड। कार चलती है दस गुणा चार, यानी चालीस मीटर।",
                     "v = 10 m/s, 4 s तक  →  s = v × t = 10 × 4 = 40 m"),
        "rect":     ("और वी गुणा टी यानी ऊँचाई गुणा चौड़ाई। यही आयत का क्षेत्रफल है!",
                     "v × t = ऊँचाई × चौड़ाई = आयत का क्षेत्रफल = 40 m"),
        "changing": ("पर अगर वेग लगातार बदलता रहे तो? समय को पतली पट्टियों में काट दो।",
                     "v बदलता रहे? समय को Δt चौड़ी पतली पट्टियों में काटो"),
        "strips":   ("एक पतली पट्टी में वेग लगभग स्थिर है। तो कार चलती है वी गुणा डेल्टा टी।",
                     "एक पट्टी में v ≈ स्थिर  →  Δs = v · Δt = पट्टी का क्षेत्रफल"),
        "sum":      ("सारी पट्टियाँ जोड़ो। पट्टियाँ जितनी पतली, उतना सटीक: आधा गुणा चार गुणा बीस, चालीस मीटर।",
                     "Σ v·Δt → 35 → 37.5 → 39.4 → ½ × 4 × 20 = 40 m  (= ½at²)"),
        "negative": ("अक्ष के नीचे वेग ऋणात्मक है, वह क्षेत्रफल ऋणात्मक गिना जाता है। कार लौटी, विस्थापन शून्य।",
                     "v < 0 → अक्ष के नीचे का क्षेत्रफल ऋणात्मक: +10 − 10 = 0 m"),
        "math":     ("इसलिए विस्थापन है वी डी टी का समाकलन, यानी वेग समय ग्राफ़ के नीचे का चिह्नित क्षेत्रफल।",
                     "s = ∫ v dt = v–t ग्राफ़ के नीचे का चिह्न सहित क्षेत्रफल"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — v–t ग्राफ़ के नीचे का क्षेत्रफल विस्थापन क्यों होता है?

🚗 v = 10 m/s, 4 s तक → s = v × t = 40 m
📐 v × t = ऊँचाई × चौड़ाई = ग्राफ़ के नीचे आयत का क्षेत्रफल

🔪 v बदलता रहे? समय को पतली पट्टियों (Δt) में काटो
➡️ हर पट्टी में v ≈ स्थिर → Δs = v·Δt = उस पट्टी का क्षेत्रफल
➕ पट्टियाँ जोड़ो: 35 → 37.5 → 39.4 → ठीक ½ × 4 × 20 = 40 m (= ½at² ✓)

⬇️ v < 0 → t-अक्ष के नीचे का क्षेत्रफल ऋणात्मक गिना जाता है
🔁 v = 10 − 5t, 4 s तक: +10 m − 10 m = 0 विस्थापन, पर दूरी = 20 m

📈 s = ∫ v dt = v–t ग्राफ़ के नीचे का चिह्न सहित क्षेत्रफल

शुद्धगतिकी (सरल रेखा में गति) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Kinematics #Physics #JEE2027""",
}
