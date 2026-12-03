# Mistake Bank #20 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _tube(x, kind, rusted):
    """Test tube (top at y=20, bottom at y=170) with an iron nail.
    kind: 'A' tap water open to air, 'B' boiled distilled water + oil layer, 'C' anhydrous CaCl2, corked (dry air)."""
    out = ""
    if kind in ("A", "B"):   # water up to y=80
        out += f'<path d="M{x} 80 H{x + 60} V150 a30 30 0 0 1 -60 0 Z" fill="#7dd3fc" opacity="0.75"/>'
    if kind == "B":          # oil layer
        out += f'<rect x="{x}" y="66" width="60" height="14" fill="#facc15"/>'
    if kind == "C":          # CaCl2 at the bottom, cork on top
        out += (f'<path d="M{x} 140 H{x + 60} V150 a30 30 0 0 1 -60 0 Z" fill="#e2e8f0"/>'
                + "".join(f'<circle cx="{x + 10 + i * 10}" cy="{150 + (i % 2) * 8}" r="4" fill="#94a3b8"/>' for i in range(5))
                + f'<rect x="{x - 4}" y="8" width="68" height="22" rx="4" fill="#a16207"/>')
    # nail: head + shank (C's nail hangs above the CaCl2)
    top, bot = (40, 128) if kind == "C" else (50, 168)
    col = "#b45309" if rusted else "#64748b"
    out += (f'<rect x="{x + 18}" y="{top}" width="24" height="7" rx="2" fill="{col}"/>'
            f'<path d="M{x + 26} {top + 7} H{x + 34} V{bot - 10} L{x + 30} {bot} L{x + 26} {bot - 10} Z" fill="{col}"/>')
    if rusted:
        out += "".join(f'<circle cx="{x + 30 + dx}" cy="{cy}" r="4" fill="#9a3412"/>' for dx, cy in ((-5, 90), (5, 115), (-4, 140)))
    # glass
    out += f'<path d="M{x} 20 V150 a30 30 0 0 0 60 0 V20" fill="none" stroke="#334155" stroke-width="4"/>'
    return out


def _label(x, l1, l2, ok):
    col = "#b45309" if ok else "#475569"
    return (f'<text x="{x}" y="88" font-size="26" font-weight="700" fill="{_INK}">{l1}</text>'
            f'<text x="{x}" y="132" font-size="28" font-weight="800" fill="{col}">{l2}</text>')


# front: the mistake — a nail in water with no air (boiled water + oil) "should rust"
RUST_SVG_WRONG = _svg(
    _tube(250, "B", False)
    + '<text x="340" y="76" font-size="28" font-weight="700" fill="#0f172a">Boiled water + oil layer</text>'
    + '<text x="340" y="116" font-size="28" font-weight="700" fill="#0f172a">(water, but no air)</text>'
    + '<text x="340" y="164" font-size="32" font-weight="800" fill="#b91c1c">“It rusts”? ✕</text>')

# back: NCERT activity — only tube A (air + water) rusts
RUST_SVG_RIGHT = _svg(
    _tube(20, "A", True) + _label(92, "A: air + water", "Rusts", True)
    + _tube(340, "B", False) + _label(412, "B: water only", "No rust", False)
    + _tube(660, "C", False) + _label(732, "C: dry air only", "No rust", False))

REEL = {
    "id": "class10-chemistry-rusting-air-water",
    "number": 20,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": RUST_SVG_WRONG, "svg_right": RUST_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Rusting needs only water",
            "stamp": ("WRONG", "Water alone<br>does not rust iron!"),
            "rule": ("Rusting needs air + water", "Missing either → no rust"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "What does iron need to rust?",
                      "wrong": "<s>Only water</s>: “iron rusts in water”",
                      "right": "Iron rusts only when <mark>air (oxygen) and water</mark> are both present",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty!", "Top board-exam mistakes · #20"),
                ("hook", "Rusting needs only water!", "Rusting needs only water!"),
                ("setup", "What does iron need to rust?", "What does iron need to rust?"),
                ("wrong", "Many students write, only water. Wrong!", "“Only water” — WRONG!"),
                ("right", "Iron rusts only when air and water are both present. Remove either, no rust.",
                 "Air (oxygen) + water, both → rust. Remove either → no rust"),
                ("done", "Air plus water, then rust!", "Air + water = rust ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "सिर्फ़ पानी से जंग लगना",
            "stamp": ("गलत!", "सिर्फ़ पानी से लोहे में<br>जंग नहीं लगती!"),
            "rule": ("जंग = हवा + पानी, दोनों", "एक भी नहीं → जंग नहीं"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "लोहे में जंग लगने के लिए क्या चाहिए?",
                      "wrong": "<s>सिर्फ़ पानी</s>: “लोहा पानी में जंग खाता है”",
                      "right": "जंग तभी लगती है जब <mark>हवा (ऑक्सीजन) और पानी</mark> दोनों हों",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #20"),
                ("hook", "सिर्फ़ पानी से जंग लगना!", "सिर्फ़ पानी से जंग लगना!"),
                ("setup", "लोहे में जंग लगने के लिए क्या चाहिए?", "लोहे में जंग के लिए क्या चाहिए?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, सिर्फ़ पानी। गलत!", "“सिर्फ़ पानी” — गलत!"),
                ("right", "जंग तभी लगती है, जब हवा और पानी दोनों हों। कोई एक हटाओ, तो जंग नहीं।",
                 "हवा (ऑक्सीजन) + पानी, दोनों → जंग। एक भी हटाओ → जंग नहीं"),
                ("done", "हवा और पानी, दोनों ज़रूरी!", "हवा + पानी = जंग ✓"),
            ],
        },
    },
}
