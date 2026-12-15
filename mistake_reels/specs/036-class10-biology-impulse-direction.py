# Mistake Bank #36 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="18" refY="15" orient="auto">'
            f'<path d="M0 0 L30 15 L0 30z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" marker-end="url(#{mid})"/>')


# one neuron: dendrites (left) → cell body with nucleus → long axon → nerve ending (right)
_BRANCHES = "M205 110 L120 62 L70 50 M120 62 L92 28 M200 125 H60 M110 125 L70 100 M205 140 L120 172 L66 168"
_ENDING = "M790 125 L842 88 L884 78 M842 88 L866 56 M790 125 H890 M790 125 L842 162 L884 172 M842 162 L866 194"


def _limb(d, w):
    return (f'<path d="{d}" fill="none" stroke="#b45309" stroke-width="{w + 6}" stroke-linecap="round" stroke-linejoin="round"/>')


def _limb_in(d, w):
    return (f'<path d="{d}" fill="none" stroke="#fde68a" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


_AXON = "M290 125 H790"
_NEURON = (_limb(_BRANCHES, 9) + _limb(_AXON, 16) + _limb(_ENDING, 9)
           + f'<ellipse cx="245" cy="125" rx="66" ry="54" fill="#fde68a" stroke="#b45309" stroke-width="4"/>'
           + _limb_in(_BRANCHES, 9) + _limb_in(_AXON, 16) + _limb_in(_ENDING, 9)
           + f'<ellipse cx="248" cy="125" rx="58" ry="46" fill="#fde68a"/>'
           + f'<circle cx="248" cy="125" r="19" fill="#b45309"/>'
           + f'<text x="140" y="212" text-anchor="middle" font-size="26" font-weight="800" fill="{_INK}">dendrite</text>'
           + f'<text x="300" y="212" text-anchor="middle" font-size="26" font-weight="800" fill="{_INK}">cell body</text>'
           + f'<text x="560" y="176" text-anchor="middle" font-size="26" font-weight="800" fill="{_INK}">axon</text>')

# front: the student's version — impulse runs from the axon back to the dendrite
IMPULSE_SVG_WRONG = _svg(
    _NEURON
    + _arrow("M740 84 H390", _RED, "iw1")
    + f'<text x="565" y="56" text-anchor="middle" font-size="32" font-weight="800" fill="{_RED}">axon → dendrite? ✕</text>')

# back: the fact — dendrite → cell body → axon, one way only
IMPULSE_SVG_RIGHT = _svg(
    _NEURON
    + _arrow("M380 84 H730", _GREEN, "ir1")
    + f'<text x="565" y="56" text-anchor="middle" font-size="32" font-weight="800" fill="{_GREEN}">one way only ✓</text>')

REEL = {
    "id": "class10-biology-impulse-direction",
    "number": 36,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": IMPULSE_SVG_WRONG, "svg_right": IMPULSE_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Nerve impulse going backwards?",
            "stamp": ("WRONG", "It starts at the dendrite!"),
            "rule": ("In a neuron: dendrite → axon", "Synapse: axon → next dendrite"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which way does an impulse travel in a neuron?",
                      "wrong": "<s>Axon → dendrite</s>",
                      "right": "<mark>Dendrite</mark> → cell body → axon",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-six!", "Top board-exam mistakes · #36"),
                ("hook", "Nerve impulse going backwards?", "Nerve impulse going backwards?"),
                ("setup", "Which way does an impulse travel in a neuron?", "Which way does an impulse travel in a neuron?"),
                ("wrong", "From axon to dendrite? Wrong!", "“Axon → dendrite” — WRONG!"),
                ("right", "Dendrite, to cell body, to axon. One way only.", "Dendrite → cell body → axon, one way only"),
                ("done", "It starts at the dendrite!", "Starts at the dendrite ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "नर्व इम्पल्स उल्टी दिशा में?",
            "stamp": ("गलत!", "शुरुआत डेंड्राइट से!"),
            "rule": ("न्यूरॉन में: डेंड्राइट → एक्सॉन", "फिर सिनैप्स → अगला डेंड्राइट"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "न्यूरॉन में इम्पल्स किस दिशा में चलता है?",
                      "wrong": "<s>एक्सॉन → डेंड्राइट</s>",
                      "right": "<mark>डेंड्राइट</mark> → सेल बॉडी → एक्सॉन",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी सिक्स!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #36"),
                ("hook", "क्या नर्व इम्पल्स उल्टी दिशा में चलता है?", "नर्व इम्पल्स उल्टी दिशा में?"),
                ("setup", "न्यूरॉन में इम्पल्स किस दिशा में चलता है?", "न्यूरॉन में इम्पल्स किस दिशा में चलता है?"),
                ("wrong", "एक्सॉन से डेंड्राइट की तरफ़? गलत!", "“एक्सॉन → डेंड्राइट” — गलत!"),
                ("right", "पहले डेंड्राइट, फिर सेल बॉडी, फिर एक्सॉन। सिर्फ़ एक ही दिशा में।",
                 "डेंड्राइट → सेल बॉडी → एक्सॉन, सिर्फ़ एक दिशा"),
                ("done", "याद रखो, शुरुआत डेंड्राइट से!", "शुरुआत डेंड्राइट से ✓"),
            ],
        },
    },
}
