# Mistake Bank #24 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


# front: the mistake — "propane" + "one" glued together → "propaneone"
DROP_E_SVG_WRONG = _svg(
    f'<text x="480" y="105" text-anchor="middle" font-size="54" font-weight="700" fill="{_INK}">'
    f'propane <tspan fill="#64748b">+</tspan> one <tspan fill="#64748b">→</tspan> '
    f'<tspan fill="{_RED}">propan<tspan text-decoration="underline">eo</tspan>ne ✕</tspan></text>'
    f'<text x="480" y="190" text-anchor="middle" font-size="34" font-weight="700" fill="{_RED}">“e” kept before a vowel</text>')

# back: the final "e" of propane is dropped → "propanone"; same for -ol and -al
DROP_E_SVG_RIGHT = _svg(
    f'<text x="290" y="105" text-anchor="end" font-size="54" font-weight="700" fill="{_INK}">propan</text>'
    f'<text x="292" y="105" font-size="54" font-weight="700" fill="{_RED}" opacity="0.75">e</text>'
    f'<path d="M286 70 L332 100" stroke="{_RED}" stroke-width="6" stroke-linecap="round"/>'
    f'<text x="346" y="105" font-size="54" font-weight="700" fill="{_INK}">'
    f'<tspan fill="#64748b">+</tspan> one <tspan fill="#64748b">→</tspan> <tspan fill="{_GREEN}">propanone ✓</tspan></text>'
    f'<text x="480" y="190" text-anchor="middle" font-size="34" font-weight="700" fill="{_GREEN}">also: propanol · propanal</text>')

REEL = {
    "id": "class10-chemistry-drop-the-e",
    "number": 24,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": DROP_E_SVG_WRONG, "svg_right": DROP_E_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Not dropping the final “e”",
            "stamp": ("WRONG", "Drop the “e” of propane<br>before “-one”!"),
            "rule": ("Vowel suffix? Drop the final “e”", "propanol · propanal · propanone"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Name the compound CH₃COCH₃",
                      "wrong": "<s>Propaneone</s>: kept the “e”",
                      "right": "<mark>Propanone</mark>: drop the final “e” before “-one”",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-four!", "Top board-exam mistakes · #24"),
                ("hook", "Not dropping the final E!", "Not dropping the final “e”!"),
                ("setup", "Name C H three, C O, C H three.", "Name CH₃COCH₃"),
                ("wrong", "Many students write propane-one. Wrong!", "“Propaneone” — WRONG!"),
                ("right", "Before a suffix starting with a vowel, drop the final E. So, propanone.",
                 "Vowel suffix → drop the “e” → propanone"),
                ("done", "Propanol, propanal, propanone!", "propanol · propanal · propanone ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "नाम में आख़िरी “e” न हटाना",
            "stamp": ("गलत!", "“-one” से पहले propane का<br>“e” हटाओ!"),
            "rule": ("वॉवल वाला suffix? आख़िरी “e” हटाओ", "propanol · propanal · propanone"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "CH₃COCH₃ का नाम लिखो",
                      "wrong": "<s>Propaneone</s>: “e” रख दिया",
                      "right": "<mark>Propanone</mark>: “-one” से पहले आख़िरी “e” हटाओ",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी फ़ोर!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #24"),
                ("hook", "नाम में आख़िरी ई न हटाना!", "नाम में आख़िरी “e” न हटाना!"),
                ("setup", "सी एच थ्री, सी ओ, सी एच थ्री का नाम बताओ।", "CH₃COCH₃ का नाम?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, प्रोपेन-ओन। गलत!", "“Propaneone” — गलत!"),
                ("right", "वॉवल से शुरू होने वाले सफ़िक्स से पहले, आख़िरी ई हटाओ। यानी, प्रोपेनोन।",
                 "वॉवल वाला suffix → “e” हटाओ → propanone"),
                ("done", "प्रोपेनॉल, प्रोपेनल, प्रोपेनोन!", "propanol · propanal · propanone ✓"),
            ],
        },
    },
}
