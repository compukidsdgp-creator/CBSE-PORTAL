"""JEE WHY? — Why is friction necessary for walking?  (Laws of Motion: friction, Newton's third law)"""
import math

import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, PathPatch, Polygon
from matplotlib.path import Path as MPath
from matplotlib.colors import LinearSegmentedColormap
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 137
TITLE = "Why can't you WALK without friction?"
TAGS = "JEE Physics · Laws of Motion"

# the worked example — every number on screen comes from these
M, GRAV, ACC = 60, 10, 2                 # 60 kg person, g = 10 m/s², wants to speed up at 2 m/s²
MU_DRY, MU_ICE = 0.6, 0.05               # typical rubber sole on a dry floor / on ice
N = M * GRAV                             # 600 N on level ground
F_NEED = M * ACC                         # 120 N of forward friction needed
F_DRY, F_ICE = MU_DRY * N, MU_ICE * N    # 360 N available / 30 N available
assert (N, F_NEED, round(F_DRY), round(F_ICE)) == (600, 120, 360, 30)
assert F_DRY >= F_NEED > F_ICE

BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",     "On a perfectly smooth floor, you couldn't walk at all. Why is friction needed?",
                 "On a perfectly SMOOTH floor you can't walk. Why is friction needed?", 4.6),
    ("push",     "Each step, your foot pushes the ground back. The ground pushes you forward.",
                 "Foot pushes ground BACK → ground pushes foot FORWARD (Newton's 3rd law)", 5.0),
    ("friction", "That forward push is static friction, because the foot does not slip.",
                 "That forward push = STATIC friction f  (the foot doesn't slip)", 4.4),
    ("opposes",  "Friction opposes slipping, not motion. Without it, the foot would slide backward.",
                 "Friction opposes SLIPPING, not motion — without it the foot slides BACK", 5.0),
    ("ice",      "On a frictionless floor, f is zero. Your feet slide, and you go nowhere.",
                 "Frictionless floor: f = 0 → no forward force → feet slide, body stays", 4.6),
    ("numbers",  "Say m is sixty kilograms and a is two. You need one twenty newtons.",
                 "m = 60 kg, a = 2 m/s²  →  needed f = ma = 120 N", 4.6),
    ("limit",    "A dry floor allows three sixty newtons. Ice, just thirty. You slip.",
                 "Max μₛN:  dry 0.6 × 600 = 360 N ✓   ice 0.05 × 600 = 30 N ✗", 4.6),
    ("math",     "Friction is the only forward force on you. No friction, no walking.",
                 "f is the ONLY forward external force:  f = ma.  f = 0 → you can't start", 4.6),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
END_Y = 0.232                            # under the answer box, clear of the floor
CAPTION = """🚶 JEE WHY? — Why can't you WALK on a perfectly frictionless floor?

1️⃣ Each step, your foot pushes the ground BACKWARD
2️⃣ Newton's 3rd law: the ground pushes your foot FORWARD — that push is friction
3️⃣ The foot doesn't slip → it is STATIC friction, and it points FORWARD (along your motion!)

⚠️ JEE trap: friction opposes RELATIVE SLIPPING, not motion. Without it the foot would slide back.

❄️ Frictionless floor: f = 0 → no forward external force → feet slide, body goes nowhere

📐 Example (g = 10 m/s²): 60 kg person, a = 2 m/s² → needed f = ma = 120 N
Dry floor (μₛ ≈ 0.6): up to 0.6 × 600 = 360 N ✓
Ice (μₛ ≈ 0.05): only 0.05 × 600 = 30 N ✗ → you slip
(μ values are typical, for illustration)

Laws of Motion (Friction) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #Friction #LawsOfMotion #Physics #JEE2027"""

# ---------------------------------------------------------------- the walker
SHIRT = LinearSegmentedColormap.from_list("shirt", ["#0b2350", "#1d56b0", "#3f8ff0", "#8cc4ff"])
SHIRT_FAR = LinearSegmentedColormap.from_list("shirtf", ["#071530", "#0f2f66", "#1d4f9a"])
PANTS = LinearSegmentedColormap.from_list("pants", ["#15172a", "#2a2f4d", "#474f7c", "#5b6496"])
PANTS_FAR = LinearSegmentedColormap.from_list("pantsf", ["#0b0c18", "#191c30", "#2a2f4d"])
SKIN = LinearSegmentedColormap.from_list("skin", ["#6e3f22", "#a9693f", "#d9a074", "#f0c49c"])
SKIN_FAR = LinearSegmentedColormap.from_list("skinf", ["#3f2414", "#6e3f22", "#8f5631"])
STRIDE, DUTY = 1.30, 0.60                # ground travelled per gait cycle; fraction of the cycle a foot is planted
HIP_Y, THIGH, SHIN = 1.24, 0.58, 0.56
SHOE = np.array([(-0.10, -0.035), (-0.09, -0.09), (0.25, -0.09), (0.29, -0.05), (0.24, -0.01), (0.10, 0.04),
                 (-0.02, 0.07), (-0.09, 0.05)])
TOE = np.array([0.27, -0.09])            # the ball/toe point that stays on the floor during push-off
SPEED = 1.05                             # walking speed (scene units per second)


def spline(pts, n=10):
    """Closed Catmull–Rom curve through pts."""
    p = np.asarray(pts, float)
    out = []
    for i in range(len(p)):
        a, b, d, e = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u ** 2 + (3 * b - a - 3 * d + e) * u ** 3))
    return np.array(out)


def shaded(dax, pts, cmap, a, z, edge=None, lw=1.5):
    """Polygon filled with a vertical light-to-dark gradient (lit from above)."""
    pts = np.asarray(pts)
    x0, y0 = pts.min(0); x1, y1 = pts.max(0)
    pp = PathPatch(MPath(np.vstack([pts, pts[:1]])), facecolor="none", edgecolor=edge or "none", lw=lw, alpha=a,
                   zorder=z + 0.01)
    dax.add_patch(pp)
    im = dax.imshow(np.linspace(1, 0, 64)[:, None], extent=(x0, x1, y0, y1), cmap=cmap, alpha=a, zorder=z,
                    interpolation="bilinear", aspect="auto", vmin=0, vmax=1)
    im.set_clip_path(pp)


def limb(dax, p, q, w0, w1, cmap, a, z):
    p, q = np.array(p), np.array(q)
    d = (q - p) / max(1e-6, np.linalg.norm(q - p)); n = np.array([-d[1], d[0]])
    th = np.linspace(0, math.pi, 9)
    cap1 = [q + w1 * (math.cos(k) * n + math.sin(k) * d) for k in th]
    cap0 = [p - w0 * (math.cos(k) * n + math.sin(k) * d) for k in th]
    shaded(dax, np.array(cap1 + cap0), cmap, a, z)


def joint(hip, foot, l1, l2, side):
    """Two-link limb: where the knee/elbow goes so the end stays exactly on `foot`."""
    d = np.array(foot) - np.array(hip); r = min(np.linalg.norm(d), l1 + l2 - 1e-3)
    d = d / np.linalg.norm(d)
    k = (l1 ** 2 - l2 ** 2 + r ** 2) / (2 * r)
    h = math.sqrt(max(0, l1 ** 2 - k ** 2))
    return np.array(hip) + k * d + side * h * np.array([-d[1], d[0]])


def rot(v, th):
    """Rotate points clockwise by th (heel lifts for th > 0)."""
    c, s = math.cos(th), math.sin(th)
    v = np.asarray(v)
    return np.c_[v[..., 0] * c + v[..., 1] * s, -v[..., 0] * s + v[..., 1] * c] if v.ndim > 1 else \
        np.array([v[0] * c + v[1] * s, -v[0] * s + v[1] * c])


def foot_state(x, dist, ph):
    """Ankle position and heel-lift angle of one leg. In stance the toe is glued to the floor (moves with `dist`)."""
    u = (dist / STRIDE + ph) % 1.0
    half = DUTY * STRIDE / 2
    if u < DUTY:
        s = u / DUTY
        toe_x = x + half - 2 * half * s + 0.12
        th = 0.55 * ease((s - 0.55) / 0.45)
        ank = np.array([toe_x, 0.0]) - rot(TOE, th)
        return ank, th, u, True
    s = (u - DUTY) / (1 - DUTY)
    th = 0.55 * (1 - ease(s / 0.5))
    toe0 = np.array([x - half + 0.12, 0.0]); toe1 = np.array([x + half + 0.12, 0.0])
    a0 = toe0 - rot(TOE, 0.55); a1 = toe1 - rot(TOE, 0.0)
    ank = a0 + (a1 - a0) * ease(s) + np.array([0, 0.14 * math.sin(math.pi * s)])
    return ank, th, u, False


def shoe(dax, ank, th, a, z, far=False, ghost=False):
    pts = ank + rot(SHOE, th)
    if ghost:
        dax.add_patch(Polygon(pts, closed=True, facecolor="none", edgecolor=PINK, lw=2.5, ls=(0, (3, 2)), alpha=a,
                              zorder=z))
        return
    dax.add_patch(Polygon(pts, closed=True, facecolor="#9aa6bd" if far else "#eef2fa", edgecolor="#1a2238", lw=1.6,
                          alpha=a, zorder=z))
    sole = ank + rot(np.array([(-0.095, -0.09), (0.25, -0.09), (0.285, -0.055), (-0.10, -0.055)]), th)
    dax.add_patch(Polygon(sole, closed=True, facecolor="#2a2f45", edgecolor="none", alpha=a, zorder=z + 0.01))
    stripe = ank + rot(np.array([(0.0, -0.03), (0.17, 0.005)]), th)
    dax.plot(stripe[:, 0], stripe[:, 1], color="#ff5fa2" if not far else "#8a3b62", lw=3, alpha=a, zorder=z + 0.02,
             solid_capstyle="round")


def walker(dax, x, dist, a, t, z=8):
    """Person walking to the right; returns the state of both feet."""
    if a <= 0.01:
        return []
    bob = 0.035 * math.cos(dist / STRIDE * 4 * math.pi)
    hip = np.array([x, HIP_Y + bob])
    neck = hip + np.array([0.11, 0.66])
    feet = []
    for ph, far in ((0.5, True), (0.0, False)):
        ank, th, u, st = foot_state(x, dist, ph)
        kn = joint(hip, ank, THIGH, SHIN, 1)
        zz = z - 1 if far else z + 0.4
        limb(dax, kn, ank, 0.085, 0.06, PANTS_FAR if far else PANTS, a, zz)
        limb(dax, hip, kn, 0.12, 0.09, PANTS_FAR if far else PANTS, a, zz + 0.02)
        shoe(dax, ank, th, a, zz + 0.05, far)
        feet.append((ank, th, u, st, far))
    # arms swing opposite to the legs
    sh = neck + np.array([-0.02, -0.08])
    for k, (ank, th, u, st, far) in enumerate(feet):
        other = feet[1 - k][0]
        hand = np.array([sh[0] + 0.55 * (other[0] - x) + 0.05, sh[1] - 0.74 + 0.05 * abs(other[0] - x)])
        el = joint(sh, hand, 0.40, 0.38, -1)
        zz = z - 1.2 if not far else z + 0.6     # far leg ↔ near arm
        cm, sk = (SHIRT, SKIN) if not far else (SHIRT, SKIN)
        if far:
            cm, sk = SHIRT, SKIN
        else:
            cm, sk = SHIRT_FAR, SKIN_FAR
        limb(dax, el, hand, 0.055, 0.05, sk, a, zz)
        limb(dax, sh, el, 0.075, 0.06, cm, a, zz + 0.02)
        dax.add_patch(Ellipse(hand, 0.12, 0.13, facecolor="#d9a074" if far else "#8f5631", edgecolor="none", alpha=a,
                              zorder=zz + 0.03))
    # torso (slight forward lean) + neck + head
    torso = [hip + (-0.20, -0.08), hip + (0.20, -0.08), hip + (0.22, 0.22), neck + (0.21, -0.04), neck + (0.08, 0.06),
             neck + (-0.15, 0.04), neck + (-0.21, -0.12), hip + (-0.22, 0.24)]
    shaded(dax, spline(torso, 8), SHIRT, a, z + 0.1)
    limb(dax, neck, neck + (0.03, 0.12), 0.06, 0.06, SKIN, a, z + 0.05)
    hc = neck + np.array([0.06, 0.30])
    P.sphere(dax, hc[0], hc[1], 0.2, "#d9a074", alpha=a, zorder=z + 0.2)
    hair = spline([hc + (-0.20, 0.02), hc + (-0.14, 0.16), hc + (0.02, 0.215), hc + (0.17, 0.12), hc + (0.06, 0.10),
                   hc + (-0.06, 0.03), hc + (-0.12, -0.10)], 8)
    dax.add_patch(Polygon(hair, closed=True, facecolor="#1b1410", edgecolor="none", alpha=a, zorder=z + 0.25))
    dax.add_patch(Ellipse(hc + (0.12, 0.03), 0.035, 0.045, facecolor="#120a06", alpha=a, zorder=z + 0.3))
    return feet


# ---------------------------------------------------------------- the floor
def floor(dax, gp, icy, a, x0=-5, x1=5):
    """A 2.5D floor: lit top face (the walking surface, foot contact at y = 0) + a front face."""
    if a <= 0.01:
        return
    yt, yn, yb = 0.20, -0.20, -1.6
    dry_t, ice_t = np.array([0.45, 0.33, 0.27]), np.array([0.62, 0.86, 1.0])
    dry_f, ice_f = np.array([0.20, 0.14, 0.15]), np.array([0.16, 0.36, 0.58])
    top = dry_t * (1 - icy) + ice_t * icy
    front = dry_f * (1 - icy) + ice_f * icy
    deep = np.array([0.03, 0.04, 0.09])
    u = np.linspace(0, 1, 64)[:, None]
    img = np.dstack([front[k] * (1 - u) + deep[k] * u for k in range(3)] + [np.clip(1.2 * (1 - u), 0, 1)])
    dax.imshow(img, extent=(x0, x1, yb, yn), aspect="auto", alpha=0.95 * a, zorder=2, interpolation="bilinear")
    v = np.linspace(0, 1, 32)[:, None]
    img = np.dstack([top[k] * (0.72 + 0.28 * v) for k in range(3)] + [np.ones_like(v)])
    dax.imshow(img, extent=(x0, x1, yn, yt), aspect="auto", alpha=0.95 * a, zorder=2, interpolation="bilinear")
    edge = dax.plot([x0, x1], [yn, yn], color="#ffe0bf" if icy < 0.5 else "#e6f7ff", lw=2.5, alpha=a, zorder=3)[0]
    P.glow(edge, "#d8a878" if icy < 0.5 else CYAN, widths=(12, 6), alpha=0.2)
    # tiles: perspective lines that move with the floor (they prove whether the body is moving over the floor)
    for k in range(-8, 9):
        xf = (k * 0.9 - gp) % 14.4 - 7.2
        if x0 - 1 < xf < x1 + 1:
            dax.plot([xf, xf * 1.06 + 0.0], [yt, yn], color="#2a1a14" if icy < 0.5 else "#7fb6d9", lw=2,
                     alpha=a * 0.45, zorder=2.5)
    dax.plot([x0, x1], [0.02, 0.02], color="#2a1a14" if icy < 0.5 else "#a9d8f5", lw=1.2, alpha=a * 0.25, zorder=2.5)
    if icy > 0.01:   # glossy streaks on ice
        for k, (xs, w) in enumerate(((-2.4, 1.1), (0.6, 1.6), (2.6, 0.8))):
            xx = (xs - gp * 0.0) % 9 - 4.5
            dax.plot([xx, xx + w], [0.12 - 0.05 * k, 0.12 - 0.05 * k], color="white", lw=3, alpha=a * icy * 0.35,
                     zorder=2.6, solid_capstyle="round")


def arrow(dax, x0, y0, x1, y1, col, a, lw=6, z=14, ms=30):
    if a <= 0.01 or math.hypot(x1 - x0, y1 - y0) < 0.02:
        return
    ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.6,head_width=0.38", mutation_scale=ms,
                         color=col, lw=lw, alpha=min(1, a), zorder=z, shrinkA=0, shrinkB=0)
    dax.add_patch(ar)
    P.glow(ar, col, widths=(16, 9), alpha=0.28)


def column(dax, x, h, w, color, a, base=-1.55):
    """A lit glass column (cylinder shading + elliptical top) for the friction meter."""
    if a <= 0.01:
        return
    from matplotlib.colors import to_rgb
    rgb = np.array(to_rgb(color))
    s = np.linspace(-1, 1, 64)
    shade = 0.35 + 0.65 * np.clip(1 - (s + 0.35) ** 2, 0, 1) + 0.45 * np.exp(-((s + 0.45) / 0.12) ** 2)
    img = np.clip(rgb[None, None, :] * shade[None, :, None], 0, 1)
    if h > 0.01:
        dax.imshow(img, extent=(x - w / 2, x + w / 2, base, base + h), aspect="auto", alpha=a, zorder=6,
                   interpolation="bilinear")
    dax.add_patch(Ellipse((x, base), w, w * 0.28, facecolor=rgb * 0.5, edgecolor="none", alpha=a, zorder=5.9))
    dax.add_patch(Ellipse((x, base + h), w, w * 0.28, facecolor=np.clip(rgb * 1.25, 0, 1), edgecolor="white", lw=1,
                          alpha=a, zorder=6.1))
    P.shadow(dax, x + 0.05, base - 0.05, w * 1.6, w * 0.35, alpha=0.55 * a, zorder=5)


# ---------------------------------------------------------------- timeline helpers
def icy_at(c, tt):
    """How icy the floor is at time tt."""
    def ph(name, a, z):
        b = c.beat(name); d = b["end"] - b["start"]
        return max(0.0, min(1.0, (tt - b["start"] - a * d) / max(1e-6, (z - a) * d)))
    hook = ease(ph("hook", 0.48, 0.62)) * (1 - ease(ph("push", 0.0, 0.15)))
    ice = ease(ph("ice", 0.0, 0.2)) * (1 - ease(ph("numbers", 0.0, 0.2)))
    return max(hook, ice)


def walking_at(c, tt):
    """1 while the person walks; 0 while frozen in the push-off pose for the close-up (push → opposes)."""
    if tt < c.beat("push")["start"]:
        return 1.0
    if tt < c.beat("ice")["start"]:
        return 0.0
    b = c.beat("ice")
    return ease((tt - b["start"]) / (0.25 * (b["end"] - b["start"])))


def timeline(c, tt=None):
    """Walking distance (legs) and floor position (moves only while the foot grips), integrated up to tt."""
    tt = c.t if tt is None else tt
    t0 = c.beat("hook")["start"]
    if tt <= t0:
        return 0.0, 0.0
    ts = np.linspace(t0, tt, max(2, int((tt - t0) * 30)))
    dt = ts[1] - ts[0]
    dist = gp = 0.0
    for x in ts[1:]:
        dd = SPEED * walking_at(c, x) * dt
        dist += dd
        gp += dd * (1 - icy_at(c, x))
    return dist, gp


POSE_U = 0.50                           # near leg late in stance: heel up, pushing off


def draw(c):
    t = c.t
    show = ease(c.phase("hook", 0.0, 0.2))
    W = show * (1 - ease(c.phase("numbers", 0.0, 0.18)))                     # walker scenes
    Bm = ease(c.phase("numbers", 0.08, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.2)))   # friction meter
    Wm = ease(c.phase("math", 0.1, 0.35))                                     # walker again for the answer
    dist, gp = timeline(c)
    icy = icy_at(c, t)

    # freeze pose: near leg exactly at POSE_U of its cycle during the close-up
    zoom = ease(c.phase("push", 0.0, 0.4)) * (1 - ease(c.phase("ice", 0.0, 0.3)))
    hold = c.beat("push")["start"]
    d_h, g_h = timeline(c, hold)
    target = (math.floor(d_h / STRIDE) + POSE_U) * STRIDE
    if target < d_h + 0.3:
        target += STRIDE
    if c.at("push") and not c.at("ice"):            # glide into the push-off pose
        k = ease(c.phase("push", 0.0, 0.35))
        dist = lerp(d_h, target, k)
        gp = g_h + (dist - d_h)
    elif c.at("ice"):
        dist += target - d_h
        gp += target - d_h

    if W > 0.01:
        ank, th, *_ = foot_state(0.0, (math.floor(dist / STRIDE) + POSE_U) * STRIDE, 0.0)
        toe = ank + rot(TOE, th)
        cx = lerp(0.0, toe[0] - 0.05, zoom) + 0.05 * math.sin(t * 0.35)
        cy = lerp(1.05, 0.50, zoom)
        wd = lerp(4.4, 2.8, zoom)
        dax = c.area(cx, cy, wd)
        floor(dax, gp, icy, W)
        P.shadow(dax, 0.05, 0.0, 1.0, 0.12, alpha=0.6 * W, zorder=3)
        feet = walker(dax, 0.0, dist, W, t)
        near = feet[1]
        ank, th = near[0], near[1]
        toe = ank + rot(TOE, th)

        if c.at("hook") and not c.at("push"):
            ha = ease(c.phase("hook", 0.55, 0.75)) * W
            P.label(dax, 0, 2.58, "perfectly smooth floor", CYAN, 28, ha, glow_col=CYAN)
            P.label(dax, 0, -0.5, "going nowhere?", WHITE, 26, ha)
            if ha > 0.01:
                for (fa, fth, fu, st, far) in feet:
                    if st:
                        arrow(dax, fa[0] + 0.1, -0.03, fa[0] - 0.35, -0.03, PINK, ha * 0.8, lw=4, ms=20)

        # ---- close-up of the push-off foot
        if zoom > 0.01:
            za = zoom * W
            tx = toe[0]
            dax.add_patch(Ellipse((tx, 0.0), 0.12, 0.05, color=GOLD, alpha=0.5 * za, lw=0, zorder=13))
            pa = ease(c.phase("push", 0.3, 0.5)) * za * (1 - ease(c.phase("ice", 0.0, 0.15)))
            arrow(dax, tx + 0.02, -0.10, tx - 0.62, -0.10, PINK, pa)
            P.label(dax, tx - 0.62, -0.38, "foot on ground:\nBACK", PINK, 21, pa)
            fa = ease(c.phase("push", 0.6, 0.8)) * za * (1 - ease(c.phase("ice", 0.0, 0.15)))
            grow = 1.0 + 0.35 * ease(c.phase("opposes", 0.4, 0.7))
            arrow(dax, tx - 0.02, 0.04, tx + 0.40 * grow, 0.04, GREEN, fa, lw=7)
            P.label(dax, tx + 0.62, -0.38, "ground on foot:\nFORWARD", GREEN, 21, fa)
            if c.at("friction") and not c.at("ice"):
                sa = ease(c.phase("friction", 0.15, 0.4)) * za * (1 - ease(c.phase("opposes", 0.0, 0.15)))
                P.label(dax, tx + 0.30, 0.26, "f", GREEN, 34, sa, glow_col=GREEN)
                P.label(dax, tx - 0.55, 0.95, "STATIC\nfriction", GREEN, 28, sa, glow_col=GREEN)
                pin = 0.5 + 0.5 * math.sin(t * 6)
                dax.add_patch(Ellipse((tx, 0.0), 0.16 + 0.05 * pin, 0.07 + 0.02 * pin, facecolor="none",
                                      edgecolor=GOLD, lw=3, alpha=sa * (1 - ease(c.phase("opposes", 0.0, 0.2))),
                                      zorder=13))
                P.label(dax, tx - 0.55, 0.55, "no slip", GOLD, 22, sa * (1 - ease(c.phase("opposes", 0.0, 0.2))))
            if c.at("opposes") and not c.at("ice"):
                oa = ease(c.phase("opposes", 0.0, 0.3)) * za
                for k, dx in enumerate((0.22, 0.44, 0.66)):
                    slide = ease(c.phase("opposes", 0.05 + 0.08 * k, 0.35 + 0.08 * k))
                    shoe(dax, ank - np.array([dx * slide, 0]), th, oa * (0.75 - 0.2 * k), 12, ghost=True)
                P.label(dax, tx - 0.55, 0.95, "without f:\nfoot slips BACK", PINK, 24,
                        ease(c.phase("opposes", 0.15, 0.4)) * za)
                P.label(dax, tx + 0.75, 0.42, "f opposes\nslipping", GREEN, 22, ease(c.phase("opposes", 0.45, 0.7)) * za,
                        glow_col=GREEN)

        # ---- frictionless floor: legs move, floor doesn't
        if c.at("ice") and not c.at("numbers"):
            ia = ease(c.phase("ice", 0.15, 0.35)) * W
            P.label(dax, 0, 2.58, "frictionless floor:  f = 0", CYAN, 30, ia, glow_col=CYAN)
            for (fa, fth, fu, st, far) in feet:
                if st:
                    arrow(dax, fa[0] + 0.1, -0.03, fa[0] - 0.40, -0.03, PINK, ia * 0.85, lw=4, ms=20)
            P.label(dax, -1.5, -0.45, "feet slide", PINK, 25, ease(c.phase("ice", 0.35, 0.55)) * W)
            P.label(dax, 1.3, -0.45, "body stays", WHITE, 25, ease(c.phase("ice", 0.55, 0.75)) * W)

    # ---- friction meter: needed 120 N vs available μₛN
    if Bm > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        sc = 2.6 / F_DRY
        base = -1.45
        P.label(dax, 0, 1.95, "max static friction  μₛN", WHITE, 27, Bm)
        g1 = ease(c.phase("limit", 0.05, 0.45)); g2 = ease(c.phase("limit", 0.42, 0.62))
        column(dax, -1.35, F_DRY * sc * g1, 0.95, GREEN, Bm * ease(c.phase("limit", 0.0, 0.1)), base)
        column(dax, 1.35, F_ICE * sc * g2, 0.95, CYAN, Bm * ease(c.phase("limit", 0.38, 0.45)), base)
        P.label(dax, -1.35, base - 0.42, "dry floor\nμₛ ≈ 0.6", GREEN, 22, Bm * ease(c.phase("limit", 0.0, 0.15)))
        P.label(dax, 1.35, base - 0.42, "ice\nμₛ ≈ 0.05", CYAN, 22, Bm * ease(c.phase("limit", 0.38, 0.5)))
        P.label(dax, -1.35, base + F_DRY * sc * g1 + 0.3, f"{F_DRY * g1:.0f} N", GREEN, 28,
                Bm * ease(c.phase("limit", 0.05, 0.15)))
        P.label(dax, 1.35, base + F_ICE * sc * g2 + 0.3, f"{F_ICE * g2:.0f} N", CYAN, 28,
                Bm * ease(c.phase("limit", 0.42, 0.5)))
        ny = base + F_NEED * sc
        na = ease(c.phase("numbers", 0.25, 0.55)) * Bm
        ln = dax.plot([-2.6, 2.6], [ny, ny], color=GOLD, lw=4, ls=(0, (6, 4)), alpha=na, zorder=7)[0]
        P.glow(ln, GOLD, widths=(12, 6), alpha=0.25)
        P.label(dax, 0.3, ny + 0.3, f"needed  ma = {F_NEED} N", GOLD, 24, na, glow_col=GOLD)
        ga = ease(c.phase("numbers", 0.0, 0.3)) * Bm * (1 - ease(c.phase("limit", 0.0, 0.12)))
        P.label(dax, 0, 1.0, f"m = {M} kg,   a = {ACC} m/s²", WHITE, 28, ga)
        P.label(dax, 0, 0.45, f"f = ma = {M} × {ACC} = {F_NEED} N", GOLD, 28, ga * ease(c.phase("numbers", 0.3, 0.6)))
        for xx in (-1.35, 1.35):          # empty glass columns waiting to be filled
            dax.add_patch(Ellipse((xx, base), 0.95, 0.27, facecolor="none", edgecolor=LTGREY, lw=1.5, ls=(0, (3, 3)),
                                  alpha=0.35 * Bm, zorder=4))
        ca = ease(c.phase("limit", 0.7, 0.85)) * Bm
        P.label(dax, -2.45, 0.45, "✓", GREEN, 46, ca, glow_col=GREEN)
        P.label(dax, 1.95, 0.25, "✗", PINK, 46, ca, glow_col=PINK)
        P.label(dax, 2.05, -0.15, "SLIP!", PINK, 26, ca)

    # ---- the answer: walking on the dry floor, f drives every step
    if Wm > 0.01:
        dax = c.area(0.0, 1.05, 4.4)
        floor(dax, gp, 0.0, Wm)
        P.shadow(dax, 0.05, 0.0, 1.0, 0.12, alpha=0.6 * Wm, zorder=3)
        feet = walker(dax, 0.0, dist, Wm, t)
        for (fa, fth, fu, st, far) in feet:
            if st and fu / DUTY > 0.45:      # the foot behind the hip is pushing off
                toe = fa + rot(TOE, fth)
                arrow(dax, toe[0] - 0.05, 0.03, toe[0] + 0.55, 0.03, GREEN, Wm, lw=7)
                P.label(dax, toe[0] + 0.3, -0.42, "f", GREEN, 34, Wm, glow_col=GREEN)
        P.label(dax, 0, 2.58, "friction = the forward push", GREEN, 28, Wm, glow_col=GREEN)

    c.steps([("only forward force:  f = ma", 0.0, WHITE),
             ("f = 0  →  a = 0  →  no walking", 0.35, GOLD)], ys=(0.352, 0.292))


HINDI = {
    "title": "घर्षण बिना चलना क्यों असंभव?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("बिलकुल चिकने फ़र्श पर आप चल ही नहीं सकते। घर्षण क्यों ज़रूरी है?",
                     "बिलकुल चिकने फ़र्श पर चलना नामुमकिन! चलने के लिए घर्षण क्यों ज़रूरी?"),
        "push":     ("हर कदम पर पैर ज़मीन को पीछे धकेलता है, और ज़मीन पैर को आगे धकेलती है।",
                     "पैर ज़मीन को पीछे धकेलता है → ज़मीन पैर को आगे (न्यूटन का तीसरा नियम)"),
        "friction": ("आगे का यह धक्का स्थैतिक घर्षण है, क्योंकि पैर फिसलता नहीं।",
                     "यह आगे का धक्का = स्थैतिक घर्षण f  (पैर फिसलता नहीं)"),
        "opposes":  ("घर्षण गति का नहीं, फिसलने का विरोध करता है। इसके बिना पैर पीछे फिसल जाता।",
                     "घर्षण फिसलने का विरोध करता है, गति का नहीं — इसके बिना पैर पीछे फिसलता"),
        "ice":      ("घर्षणरहित फ़र्श पर एफ़ शून्य है। पैर फिसलते हैं, और आप वहीं रहते हैं।",
                     "घर्षणरहित फ़र्श: f = 0 → आगे का कोई बल नहीं → पैर फिसलते, शरीर वहीं"),
        "numbers":  ("मान लो एम साठ किलोग्राम और ए दो है। तो एक सौ बीस न्यूटन चाहिए।",
                     "m = 60 kg, a = 2 m/s²  →  ज़रूरी f = ma = 120 N"),
        "limit":    ("सूखा फ़र्श तीन सौ साठ न्यूटन तक देता है, बर्फ़ सिर्फ़ तीस। आप फिसलेंगे।",
                     "अधिकतम μₛN:  सूखा फ़र्श 360 N ✓   बर्फ़ 30 N ✗"),
        "math":     ("आपको आगे धकेलने वाला अकेला बल घर्षण है। घर्षण नहीं, तो चलना नहीं।",
                     "अकेला आगे का बल: f = ma;  f = 0 → चलना नहीं"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🚶 JEE WHY? (हिंदी) — बिलकुल घर्षणरहित फ़र्श पर हम चल क्यों नहीं सकते?

1️⃣ हर कदम पर पैर ज़मीन को पीछे धकेलता है
2️⃣ न्यूटन का तीसरा नियम: ज़मीन पैर को आगे धकेलती है — यही घर्षण है
3️⃣ पैर फिसलता नहीं → यह स्थैतिक घर्षण है, और इसकी दिशा आगे (गति की दिशा में!) है

⚠️ JEE ट्रैप: घर्षण सापेक्ष फिसलन का विरोध करता है, गति का नहीं। इसके बिना पैर पीछे फिसलता।

❄️ घर्षणरहित फ़र्श: f = 0 → आगे का कोई बाह्य बल नहीं → पैर फिसलते, शरीर वहीं

📐 उदाहरण (g = 10 m/s²): 60 kg व्यक्ति, a = 2 m/s² → ज़रूरी f = ma = 120 N
सूखा फ़र्श (μₛ ≈ 0.6): 0.6 × 600 = 360 N तक ✓
बर्फ़ (μₛ ≈ 0.05): सिर्फ़ 0.05 × 600 = 30 N ✗ → आप फिसलेंगे
(μ के मान सामान्य उदाहरण के लिए हैं)

गति के नियम (घर्षण) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #Friction #LawsOfMotion #JEE2027""",
}
