# Mistake Bank #33 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_RBC = "#dc2626"
_PLASMA = "#fef3c7"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub2(size=17):
    return f'<tspan font-size="{size}" baseline-shift="-6">2</tspan>'


def _bubble(x, y, label, fill, col):
    """A small gas molecule: circle with O₂ / CO₂ inside."""
    return (f'<circle cx="{x}" cy="{y}" r="34" fill="{fill}" stroke="{_INK}" stroke-width="3"/>'
            f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-size="25" font-weight="800" fill="{col}">{label}{_sub2()}</text>')


def _o2(x, y):
    return _bubble(x, y, "O", "#dbeafe", _INK)


def _co2(x, y, col=_INK):
    return _bubble(x, y, "CO", "#e5e7eb", col)


# red blood cell with haemoglobin, O₂ bound around it
_CELL = (f'<ellipse cx="210" cy="98" rx="130" ry="74" fill="{_RBC}" stroke="{_INK}" stroke-width="4"/>'
         f'<ellipse cx="210" cy="98" rx="70" ry="34" fill="#b91c1c"/>'
         f'<text x="210" y="92" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">RBC</text>'
         f'<text x="210" y="120" text-anchor="middle" font-size="22" font-weight="700" fill="#fff">haemoglobin</text>'
         + _o2(62, 40) + _o2(358, 40))

# front: the student's version — haemoglobin carries most of the CO₂
HB_SVG_WRONG = _svg(
    _CELL + _co2(70, 162, _RED) + _co2(350, 162, _RED)
    + f'<text x="680" y="90" text-anchor="middle" font-size="34" font-weight="800" fill="{_RED}">haemoglobin carries</text>'
    + f'<text x="680" y="138" text-anchor="middle" font-size="34" font-weight="800" fill="{_RED}">most CO{_sub2(22)}? ✕</text>')

# back: the fact — haemoglobin carries O₂; CO₂ (more soluble) travels mostly dissolved in plasma
HB_SVG_RIGHT = _svg(
    _CELL
    + f'<rect x="440" y="8" width="500" height="166" rx="26" fill="{_PLASMA}" stroke="#d97706" stroke-width="4"/>'
    + f'<text x="690" y="44" text-anchor="middle" font-size="28" font-weight="800" fill="#92400e">plasma</text>'
    + _co2(520, 110) + _co2(640, 120) + _co2(760, 104) + _co2(870, 122)
    + f'<text x="210" y="214" text-anchor="middle" font-size="27" font-weight="800" fill="{_GREEN}">haemoglobin: O{_sub2(18)} ✓</text>'
    + f'<text x="690" y="214" text-anchor="middle" font-size="27" font-weight="800" fill="{_GREEN}">CO{_sub2(18)}: mostly dissolved ✓</text>')

REEL = {
    "id": "class10-biology-haemoglobin-co2",
    "number": 33,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": HB_SVG_WRONG, "svg_right": HB_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Haemoglobin carries CO₂?",
            "stamp": ("WRONG", "Haemoglobin carries O₂;<br>CO₂ is mostly dissolved!"),
            "rule": ("Haemoglobin → oxygen", "CO₂ → mostly dissolved in plasma"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "How is most CO₂ carried in blood?",
                      "wrong": "<s>By haemoglobin</s>, like oxygen",
                      "right": "Mostly <mark>dissolved in plasma</mark>; haemoglobin carries O₂",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-three!", "Top board-exam mistakes · #33"),
                ("hook", "Haemoglobin carries C O two?", "Haemoglobin carries CO₂?"),
                ("setup", "How does blood carry most C O two?", "How does blood carry most CO₂?"),
                ("wrong", "By haemoglobin? Wrong! It carries oxygen.", "“By haemoglobin” — WRONG!"),
                ("right", "C O two is more soluble. It travels mostly dissolved in plasma.",
                 "More soluble → mostly dissolved in plasma"),
                ("done", "C O two rides in plasma!", "CO₂ → plasma ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "हीमोग्लोबिन CO₂ ले जाता है?",
            "stamp": ("गलत!", "हीमोग्लोबिन O₂ ले जाता है;<br>CO₂ ज़्यादातर घुलकर!"),
            "rule": ("हीमोग्लोबिन → ऑक्सीजन", "CO₂ → ज़्यादातर प्लाज़्मा में घुलकर"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "खून में ज़्यादातर CO₂ कैसे जाती है?",
                      "wrong": "<s>हीमोग्लोबिन से</s>, O₂ की तरह",
                      "right": "ज़्यादातर <mark>प्लाज़्मा में घुलकर</mark>; हीमोग्लोबिन O₂ ले जाता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी थ्री!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #33"),
                ("hook", "क्या हीमोग्लोबिन सी ओ टू ले जाता है?", "हीमोग्लोबिन CO₂ ले जाता है?"),
                ("setup", "खून में ज़्यादातर सी ओ टू कैसे जाती है?", "खून में ज़्यादातर CO₂ कैसे जाती है?"),
                ("wrong", "हीमोग्लोबिन से? गलत! हीमोग्लोबिन ऑक्सीजन ले जाता है।", "“हीमोग्लोबिन से” — गलत!"),
                ("right", "सी ओ टू पानी में ज़्यादा घुलती है, इसलिए ज़्यादातर प्लाज़्मा में घुलकर जाती है।",
                 "CO₂ ज़्यादा घुलनशील → ज़्यादातर प्लाज़्मा में घुलकर"),
                ("done", "सी ओ टू, प्लाज़्मा में!", "CO₂ → प्लाज़्मा ✓"),
            ],
        },
    },
}
