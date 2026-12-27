# Mistake Bank #45 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_PINK = "#be185d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


def _pin(x, y, n, col):
    return (f'<circle cx="{x}" cy="{y}" r="19" fill="{col}" stroke="#fff" stroke-width="4"/>'
            f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-size="25" font-weight="800" fill="#fff">{n}</text>')


# Female reproductive system (front view, simplified): uterus, two oviducts, two ovaries
_SYSTEM = ('<path d="M219 82 C170 42 120 42 88 92" fill="none" stroke="#f472b6" stroke-width="12" stroke-linecap="round"/>'
           '<path d="M311 82 C360 42 410 42 442 92" fill="none" stroke="#f472b6" stroke-width="12" stroke-linecap="round"/>'
           '<ellipse cx="82" cy="122" rx="28" ry="18" fill="#fbcfe8" stroke="#be185d" stroke-width="4"/>'
           '<ellipse cx="448" cy="122" rx="28" ry="18" fill="#fbcfe8" stroke="#be185d" stroke-width="4"/>'
           '<path d="M213 72 Q265 52 317 72 Q326 148 282 186 L282 214 L248 214 L248 186 Q204 148 213 72 Z" fill="#fce7f3" stroke="#be185d" stroke-width="4"/>'
           '<text x="265" y="132" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">uterus</text>'
           '<text x="150" y="30" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">oviduct</text>'
           '<text x="82" y="168" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">ovary</text>')

# front: the student's version — fertilisation in the uterus
FERT_SVG_WRONG = _svg(_SYSTEM + _pin(265, 96, "✕", _RED)
                      + _box(520, 70, 410, 92, "fertilisation here? ✕", "#fee2e2", _RED, _RED, 32))

# back: the fact — ① fertilisation in the oviduct, ② implantation in the uterus
FERT_SVG_RIGHT = _svg(_SYSTEM + _pin(150, 56, "1", _GREEN) + _pin(265, 166, "2", _PINK)
                      + _box(520, 24, 410, 86, "① oviduct: fertilisation", "#dcfce7", _GREEN, _GREEN, 28)
                      + _box(520, 122, 410, 86, "② uterus: implantation", "#fce7f3", _PINK, _PINK, 28))

REEL = {
    "id": "class10-biology-fertilisation-oviduct",
    "number": 45,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": FERT_SVG_WRONG, "svg_right": FERT_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Fertilisation in the uterus?",
            "stamp": ("WRONG", "Fertilisation is in the oviduct!"),
            "rule": ("Fertilisation → oviduct", "Implantation → uterus"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "In humans, where does fertilisation take place?",
                      "wrong": "<s>In the uterus</s>",
                      "right": "In the <mark>oviduct</mark> (fallopian tube); the embryo implants in the uterus",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-five!", "Top board-exam mistakes · #45"),
                ("hook", "Fertilisation in the uterus?", "Fertilisation in the uterus?"),
                ("setup", "In humans, where does fertilisation take place?", "In humans: where does fertilisation happen?"),
                ("wrong", "Many students say the uterus. Wrong!", "“In the uterus” — WRONG!"),
                ("right", "Fertilisation happens in the oviduct. The embryo is implanted in the uterus.",
                 "Oviduct → fertilisation · Uterus → implantation"),
                ("done", "Oviduct first, then uterus!", "Oviduct, then uterus ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "फ़र्टिलाइज़ेशन यूटरस में?",
            "stamp": ("गलत!", "फ़र्टिलाइज़ेशन ओवीडक्ट में होता है!"),
            "rule": ("फ़र्टिलाइज़ेशन → ओवीडक्ट", "इम्प्लांटेशन → यूटरस"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "इंसानों में फ़र्टिलाइज़ेशन कहाँ होता है?",
                      "wrong": "<s>यूटरस में</s>",
                      "right": "<mark>ओवीडक्ट</mark> (फ़ैलोपियन ट्यूब) में; भ्रूण यूटरस में इम्प्लांट होता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी फ़ाइव!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #45"),
                ("hook", "फ़र्टिलाइज़ेशन यूटरस में होता है?", "फ़र्टिलाइज़ेशन यूटरस में?"),
                ("setup", "इंसानों में फ़र्टिलाइज़ेशन कहाँ होता है?", "इंसानों में फ़र्टिलाइज़ेशन कहाँ होता है?"),
                ("wrong", "बहुत से स्टूडेंट्स कहते हैं, यूटरस में। गलत!", "“यूटरस में” — गलत!"),
                ("right", "फ़र्टिलाइज़ेशन ओवीडक्ट में होता है। भ्रूण यूटरस में इम्प्लांट होता है।",
                 "ओवीडक्ट → फ़र्टिलाइज़ेशन · यूटरस → इम्प्लांटेशन"),
                ("done", "पहले ओवीडक्ट, फिर यूटरस!", "पहले ओवीडक्ट, फिर यूटरस ✓"),
            ],
        },
    },
}
