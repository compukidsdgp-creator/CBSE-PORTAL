# Mistake Bank #28 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub(n):
    return f'<tspan font-size="26" baseline-shift="-9">{n}</tspan>'


def _equation(water_in, water_out, col):
    """6CO₂ + nH₂O ──→ C₆H₁₂O₆ + 6O₂ (+ 6H₂O) with a long arrow (x 350–510 after the shift) leaving room above and below it."""
    t = f'font-size="40" font-weight="700" fill="{_INK}"'
    out = f' + {water_out}H{_sub(2)}O' if water_out else ''
    return (f'<g transform="translate(50 0)"><text x="14" y="128" {t}>6CO{_sub(2)} + {water_in}H{_sub(2)}O</text>'
            f'<path d="M300 114 H448" stroke="{col}" stroke-width="5"/>'
            f'<path d="M438 102 L460 114 L438 126 Z" fill="{col}"/>'
            f'<text x="474" y="128" {t}>C{_sub(6)}H{_sub(12)}O{_sub(6)} + 6O{_sub(2)}{out}</text></g>')


# front: the student's version — a bare arrow and 6H₂O
PHOTO_SVG_WRONG = _svg(
    _equation(6, 0, _INK)
    + f'<rect x="368" y="34" width="124" height="56" rx="10" fill="none" stroke="{_RED}" stroke-width="4" stroke-dasharray="10 7"/>'
    + f'<text x="430" y="77" text-anchor="middle" font-size="40" font-weight="800" fill="{_RED}">?</text>'
    + f'<text x="480" y="212" text-anchor="middle" font-size="30" font-weight="700" fill="{_RED}">no sunlight, no chlorophyll ✕</text>')

# back: the NCERT form, conditions on the arrow
PHOTO_SVG_RIGHT = _svg(
    _equation(12, 6, _GREEN)
    + f'<text x="430" y="88" text-anchor="middle" font-size="28" font-weight="800" fill="{_GREEN}">sunlight</text>'
    + f'<text x="430" y="164" text-anchor="middle" font-size="28" font-weight="800" fill="{_GREEN}">chlorophyll</text>'
    + f'<text x="480" y="216" text-anchor="middle" font-size="30" font-weight="700" fill="{_GREEN}">conditions on the arrow ✓</text>')

REEL = {
    "id": "class10-biology-photosynthesis-equation",
    "number": 28,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": PHOTO_SVG_WRONG, "svg_right": PHOTO_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Bare arrow in photosynthesis",
            "stamp": ("WRONG", "Sunlight + chlorophyll<br>go on the arrow!"),
            "rule": ("Arrow: sunlight + chlorophyll", "NCERT: 12H₂O in, 6H₂O out"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Write the equation for photosynthesis",
                      "wrong": "A bare arrow: <s>no sunlight, no chlorophyll</s>",
                      "right": "<mark>Sunlight + chlorophyll</mark> on the arrow, and 12H₂O",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-eight!", "Top board-exam mistakes · #28"),
                ("hook", "A bare arrow in photosynthesis!", "A bare arrow in photosynthesis!"),
                ("setup", "Write the equation for photosynthesis.", "Write the equation for photosynthesis"),
                ("wrong", "Many students skip sunlight and chlorophyll. Wrong!", "No sunlight, no chlorophyll — WRONG!"),
                ("right", "Write both on the arrow. And NCERT takes twelve water, giving six water back.",
                 "Sunlight + chlorophyll on the arrow · 12H₂O in, 6H₂O out"),
                ("done", "Conditions on the arrow!", "Conditions on the arrow ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "फ़ोटोसिंथेसिस में खाली तीर",
            "stamp": ("गलत!", "सनलाइट + क्लोरोफ़िल<br>तीर पर लिखो!"),
            "rule": ("तीर पर: सनलाइट + क्लोरोफ़िल", "NCERT: 12H₂O अंदर, 6H₂O बाहर"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "फ़ोटोसिंथेसिस का समीकरण लिखो",
                      "wrong": "खाली तीर: <s>न सनलाइट, न क्लोरोफ़िल</s>",
                      "right": "तीर पर <mark>सनलाइट + क्लोरोफ़िल</mark>, और 12H₂O",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी एट!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #28"),
                ("hook", "फ़ोटोसिंथेसिस में खाली तीर!", "फ़ोटोसिंथेसिस में खाली तीर!"),
                ("setup", "फ़ोटोसिंथेसिस का समीकरण लिखो।", "फ़ोटोसिंथेसिस का समीकरण लिखो"),
                ("wrong", "बहुत से स्टूडेंट्स सनलाइट और क्लोरोफ़िल लिखना भूल जाते हैं। गलत!", "न सनलाइट, न क्लोरोफ़िल — गलत!"),
                ("right", "दोनों तीर पर लिखो। और एन सी ई आर टी की तरह, ट्वेल्व एच टू ओ लो, और सिक्स एच टू ओ वापस बनता है।",
                 "तीर पर सनलाइट + क्लोरोफ़िल · 12H₂O अंदर, 6H₂O बाहर"),
                ("done", "कंडीशन तीर पर लिखो!", "कंडीशन तीर पर लिखो ✓"),
            ],
        },
    },
}
