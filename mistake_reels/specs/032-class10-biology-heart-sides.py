# Mistake Bank #32 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_DEOXY = "#bfdbfe"    # right side of the heart: deoxygenated blood (blue, as in the notes' diagram)
_OXY = "#fecaca"      # left side of the heart: oxygenated blood (red)
_PLAIN = "#e2e8f0"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _chamber(x, y, fill, l1, l2, col):
    """One chamber box (170×100) with a two-line label."""
    return (f'<rect x="{x}" y="{y}" width="170" height="100" rx="16" fill="{fill}" stroke="{_INK}" stroke-width="4"/>'
            f'<text x="{x + 85}" y="{y + 44}" text-anchor="middle" font-size="29" font-weight="800" fill="{col}">{l1}</text>'
            f'<text x="{x + 85}" y="{y + 80}" text-anchor="middle" font-size="29" font-weight="800" fill="{col}">{l2}</text>')


def _side(x, l1, l2, col):
    return (f'<text x="{x}" y="100" text-anchor="middle" font-size="32" font-weight="700" fill="{_INK}">{l1}</text>'
            f'<text x="{x}" y="144" text-anchor="middle" font-size="32" font-weight="800" fill="{col}">{l2}</text>')


# front: the student's version — left atrium/ventricle drawn on the page's left
HEART_SVG_WRONG = _svg(
    _chamber(306, 10, _PLAIN, "Left", "atrium", _RED) + _chamber(482, 10, _PLAIN, "Right", "atrium", _RED)
    + _chamber(306, 118, _PLAIN, "Left", "ventricle", _RED) + _chamber(482, 118, _PLAIN, "Right", "ventricle", _RED)
    + _side(150, "your left", "= heart's left ✕", _RED)
    + _side(810, "your right", "= heart's right ✕", _RED))

# back: the fact — the diagram faces you, so the heart's right side is on the page's left
HEART_SVG_RIGHT = _svg(
    _chamber(306, 10, _DEOXY, "Right", "atrium", _INK) + _chamber(482, 10, _OXY, "Left", "atrium", _INK)
    + _chamber(306, 118, _DEOXY, "Right", "ventricle", _INK) + _chamber(482, 118, _OXY, "Left", "ventricle", _INK)
    + _side(150, "your left", "= heart's right ✓", _GREEN)
    + _side(810, "your right", "= heart's left ✓", _GREEN))

REEL = {
    "id": "class10-biology-heart-sides",
    "number": 32,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": HEART_SVG_WRONG, "svg_right": HEART_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Heart sides labelled backwards",
            "stamp": ("WRONG", "The heart faces you:<br>its left is on your right!"),
            "rule": ("The diagram faces you", "Heart's left = your right"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Where is the left atrium in the heart diagram?",
                      "wrong": "On the <s>left of the page</s>",
                      "right": "On the <mark>right of the page</mark>: the heart faces you",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-two!", "Top board-exam mistakes · #32"),
                ("hook", "Heart diagram labelled backwards!", "Heart diagram labelled backwards!"),
                ("setup", "Where's the left atrium?", "Where's the left atrium?"),
                ("wrong", "On your left? Wrong! The heart faces you.", "“On your left” — WRONG! The heart faces you."),
                ("right", "The heart's right side appears on your left. So the left atrium is on your right.",
                 "Heart's right = your left → left atrium on your right"),
                ("done", "Flip the sides!", "Flip the sides ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "हार्ट डायग्राम में लेफ्ट-राइट उल्टा",
            "stamp": ("गलत!", "हार्ट आपकी तरफ़ है:<br>उसका लेफ्ट आपके राइट में!"),
            "rule": ("डायग्राम में हार्ट आपकी तरफ़", "हार्ट का लेफ्ट = आपका राइट"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "हार्ट डायग्राम में लेफ्ट एट्रियम कहाँ है?",
                      "wrong": "<s>पेज के लेफ्ट में</s>",
                      "right": "<mark>पेज के राइट में</mark>: हार्ट आपकी तरफ़ है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी टू!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #32"),
                ("hook", "हार्ट डायग्राम में लेफ्ट राइट उल्टा!", "हार्ट डायग्राम में लेफ्ट-राइट उल्टा!"),
                ("setup", "लेफ्ट एट्रियम कहाँ है?", "लेफ्ट एट्रियम कहाँ है?"),
                ("wrong", "आपके लेफ्ट में? गलत! हार्ट आपकी तरफ़ मुँह करके है।", "“पेज के लेफ्ट में” — गलत!"),
                ("right", "हार्ट का राइट साइड आपके लेफ्ट में दिखता है। इसलिए लेफ्ट एट्रियम आपके राइट में है।",
                 "हार्ट का राइट = आपका लेफ्ट → लेफ्ट एट्रियम आपके राइट में"),
                ("done", "साइड पलट दो!", "साइड पलटो ✓"),
            ],
        },
    },
}
