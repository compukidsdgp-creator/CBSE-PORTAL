# Mistake Bank #25 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub(n):
    return f'<tspan font-size="36" baseline-shift="-12">{n}</tspan>'


def _equation(col):
    """C₂H₄ + H₂ ──→ C₂H₆ with a long arrow (x 440–652) that leaves room for the catalyst above it."""
    t = f'font-size="60" font-weight="700" fill="{_INK}"'
    return (f'<text x="90" y="162" {t}>C{_sub(2)}H{_sub(4)} + H{_sub(2)}</text>'
            f'<path d="M440 145 H640" stroke="{col}" stroke-width="6"/>'
            f'<path d="M628 130 L654 145 L628 160 Z" fill="{col}"/>'
            f'<text x="678" y="162" {t}>C{_sub(2)}H{_sub(6)}</text>')


# front: the mistake — a bare arrow, nothing written on it
COND_SVG_WRONG = _svg(
    _equation(_INK)
    + f'<rect x="472" y="50" width="150" height="62" rx="10" fill="none" stroke="{_RED}" stroke-width="4" stroke-dasharray="10 7"/>'
    + f'<text x="547" y="98" text-anchor="middle" font-size="46" font-weight="800" fill="{_RED}">?</text>'
    + f'<text x="547" y="216" text-anchor="middle" font-size="30" font-weight="700" fill="{_RED}">no catalyst ✕</text>')

# back: the catalyst Ni / Pd written on the arrow
COND_SVG_RIGHT = _svg(
    _equation(_GREEN)
    + f'<text x="547" y="108" text-anchor="middle" font-size="44" font-weight="800" fill="{_GREEN}">Ni / Pd</text>'
    + f'<text x="547" y="216" text-anchor="middle" font-size="30" font-weight="700" fill="{_GREEN}">catalyst on the arrow ✓</text>')

REEL = {
    "id": "class10-chemistry-reaction-conditions",
    "number": 25,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": COND_SVG_WRONG, "svg_right": COND_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Missing reaction conditions",
            "stamp": ("WRONG", "Hydrogenation needs<br>a Ni / Pd catalyst!"),
            "rule": ("Hydrogenation → Ni / Pd", "Substitution with Cl₂ → sunlight"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Write the hydrogenation of ethene",
                      "wrong": "A bare arrow: <s>no catalyst</s>",
                      "right": "Write <mark>Ni / Pd catalyst</mark> on the arrow",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-five!", "Top board-exam mistakes · #25"),
                ("hook", "Missing reaction conditions!", "Missing reaction conditions!"),
                ("setup", "Write the hydrogenation of ethene.", "Write the hydrogenation of ethene"),
                ("wrong", "Many students skip the catalyst. Wrong!", "Bare arrow, no catalyst — WRONG!"),
                ("right", "Write nickel or palladium on the arrow. Sunlight for chlorine substitution.",
                 "Ni / Pd on the arrow · sunlight for Cl₂ substitution"),
                ("done", "Conditions go on the arrow!", "Conditions on the arrow ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रिएक्शन की कंडीशन न लिखना",
            "stamp": ("गलत!", "हाइड्रोजिनेशन में<br>Ni / Pd कैटलिस्ट ज़रूरी!"),
            "rule": ("हाइड्रोजिनेशन → Ni / Pd", "Cl₂ सब्स्टिट्यूशन → सनलाइट"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "एथीन का हाइड्रोजिनेशन लिखो",
                      "wrong": "खाली तीर: <s>कैटलिस्ट नहीं</s>",
                      "right": "तीर पर <mark>Ni / Pd कैटलिस्ट</mark> लिखो",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी फ़ाइव!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #25"),
                ("hook", "रिएक्शन की कंडीशन न लिखना!", "रिएक्शन की कंडीशन न लिखना!"),
                ("setup", "एथीन का हाइड्रोजिनेशन लिखो।", "एथीन का हाइड्रोजिनेशन लिखो"),
                ("wrong", "बहुत से स्टूडेंट्स कैटलिस्ट लिखना भूल जाते हैं। गलत!", "खाली तीर, कैटलिस्ट नहीं — गलत!"),
                ("right", "तीर पर निकल या पैलेडियम लिखो। क्लोरीन सब्स्टिट्यूशन में सनलाइट।",
                 "तीर पर Ni / Pd · Cl₂ सब्स्टिट्यूशन में सनलाइट"),
                ("done", "कंडीशन तीर पर लिखो!", "कंडीशन तीर पर ✓"),
            ],
        },
    },
}
