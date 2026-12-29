# Mistake Bank #49 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#1d4ed8"


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0f172a"/></marker></defs>'
            + body + '</svg>')


def _cell(cx, cy, r, text, fill, edge, col, size):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


def _arrow(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'


def _parent(cx, text):
    return (_cell(cx, 105, 74, text, "#dbeafe", _BLUE, _BLUE, 52)
            + f'<text x="{cx}" y="224" text-anchor="middle" font-size="28" font-weight="700" fill="#475569">plant</text>')


# front: the student's version — germ cell of a TT plant written as "TT"
GERM_SVG_WRONG = _svg(_parent(170, "TT") + _arrow(260, 105, 440, 105)
                      + _cell(540, 105, 74, "TT", "#fee2e2", _RED, _RED, 52)
                      + '<text x="540" y="224" text-anchor="middle" font-size="28" font-weight="700" fill="#475569">germ cell</text>'
                      + '<text x="700" y="136" font-size="90" font-weight="800" fill="#b91c1c">✕</text>')

# back: the fact — one copy of each gene per germ cell: TT → T ; Tt → T and t
GERM_SVG_RIGHT = _svg(_parent(90, "TT") + _arrow(168, 80, 252, 58) + _arrow(168, 130, 252, 168)
                      + _cell(306, 50, 46, "T", "#dcfce7", _GREEN, _GREEN, 46) + _cell(306, 180, 46, "T", "#dcfce7", _GREEN, _GREEN, 46)
                      + '<text x="370" y="132" font-size="56" font-weight="800" fill="#15803d">✓</text>'
                      + _parent(570, "Tt") + _arrow(648, 80, 732, 58) + _arrow(648, 130, 732, 168)
                      + _cell(786, 50, 46, "T", "#dcfce7", _GREEN, _GREEN, 46) + _cell(786, 180, 46, "t", "#dcfce7", _GREEN, _GREEN, 46)
                      + '<text x="850" y="132" font-size="56" font-weight="800" fill="#15803d">✓</text>')

REEL = {
    "id": "class10-biology-germ-cell-one-copy",
    "number": 49,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip", "svg_wrong": GERM_SVG_WRONG, "svg_right": GERM_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Two copies in a germ cell?",
            "stamp": ("WRONG", "One copy of each gene!"),
            "rule": ("Germ cell = one copy of each gene", "TT → T ;  Tt → T and t"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Write the germ cells of a pure tall (TT) plant.",
                      "wrong": "<s>TT</s>",
                      "right": "Only <mark>T</mark>: a germ cell carries one copy of each gene",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-nine!", "Top board-exam mistakes · #49"),
                ("hook", "Two gene copies in one germ cell?", "Two copies in a germ cell?"),
                ("setup", "What germ cells does a T T plant make?", "Germ cells of a TT plant?"),
                ("wrong", "Many students write, T T. Wrong!", "“TT” — WRONG!"),
                ("right", "A germ cell carries only one copy of each gene. So T T gives just T.",
                 "One copy of each gene → TT gives only T"),
                ("done", "One copy per germ cell!", "One copy ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "जर्म सेल में दो कॉपी?",
            "stamp": ("गलत!", "हर जीन की एक ही कॉपी!"),
            "rule": ("जर्म सेल = हर जीन की एक कॉपी", "TT → T ;  Tt → T और t"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "शुद्ध लंबे (TT) पौधे के जर्म सेल लिखो।",
                      "wrong": "<s>TT</s>",
                      "right": "सिर्फ़ <mark>T</mark>: जर्म सेल में हर जीन की एक ही कॉपी होती है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी नाइन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #49"),
                ("hook", "एक जर्म सेल में, जीन की दो कॉपी?", "जर्म सेल में दो कॉपी?"),
                ("setup", "टी टी पौधे से कौन से जर्म सेल बनते हैं?", "TT पौधे के जर्म सेल?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, टी टी। गलत!", "“TT” — गलत!"),
                ("right", "जर्म सेल में हर जीन की सिर्फ़ एक कॉपी होती है। इसलिए टी टी से सिर्फ़ टी।",
                 "हर जीन की एक कॉपी → TT से सिर्फ़ T"),
                ("done", "एक जर्म सेल, एक कॉपी!", "एक कॉपी ✓"),
            ],
        },
    },
}
