"""WHY? — Why do antibiotics work on bacteria but not on viruses?  (Class 12 Biology — Microbes in Human Welfare /
Human Health and Disease; cell structure from Class 11 "Cell: The Unit of Life", viruses from "Biological Classification")

Accuracy notes (plan guard): many antibiotics act on parts only bacteria have — penicillin blocks cell-wall building,
others (e.g. tetracycline, streptomycin) jam the bacterial 70S ribosome. Human cells have no cell wall and 80S
ribosomes in their cytoplasm. A virus has no cell wall, no ribosomes, no metabolism of its own: it is nucleic acid in a
protein coat and copies itself with the host cell's machinery — so an antibiotic has nothing to act on.
"""
import math
import numpy as np
from matplotlib.patches import Circle, Polygon, FancyBboxPatch
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

RED = "#ff4d5e"
BAC_RIBO, HUMAN_RIBO = 70, 80            # ribosome types (Svedberg units, NCERT Class 11)

TITLE = "Why don't ANTIBIOTICS kill viruses?"
TAGS = "Class 12 Biology"
PLAN_RANK = 24
BEATS = [
    ("hook",  "Antibiotics kill bacteria. So why can't they cure a cold?",
              "Antibiotics kill BACTERIA… so why can't they cure a COLD?", 3.4),
    ("bact",  "A bacterium is a cell, with a wall and its own ribosomes.",
              f"A bacterium is a CELL: cell wall + its own ribosomes ({BAC_RIBO}S)", 3.6),
    ("wall",  "Penicillin blocks the wall from being built. The cell bursts.",
              "PENICILLIN blocks cell-wall building → the cell BURSTS", 4.2),
    ("ribo",  "Others jam bacterial ribosomes. Our cells have no wall, and different ribosomes.",
              f"Others jam bacterial RIBOSOMES. Our cells: no wall, {HUMAN_RIBO}S ribosomes → spared", 4.6),
    ("virus", "A virus has neither. Just D N A or R N A in a protein coat.",
              "A VIRUS: no cell wall, no ribosomes — just DNA or RNA in a protein coat", 4.2),
    ("miss",  "Antibiotics find nothing to hit. The virus copies itself on our ribosomes.",
              "Antibiotic finds NOTHING to hit… the virus copies itself on OUR ribosomes", 5.0),
    ("math",  "No wall, no ribosomes, no target.",
              "No wall + no own ribosomes = NO TARGET", 3.6),
    ("cold",  "Colds are viral. Antibiotics won't help, and misuse breeds resistant bacteria.",
              "Colds are VIRAL → antibiotics won't help; misuse breeds RESISTANCE", 4.2),
    ("end",   "Follow C B S E Mock for more why videos.",
              "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""💊 WHY? — Why do antibiotics work on BACTERIA but not on VIRUSES?

🦠 A bacterium is a living cell with a CELL WALL and its own ribosomes ({BAC_RIBO}S).
Antibiotics attack exactly these:
• Penicillin blocks cell-wall building → the bacterium bursts
• Others jam bacterial ribosomes → no proteins, no growth
Our cells have no cell wall and {HUMAN_RIBO}S ribosomes → they are spared ✅

🧬 A virus has NO cell wall, NO ribosomes — just DNA or RNA in a protein coat.
It copies itself using OUR cell's machinery → antibiotics have nothing to hit ❌

🤧 Common cold & flu are viral — antibiotics won't cure them.
Misuse only helps bacteria become RESISTANT. Take antibiotics only when a doctor prescribes, and finish the course.

Microbes in Human Welfare · Human Health and Disease — Class 12 Biology. 📘

💾 Save it · 📤 Share with your family group

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Antibiotics #Bacteria #Virus #Class12Biology #NEET #CBSE"""

# ── geometry ──
L_BAC, R_BAC = 1.25, 0.95                 # bacterium: straight half-length, end radius (drawing units at s = 1)
_rng = np.random.default_rng(24)
RIBOS = []
while len(RIBOS) < 11:                    # ribosome dots inside the cell, away from the DNA loop
    x, y = _rng.uniform(-1.9, 1.9), _rng.uniform(-0.65, 0.65)
    if abs(x) > L_BAC + R_BAC - 0.45 - math.sqrt(max(0, 0.65 ** 2 - y ** 2)) * 0.3:
        continue
    if (x / 0.9) ** 2 + (y / 0.45) ** 2 < 1.4:
        continue
    if all(math.hypot(x - a, y - b) > 0.38 for a, b in RIBOS):
        RIBOS.append((x, y))
HITS = [0.12, 0.37, 0.62, 0.87]          # where penicillin weakens the wall (fraction of the outline)


def stadium(n=240):
    """Unit outline of a rod-shaped bacterium (two semicircles joined by straight sides), counter-clockwise."""
    per = 4 * L_BAC + 2 * math.pi * R_BAC
    pts = []
    for k in range(n):
        d = per * k / n
        if d < 2 * L_BAC:                                   # bottom side, left → right
            pts.append((-L_BAC + d, -R_BAC))
        elif d < 2 * L_BAC + math.pi * R_BAC:               # right cap
            a = -math.pi / 2 + (d - 2 * L_BAC) / R_BAC
            pts.append((L_BAC + R_BAC * math.cos(a), R_BAC * math.sin(a)))
        elif d < 4 * L_BAC + math.pi * R_BAC:               # top side, right → left
            pts.append((L_BAC - (d - 2 * L_BAC - math.pi * R_BAC), R_BAC))
        else:                                               # left cap
            a = math.pi / 2 + (d - 4 * L_BAC - math.pi * R_BAC) / R_BAC
            pts.append((-L_BAC + R_BAC * math.cos(a), R_BAC * math.sin(a)))
    return np.array(pts)


OUT = stadium()


def bacterium(dax, cx, cy, s, a, crack=0.0, burst=0.0, jam=0.0, t=0.0):
    """Rod bacterium: gold cell wall, membrane, cyan DNA loop, pink ribosomes.
    crack 0..1 opens gaps in the wall, burst 0..1 blows it apart, jam 0..1 puts antibiotic on each ribosome."""
    if a <= 0.01:
        return
    n = len(OUT)
    sw = 1 + 0.05 * min(1, burst * 3)                       # swells just before bursting
    fly = ease(max(0, burst - 0.25) / 0.75)
    fa = a * (1 - 0.8 * fly)
    # cytoplasm
    dax.add_patch(Polygon(OUT * s * sw * 0.93 + [cx, cy], closed=True, facecolor="#123a5a", edgecolor="#5fb0e0",
                          lw=2, alpha=fa * 0.9, zorder=4))
    # wall: one continuous gold outline; gaps open at the hit points; on bursting it breaks into flying pieces
    f = np.arange(n) / n
    gap = np.min([np.abs(((f - h) + 0.5) % 1.0 - 0.5) for h in HITS], axis=0)
    keep = gap >= 0.045 * crack
    if fly <= 0:
        p = OUT * s * sw
        xs, ys = p[:, 0].copy() + cx, p[:, 1].copy() + cy
        xs[~keep], ys[~keep] = np.nan, np.nan
        xs, ys = np.append(xs, xs[0]), np.append(ys, ys[0])
        dax.plot(xs, ys, color=GOLD, lw=9 * s, alpha=a, zorder=5, solid_capstyle="round")
    else:
        seg = 12
        for k in range(0, n, seg):
            if not keep[k]:
                continue
            q = OUT[k:k + seg + 1] * s * sw
            mid = q.mean(axis=0)
            q = q + mid / (np.linalg.norm(mid) + 1e-6) * np.array([0.3, 0.9]) * fly
            dax.plot(q[:, 0] + cx, q[:, 1] + cy, color=GOLD, lw=9 * s, alpha=a * (1 - 0.8 * fly), zorder=5,
                     solid_capstyle="round")
    # DNA loop (wavy closed curve)
    u = np.linspace(0, 2 * math.pi, 200)
    rr = 1 + 0.12 * np.sin(9 * u + t * 2)
    dax.plot(cx + s * 0.85 * rr * np.cos(u), cy + s * 0.38 * rr * np.sin(u), color=CYAN, lw=3, alpha=fa, zorder=6)
    for i, (x, y) in enumerate(RIBOS):
        px, py = cx + s * x * sw + s * x * 0.35 * fly, cy + s * y * sw + s * y * 0.9 * fly
        dax.add_patch(Circle((px, py), 0.09 * s, color=PINK, alpha=fa, zorder=7))
        if jam > 0:
            j = ease(min(1, max(0, jam * 1.6 - i * 0.05)))
            dax.add_patch(Circle((px + 0.07 * s, py + 0.07 * s), 0.07 * s, color=GREEN, alpha=fa * j, zorder=8))
            if j > 0.8:
                q = 0.11 * s
                for sx in (-1, 1):
                    dax.plot([px - q, px + q], [py - sx * q, py + sx * q], color=RED, lw=3, alpha=fa, zorder=9)


def virus(dax, cx, cy, s, a, t=0.0):
    """Virus: purple protein coat (hexagon outline of an icosahedron) with spikes, nucleic acid inside."""
    if a <= 0.01:
        return
    hexa = [(cx + s * math.cos(math.pi / 6 + k * math.pi / 3), cy + s * math.sin(math.pi / 6 + k * math.pi / 3))
            for k in range(6)]
    for k in range(6):
        ang = math.pi / 6 + k * math.pi / 3
        x0, y0 = cx + s * math.cos(ang), cy + s * math.sin(ang)
        x1, y1 = cx + 1.35 * s * math.cos(ang), cy + 1.35 * s * math.sin(ang)
        dax.plot([x0, x1], [y0, y1], color=PURPLE, lw=max(1.5, 3.5 * s), alpha=a, zorder=6)
        dax.add_patch(Circle((x1, y1), 0.11 * s, color=PURPLE, alpha=a, zorder=6))
    dax.add_patch(Polygon(hexa, closed=True, facecolor="#2a1f55", edgecolor=PURPLE, lw=max(2, 6 * s), alpha=a, zorder=7))
    u = np.linspace(-0.55, 0.55, 80)
    dax.plot(cx + s * u, cy + s * 0.22 * np.sin(u * 14 + t * 2), color=GREEN, lw=max(1.5, 3.5 * s), alpha=a, zorder=8)


def drug(dax, x, y, s, a, ang=0.0):
    """A small antibiotic capsule (green / white)."""
    if a <= 0.01:
        return
    dx, dy = 0.17 * s * math.cos(ang), 0.17 * s * math.sin(ang)
    dax.plot([x - dx, x], [y - dy, y], color=GREEN, lw=13 * s, alpha=a, zorder=10, solid_capstyle="round")
    dax.plot([x, x + dx], [y, y + dy], color=WHITE, lw=13 * s, alpha=a, zorder=10, solid_capstyle="round")


def label(dax, x, y, s, size, color, a, ha="center"):
    if a > 0.01:
        outline(dax.text(x, y, s, ha=ha, va="center", fontsize=size, color=color, fontweight="bold", alpha=min(1, a),
                         zorder=12))


SCENE_BOX = [0.0, 0.235, 1.0, 0.595]     # taller drawing area for the cell scenes (stays clear of title and caption)


def draw(c):
    dax = c.area(0.0, 0.0, 6.4, box=SCENE_BOX)      # y spans about ±3.36
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.35))
    gb = ease(c.phase("bact", 0.0, 0.35))             # bacterium moves to centre, virus leaves
    rv = ease(c.phase("ribo", 0.0, 0.12))             # a fresh bacterium for the ribosome step
    out_b = ease(c.phase("virus", 0.0, 0.2))
    vi = ease(c.phase("virus", 0.1, 0.35))
    tab = ease(c.phase("math", 0.0, 0.25))
    BY = 0.35                                         # bacterium centre height

    # ── hook: both side by side, an antibiotic between them ──
    if not c.at("ribo"):
        burst = c.phase("wall", 0.55, 0.95)
        crack = ease(c.phase("wall", 0.25, 0.6))
        bacterium(dax, lerp(-1.65, 0, gb), BY, lerp(0.55, 1.15, gb), a0, crack=crack, burst=burst, t=t)
    hv = a0 * (1 - gb)
    virus(dax, 1.75, BY, 0.62, hv, t)
    if hv > 0.01:
        drug(dax, 0.0, 2.05, 1.8, hv, ang=0.5 * math.sin(t * 3))
        label(dax, 0.0, 2.75, "?", 44, GOLD, hv)
        label(dax, -1.65, -0.75, "bacterium", 26, GOLD, hv)
        label(dax, 1.75, -0.75, "virus", 26, PURPLE, hv)

    # ── bact: labels ──
    if c.at("bact") and not c.at("wall"):
        label(dax, 0, 2.05, "cell wall", 28, GOLD, ease(c.phase("bact", 0.3, 0.55)))
        label(dax, 0, -1.45, f"its own ribosomes ({BAC_RIBO}S)", 26, PINK, ease(c.phase("bact", 0.5, 0.75)))
        label(dax, 0, BY, "DNA", 22, CYAN, ease(c.phase("bact", 0.6, 0.85)))

    # ── wall: penicillin hits the wall, it cracks, the cell bursts ──
    if c.at("wall") and not c.at("ribo"):
        ph = ease(c.phase("wall", 0.0, 0.3))
        gone = 1 - ease(c.phase("wall", 0.5, 0.65))
        for h in HITS:
            px, py = OUT[int(h * len(OUT)) % len(OUT)] * 1.15
            nrm = math.hypot(px, py) + 1e-6
            d = 0.35 + 1.4 * (1 - ph)
            drug(dax, px + px / nrm * d, BY + py + py / nrm * d, 1.1, gone, ang=math.atan2(py, px))
        label(dax, 0, 2.75, "penicillin → no new wall", 26, GREEN, ease(c.phase("wall", 0.05, 0.3)) * gone)
        label(dax, 0, -2.55, "BURST!", 50, RED, ease(c.phase("wall", 0.65, 0.8)))

    # ── ribo: a fresh bacterium, antibiotic sticks to every ribosome ──
    if c.at("ribo") and not c.at("virus"):
        ra = rv
        bacterium(dax, 0, 0.75, 1.05, ra, jam=c.phase("ribo", 0.1, 0.45), t=t)
        label(dax, 0, 2.45, "ribosomes jammed → no proteins", 25, PINK, ra * ease(c.phase("ribo", 0.2, 0.4)))
        ua = ra * ease(c.phase("ribo", 0.5, 0.7))
        if ua > 0.01:
            dax.add_patch(FancyBboxPatch((-2.9, -2.75), 5.8, 1.45, boxstyle="round,pad=0,rounding_size=0.25",
                                         facecolor="#0e2a1e", edgecolor=GREEN, lw=2.5, alpha=ua, zorder=11))
            label(dax, 0, -1.72, "OUR cells: no wall", 25, GREEN, ua)
            label(dax, 0, -2.3, f"{HUMAN_RIBO}S ribosomes → spared", 25, WHITE, ua)

    # ── virus / miss: big virus, what it lacks, then inside our cell ──
    if c.at("virus") and not c.at("math"):
        mv = ease(c.phase("miss", 0.45, 0.75))           # virus moves into our cell
        host = ease(c.phase("miss", 0.4, 0.6))
        HY = 0.45
        if host > 0.01:
            dax.add_patch(Circle((0, HY), 2.35, facecolor="#10243d", edgecolor="#5fb0e0", lw=3, alpha=host * 0.9,
                                 zorder=3))
            for k in range(14):
                ang = k * 2 * math.pi / 14 + 0.2
                rr = 1.95 if k % 2 else 1.55
                dax.add_patch(Circle((rr * math.cos(ang), HY + rr * math.sin(ang)), 0.09, color=LTGREY,
                                     alpha=host, zorder=4))
            label(dax, 0, HY + 2.6, "our cell", 24, "#8fd0ff", host)
        virus(dax, lerp(0, -0.85, mv), lerp(HY, HY + 0.1, mv), lerp(1.15, 0.5, mv), vi, t)
        if not c.at("miss"):
            label(dax, 2.25, HY + 1.6, "protein\ncoat", 24, PURPLE, ease(c.phase("virus", 0.25, 0.45)))
            label(dax, -2.25, HY + 1.6, "DNA or\nRNA", 24, GREEN, ease(c.phase("virus", 0.3, 0.5)))
            for i, s in enumerate(("✗ no cell wall", "✗ no ribosomes")):
                label(dax, 0, -1.6 - 0.62 * i, s, 28, RED, ease(c.phase("virus", 0.5 + 0.15 * i, 0.65 + 0.15 * i)))
        else:
            dm = 1 - host                                   # antibiotics drift past — nothing to bind
            for k in range(4):
                f = (c.phase("miss", 0.0, 0.45) * 1.2 + k * 0.22) % 1.0
                drug(dax, lerp(-3.0, 3.0, f), 2.2 - k * 1.25, 1.1, dm * vi, ang=f * 6)
            label(dax, 0, -2.3, "nothing to hit?", 30, GOLD, dm * ease(c.phase("miss", 0.05, 0.2)))
            cp = c.phase("miss", 0.68, 0.92)                # copies made on our ribosomes
            spots = [(0.55, 1.45), (1.35, 0.75), (0.75, -0.15), (-0.35, -0.85), (-1.35, -0.45), (0.6, -1.15)]
            for i, (x, y) in enumerate(spots):
                virus(dax, x, HY + y, 0.27, ease(min(1, max(0, cp * 6 - i))) * host, t)
            label(dax, 0, -2.6, "copies made on OUR ribosomes", 25, PINK, ease(c.phase("miss", 0.72, 0.88)))

    # ── math / cold / end: the table (default drawing area, clear of the steps and the end pill) ──
    if tab > 0.01:
        tax = c.area(0.0, 0.0, 6.6)                    # y spans about ±2.49
        xs = (1.15, 2.45)
        rows = [("cell wall", "✓", "✗"), ("own ribosomes", "✓", "✗"), ("antibiotic works?", "✓", "✗")]
        y0, dy = 1.75, 0.95
        tax.add_patch(FancyBboxPatch((-3.1, y0 - dy * 3 - 0.45), 6.2, dy * 3 + 1.0,
                                     boxstyle="round,pad=0,rounding_size=0.2", facecolor="#0b1630",
                                     edgecolor=GOLD, lw=2, alpha=tab * 0.9, zorder=3))
        label(tax, xs[0], y0, "bacteria", 23, GOLD, tab)
        label(tax, xs[1], y0, "virus", 23, PURPLE, tab)
        for i, (name, b, v) in enumerate(rows):
            ra = ease(c.phase("math", 0.12 + 0.2 * i, 0.3 + 0.2 * i))
            y = y0 - dy * (i + 1)
            tax.plot([-2.85, 2.85], [y + dy / 2, y + dy / 2], color=GREY, lw=1, alpha=tab * 0.6, zorder=4)
            last = (i == 2)
            label(tax, -2.85, y, name, 25, GOLD if last else WHITE, ra, ha="left")
            label(tax, xs[0], y, b, 40, GREEN, ra)
            label(tax, xs[1], y, v, 40, RED, ra)

    nt = ease(c.phase("math", 0.75, 0.95)) * (1 - ease(c.phase("cold", 0.0, 0.15)))
    if nt > 0.01:
        c.pill(0.5, 0.330, 0.52, 0.062, GOLD, alpha=nt, dark="#2a2000")
        c.text(0.5, 0.330, "NO TARGET", size=52, color=GOLD, alpha=nt)
    c.text(0.5, 0.352, "cold & flu = virus → no antibiotic", size=38, color=WHITE,
           alpha=ease(c.phase("cold", 0.1, 0.3)), max_w=0.9)
    c.steps([("misuse → RESISTANT bacteria", 0.45, GOLD)], ys=(0.290,), beat="cold")


# ── Hindi version (Hindi slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "विषाणु पर प्रतिजैविक क्यों नहीं?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":  ("प्रतिजैविक जीवाणुओं को मारते हैं। फिर ये ज़ुकाम ठीक क्यों नहीं करते?",
                  "प्रतिजैविक जीवाणु मारते हैं… फिर ज़ुकाम में बेअसर क्यों?"),
        "bact":  ("जीवाणु एक कोशिका है, जिसमें कोशिका भित्ति और अपने राइबोसोम होते हैं।",
                  f"जीवाणु = कोशिका: कोशिका भित्ति + अपने राइबोसोम ({BAC_RIBO}S)"),
        "wall":  ("पेनिसिलिन भित्ति बनने नहीं देता। और कोशिका फट जाती है।",
                  "पेनिसिलिन → भित्ति नहीं बनती → कोशिका फट जाती है!"),
        "ribo":  ("दूसरे प्रतिजैविक राइबोसोम जाम करते हैं। हमारी कोशिकाओं में भित्ति नहीं, और राइबोसोम अलग हैं।",
                  f"दूसरे: जीवाणु के राइबोसोम जाम। हमारी कोशिका: भित्ति नहीं, {HUMAN_RIBO}S राइबोसोम → सुरक्षित"),
        "virus": ("विषाणु में ये दोनों नहीं। बस प्रोटीन आवरण में डी एन ए या आर एन ए।",
                  "विषाणु: न भित्ति, न राइबोसोम — प्रोटीन आवरण में बस DNA या RNA"),
        "miss":  ("प्रतिजैविक को निशाना ही नहीं मिलता। विषाणु हमारे राइबोसोम से अपनी प्रतियाँ बनाता है।",
                  "प्रतिजैविक को निशाना नहीं मिला… विषाणु हमारे राइबोसोम से प्रतियाँ बनाता है"),
        "math":  ("न भित्ति, न राइबोसोम, तो कोई निशाना नहीं।",
                  "न भित्ति + न अपने राइबोसोम = कोई निशाना नहीं"),
        "cold":  ("ज़ुकाम विषाणु से होता है। प्रतिजैविक काम नहीं आते, और गलत इस्तेमाल जीवाणुओं को प्रतिरोधी बनाता है।",
                  "ज़ुकाम, फ़्लू = विषाणु → प्रतिजैविक बेकार। गलत इस्तेमाल → प्रतिरोधी जीवाणु"),
        "end":   ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                  "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""💊 WHY? (हिंदी) — प्रतिजैविक (एंटीबायोटिक) जीवाणु पर काम करते हैं, पर विषाणु पर क्यों नहीं?

🦠 जीवाणु एक जीवित कोशिका है — इसकी कोशिका भित्ति और अपने राइबोसोम ({BAC_RIBO}S) होते हैं।
प्रतिजैविक इन्हीं पर हमला करते हैं:
• पेनिसिलिन भित्ति बनने नहीं देता → जीवाणु फट जाता है
• दूसरे प्रतिजैविक राइबोसोम जाम करते हैं → प्रोटीन नहीं, वृद्धि नहीं
हमारी कोशिकाओं में भित्ति नहीं, और {HUMAN_RIBO}S राइबोसोम → वे बच जाती हैं ✅

🧬 विषाणु में न कोशिका भित्ति, न राइबोसोम — बस प्रोटीन आवरण में DNA या RNA।
यह हमारी कोशिका की मशीनरी से अपनी प्रतियाँ बनाता है → प्रतिजैविक को निशाना ही नहीं मिलता ❌

🤧 सामान्य ज़ुकाम और फ़्लू विषाणु से होते हैं — प्रतिजैविक इन्हें ठीक नहीं करते।
गलत इस्तेमाल से जीवाणु प्रतिरोधी बनते हैं। प्रतिजैविक सिर्फ़ डॉक्टर के कहने पर लें, और पूरा कोर्स करें।

मानव कल्याण में सूक्ष्मजीव · मानव स्वास्थ्य तथा रोग — कक्षा 12 जीव विज्ञान। 📘

💾 सेव करें · 📤 अपने परिवार के ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Antibiotics #Virus #Class12Biology #NEET""",
}
