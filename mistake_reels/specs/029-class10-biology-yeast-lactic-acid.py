# Mistake Bank #29 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub(n):
    return f'<tspan font-size="24" baseline-shift="-8">{n}</tspan>'


def _paths(yeast, yeast_col, muscle, muscle_col):
    """Pyruvate branching into two anaerobic paths: yeast (top row) and muscle (bottom row)."""
    lab = f'font-size="34" font-weight="800" fill="{_INK}"'
    note = 'font-size="22" font-weight="700" fill="#475569"'
    res = 'font-size="38" font-weight="800"'
    return (f'<rect x="14" y="88" width="196" height="64" rx="14" fill="#fef3c7" stroke="{_INK}" stroke-width="4"/>'
            f'<text x="112" y="132" text-anchor="middle" font-size="34" font-weight="800" fill="{_INK}">Pyruvate</text>'
            f'<path d="M212 112 L318 60 M212 128 L318 172" stroke="{_INK}" stroke-width="5"/>'
            f'<path d="M306 52 L326 56 L314 72 Z M314 160 L326 176 L306 180 Z" fill="{_INK}"/>'
            f'<text x="340" y="66" {lab}>Yeast</text><text x="340" y="94" {note}>no O<tspan font-size="16" baseline-shift="-5">2</tspan></text>'
            f'<text x="340" y="182" {lab}>Muscle</text><text x="340" y="210" {note}>lack of O<tspan font-size="16" baseline-shift="-5">2</tspan></text>'
            f'<path d="M488 54 H522 M488 170 H522" stroke="{_INK}" stroke-width="5"/>'
            f'<path d="M516 44 L532 54 L516 64 Z M516 160 L532 170 L516 180 Z" fill="{_INK}"/>'
            f'<text x="546" y="68" {res} fill="{yeast_col}">{yeast}</text>'
            f'<text x="546" y="184" {res} fill="{muscle_col}">{muscle}</text>')


# front: the student's version — lactic acid and CO₂ from yeast
YEAST_SVG_WRONG = _svg(_paths(f'lactic acid + CO{_sub(2)} ✕', _RED, 'lactic acid', _INK))

# back: the fact — yeast gives ethanol + CO₂; muscle gives lactic acid only
YEAST_SVG_RIGHT = _svg(_paths(f'ethanol + CO{_sub(2)} ✓', _GREEN, 'lactic acid only ✓', _GREEN))

REEL = {
    "id": "class10-biology-yeast-lactic-acid",
    "number": 29,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": YEAST_SVG_WRONG, "svg_right": YEAST_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Lactic acid in yeast",
            "stamp": ("WRONG", "Yeast makes ethanol,<br>not lactic acid!"),
            "rule": ("Yeast → ethanol + CO₂", "Muscles → lactic acid only"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "What does yeast make without oxygen?",
                      "wrong": "Yeast → <s>lactic acid + CO₂</s>",
                      "right": "Yeast → <mark>ethanol + CO₂</mark>. Muscles → lactic acid only.",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-nine!", "Top board-exam mistakes · #29"),
                ("hook", "Lactic acid in yeast?", "Lactic acid in yeast?"),
                ("setup", "What does yeast make without oxygen?", "What does yeast make without oxygen?"),
                ("wrong", "Lactic acid and carbon dioxide? Wrong!", "Lactic acid + CO₂? WRONG!"),
                ("right", "Yeast makes ethanol and carbon dioxide. Muscles make lactic acid only.",
                 "Yeast → ethanol + CO₂ · muscles → lactic acid only"),
                ("done", "Yeast means ethanol!", "Yeast means ethanol ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "यीस्ट में लैक्टिक एसिड?",
            "stamp": ("गलत!", "यीस्ट इथेनॉल बनाता है,<br>लैक्टिक एसिड नहीं!"),
            "rule": ("यीस्ट → इथेनॉल + CO₂", "मसल्स → सिर्फ़ लैक्टिक एसिड"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "ऑक्सीजन के बिना यीस्ट क्या बनाता है?",
                      "wrong": "यीस्ट → <s>लैक्टिक एसिड + CO₂</s>",
                      "right": "यीस्ट → <mark>इथेनॉल + CO₂</mark>। मसल्स → सिर्फ़ लैक्टिक एसिड।",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी नाइन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #29"),
                ("hook", "यीस्ट में लैक्टिक एसिड?", "यीस्ट में लैक्टिक एसिड?"),
                ("setup", "ऑक्सीजन के बिना, यीस्ट क्या बनाता है?", "ऑक्सीजन के बिना यीस्ट क्या बनाता है?"),
                ("wrong", "लैक्टिक एसिड और कार्बन डाइऑक्साइड? गलत!", "लैक्टिक एसिड + CO₂? गलत!"),
                ("right", "यीस्ट इथेनॉल और कार्बन डाइऑक्साइड बनाता है। मसल्स में सिर्फ़ लैक्टिक एसिड बनता है।",
                 "यीस्ट → इथेनॉल + CO₂ · मसल्स → सिर्फ़ लैक्टिक एसिड"),
                ("done", "यीस्ट मतलब इथेनॉल!", "यीस्ट मतलब इथेनॉल ✓"),
            ],
        },
    },
}
