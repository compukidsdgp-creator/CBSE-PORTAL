"""JEE WHY? — Why is centripetal force not an extra force?  (Laws of Motion · circular motion)"""
import math

import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.patheffects as pe
from why_kit import ease, lerp, CYAN, GOLD, PINK, GREEN, WHITE, LTGREY
import premium as P

EXAM = "JEE"
COMP_ID = 139
TITLE = "Why is CENTRIPETAL force not an extra force?"
TAGS = "JEE Physics · Laws of Motion"
BEATS = [
    ("challenge", "J E E and NEET aspirants, can you answer this?",
                  "JEE + NEET aspirants — can you answer this?", 2.6),
    ("hook",     "A stone whirls in a circle. Is centripetal force one more force acting on it?",
                 "A stone whirls in a circle. Is CENTRIPETAL force one MORE force on it?", 4.6),
    ("role",     "No. Centripetal is a job, not a new force. It means the net force towards the centre.",
                 "No! CENTRIPETAL is a JOB, not a new force: the NET force towards the centre", 5.0),
    ("string",   "On a smooth table, string tension does the job. Cut it, the stone flies straight off.",
                 "Smooth table: TENSION does the job. Cut it → it flies off along the tangent", 6.0),
    ("gravity",  "For the Moon, Earth's gravity does the same job. No string at all.",
                 "Moon around Earth: GRAVITY does the same job", 4.2),
    ("friction", "For a car turning on a flat road, static friction from the road does it.",
                 "Car turning on a flat road: STATIC FRICTION does the job", 4.4),
    ("fbd",      "So in a free body diagram, draw only real forces. Never an extra arrow.",
                 "Free-body diagram: only REAL forces. NO extra 'mv²/r' arrow!", 4.8),
    ("math",     "Net inward force equals m v squared by r. For the car, v max equals root mu r g.",
                 "Net inward force = mv²/r.  Car: μmg = mv²/r → v_max = √(μrg)", 6.4),
    ("end",      "Follow C B S E Mock for more J E E why videos.",
                 "Follow @cbsemock for more JEE WHY? videos.", 3.0),
]
END_TEXT = "Follow for more JEE WHY? videos"
CAPTION = """🎯 JEE WHY? — Why is CENTRIPETAL force not an extra force?

"Centripetal" is a JOB, not a new kind of force: it is the NET force towards the centre, needed = mv²/r.

🪨 Stone on a string (smooth table): TENSION does the job — cut the string → it flies off along the tangent
🌍 Moon around Earth: GRAVITY does the job
🚗 Car on a flat circular road: STATIC FRICTION does the job

📐 Free-body diagram: draw only real forces — never an extra "mv²/r" arrow. Then ΣF(towards centre) = mv²/r.
Car: μmg = mv²/r → v_max = √(μrg). μ = 0.5, r = 50 m → v_max ≈ 15.7 m/s ≈ 56 km/h

Laws of Motion (circular motion) — JEE Main / NEET Physics. 📘

💾 Save it · 📤 Share with your JEE batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #JEEMain #LawsOfMotion #CircularMotion #Physics #JEE2027"""

MU, RAD, G = 0.5, 50.0, 9.8
VMAX = math.sqrt(MU * RAD * G)             # 15.65 m/s
VKMH = VMAX * 3.6                          # 56.3 km/h

ELEV, R0, OMEGA = 30, 1.0, 1.15
STONE, EARTH, MOON, CAR = "#b8c2d6", "#2f7bd8", "#cfd5e0", "#ff5f5f"


def azim_at(t):
    return -62 + 4.5 * t                   # slow camera orbit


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


def arrow3d(a3, p0, p1, col, a, vv, lw=6, hl=0.22, hw=0.11, z=40, dashed=False):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    if a <= 0.01 or L < 0.05:
        return
    d /= L
    b = p1 - d * min(hl, 0.6 * L)
    ln = a3.plot([p0[0], b[0]], [p0[1], b[1]], [p0[2], b[2]], color=col, lw=lw, alpha=a, zorder=z,
                 solid_capstyle="round", ls=(0, (2.2, 1.6)) if dashed else "-")[0]
    P.glow(ln, col, widths=(16, 9), alpha=0.22 * a)
    e = np.cross(d, vv)
    if np.linalg.norm(e) < 1e-6:
        e = np.array([0, 0, 1.0])
    e /= np.linalg.norm(e)
    tri = Poly3DCollection([[p1, b + e * hw, b - e * hw]], facecolor=col, edgecolor=col, lw=1, alpha=a)
    tri.set_zorder(z + 0.1)
    a3.add_collection3d(tri)


def ring(a3, r, z, col, a, vv, lw=2, ls=(0, (4, 4)), zc=20):
    """Circle in the plane z, split into back / front halves so depth looks right."""
    th = np.linspace(0, 2 * np.pi, 241)
    x, y = r * np.cos(th), r * np.sin(th)
    front = (x * vv[0] + y * vv[1]) > 0
    for mask, zz in ((~front, zc - 2), (front, zc + 2)):
        xm, ym = np.where(mask, x, np.nan), np.where(mask, y, np.nan)
        a3.plot(xm, ym, np.full_like(th, z), color=col, lw=lw, ls=ls, alpha=a, zorder=zz)


def disk(a3, r_in, r_out, z, col, a, zc=2, n=60):
    rr, th = np.meshgrid(np.linspace(r_in, r_out, 6), np.linspace(0, 2 * np.pi, n))
    a3.plot_surface(rr * np.cos(th), rr * np.sin(th), np.full_like(rr, z), color=col, alpha=a, linewidth=0,
                    shade=False, zorder=zc)


def box(a3, c, u, w, h, dims, col, a, vv, zc):
    """Shaded cuboid centred at c: length along u, width along w, height along z."""
    L, W, Hh = dims
    up = np.array([0, 0, 1.0])
    corners = {}
    for i in (-1, 1):
        for j in (-1, 1):
            for k in (-1, 1):
                corners[(i, j, k)] = c + i * u * L / 2 + j * w * W / 2 + k * up * Hh / 2
    faces = [((1, 0, 0), [(1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)]),
             ((-1, 0, 0), [(-1, -1, -1), (-1, 1, -1), (-1, 1, 1), (-1, -1, 1)]),
             ((0, 1, 0), [(-1, 1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1)]),
             ((0, -1, 0), [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)]),
             ((0, 0, 1), [(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)])]
    rgb = np.array(P.to_rgb(col))
    light = np.array([-0.4, -0.5, 0.75]); light /= np.linalg.norm(light)
    for (ni, nj, nk), ids in faces:
        n = ni * u + nj * w + nk * up
        if n @ vv < -0.05:
            continue                       # back face — hidden
        shade = 0.45 + 0.55 * max(0.0, n @ light)
        poly = Poly3DCollection([[corners[k] for k in ids]], facecolor=np.clip(rgb * shade, 0, 1),
                                edgecolor=np.clip(rgb * 0.5, 0, 1), lw=0.8, alpha=a)
        poly.set_zorder(zc + 0.01 * (n @ vv))
        a3.add_collection3d(poly)


def car3d(a3, th, r, a, vv):
    pos = np.array([r * math.cos(th), r * math.sin(th), 0.0])
    u = np.array([-math.sin(th), math.cos(th), 0.0])       # heading (anticlockwise)
    w = np.array([math.cos(th), math.sin(th), 0.0])        # outward
    zc = 30 + 5 * (pos @ vv)
    for i in (-1, 1):
        for j in (-1, 1):
            q = pos + i * u * 0.15 + j * w * 0.13 + np.array([0, 0, 0.05])
            P.ball3d(a3, *q, 0.055, "#20242e", alpha=a, n=10, zorder=zc - 0.5)
    box(a3, pos + np.array([0, 0, 0.11]), u, w, 0, (0.46, 0.26, 0.11), CAR, a, vv, zc)
    box(a3, pos + np.array([0, 0, 0.21]) - u * 0.03, u, w, 0, (0.24, 0.22, 0.10), "#ffb0b0", a, vv, zc + 0.2)
    return pos, u, w


def scene3d(c, t):
    azim = azim_at(t)
    a3 = P.axes3d(c, elev=ELEV, azim=azim, lim=1.72, zoom=1.8)
    return a3, view_vec(ELEV, azim)


def stone_state(c, t):
    """Stone angle / position; after the cut (string beat) it moves in a straight line along the tangent."""
    b = c.beat("string")
    tc = b["start"] + 0.55 * (b["end"] - b["start"])
    front = math.radians(azim_at(tc))      # stone nearest the camera at the cut → it flies across the screen
    th0 = front - OMEGA * tc
    if t < tc:
        th = th0 + OMEGA * t
        return np.array([R0 * math.cos(th), R0 * math.sin(th), 0.08]), th, False
    thc = th0 + OMEGA * tc
    pc = np.array([R0 * math.cos(thc), R0 * math.sin(thc), 0.08])
    tang = np.array([-math.sin(thc), math.cos(thc), 0.0])
    return pc + tang * OMEGA * R0 * min(t - tc, 0.75), thc, True


def draw(c):
    t = c.t
    A = ease(c.phase("hook", 0.0, 0.2)) * (1 - ease(c.phase("gravity", 0.0, 0.2)))
    Gr = ease(c.phase("gravity", 0.08, 0.3)) * (1 - ease(c.phase("friction", 0.0, 0.2)))
    Fr = ease(c.phase("friction", 0.08, 0.3)) * (1 - ease(c.phase("fbd", 0.0, 0.2)))
    Fb = ease(c.phase("fbd", 0.08, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.2)))
    M = ease(c.phase("math", 0.08, 0.3))

    # ---- scene A: stone on a smooth table, tied to a peg
    if A > 0.01:
        a3, vv = scene3d(c, t)
        disk(a3, 0.0, 1.42, -0.0, "#1d3a66", 0.40 * A)
        ring(a3, 1.42, 0.0, "#7cc4ff", 0.6 * A, vv, lw=2.5, ls="-")
        ring(a3, R0, 0.0, LTGREY, 0.55 * A, vv)
        a3.plot([0, 0], [0, 0], [0, 0.22], color="#c9a227", lw=7, alpha=A, zorder=24)
        P.ball3d(a3, 0, 0, 0.22, 0.06, GOLD, alpha=A, n=12, zorder=25)
        pos, th, cut = stone_state(c, t)
        zs = 22 + 6 * (pos @ vv)
        radial_in = -np.array([math.cos(th), math.sin(th), 0])
        tang = np.array([-math.sin(th), math.cos(th), 0.0])
        if not cut:
            a3.plot([0, pos[0]], [0, pos[1]], [0.2, pos[2]], color="#e8e3d0", lw=3, alpha=A, zorder=zs - 0.5)
        P.ball3d(a3, *pos, 0.13, STONE, alpha=A, n=18, zorder=zs)
        arrow3d(a3, pos + np.array([0, 0, 0.02]), pos + tang * 0.65 + np.array([0, 0, 0.02]), CYAN, A, vv, lw=5,
                z=zs + 1)
        label3d(a3, pos + tang * 0.8 + np.array([0, 0, 0.16]), "v", CYAN, 26, A)
        tip = pos + radial_in * 0.62
        if c.at("hook") and not c.at("role"):            # the misconception: one more force?
            pa = A * ease(c.phase("hook", 0.35, 0.6))
            arrow3d(a3, pos + np.array([0, 0, 0.05]), tip + np.array([0, 0, 0.05]), PINK, pa, vv, dashed=True, z=zs + 2)
        elif not cut:
            col = GOLD if not c.at("string") else GREEN
            arrow3d(a3, pos + np.array([0, 0, 0.05]), tip + np.array([0, 0, 0.05]), col, A, vv, z=zs + 2)
            if c.at("string"):
                label3d(a3, (pos + tip) / 2 + np.array([0, 0, 0.36]), "T", GREEN, 32, A, glow_col=GREEN)
        if cut:
            b = c.beat("string")
            ca = A * ease((t - (b["start"] + 0.55 * (b["end"] - b["start"]))) / 0.4)
            pc = stone_state(c, b["start"] + 0.55 * (b["end"] - b["start"]) - 1e-3)[0]
            a3.plot([pc[0], pos[0]], [pc[1], pos[1]], [pc[2], pos[2]], color=CYAN, lw=2.5, ls=(0, (2, 2)),
                    alpha=0.8 * ca, zorder=zs - 1)
        dax = c.area(0.0, 0.0, 6.0)
        if c.at("hook") and not c.at("role"):
            P.label(dax, 0, 1.95, "one MORE force?", PINK, 36, A * ease(c.phase("hook", 0.15, 0.4)), glow_col=PINK)
            P.label(dax, 0, -1.9, "+ an extra 'centripetal force' ?", PINK, 26, A * ease(c.phase("hook", 0.4, 0.65)))
        if c.at("role") and not c.at("string"):
            ra = A * ease(c.phase("role", 0.1, 0.35))
            P.label(dax, 0, 1.95, "CENTRIPETAL = a JOB", GOLD, 38, ra, glow_col=GOLD)
            P.label(dax, 0, -1.9, "net force → centre  =  mv²/r", WHITE, 28, A * ease(c.phase("role", 0.4, 0.65)))
        if c.at("string"):
            P.label(dax, 0, 1.95, "TENSION does the job", GREEN, 36, A * ease(c.phase("string", 0.05, 0.25)),
                    glow_col=GREEN)
            if cut:
                b = c.beat("string")
                ca = A * ease((t - (b["start"] + 0.6 * (b["end"] - b["start"]))) / 0.4)
                P.label(dax, 0, -1.9, "✂ cut → no inward force → straight line", PINK, 25, ca)
            else:
                P.label(dax, 0, -1.9, "smooth table (no friction)", LTGREY, 22, A * ease(c.phase("string", 0.1, 0.3)))

    # ---- scene G: Moon around Earth
    if Gr > 0.01:
        a3, vv = scene3d(c, t)
        thm = 0.3 * (t - c.beat("gravity")["start"]) + math.radians(azim_at(t)) + math.pi / 2 - 0.9
        pm = np.array([1.12 * math.cos(thm), 1.12 * math.sin(thm), 0.0])
        ring(a3, 1.12, 0.0, LTGREY, 0.55 * Gr, vv)
        for k in range(4):
            P.ball3d(a3, 0, 0, 0, 0.52 + 0.035 * (k + 1), "#7cc4ff", alpha=Gr * 0.06, n=16, zorder=19)
        P.ball3d(a3, 0, 0, 0, 0.52, EARTH, alpha=Gr, n=26, zorder=20)
        label3d(a3, (0, 0, -0.78), "Earth", "#7cc4ff", 24, Gr * 0.9)
        zm = 20 + 6 * (pm @ vv)
        P.ball3d(a3, *pm, 0.16, MOON, alpha=Gr, n=18, zorder=zm)
        rin = -pm / np.linalg.norm(pm)
        tang = np.array([-math.sin(thm), math.cos(thm), 0.0])
        arrow3d(a3, pm, pm + tang * 0.6, CYAN, Gr, vv, lw=5, z=zm + 1)
        arrow3d(a3, pm + rin * 0.18, pm + rin * 0.6, GREEN, Gr, vv, z=zm + 2)
        label3d(a3, pm + rin * 0.4 + np.array([0, 0, 0.36]), "gravity", GREEN, 26, Gr, glow_col=GREEN)
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.95, "GRAVITY does the job", GREEN, 36, Gr * ease(c.phase("gravity", 0.1, 0.35)),
                glow_col=GREEN)
        P.label(dax, 0, -1.9, "no string at all", LTGREY, 24, Gr * ease(c.phase("gravity", 0.4, 0.65)))

    # ---- scene F: car on a flat circular road
    if Fr > 0.01:
        a3, vv = scene3d(c, t)
        disk(a3, 0.62, 1.42, 0.0, "#2b3245", 0.92 * Fr)
        ring(a3, 0.62, 0.0, "#e8e3d0", 0.8 * Fr, vv, lw=2.5, ls="-", zc=4)
        ring(a3, 1.42, 0.0, "#e8e3d0", 0.8 * Fr, vv, lw=2.5, ls="-", zc=4)
        ring(a3, R0, 0.0, "#ffd23f", 0.55 * Fr, vv, lw=2, ls=(0, (5, 5)), zc=4)
        disk(a3, 0.0, 0.6, 0.0, "#1f5a3a", 0.75 * Fr)
        thc = 0.22 * (t - c.beat("friction")["start"]) + math.radians(azim_at(t)) + math.pi / 2 - 0.88
        pos, u, w = car3d(a3, thc, R0, Fr, vv)
        zc = 30 + 5 * (pos @ vv)
        arrow3d(a3, pos + u * 0.25 + np.array([0, 0, 0.12]), pos + u * 0.8 + np.array([0, 0, 0.12]), CYAN, Fr, vv,
                lw=5, z=zc + 1)
        arrow3d(a3, pos - w * 0.17 + np.array([0, 0, 0.02]), pos - w * 0.72 + np.array([0, 0, 0.02]), GREEN, Fr, vv,
                z=zc + 2)
        label3d(a3, pos - w * 0.62 + np.array([0, 0, 0.3]), "friction", GREEN, 26, Fr, glow_col=GREEN)
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.95, "FRICTION does the job", GREEN, 36, Fr * ease(c.phase("friction", 0.1, 0.35)),
                glow_col=GREEN)
        P.label(dax, 0, -1.9, "static friction: road on the tyres", LTGREY, 24, Fr * ease(c.phase("friction", 0.4, 0.65)))

    # ---- scene FBD: top view of the car — real forces only
    if Fb > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        th = np.linspace(0, 2 * np.pi, 200)
        dax.plot(-1.0 + 1.5 * np.cos(th), 1.5 * np.sin(th), color=LTGREY, lw=2,
                 ls=(0, (4, 4)), alpha=0.6 * Fb, zorder=4)
        P.sphere(dax, -1.0, 0, 0.09, GOLD, alpha=Fb)
        P.label(dax, -1.0, -0.34, "centre", GOLD, 22, Fb)
        cx = 0.5
        P.shadow(dax, cx + 0.05, -0.05, 0.7, 1.0, alpha=0.5 * Fb)
        dax.add_patch(FancyBboxPatch((cx - 0.26, -0.45), 0.52, 0.9, boxstyle="round,pad=0,rounding_size=0.14",
                                     facecolor=CAR, edgecolor="#ffd0d0", lw=2, alpha=Fb, zorder=6))
        dax.add_patch(FancyBboxPatch((cx - 0.18, -0.12), 0.36, 0.34, boxstyle="round,pad=0,rounding_size=0.08",
                                     facecolor="#1b2440", edgecolor="none", alpha=Fb, zorder=7))

        def arr(x0, y0, x1, y1, col, a, ls="-"):
            if a <= 0.01:
                return
            ar = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.6,head_width=0.4",
                                 mutation_scale=26, color=col, lw=5, alpha=a, zorder=9, linestyle=ls)
            dax.add_patch(ar)
            P.glow(ar, col, widths=(14, 8), alpha=0.22)
        arr(cx, 0.5, cx, 1.35, CYAN, Fb)
        P.label(dax, cx + 0.3, 1.25, "v", CYAN, 26, Fb)
        fa = Fb * ease(c.phase("fbd", 0.15, 0.4))
        arr(cx - 0.3, 0.12, cx - 1.3, 0.12, GREEN, fa)
        P.label(dax, cx - 0.8, 0.5, "f  ✓", GREEN, 32, fa, glow_col=GREEN)
        xa = Fb * ease(c.phase("fbd", 0.35, 0.6))
        arr(cx + 2.2, -0.8, cx + 0.34, -0.8, PINK, xa, ls="--")
        P.label(dax, cx + 1.5, -0.4, "mv²/r", PINK, 30, xa)
        ka = Fb * ease(c.phase("fbd", 0.55, 0.75))
        P.label(dax, cx + 1.3, -0.82, "✗", "#ff3b3b", 80, ka, glow_col="#ff3b3b")
        P.label(dax, cx + 1.55, 0.6, "NOT a\nreal force", PINK, 26, ka)
        P.label(dax, 0, 1.95, "real forces only", WHITE, 34, Fb * ease(c.phase("fbd", 0.05, 0.3)))
        P.label(dax, 0, -1.9, "(N and mg cancel — vertical)", LTGREY, 21, Fb * ease(c.phase("fbd", 0.6, 0.85)))

    # ---- scene M: the equation + a number
    if M > 0.01:
        dax = c.area(0.0, 0.0, 6.0)
        P.label(dax, 0, 1.7, "real inward force  =  mv²/r", WHITE, 32, M)
        P.label(dax, 0, 0.85, "car:  μmg = mv²/r", GREEN, 36, M * ease(c.phase("math", 0.3, 0.5)),
                glow_col=GREEN)
        na = ease(c.phase("math", 0.55, 0.8))
        P.label(dax, 0, -0.15, f"μ = {MU},  r = {RAD:.0f} m", LTGREY, 28, M * na)
        P.label(dax, 0, -0.85, f"v_max ≈ {VMAX:.1f} m/s ≈ {VKMH:.0f} km/h", GOLD, 32, M * na, glow_col=GOLD)
        P.label(dax, 0, -1.5, "faster → it skids outward", PINK, 24, M * ease(c.phase("math", 0.75, 0.95)))

    c.steps([("ΣF (towards centre) = mv²/r", 0.25, WHITE)], ys=(0.352,), beat="fbd")
    c.steps([("v_max = √(μrg)", 0.4, GOLD)], ys=(0.292,), beat="math")


HINDI = {
    "title": "अभिकेंद्र बल अलग बल क्यों नहीं?",
    "end_text": "और JEE WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "challenge": ("जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
                      "JEE + NEET की तैयारी? इसका जवाब दो!"),
        "hook":     ("एक पत्थर वृत्त में घूम रहा है। क्या अभिकेंद्र बल उस पर लगने वाला एक और बल है?",
                     "पत्थर वृत्त में घूम रहा है। क्या अभिकेंद्र बल एक और बल है?"),
        "role":     ("नहीं। अभिकेंद्र कोई नया बल नहीं, एक काम है। यानी केंद्र की ओर लगने वाला कुल बल।",
                     "नहीं! अभिकेंद्र = एक काम, नया बल नहीं: केंद्र की ओर कुल बल"),
        "string":   ("चिकनी मेज़ पर यह काम डोरी का तनाव करता है। डोरी काटो, तो पत्थर सीधा निकल जाता है।",
                     "चिकनी मेज़: तनाव यह काम करता है। डोरी कटी → स्पर्शरेखा पर सीधा"),
        "gravity":  ("चंद्रमा के लिए यही काम पृथ्वी का गुरुत्वाकर्षण करता है। कोई डोरी नहीं।",
                     "पृथ्वी के चारों ओर चंद्रमा: गुरुत्वाकर्षण यही काम करता है"),
        "friction": ("समतल सड़क पर मुड़ती कार के लिए यह काम सड़क का स्थैतिक घर्षण करता है।",
                     "समतल सड़क पर मुड़ती कार: स्थैतिक घर्षण यह काम करता है"),
        "fbd":      ("इसलिए मुक्त पिंड आरेख में कोई अलग तीर मत बनाओ। सिर्फ़ असली बल बनाओ।",
                     "मुक्त पिंड आरेख: सिर्फ़ असली बल। अलग 'mv²/r' तीर नहीं!"),
        "math":     ("फिर केंद्र की ओर कुल बल बराबर एम वी स्क्वेयर्ड बाय आर। कार के लिए वी मैक्स, रूट म्यू आर जी।",
                     "केंद्र की ओर कुल बल = mv²/r;  कार: v_max = √(μrg)"),
        "end":      ("और ऐसे ही जे ई ई व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                     "और JEE WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🎯 JEE WHY? (हिंदी) — अभिकेंद्र बल कोई अलग बल क्यों नहीं है?

"अभिकेंद्र" एक काम है, नया बल नहीं: यह केंद्र की ओर लगने वाला कुल (नेट) बल है, जो mv²/r होना चाहिए।

🪨 डोरी से बँधा पत्थर (चिकनी मेज़): तनाव यह काम करता है — डोरी कटी → स्पर्शरेखा पर सीधा
🌍 पृथ्वी के चारों ओर चंद्रमा: गुरुत्वाकर्षण यह काम करता है
🚗 समतल वृत्तीय सड़क पर कार: स्थैतिक घर्षण यह काम करता है

📐 मुक्त पिंड आरेख: सिर्फ़ असली बल — अलग "mv²/r" तीर कभी नहीं। फिर ΣF (केंद्र की ओर) = mv²/r
कार: μmg = mv²/r → v_max = √(μrg)। μ = 0.5, r = 50 m → v_max ≈ 15.7 m/s ≈ 56 km/h

गति के नियम (वृत्तीय गति) — JEE Main / NEET भौतिकी। 📘

💾 सेव करें · 📤 अपने JEE ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#JEEWhy #WhySeries #CBSEMock #HindiMedium #JEEMain #LawsOfMotion #CircularMotion #JEE2027""",
}
