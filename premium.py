"""
premium.py — the "premium 2.5D" look for the JEE / NEET WHY? series (free tools only: matplotlib + numpy).

A reel opts in with   EXAM = "JEE"  or  EXAM = "NEET"   in its module. why_kit then draws:
  · a deep radial-gradient background with slow volumetric light shafts, drifting bokeh and a vignette
  · an exam badge in the header (JEE blue / NEET green) and a glass caption panel

Helpers for draw(c):
  glow(artist, color)                  soft neon glow behind any line/text/patch
  sphere(dax, x, y, r, color)          lit 3D ball (specular highlight + terminator shadow)
  shadow(dax, x, y, w, h)              soft contact shadow under an object
  card(c, x, y, w, h, color)           frosted glass card on the frame (figure fractions)
  axes3d(c, elev, azim, lim, box)      a transparent real-3D axes (mplot3d) for molecules, fields, helices
  ease_io(x), spring(x)                smoother camera / motion curves
  label(dax, x, y, s, color, size)     outlined, glowing label
"""
import functools
import math

import numpy as np
import matplotlib.patheffects as pe
from matplotlib.colors import to_rgb
from matplotlib.patches import Ellipse, FancyBboxPatch

NAVY = "#070f24"
EXAM_COL = {"JEE": "#4da3ff", "NEET": "#3ddc97"}
EXAM_DARK = {"JEE": "#05142e", "NEET": "#03201a"}


def ease_io(x):
    x = max(0.0, min(1.0, x))
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def spring(x):
    """Overshoots a little and settles — for things that 'land'."""
    x = max(0.0, min(1.0, x))
    return 1 - math.exp(-6 * x) * math.cos(9 * x)


def glow(artist, color, widths=(18, 10, 5), alpha=0.16):
    effects = [pe.Stroke(linewidth=w, foreground=color, alpha=alpha * (i + 1) / len(widths))
               for i, w in enumerate(widths)]
    artist.set_path_effects(effects + [pe.Normal()])
    return artist


def label(dax, x, y, s, color="white", size=22, alpha=1.0, ha="center", va="center", zorder=12, glow_col=None):
    t = dax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color, fontweight="bold", alpha=max(0, min(1, alpha)),
                 zorder=zorder)
    fx = [pe.withStroke(linewidth=7, foreground=NAVY)]
    if glow_col:
        fx = [pe.Stroke(linewidth=14, foreground=glow_col, alpha=0.18 * alpha)] + fx
    t.set_path_effects(fx + [pe.Normal()])
    return t


# ---------------------------------------------------------------- background
@functools.lru_cache(maxsize=4)
def background(exam, w=270, h=480):
    """Radial gradient + vignette, small (upscaled smoothly by imshow)."""
    base = np.array(to_rgb(EXAM_DARK.get(exam, "#05142e")))
    deep = np.array(to_rgb("#02050f"))
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w * 0.5, h * 0.42
    r = np.sqrt(((xx - cx) / w) ** 2 + ((yy - cy) / h * 0.75) ** 2)
    k = np.clip(r / 0.75, 0, 1)[..., None] ** 1.3
    img = base * (1 - k) * 1.35 + deep * k
    return np.clip(img, 0, 1)


def draw_background(ax, t, exam):
    col = np.array(to_rgb(EXAM_COL.get(exam, "#4da3ff")))
    ax.imshow(background(exam), extent=(0, 1, 0, 1), transform=ax.transAxes, zorder=0, interpolation="bicubic",
              aspect="auto")
    # volumetric light shafts from the top-left, slowly swaying
    for i, (x0, wd, sp) in enumerate(((0.18, 0.10, 0.07), (0.42, 0.16, 0.05), (0.70, 0.08, 0.09))):
        sway = 0.04 * math.sin(t * sp * 2 * math.pi + i)
        xs = [x0 + sway - wd / 2, x0 + sway + wd / 2, x0 + 0.30 + wd, x0 + 0.30 - wd * 0.2]
        ys = [0.92, 0.92, 0.05, 0.05]
        ax.fill(xs, ys, color=col, alpha=0.035 + 0.015 * math.sin(t * 0.7 + i), lw=0, zorder=0.5,
                transform=ax.transAxes)
    # drifting bokeh
    rng = np.random.default_rng(11)
    n = 26
    px, py, ps, pv = rng.random(n), rng.random(n), rng.random(n) * 900 + 120, rng.random(n) * 0.012 + 0.004
    y = (py + pv * t) % 1.0
    x = px + 0.01 * np.sin(t * 0.5 + py * 9)
    ax.scatter(x, y * 0.86 + 0.06, s=ps, color=col, alpha=0.05, linewidths=0, zorder=0.6, transform=ax.transAxes)
    ax.scatter(x, y * 0.86 + 0.06, s=ps * 0.25, color="white", alpha=0.05, linewidths=0, zorder=0.6,
               transform=ax.transAxes)


def exam_badge(ax, exam, flat_text, pill, rgba):
    col = EXAM_COL.get(exam, "#4da3ff")
    pill(ax, 0.875, 0.962, 0.20, 0.034, fill=rgba(col, 0.95), edge=rgba("#ffffff", 0.9), lw=1.5, zorder=9)
    flat_text(ax, 0.875, 0.962, f"{exam} WHY?", size=19, color="#02101f")
    flat_text(ax, 0.875, 0.934, "cbsemock.org.in", size=12, color="#b9c6dd", weight="normal")


# ---------------------------------------------------------------- objects
@functools.lru_cache(maxsize=32)
def _sphere_img(color, n=160):
    rgb = np.array(to_rgb(color))
    yy, xx = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    rr = xx ** 2 + yy ** 2
    inside = rr <= 1
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    L = np.array([-0.45, 0.55, 0.70]); L /= np.linalg.norm(L)
    diff = np.clip(xx * L[0] + yy * L[1] + z * L[2], 0, 1)
    spec = diff ** 40
    rim = np.clip(1 - z, 0, 1) ** 3 * 0.35
    shade = 0.18 + 0.82 * diff
    img = rgb * shade[..., None] + spec[..., None] * 0.85 + rim[..., None] * rgb
    alpha = np.clip((1 - rr) * 40, 0, 1) * inside
    return np.dstack([np.clip(img, 0, 1), alpha])[::-1]


def sphere(dax, x, y, r, color, alpha=1.0, zorder=6):
    if alpha <= 0.005 or r <= 0:
        return
    im = dax.imshow(_sphere_img(color), extent=(x - r, x + r, y - r, y + r), zorder=zorder, alpha=min(1, alpha),
                    interpolation="bilinear")
    return im


def shadow(dax, x, y, w, h, alpha=0.5, zorder=2):
    for k in range(6):
        f = 1 + k * 0.18
        dax.add_patch(Ellipse((x, y), w * f, h * f, color="black", alpha=alpha * 0.16 * (1 - k / 6), lw=0,
                              zorder=zorder))


def card(c, x, y, w, h, color="#4da3ff", alpha=1.0, zorder=7):
    if alpha <= 0.005:
        return
    ax = c.ax
    ax.add_patch(FancyBboxPatch((x - w / 2 + 0.004, y - h / 2 - 0.006), w, h, boxstyle="round,pad=0,rounding_size=0.018",
                                facecolor="black", edgecolor="none", alpha=0.35 * alpha, zorder=zorder,
                                transform=ax.transAxes))
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.018",
                                facecolor="#0e1a33", edgecolor=color, lw=1.8, alpha=0.86 * alpha, zorder=zorder,
                                transform=ax.transAxes))
    ax.add_patch(FancyBboxPatch((x - w / 2 + 0.01, y + h / 2 - 0.012), w - 0.02, 0.004,
                                boxstyle="round,pad=0,rounding_size=0.002", facecolor="white", edgecolor="none",
                                alpha=0.18 * alpha, zorder=zorder, transform=ax.transAxes))


def axes3d(c, elev=18, azim=-60, lim=1.6, box=None, zoom=1.0):
    """A transparent 3D axes over the drawing area (real perspective; rotate by changing azim/elev each frame)."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    import why_kit as K
    box = box or K.DRAW_BOX
    a3 = c.fig.add_axes(box, projection="3d", computed_zorder=False)
    a3.set_proj_type("persp", focal_length=0.45)
    a3.view_init(elev=elev, azim=azim)
    a3.set_xlim(-lim, lim); a3.set_ylim(-lim, lim); a3.set_zlim(-lim * box[3] * K.H / (box[2] * K.W), lim * box[3] * K.H / (box[2] * K.W))
    a3.set_box_aspect((1, 1, box[3] * K.H / (box[2] * K.W)), zoom=zoom)
    a3.set_axis_off()
    a3.patch.set_alpha(0)
    return a3


def ball3d(a3, x, y, z, r, color, alpha=1.0, n=22, zorder=5):
    """A shaded sphere in a 3D axes."""
    u, v = np.mgrid[0:2 * np.pi:n * 1j, 0:np.pi:(n // 2) * 1j]
    X, Y, Z = x + r * np.cos(u) * np.sin(v), y + r * np.sin(u) * np.sin(v), z + r * np.cos(v)
    from matplotlib.colors import LightSource
    ls = LightSource(azdeg=315, altdeg=50)
    s = a3.plot_surface(X, Y, Z, color=color, shade=True, lightsource=ls, linewidth=0, antialiased=True,
                        alpha=alpha, zorder=zorder)
    return s


# ---------------------------------------------------------------- 0–3 s hook ("challenge" beat)
def audience(mod):
    """Who the hook calls out: Physics/Chemistry → JEE + NEET, Maths → JEE, Biology → NEET."""
    tags = getattr(mod, "TAGS", "")
    if "Biology" in tags:
        return "NEET"
    if "Maths" in tags or "Mathematics" in tags:
        return "JEE"
    return "JEE + NEET"


HOOK_SAY = {"JEE + NEET": "J E E and NEET aspirants, can you answer this?",
            "JEE": "J E E aspirants, can you answer this?",
            "NEET": "NEET aspirants, can you answer this?"}
HOOK_SAY_HI = {"JEE + NEET": "जे ई ई और नीट की तैयारी कर रहे हो? इसका जवाब दो!",
               "JEE": "जे ई ई की तैयारी कर रहे हो? इसका जवाब दो!",
               "NEET": "नीट की तैयारी कर रहे हो? इसका जवाब दो!"}
HOOK_CAP_HI = {"JEE + NEET": "JEE + NEET की तैयारी? इसका जवाब दो!",
               "JEE": "JEE की तैयारी? इसका जवाब दो!",
               "NEET": "NEET की तैयारी? इसका जवाब दो!"}


def challenge(c, mod, hindi=False):
    """Full-width call-out over the drawing area during the 'challenge' beat (fades out as the hook starts)."""
    b = c.beat("challenge")
    nxt = next((x for x in c.beats if x["start"] >= b["end"] - 1e-6), None)
    t = c.t
    if nxt and t > nxt["start"] + 0.35:
        return
    a_in = ease_io((t - b["start"]) / 0.35)
    a_out = 1 - ease_io((t - (nxt["start"] if nxt else b["end"])) / 0.35) if nxt else 1
    a = max(0.0, min(a_in, a_out))
    if a <= 0.01:
        return
    import why_kit as K
    exam = getattr(mod, "EXAM", "JEE")
    col = EXAM_COL.get(exam, "#4da3ff")
    aud = audience(mod)
    ax = c.ax
    x0, y0, w, h = K.DRAW_BOX
    cy = y0 + h * 0.55
    pulse = 1 + 0.04 * math.sin(t * 7)
    # glow disc + big question mark
    for k in range(6):
        ax.add_patch(Ellipse((0.5, cy + 0.06), (0.30 + k * 0.05) * pulse, (0.17 + k * 0.028) * pulse, color=col,
                             alpha=a * 0.05, lw=0, zorder=8, transform=ax.transAxes))
    q = ax.text(0.5, cy + 0.06, "?", ha="center", va="center", fontsize=150 * pulse, fontweight="bold", color="white",
                alpha=a, zorder=9, transform=ax.transAxes)
    glow(q, col, widths=(30, 18, 8), alpha=0.25)
    s = 1 + 0.12 * (1 - ease_io((t - b["start"]) / 0.5))
    t1 = ax.text(0.5, cy - 0.105, aud if hindi else f"{aud} ASPIRANTS", ha="center", va="center", fontsize=46 * s, fontweight="bold",
                 color=col, alpha=a, zorder=9, transform=ax.transAxes)
    t1.set_path_effects([pe.Stroke(linewidth=16, foreground=col, alpha=0.18 * a), pe.withStroke(linewidth=8, foreground=NAVY),
                         pe.Normal()])
    if not hindi:
        t2 = ax.text(0.5, cy - 0.165, "Can you answer this?", ha="center", va="center", fontsize=38, fontweight="bold",
                     color="#ffd23f", alpha=a * ease_io((t - b["start"] - 0.25) / 0.35), zorder=9, transform=ax.transAxes)
        t2.set_path_effects([pe.withStroke(linewidth=8, foreground=NAVY), pe.Normal()])
    # 3-2-1 ring timer
    frac = max(0.0, min(1.0, (t - b["start"]) / max(0.5, b["end"] - b["start"])))
    th = np.linspace(math.pi / 2, math.pi / 2 - 2 * math.pi * (1 - frac), 60)
    ax.plot(0.5 + 0.035 * np.cos(th) * (1920 / 1080), cy - 0.235 + 0.035 * np.sin(th), color=col, lw=5, alpha=a,
            zorder=9, transform=ax.transAxes, solid_capstyle="round")
    n = max(1, 3 - int(frac * 3))
    ax.text(0.5, cy - 0.235, str(n), ha="center", va="center", fontsize=28, fontweight="bold", color="white", alpha=a,
            zorder=9, transform=ax.transAxes)
