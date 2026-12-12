"""WHY? — Why is DNA copied continuously on one strand but in fragments on the other?  (Class 12 Biology)

NCERT (Class 12 Biology, Molecular Basis of Inheritance, 'The Machinery and the Enzymes'): DNA-dependent DNA
polymerases catalyse polymerisation only in ONE direction, 5′→3′. So at the replication fork, replication is
CONTINUOUS on the template with polarity 3′→5′ and DISCONTINUOUS on the template with polarity 5′→3′; the
discontinuously made fragments (Okazaki fragments) are later joined by DNA ligase.

Picture: a replication fork moving right. Top template 3′→5′ (left→right) → the new strand grows 5′→3′ TOWARDS the
fork, non-stop (leading). Bottom template 5′→3′ → the new strand must grow AWAY from the fork, so it is made in
short pieces each time more DNA opens (lagging), then sealed by ligase.
"""
import numpy as np
from matplotlib.patches import Ellipse, Polygon
from why_kit import ease, lerp, outline, CYAN, GOLD, PINK, GREEN, PURPLE, WHITE, LTGREY, GREY

TITLE = "Why is ONE DNA strand copied in PIECES?"
TAGS = "Class 12 Biology"
PLAN_RANK = 16
END_Y = 0.395
BEATS = [
    ("hook",    "Why is one new D N A strand copied in pieces?",
                "Why is one new DNA strand copied in PIECES?", 3.0),
    ("unzip",   "D N A unzips at the replication fork. The two strands run opposite ways.",
                "DNA unzips at the REPLICATION FORK. Its strands are ANTIPARALLEL.", 4.0),
    ("rule",    "D N A polymerase builds only from five prime to three prime.",
                "DNA POLYMERASE builds ONLY 5′ → 3′", 4.0),
    ("leading", "On the top strand, that direction follows the fork. One smooth leading strand.",
                "Template 3′→5′: building runs TOWARDS the fork → one smooth LEADING strand", 4.6),
    ("lagging", "On the bottom strand, it points away from the fork. So it keeps restarting.",
                "Template 5′→3′: building points AWAY from the fork → it keeps RESTARTING", 4.6),
    ("pieces",  "Short pieces, built backwards: Okazaki fragments. This is the lagging strand.",
                "Short pieces built backwards = OKAZAKI FRAGMENTS → the LAGGING strand", 4.8),
    ("ligase",  "D N A ligase then joins them into one strand.",
                "DNA LIGASE seals the gaps → one complete strand", 3.4),
    ("math",    "One way enzyme, opposite strands: continuous on one, fragments on the other.",
                "One-way enzyme + antiparallel strands → continuous vs DISCONTINUOUS", 4.8),
    ("end",     "Follow C B S E Mock for more why videos.",
                "Follow @cbsemock for more WHY? videos.", 3.0),
]
CAPTION = """🧬 WHY? — Why is DNA copied continuously on one strand but in FRAGMENTS on the other?

DNA unzips at the replication fork. Its two strands are antiparallel (5′→3′ and 3′→5′).
DNA polymerase has ONE rule: it builds a new strand only 5′ → 3′.

➡️ 3′→5′ template: 5′→3′ runs TOWARDS the fork → built non-stop = LEADING strand (continuous)
⬅️ 5′→3′ template: 5′→3′ points AWAY from the fork → built in short pieces = LAGGING strand (discontinuous)
Those short pieces = OKAZAKI FRAGMENTS 🧩 → joined by DNA LIGASE

One-way enzyme + antiparallel strands = continuous on one, discontinuous on the other. ✨

Molecular Basis of Inheritance — Class 12 Biology. Draw the replication fork in boards & NEET! 📘

💾 Save it · 📤 Share with your batchmates

🌐 Free notes & mock papers → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #DNAReplication #OkazakiFragments #LaggingStrand #Class12Biology #NEET #BoardExams"""

# ── picture labels in the reel's language (the Hindi build sets lang = "hi" in why_kit's G) ──
STEP1 = "polymerase only 5′→3′ + antiparallel strands"
STEP2 = "continuous on one, fragments on the other"
HI_LABELS = {
    "template 3′ → 5′": "टेम्पलेट 3′ → 5′",
    "template 5′ → 3′": "टेम्पलेट 5′ → 3′",
    "replication fork": "प्रतिकृति द्विशाख",
    "DNA polymerase builds ONLY 5′ → 3′": "DNA पॉलीमरेज़ केवल 5′ → 3′ बनाता है",
    "polymerase": "पॉलीमरेज़",
    "fork moves →": "द्विशाख आगे →",
    "LEADING strand: continuous": "लीडिंग रज्जुक: सतत",
    "builds AWAY from the fork ←": "द्विशाख से उल्टी दिशा में ←",
    "LAGGING strand: Okazaki fragments": "लैगिंग रज्जुक: ओकाज़ाकी खंड",
    "DNA ligase seals the gaps": "DNA लाइगेज़ खाली जगह जोड़ता है",
    STEP1: "पॉलीमरेज़ केवल 5′→3′ + प्रतिसमांतर रज्जुक",
    STEP2: "एक पर सतत, दूसरे पर टुकड़ों में",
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


# ── geometry (drawing units; camera width 7.0 → about ±2.64 tall) ──
X0, X1 = -2.75, 2.75          # DNA drawn between these x
Y_PAIR, Y_OPEN = 0.30, 1.35  # template height when paired / fully separated
Y_NEW = 0.85                # new strands sit here (paired to their template)
OPEN_W = 0.8                # width of the fork's Y-shaped opening
AHEAD = 0.65                # new strands can reach only this far behind the fork
FRAG = 1.0                  # length of one Okazaki fragment (picture units, schematic)
GAP = 0.07                  # nick between fragments before ligase
PRIME = 1.25                # a fragment grows this fast vs. the opening (finishes before the next one starts)
TEMPLATE_COL, LEAD_COL, LAG_COLS = "#9fb6d8", GREEN, (PINK, "#ff9fc8")
BOUNDS = [X0 + k * FRAG for k in range(6)]          # fragment k lies on [BOUNDS[k-1], BOUNDS[k]]


def fork(c):
    """x of the fork point: opens in 'unzip', moves in 'leading', waits in 'lagging', moves again in 'pieces'."""
    fx = lerp(X0, -1.1, ease(c.phase("unzip", 0.1, 0.7)))
    fx = lerp(fx, 0.35, ease(c.phase("leading", 0.15, 0.85)))
    return lerp(fx, X0 + 4 * FRAG + AHEAD, ease(c.phase("pieces", 0.05, 0.9)))


def template_y(x, fx):
    """Height of the top template at x (bottom template is the mirror image)."""
    d = fx - np.asarray(x, float)
    return np.where(d <= 0, Y_PAIR, np.where(d >= OPEN_W, Y_OPEN, Y_PAIR + (Y_OPEN - Y_PAIR) * (3 - 2 * np.clip(d / OPEN_W, 0, 1)) * np.clip(d / OPEN_W, 0, 1) ** 2))


def lagging_reach(c, fx):
    """How far the lagging-strand machinery has 'seen' the opened template: catches up during 'lagging', then follows."""
    e = fx - AHEAD
    if not c.at("lagging"):
        return X0
    return lerp(X0, e, ease(c.phase("lagging", 0.05, 0.95))) if not c.at("pieces") else e


def fragments(reach):
    """[(left, right, growing)] for each Okazaki fragment made so far (right end primed first, grows leftwards)."""
    out = []
    for k in range(1, len(BOUNDS)):
        r = BOUNDS[k]
        if reach < r:
            break
        n = min(FRAG, (reach - r) * PRIME)
        if n > 0.02:
            out.append((r - n, r, n < FRAG))
    return out


def arrow_tip(dax, x, y, direction, col, a, size=0.17):
    dax.add_patch(Polygon([[x, y + size * 0.75], [x, y - size * 0.75], [x + direction * size * 1.3, y]], closed=True,
                          facecolor=col, edgecolor="none", alpha=a, zorder=7))


def polymerase(dax, x, y, a):
    dax.add_patch(Ellipse((x, y), 0.5, 0.42, facecolor=PURPLE, edgecolor=WHITE, lw=1.5, alpha=0.9 * a, zorder=8))


def lab(dax, x, y, s, size, col, a, ha="center"):
    if a > 0.01:
        outline(dax.text(x, y, L(s), ha=ha, va="center", fontsize=size, color=col, fontweight="bold",
                         alpha=min(1, a), zorder=11))


def draw(c):
    if _lang() == "hi":
        _hindi_fonts()
    dax = c.area(0.0, 0.2, 6.4)
    a0 = ease(c.phase("hook", 0.05, 0.35))
    endf = 1 - 0.75 * ease(c.phase("end", 0.0, 0.3))          # dim the picture under the follow pill
    A = a0 * endf
    fx = fork(c)
    xs = np.linspace(X0, X1, 400)
    yt = template_y(xs, fx)

    # base-pair rungs: paired region (between the templates) and new pairs (template ↔ new strand)
    lead_e = X0 + (fx - AHEAD - X0) * ease(c.phase("leading", 0.0, 0.55)) if c.at("leading") else X0
    reach = lagging_reach(c, fx)
    frs = fragments(reach)
    for x in np.arange(X0 + 0.1, X1, 0.2):
        y = float(template_y(x, fx))
        if fx <= x:
            dax.plot([x, x], [-y, y], color=GREY, lw=2.2, alpha=A * 0.8, zorder=2)
        else:
            top_to = Y_NEW if x < lead_e else y - 0.16
            dax.plot([x, x], [y, top_to], color=GREY, lw=2.2, alpha=A * 0.8, zorder=2)
            covered = any(l <= x <= r for l, r, _ in frs)
            dax.plot([x, x], [-y, -Y_NEW if covered else -y + 0.16], color=GREY, lw=2.2, alpha=A * 0.8, zorder=2)

    # the two parent (template) strands
    for s in (1, -1):
        dax.plot(xs, s * yt, color=TEMPLATE_COL, lw=6, alpha=A, zorder=4, solid_capstyle="round")
    ua = A * ease(c.phase("unzip", 0.3, 0.6))
    yl = float(template_y(X0, fx))
    lab(dax, X0 - 0.25, yl, "3′", 22, TEMPLATE_COL, ua)
    lab(dax, X0 - 0.25, -yl, "5′", 22, TEMPLATE_COL, ua)
    lab(dax, X1 + 0.25, Y_PAIR + 0.1, "5′", 22, TEMPLATE_COL, ua)
    lab(dax, X1 + 0.25, -Y_PAIR - 0.1, "3′", 22, TEMPLATE_COL, ua)

    # labels above / below: template polarity first, then the name of the new strand
    lead_lab = ease(c.phase("leading", 0.45, 0.7))
    lab(dax, -0.8, 1.72, "template 3′ → 5′", 22, TEMPLATE_COL, ua * (1 - lead_lab))
    lab(dax, -0.8, 1.72, "LEADING strand: continuous", 23, LEAD_COL, A * lead_lab)
    lag_lab = ease(c.phase("pieces", 0.35, 0.6))
    away = ease(c.phase("lagging", 0.1, 0.35)) * (1 - lag_lab)
    lab(dax, -0.8, -1.75, "template 5′ → 3′", 22, TEMPLATE_COL, ua * (1 - ease(c.phase("lagging", 0.0, 0.1))))
    lab(dax, -0.8, -1.75, "builds AWAY from the fork ←", 22, PINK, A * away)
    lab(dax, -0.8, -1.75, "LAGGING strand: Okazaki fragments", 22, PINK, A * lag_lab)

    # fork name, then its motion
    fa = ease(c.phase("unzip", 0.5, 0.8)) * (1 - ease(c.phase("leading", 0.0, 0.15)))
    lab(dax, min(fx + 1.25, 1.9), Y_PAIR + 0.5, "replication fork", 21, WHITE, A * fa)
    ma = ease(c.phase("leading", 0.1, 0.25)) * (1 - ease(c.phase("ligase", 0.0, 0.3)))
    lab(dax, min(fx + 1.1, 2.4), Y_PAIR + 0.5, "fork moves →", 21, WHITE, A * ma)

    # the rule, as a badge that stays up
    ra = ease(c.phase("rule", 0.15, 0.45)) * (1 - ease(c.phase("math", 0.0, 0.3)))
    if ra > 0.01:
        c.pill(0.5, 0.795, 0.80, 0.042, PURPLE, alpha=A * ra, dark="#1a1030")
        c.text(0.5, 0.795, L("DNA polymerase builds ONLY 5′ → 3′"), size=26, color=WHITE, alpha=A * ra)
    pa = ease(c.phase("rule", 0.3, 0.6))
    if c.at("rule") and not c.at("leading"):
        polymerase(dax, X0 + 0.25, Y_NEW, A * pa)
        lab(dax, X0 + 0.05, 0.0, "polymerase", 21, PURPLE, A * pa, ha="left")

    # leading strand: one continuous piece, 5′ at the left, 3′ end chasing the fork
    if lead_e > X0 + 0.05:
        dax.plot([X0, lead_e], [Y_NEW, Y_NEW], color=LEAD_COL, lw=7, alpha=A, zorder=6, solid_capstyle="butt")
        arrow_tip(dax, lead_e, Y_NEW, +1, LEAD_COL, A)
        if not c.at("ligase"):
            polymerase(dax, lead_e + 0.2, Y_NEW, A)

    # lagging strand: Okazaki fragments, each built right → left (its 3′ end points away from the fork)
    seal = ease(c.phase("ligase", 0.15, 0.7))
    growing = [f for f in frs if f[2]]
    for k, (l, r, g) in enumerate(frs):
        col = LAG_COLS[k % 2] if seal < 0.5 else PINK
        nick = GAP * (1 - seal) if l > X0 + 0.01 else 0.0       # nick at the left joint, closed by ligase
        tip = 0.17 * (1 - seal)                                 # room for the arrow head, gone once sealed
        dax.plot([l + nick + tip, r], [-Y_NEW, -Y_NEW], color=col, lw=7, alpha=A, zorder=6, solid_capstyle="butt")
        if seal < 0.95:
            arrow_tip(dax, l + nick + tip, -Y_NEW, -1, col, A * (1 - seal))
    if growing and not c.at("ligase"):
        l = growing[-1][0]
        polymerase(dax, l - 0.05, -Y_NEW, A)

    # ligase: gold sparks where the nicks were
    if c.at("ligase") and not c.at("end"):
        la = ease(c.phase("ligase", 0.05, 0.3)) * (1 - ease(c.phase("math", 0.0, 0.3)))
        for l, r, g in frs:
            if l > X0 + 0.01:
                f = ease(c.phase("ligase", 0.15, 0.7))
                dax.scatter([l], [-Y_NEW], s=220 * (1 - abs(2 * f - 1)) + 40, color=GOLD, alpha=A * la,
                            zorder=9, edgecolors="none")
        lab(dax, -0.8, -2.2, "DNA ligase seals the gaps", 23, GOLD, A * la)

    c.steps([(L(STEP1), 0.05, WHITE), (L(STEP2), 0.4, GOLD)], ys=(0.345, 0.290))


# ── Hindi version (Hindi slot; voice: Indic Parler-TTS "rohit") ──
HINDI = {
    "title": "DNA रज्जुक टुकड़ों में क्यों?",
    "end_text": "और WHY? वीडियो के लिए फ़ॉलो करें",
    "beats": {
        "hook":    ("डी एन ए का एक नया रज्जुक टुकड़ों में क्यों बनता है?",
                    "DNA का एक नया रज्जुक टुकड़ों में क्यों?"),
        "unzip":   ("डी एन ए प्रतिकृति द्विशाख पर खुलता है। दोनों रज्जुक उल्टी दिशाओं में चलते हैं।",
                    "DNA प्रतिकृति द्विशाख पर खुलता है। रज्जुक प्रतिसमांतर हैं।"),
        "rule":    ("डी एन ए पॉलीमरेज़ सिर्फ़ फ़ाइव प्राइम से थ्री प्राइम दिशा में बनाता है।",
                    "DNA पॉलीमरेज़ सिर्फ़ 5′ → 3′ बनाता है"),
        "leading": ("ऊपर वाले रज्जुक पर यह दिशा द्विशाख के साथ चलती है। एक लगातार लीडिंग रज्जुक।",
                    "टेम्पलेट 3′→5′: द्विशाख की ओर → एक लगातार लीडिंग रज्जुक"),
        "lagging": ("नीचे वाले रज्जुक पर यह दिशा द्विशाख से उल्टी है। इसलिए बार-बार नई शुरुआत।",
                    "टेम्पलेट 5′→3′: द्विशाख से उल्टी → बार-बार नई शुरुआत"),
        "pieces":  ("पीछे की ओर बने छोटे टुकड़े, ओकाज़ाकी खंड। यही लैगिंग रज्जुक है।",
                    "पीछे की ओर छोटे टुकड़े = ओकाज़ाकी खंड → लैगिंग रज्जुक"),
        "ligase":  ("फिर डी एन ए लाइगेज़ इन्हें जोड़कर एक रज्जुक बना देता है।",
                    "DNA लाइगेज़ खाली जगह जोड़ता है → एक पूरा रज्जुक"),
        "math":    ("एक दिशा वाला एंज़ाइम, उल्टी दिशा के रज्जुक। एक पर सतत, दूसरे पर असतत।",
                    "एक दिशा वाला एंज़ाइम + प्रतिसमांतर रज्जुक → सतत और असतत"),
        "end":     ("और ऐसे ही व्हाई वीडियो के लिए सी बी एस ई मॉक को फ़ॉलो करें।",
                    "और WHY? वीडियो के लिए @cbsemock को फ़ॉलो करें"),
    },
    "caption": """🧬 WHY? (हिंदी) — DNA प्रतिकृति में एक रज्जुक लगातार और दूसरा टुकड़ों में क्यों बनता है?

DNA प्रतिकृति द्विशाख पर खुलता है। इसके दोनों रज्जुक प्रतिसमांतर हैं (5′→3′ और 3′→5′)।
DNA पॉलीमरेज़ का एक ही नियम: नया रज्जुक सिर्फ़ 5′ → 3′ दिशा में बनता है।

➡️ 3′→5′ टेम्पलेट: 5′→3′ दिशा द्विशाख की ओर → लगातार बनता है = लीडिंग रज्जुक (सतत)
⬅️ 5′→3′ टेम्पलेट: 5′→3′ दिशा द्विशाख से उल्टी → छोटे टुकड़ों में बनता है = लैगिंग रज्जुक (असतत)
ये छोटे टुकड़े = ओकाज़ाकी खंड 🧩 → DNA लाइगेज़ इन्हें जोड़ता है

एक दिशा वाला एंज़ाइम + प्रतिसमांतर रज्जुक = एक पर सतत, दूसरे पर असतत। ✨

कक्षा 12 जीव विज्ञान — वंशागति का आणविक आधार। बोर्ड और NEET में प्रतिकृति द्विशाख का चित्र ज़रूर बनाएँ! 📘

💾 सेव करें · 📤 अपने बायो ग्रुप में शेयर करें

🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in
📲 Telegram: t.me/cbsemockportal

#WhySeries #CBSEMock #HindiMedium #DNAReplication #Class12Biology #NEET""",
}
