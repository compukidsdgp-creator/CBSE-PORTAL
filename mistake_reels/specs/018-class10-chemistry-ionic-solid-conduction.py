# Mistake Bank #18 — generic "flip" scene.
_INK = "#0f172a"
_NA, _CL = "#7c3aed", "#16a34a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _ion(cx, cy, na):
    col, sym = (_NA, "+") if na else (_CL, "−")
    return (f'<circle cx="{cx}" cy="{cy}" r="20" fill="{col}"/>'
            f'<text x="{cx}" y="{cy + 10}" text-anchor="middle" font-size="30" font-weight="800" fill="#fff">{sym}</text>')


def _lattice(x0, y0):
    """Solid NaCl: Na⁺ and Cl⁻ alternating in a fixed grid."""
    return "".join(_ion(x0 + c * 48, y0 + r * 48, (r + c) % 2 == 0) for r in range(4) for c in range(4))


def _free(x0, y0):
    """Molten / dissolved NaCl: ions scattered, each with a motion arrow."""
    pts = [(0, 0, 1, 1), (95, 10, 0, -1), (175, -2, 1, 1), (20, 72, 0, 1), (110, 62, 1, 1), (190, 78, 0, 1),
           (60, 134, 1, -1), (150, 128, 0, 1)]
    out = ""
    for dx, dy, na, d in pts:
        cx, cy = x0 + dx, y0 + dy
        out += _ion(cx, cy, na)
        out += f'<path d="M{cx + 23 * d} {cy} h{16 * d}" stroke="#334155" stroke-width="3" marker-end="url(#m)"/>'
    return out


def _bulb(cx, cy, on):
    glow = (f'<circle cx="{cx}" cy="{cy}" r="44" fill="#fde047" opacity="0.45"/>' if on else "")
    return (glow + f'<circle cx="{cx}" cy="{cy}" r="28" fill="{"#facc15" if on else "#e2e8f0"}" stroke="#475569" stroke-width="3"/>'
            f'<rect x="{cx - 12}" y="{cy + 26}" width="24" height="16" rx="3" fill="#64748b"/>')


def _mark(cx, cy, sym, col):
    return (f'<circle cx="{cx}" cy="{cy}" r="22" fill="{col}"/>'
            f'<text x="{cx}" y="{cy + 10}" text-anchor="middle" font-size="30" font-weight="800" fill="#fff">{sym}</text>')


_DEFS = ('<defs><marker id="m" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto">'
         '<path d="M0 0 L8 4 L0 8z" fill="#334155"/></marker></defs>')

# front: the mistake — solid NaCl lights the bulb because "it has ions"
ION_SVG_WRONG = _svg(
    _lattice(290, 34)
    + '<text x="362" y="226" text-anchor="middle" font-size="26" font-weight="700" fill="#334155">solid NaCl</text>'
    + _bulb(620, 100, True)
    + '<text x="620" y="190" text-anchor="middle" font-size="28" font-weight="800" fill="#b91c1c">bulb glows?</text>'
    + _mark(760, 100, "✕", "#b91c1c"))

# back: solid — ions fixed, no current; molten / in water — ions move, conducts (NCERT)
ION_SVG_RIGHT = _svg(
    _DEFS
    + _lattice(50, 30)
    + _bulb(290, 90, False)
    + '<text x="190" y="222" text-anchor="middle" font-size="24" font-weight="700" fill="#b91c1c">solid: ions fixed</text>'
    + '<path d="M480 20 V210" stroke="#cbd5e1" stroke-width="3"/>'
    + _free(555, 34)
    + _bulb(860, 90, True)
    + '<text x="720" y="222" text-anchor="middle" font-size="24" font-weight="700" fill="#15803d">molten / in water: ions move</text>')

REEL = {
    "id": "class10-chemistry-ionic-solid-conduction",
    "number": 18,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": ION_SVG_WRONG, "svg_right": ION_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Ionic solids conducting electricity",
            "stamp": ("WRONG", "Ions in a solid<br>cannot move!"),
            "rule": ("Solid NaCl: ions fixed → no current", "Molten or in water: ions move → conducts"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Does solid NaCl conduct electricity?",
                      "wrong": "Yes — <s>because it has ions</s>",
                      "right": "No: in the solid, ions <mark>cannot move</mark>. It conducts only when molten or dissolved",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number eighteen!", "Top board-exam mistakes · #18"),
                ("hook", "Ionic solids conducting electricity!", "Ionic solids conducting electricity!"),
                ("setup", "Does solid sodium chloride conduct electricity?", "Does solid NaCl conduct electricity?"),
                ("wrong", "Yes, because it has ions? Wrong!", "“Yes, it has ions” — WRONG!"),
                ("right", "In the solid, ions are fixed. Molten or dissolved, they move and conduct.",
                 "Solid: ions fixed · molten or in water: ions move → conducts"),
                ("done", "Ions must move to conduct!", "Ions must move to conduct ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "ठोस आयनिक कंपाउंड को कंडक्टर मानना",
            "stamp": ("गलत!", "ठोस में आयन<br>चल नहीं सकते!"),
            "rule": ("ठोस NaCl: आयन फ़िक्स → करंट नहीं", "पिघला या पानी में घुला: आयन चलते → कंडक्ट"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "क्या ठोस NaCl बिजली कंडक्ट करता है?",
                      "wrong": "हाँ — <s>क्योंकि इसमें आयन हैं</s>",
                      "right": "नहीं: ठोस में आयन <mark>चल नहीं सकते</mark>। सिर्फ़ पिघलने या घुलने पर कंडक्ट करता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर एटीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #18"),
                ("hook", "ठोस आयनिक कंपाउंड को कंडक्टर मानना!", "ठोस आयनिक कंपाउंड को कंडक्टर मानना!"),
                ("setup", "क्या ठोस सोडियम क्लोराइड बिजली कंडक्ट करता है?", "क्या ठोस NaCl बिजली कंडक्ट करता है?"),
                ("wrong", "हाँ, क्योंकि इसमें आयन हैं? गलत!", "“हाँ, इसमें आयन हैं” — गलत!"),
                ("right", "ठोस में आयन फ़िक्स होते हैं। पिघलाने या पानी में घोलने पर ही आयन चलते हैं।",
                 "ठोस: आयन फ़िक्स · पिघला या पानी में घुला: आयन चलते → कंडक्ट"),
                ("done", "कंडक्ट करने के लिए आयन का चलना ज़रूरी!", "आयन चलें, तभी कंडक्ट ✓"),
            ],
        },
    },
}
