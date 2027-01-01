"""WHY? — Why doesn't your heart get tired like your arm muscles?  (Class 10 Life Processes: heart + respiration)

Facts (NCERT): heart ~72 beats/min; one cardiac cycle ~0.8 s, ventricles contract ~0.3 s and relax ~0.5 s;
lack of oxygen in muscle cells -> pyruvate -> lactic acid, whose build-up causes cramps (Class 10 Life Processes).
Heart muscle cells: mitochondria fill roughly a third of the cell volume; the heart's own (coronary) arteries
fill mainly while it relaxes. Framing: the "myth" is that the heart never rests — it rests after every beat.
"""
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle
from why_kit import ease, lerp, outline, back_out, CYAN, GOLD, PINK, GREEN, PURPLE, NAVY, WHITE, LTGREY, GREY

# ---- every number computed here ----
BPM = 72
BEATS_PER_DAY = BPM * 60 * 24                     # 103,680
assert BEATS_PER_DAY > 100_000                    # "over a lakh a day"
CYCLE, SQUEEZE, RELAX = 0.8, 0.3, 0.5             # NCERT cardiac cycle (s)
assert abs(SQUEEZE + RELAX - CYCLE) < 1e-9
assert abs(60 / BPM - CYCLE) < 0.05               # 0.83 s at 72 bpm ≈ 0.8 s
def _indian(n):
    s = str(n); head, tail = s[:-3], s[-3:]
    while len(head) > 2:
        tail = head[-2:] + "," + tail; head = head[:-2]
    return (head + "," + tail) if head else tail


BEATS_DAY_TXT = _indian(BEATS_PER_DAY)             # "1,03,680"
RELAX_PCT = int(100 * RELAX / CYCLE)              # 62 % of every beat is relaxation
SQ_FRAC = SQUEEZE / CYCLE                         # 0.375 of the timeline bar

TITLE = "Why doesn't your HEART get tired?"
TAGS = "Class 10 Science"
PLAN_RANK = 33
BEATS = [
    ("hook",   "Your heart beats over a lakh times a day. Your arms tire in minutes. Why not the heart?",
               "Heart: 1 lakh+ beats a DAY. Arms tire in MINUTES. Why doesn't the heart get tired?", 4.6),
    ("rest",   "Secret one: it rests after every beat. Squeeze point three seconds, relax point five.",
               f"Secret 1: it DOES rest! Every beat: squeeze {SQUEEZE} s, relax {RELAX} s — relaxed {RELAX_PCT}% of the time.", 5.6),
    ("mito",   "Secret two: heart cells are packed with mitochondria. Nonstop energy.",
               "Secret 2: heart cells are PACKED with MITOCHONDRIA (about ⅓ of each cell) → nonstop ATP.", 5.4),
    ("blood",  "Secret three: its own arteries bring oxygen, filling while it relaxes.",
               "Secret 3: its OWN arteries bring fresh O₂ — they fill while the heart RELAXES.", 5.4),
    ("arm",    "In hard exercise, your arm runs short of oxygen and switches to anaerobic respiration.",
               "Hard exercise: the ARM runs short of O₂ → ANAEROBIC respiration.", 5.2),
    ("lactic", "Lactic acid builds up and causes cramps. The arm must stop.",
               "→ LACTIC ACID builds up → CRAMPS → the arm must STOP.", 4.6),
    ("math",   "The heart rests every beat and never runs short of oxygen. No lactic acid, no tiredness.",
               "Heart: rest every beat + nonstop O₂ → stays AEROBIC → no lactic acid, no tiredness.", 5.6),
    ("end",    "Follow C B S E Mock for more why videos.",
               "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = f"""❤️ WHY? — Your heart beats {BEATS_DAY_TXT} times a day. Why doesn't it get tired like your arm muscles?

3 secrets of heart muscle:
1️⃣ It DOES rest — after every beat! Ventricles squeeze ~{SQUEEZE} s, relax ~{RELAX} s (one beat ≈ {CYCLE} s)
2️⃣ Heart cells are packed with MITOCHONDRIA (about ⅓ of each cell) → nonstop ATP 🔋
3️⃣ Its OWN arteries bring fresh O₂ — they fill while the heart relaxes 🩸

💪 Arm muscle in hard exercise: O₂ runs short → anaerobic respiration
→ LACTIC ACID builds up → cramps → you have to stop.

A healthy heart stays aerobic → no lactic acid build-up → no tiredness ✅

Life Processes (heart + respiration) — Class 10 Science. 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #Heart #Respiration #LacticAcid #Class10Science #CBSE #BoardExams"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
BEAT_TXT = f"one beat ≈ {CYCLE} s"
SQ_TXT = f"squeeze {SQUEEZE} s"
RX_TXT = f"relax {RELAX} s ({RELAX_PCT}%)"
STEP1, STEP2 = "rest every beat + nonstop O₂", "always aerobic → no lactic acid"
HI_LABELS = {
    "HEART": "हृदय", "ARM MUSCLE": "बाँह की पेशी", "energy: full": "ऊर्जा: पूरी", "energy: tiring…": "ऊर्जा: घट रही…",
    "energy: STOP": "ऊर्जा: रुको!", "CRAMP!": "ऐंठन!",
    BEAT_TXT: f"एक धड़कन ≈ {CYCLE} s", SQ_TXT: f"सिकुड़न {SQUEEZE} s", RX_TXT: f"आराम {RELAX} s ({RELAX_PCT}%)",
    "heart cell: PACKED": "हृदय कोशिका: भरी हुई", "arm cell: fewer": "बाँह कोशिका: कम",
    "own arteries": "अपनी धमनियाँ", "O₂ nonstop ✓": "O₂ लगातार ✓", "AEROBIC ✓": "वायवीय ✓",
    "O₂ runs short": "O₂ कम पड़ी", "→ anaerobic": "→ अवायवीय", "→ lactic acid": "→ लैक्टिक अम्ल",
    STEP1: "हर धड़कन पर आराम + लगातार O₂", STEP2: "सदा वायवीय → लैक्टिक अम्ल नहीं",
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
    """Devanagari fallback after the house Latin font (matplotlib ≥ 3.11 shapes Devanagari)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    from pathlib import Path
    f = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "NotoSansDevanagari-Bold.ttf"
    if "CBSEMock Deva" not in {x.name for x in fm.fontManager.ttflist}:
        fm.fontManager.addfont(str(f))
    fam = list(plt.rcParams["font.family"])
    if "CBSEMock Deva" not in fam:
        plt.rcParams["font.family"] = fam[:1] + ["CBSEMock Deva"] + fam[1:]


HEART = (-1.6, 1.12)
ARM = (1.6, 1.12)
RED, DKRED, MITO, LACTIC = "#ff4d5e", "#8a1c2b", "#ff9f43", "#c8f25a"

_t = np.linspace(0, 2 * np.pi, 220)
_HX = 16 * np.sin(_t) ** 3
_HY = 13 * np.cos(_t) - 5 * np.cos(2 * _t) - 2 * np.cos(3 * _t) - np.cos(4 * _t)
_HX, _HY = _HX / 34.0, (_HY + 2.5) / 34.0          # ~1 unit wide, centred

# mitochondria in a cell box: a third of the heart cell's area, computed
CELL_W, CELL_H = 2.6, 0.95
MITO_W, MITO_H = 0.26, 0.12
N_HEART = round((CELL_W * CELL_H / 3) / (np.pi / 4 * MITO_W * MITO_H))   # ≈ 33 → about ⅓ of the cell
N_ARM = 5                                                              # "fewer" (no number claimed)
_rng = np.random.default_rng(3)


def _spots(n, rng):
    cols = int(np.ceil(np.sqrt(n * CELL_W / CELL_H)))
    rows = int(np.ceil(n / cols))
    pts = []
    for k in range(n):
        i, j = k % cols, k // cols
        x = -CELL_W / 2 + (i + 0.5) * CELL_W / cols + rng.uniform(-0.03, 0.03)
        y = -CELL_H / 2 + (j + 0.5) * CELL_H / rows + rng.uniform(-0.03, 0.03)
        pts.append((x, y))
    return pts


HEART_SPOTS = _spots(N_HEART, _rng)
ARM_SPOTS = [(-0.9, 0.18), (-0.2, -0.2), (0.45, 0.22), (0.95, -0.15), (0.1, 0.25)][:N_ARM]


def beat_phase(t):
    """0..1 through one 0.8 s cardiac cycle; the first SQ_FRAC is the squeeze."""
    return (t % CYCLE) / CYCLE


def heart_scale(t):
    ph = beat_phase(t)
    return 1.0 - 0.10 * np.sin(np.pi * ph / SQ_FRAC) if ph < SQ_FRAC else 1.0


def draw_heart(dax, a, s, arteries=0.0, t=0.0):
    cx, cy = HEART
    k = 1.55 * s
    dax.add_patch(Polygon(np.c_[cx + _HX * k, cy + _HY * k], closed=True, facecolor=RED, edgecolor=DKRED, lw=4,
                          alpha=a, zorder=5))
    dax.add_patch(Ellipse((cx - 0.25 * k, cy + 0.18 * k), 0.22 * k, 0.14 * k, angle=30, color="white",
                          alpha=0.35 * a, zorder=6))
    if arteries > 0:
        # the heart's own (coronary) arteries over its surface, with O2 flowing in
        paths = [[(-0.02, 0.34), (-0.20, 0.22), (-0.32, 0.02), (-0.24, -0.20)],
                 [(0.02, 0.34), (0.22, 0.20), (0.30, -0.02), (0.18, -0.24)]]
        relaxed = beat_phase(t) >= SQ_FRAC
        for p in paths:
            p = np.array(p)
            xs, ys = cx + p[:, 0] * k, cy + p[:, 1] * k
            dax.plot(xs, ys, color=GOLD, lw=4, alpha=0.85 * a * arteries, zorder=7, solid_capstyle="round")
            for m in range(3):
                f = ((t * 0.9 + m / 3) % 1.0)
                seg = min(2, int(f * 3)); u = f * 3 - seg
                x = lerp(xs[seg], xs[seg + 1], u); y = lerp(ys[seg], ys[seg + 1], u)
                dax.add_patch(Circle((x, y), 0.065, color=CYAN, alpha=a * arteries * (1.0 if relaxed else 0.35),
                                     zorder=8))


def draw_arm(dax, a, contract, lactic=0.0, o2=1.0, t=0.0):
    cx, cy = ARM
    # bones/tendons either side
    for sx in (-1, 1):
        dax.add_patch(FancyBboxPatch((cx + sx * 1.25 - 0.12, cy - 0.12), 0.24, 0.24,
                                     boxstyle="round,pad=0,rounding_size=0.08", facecolor=LTGREY, edgecolor="none",
                                     alpha=a * 0.8, zorder=4))
    w = 1.95 * (1 - 0.14 * contract)
    h = 0.85 * (1 + 0.32 * contract)
    dax.plot([cx - 1.25, cx - w / 2], [cy, cy], color=LTGREY, lw=5, alpha=a * 0.8, zorder=4)
    dax.plot([cx + w / 2, cx + 1.25], [cy, cy], color=LTGREY, lw=5, alpha=a * 0.8, zorder=4)
    dax.add_patch(Ellipse((cx, cy), w, h, facecolor="#e0565b", edgecolor=DKRED, lw=4, alpha=a, zorder=5))
    for dy in (-0.18, 0.0, 0.18):     # muscle fibres
        dax.plot([cx - w * 0.36, cx + w * 0.36], [cy + dy * h / 0.85, cy + dy * h / 0.85], color=DKRED, lw=1.6,
                 alpha=a * 0.55, zorder=6)
    if o2 > 0.01:
        for m in range(4):
            f = (t * 0.6 + m / 4) % 1.0
            dax.add_patch(Circle((lerp(cx - 1.1, cx - 0.2, f), cy + 0.62 - 0.5 * f), 0.065, color=CYAN,
                                 alpha=a * o2 * (1 - f * 0.6), zorder=7))
    if lactic > 0.01:
        n = int(14 * lactic)
        rng = np.random.default_rng(11)
        for k in range(n):
            x = cx + rng.uniform(-0.38, 0.38) * w; y = cy + rng.uniform(-0.28, 0.28) * h
            dax.add_patch(Circle((x, y), 0.06, color=LACTIC, alpha=a, zorder=7))


def bar(dax, x, y, level, col, a):
    dax.add_patch(FancyBboxPatch((x - 1.1, y - 0.11), 2.2, 0.22, boxstyle="round,pad=0,rounding_size=0.1",
                                 facecolor="#1a2238", edgecolor=LTGREY, lw=1.5, alpha=a, zorder=5))
    if level > 0.01:
        dax.add_patch(FancyBboxPatch((x - 1.1, y - 0.11), 2.2 * level, 0.22, boxstyle="round,pad=0,rounding_size=0.1",
                                     facecolor=col, edgecolor="none", alpha=a, zorder=6))


def cell(dax, cx, cy, spots, a, label, col):
    dax.add_patch(FancyBboxPatch((cx - CELL_W / 2, cy - CELL_H / 2), CELL_W, CELL_H,
                                 boxstyle="round,pad=0,rounding_size=0.15", facecolor="#3a1622", edgecolor=RED, lw=2.5,
                                 alpha=a, zorder=5))
    for (x, y) in spots:
        dax.add_patch(Ellipse((cx + x, cy + y), MITO_W, MITO_H, facecolor=MITO, edgecolor="#7a3d00", lw=1,
                              alpha=a, zorder=6))
    outline(dax.text(cx, cy + CELL_H / 2 + 0.2, L(label), ha="center", fontsize=21, color=col, fontweight="bold",
                     alpha=a, zorder=8))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.0, 6.4)
    t = c.t
    a0 = ease(c.phase("hook", 0.05, 0.3))
    end = ease(c.phase("end", 0.0, 0.3))
    if a0 <= 0:
        return
    t_l0 = c.beat("hook")["start"]
    t_l1 = c.beat("lactic")["start"]
    tire = ease(min(1.0, max(0.0, (t - t_l0) / (t_l1 - t_l0))))          # slow tiring up to the lactic beat
    lac = ease(c.phase("lactic", 0.05, 0.6))
    stop = ease(c.phase("lactic", 0.6, 1.0))

    # ---- heart (left) and arm muscle (right) ----
    art = ease(c.phase("blood", 0.1, 0.4))
    draw_heart(dax, a0, heart_scale(t), arteries=art, t=t)
    rep_T = lerp(1.4, 2.6, tire)
    contract = (0.5 - 0.5 * np.cos(2 * np.pi * (t - t_l0) / rep_T)) * (1 - stop)
    o2_arm = 1.0 - 0.85 * ease(c.phase("arm", 0.2, 0.6))
    draw_arm(dax, a0, contract, lactic=lac, o2=o2_arm, t=t)
    outline(dax.text(HEART[0], 1.98, L("HEART"), ha="center", fontsize=26, color=PINK, fontweight="bold", alpha=a0, zorder=9))
    outline(dax.text(ARM[0], 1.98, L("ARM MUSCLE"), ha="center", fontsize=26, color=LTGREY, fontweight="bold", alpha=a0,
                     zorder=9))
    # energy bars
    bar(dax, HEART[0], 0.05, 1.0, GREEN, a0)
    arm_lvl = 1.0 - 0.40 * tire - 0.45 * lac
    arm_col = GREEN if arm_lvl > 0.6 else (GOLD if arm_lvl > 0.3 else RED)
    bar(dax, ARM[0], 0.05, arm_lvl, arm_col, a0)
    outline(dax.text(HEART[0], -0.38, L("energy: full"), ha="center", fontsize=20, color=GREEN, fontweight="bold",
                     alpha=a0, zorder=9))
    outline(dax.text(ARM[0], -0.38, L("energy: tiring…" if arm_lvl > 0.3 else "energy: STOP"), ha="center", fontsize=20,
                     color=arm_col, fontweight="bold", alpha=a0, zorder=9))
    if lac > 0.3:
        outline(dax.text(ARM[0], 0.36, L("CRAMP!"), ha="center", fontsize=28, color=LACTIC, fontweight="bold",
                         alpha=a0 * ease((lac - 0.3) / 0.4), zorder=10))

    # ---- lower panel, changes per beat ----
    pa = a0 * (1 - end)
    ra = ease(c.phase("rest", 0.05, 0.25)) * (1 - ease(c.phase("mito", 0.0, 0.15)))
    if ra > 0.01:
        x0, x1, y = -2.8, 2.8, -1.55
        xs = lerp(x0, x1, SQ_FRAC)
        dax.add_patch(Rectangle((x0, y - 0.2), xs - x0, 0.4, facecolor=PINK, edgecolor="none", alpha=pa * ra, zorder=5))
        dax.add_patch(Rectangle((xs, y - 0.2), x1 - xs, 0.4, facecolor=CYAN, edgecolor="none", alpha=pa * ra * 0.8,
                                zorder=5))
        cur = lerp(x0, x1, beat_phase(t))
        dax.plot([cur, cur], [y - 0.32, y + 0.32], color=WHITE, lw=4, alpha=pa * ra, zorder=7)
        outline(dax.text(0, -0.95, L(BEAT_TXT), ha="center", fontsize=22, color=WHITE, fontweight="bold",
                         alpha=pa * ra, zorder=8))
        outline(dax.text((x0 + xs) / 2, -2.15, L(SQ_TXT), ha="center", fontsize=21, color=PINK,
                         fontweight="bold", alpha=pa * ra, zorder=8))
        outline(dax.text((xs + x1) / 2, -2.15, L(RX_TXT), ha="center", fontsize=21, color=CYAN,
                         fontweight="bold", alpha=pa * ra, zorder=8))
    ma = ease(c.phase("mito", 0.05, 0.3)) * (1 - ease(c.phase("blood", 0.0, 0.15)))
    if ma > 0.01:
        ha = ease(c.phase("mito", 0.05, 0.5))
        cell(dax, HEART[0], -1.75, HEART_SPOTS[:max(1, int(N_HEART * ha))], pa * ma, "heart cell: PACKED", MITO)
        aa = ease(c.phase("mito", 0.45, 0.7))
        if aa > 0.01:
            cell(dax, ARM[0], -1.75, ARM_SPOTS, pa * ma * aa, "arm cell: fewer", LTGREY)
    la = ease(c.phase("blood", 0.15, 0.4))
    if la > 0.01:
        lines = [("own arteries", GOLD, "blood"), ("O₂ nonstop ✓", CYAN, "blood")]
        if c.at("math"):
            lines.append(("AEROBIC ✓", GREEN, "math"))
        for i, (s, col, bt) in enumerate(lines):
            al = ease(c.phase(bt, 0.15 + 0.2 * (i % 2 if bt == "blood" else 0), 0.45)) if bt == "blood" else \
                ease(c.phase("math", 0.1, 0.35))
            outline(dax.text(HEART[0], -1.05 - 0.55 * i, L(s), ha="center", fontsize=23, color=col, fontweight="bold",
                             alpha=pa * al, zorder=8))
    aa = ease(c.phase("arm", 0.2, 0.45))
    if aa > 0.01:
        rows = [("O₂ runs short", CYAN, ease(c.phase("arm", 0.2, 0.45))),
                ("→ anaerobic", GOLD, ease(c.phase("arm", 0.5, 0.75))),
                ("→ lactic acid", LACTIC, ease(c.phase("lactic", 0.05, 0.3)))]
        for i, (s, col, al) in enumerate(rows):
            if al > 0.01:
                outline(dax.text(ARM[0], -1.05 - 0.55 * i, L(s), ha="center", fontsize=23, color=col, fontweight="bold",
                                 alpha=pa * al, zorder=8))

    c.steps([(L(STEP1), 0.0, WHITE),
             (L(STEP2), 0.35, GOLD)], ys=(0.352, 0.290))


HINDI = {
    "title": "दिल क्यों नहीं थकता?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":   ("दिल दिन में एक लाख से ज़्यादा बार धड़कता है। बाँहें मिनटों में थकती हैं। दिल क्यों नहीं?",
                   "दिल: दिन में 1 लाख+ धड़कनें। बाँहें मिनटों में थकती हैं। दिल क्यों नहीं थकता?"),
        "rest":   ("पहला राज़: हर धड़कन के बाद दिल आराम करता है। दशमलव तीन सेकंड सिकुड़न, दशमलव पाँच आराम।",
                   f"राज़ 1: दिल आराम करता है! हर धड़कन: सिकुड़न {SQUEEZE} s, आराम {RELAX} s — {RELAX_PCT}% समय आराम।"),
        "mito":   ("दूसरा राज़: दिल की कोशिकाएँ माइटोकॉन्ड्रिया से भरी हैं। लगातार ऊर्जा।",
                   "राज़ 2: दिल की कोशिकाएँ माइटोकॉन्ड्रिया से भरी (लगभग ⅓ कोशिका) → लगातार ATP"),
        "blood":  ("तीसरा राज़: दिल की अपनी धमनियाँ ऑक्सीजन लाती हैं, और आराम के समय भरती हैं।",
                   "राज़ 3: दिल की अपनी धमनियाँ ताज़ा O₂ लाती हैं — दिल के आराम के समय भरती हैं।"),
        "arm":    ("ज़ोरदार कसरत में बाँह को ऑक्सीजन कम पड़ती है, तो वह अवायवीय श्वसन करने लगती है।",
                   "बाँह की पेशी, ज़ोरदार कसरत: O₂ कम → अवायवीय श्वसन"),
        "lactic": ("लैक्टिक अम्ल जमा होता है और ऐंठन होती है। बाँह को रुकना पड़ता है।",
                   "→ लैक्टिक अम्ल जमा → ऐंठन (क्रैम्प) → बाँह को रुकना पड़ता है"),
        "math":   ("दिल हर धड़कन पर आराम करता है, ऑक्सीजन कभी कम नहीं। न लैक्टिक अम्ल, न थकान।",
                   "दिल: हर धड़कन पर आराम + लगातार O₂ → वायवीय श्वसन → न लैक्टिक अम्ल, न थकान"),
        "end":    ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                   "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": f"""❤️ WHY? (हिंदी) — दिल दिन में {BEATS_DAY_TXT} बार धड़कता है। फिर भी बाँह की पेशियों की तरह थकता क्यों नहीं?

हृदय पेशी के 3 राज़:
1️⃣ दिल आराम करता है — हर धड़कन के बाद! निलय ~{SQUEEZE} s सिकुड़ते हैं, ~{RELAX} s आराम (एक धड़कन ≈ {CYCLE} s)
2️⃣ दिल की कोशिकाएँ माइटोकॉन्ड्रिया से भरी हैं (लगभग ⅓ कोशिका) → लगातार ATP 🔋
3️⃣ दिल की अपनी धमनियाँ ताज़ा O₂ लाती हैं — दिल के आराम के समय भरती हैं 🩸

💪 ज़ोरदार कसरत में बाँह की पेशी: O₂ कम → अवायवीय श्वसन
→ लैक्टिक अम्ल जमा → ऐंठन (क्रैम्प) → रुकना पड़ता है।

स्वस्थ दिल वायवीय श्वसन करता रहता है → लैक्टिक अम्ल जमा नहीं → थकान नहीं ✅

जैव प्रक्रम (हृदय + श्वसन) — कक्षा 10 विज्ञान। 📘

💾 सेव करें · 📤 अपने साथियों के साथ शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #Heart #Respiration #LacticAcid #Class10Science #BoardExams""",
}
