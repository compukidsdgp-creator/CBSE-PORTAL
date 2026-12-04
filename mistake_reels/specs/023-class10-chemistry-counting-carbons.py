# Mistake Bank #23 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub(n):
    return f'<tspan font-size="30" dy="10">{n}</tspan>'


def _chain():
    """CH₃–CH₂–CHO drawn out: the aldehyde carbon (x 470) with =O above and –H to the right."""
    t = f'font-size="46" font-weight="700" fill="{_INK}" text-anchor="middle"'
    return (f'<text x="90" y="156" {t}>CH{_sub(3)}</text>'
            f'<text x="290" y="156" {t}>CH{_sub(2)}</text>'
            f'<text x="470" y="156" {t}>C</text>'
            f'<text x="470" y="62" {t}>O</text>'
            f'<text x="582" y="156" {t}>H</text>'
            f'<path d="M150 140 H232 M350 140 H432 M508 140 H556 M461 74 V104 M479 74 V104" stroke="{_INK}" stroke-width="5"/>')


def _badge(x, n, col):
    return (f'<circle cx="{x}" cy="204" r="19" fill="{col}"/>'
            f'<text x="{x}" y="214" text-anchor="middle" font-size="26" font-weight="800" fill="#fff">{n}</text>')


# front: the mistake — only CH₃ and CH₂ counted, the –CHO carbon skipped → "ethanal"
CARBON_SVG_WRONG = _svg(
    _chain() + _badge(78, 1, "#b91c1c") + _badge(278, 2, "#b91c1c")
    + '<circle cx="470" cy="140" r="34" fill="none" stroke="#b91c1c" stroke-width="4" stroke-dasharray="8 6"/>'
    + '<text x="470" y="214" text-anchor="middle" font-size="30" font-weight="800" fill="#b91c1c">?</text>'
    + '<text x="650" y="104" font-size="34" font-weight="800" fill="#b91c1c">2 carbons</text>'
    + '<text x="650" y="156" font-size="34" font-weight="800" fill="#b91c1c">→ ethanal ✕</text>')

# back: the –CHO carbon is part of the chain → 3 carbons → propanal
CARBON_SVG_RIGHT = _svg(
    _chain() + _badge(78, 1, "#15803d") + _badge(278, 2, "#15803d") + _badge(470, 3, "#15803d")
    + '<circle cx="470" cy="140" r="34" fill="none" stroke="#15803d" stroke-width="4"/>'
    + '<text x="650" y="104" font-size="34" font-weight="800" fill="#15803d">3 carbons</text>'
    + '<text x="650" y="156" font-size="34" font-weight="800" fill="#15803d">→ propanal ✓</text>')

REEL = {
    "id": "class10-chemistry-counting-carbons",
    "number": 23,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": CARBON_SVG_WRONG, "svg_right": CARBON_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Counting carbons wrongly in names",
            "stamp": ("WRONG", "The –CHO carbon<br>counts too!"),
            "rule": ("Count the C of –CHO / –COOH", "CH₃CH₂CHO: 3 C = propanal"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Name the compound CH₃CH₂CHO",
                      "wrong": "<s>Ethanal</s>: counted only 2 carbons",
                      "right": "<mark>Propanal</mark>: the –CHO carbon counts, so 3 carbons",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-three!", "Top board-exam mistakes · #23"),
                ("hook", "Counting carbons wrongly in names!", "Counting carbons wrongly in names!"),
                ("setup", "Name C H three, C H two, C H O.", "Name CH₃CH₂CHO"),
                ("wrong", "Many students write ethanal. Wrong!", "“Ethanal” — WRONG!"),
                ("right", "The carbon of C H O is part of the chain. Three carbons, so propanal.",
                 "The –CHO carbon counts → 3 carbons → propanal"),
                ("done", "Count every carbon!", "Count every C ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "नाम में कार्बन गलत गिनना",
            "stamp": ("गलत!", "–CHO का कार्बन<br>भी गिनो!"),
            "rule": ("–CHO / –COOH का C भी गिनो", "CH₃CH₂CHO: 3 C = प्रोपेनल"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "CH₃CH₂CHO का नाम लिखो",
                      "wrong": "<s>एथेनल</s>: सिर्फ़ 2 कार्बन गिने",
                      "right": "<mark>प्रोपेनल</mark>: –CHO का कार्बन भी गिनो, कुल 3 कार्बन",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी थ्री!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #23"),
                ("hook", "नाम में कार्बन गलत गिनना!", "नाम में कार्बन गलत गिनना!"),
                ("setup", "सी एच थ्री, सी एच टू, सी एच ओ का नाम बताओ।", "CH₃CH₂CHO का नाम?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, एथेनल। गलत!", "“एथेनल” — गलत!"),
                ("right", "सी एच ओ का कार्बन भी चेन में गिना जाता है। तीन कार्बन, यानी प्रोपेनल।",
                 "–CHO का कार्बन भी गिनो → 3 कार्बन → प्रोपेनल"),
                ("done", "हर कार्बन गिनो!", "हर C गिनो ✓"),
            ],
        },
    },
}
