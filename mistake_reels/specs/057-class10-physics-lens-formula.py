# Mistake Bank #57 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_SLATE = "#475569"


def _t(x, y, text, col=_INK, size=28, weight=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{col}">{text}</text>'


def _box(x, head, f, m, col, fill):
    return (f'<rect x="{x}" y="14" width="420" height="202" rx="18" fill="{fill}" stroke="{col}" stroke-width="5"/>'
            + _t(x + 210, 58, head, col, 32, 800)
            + _t(x + 210, 126, f, _INK, 40, 800)
            + _t(x + 210, 188, m, _INK, 40, 800))


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def svg_wrong(mirror, lens):
    # the student's version: the mirror forms copied into the lens box
    return _svg(_box(20, mirror, "1/v + 1/u = 1/f", "m = −v/u", _SLATE, "#f1f5f9")
                + _box(520, lens, "1/v + 1/u = 1/f", "m = −v/u", _RED, "#fee2e2")
                + _t(900, 60, "✕", _RED, 52, 800))


def svg_right(mirror, lens):
    # the fact: lens formula has a minus sign, lens magnification has none
    return _svg(_box(20, mirror, "1/v + 1/u = 1/f", "m = −v/u", _SLATE, "#f1f5f9")
                + _box(520, lens, "1/v − 1/u = 1/f", "m = v/u", _GREEN, "#dcfce7")
                + _t(900, 60, "✓", _GREEN, 52, 800))


REEL = {
    "id": "class10-physics-lens-formula",
    "number": 57,
    "subject_key": "class10/science", "chapter": 9, "chapter_title": "Light – Reflection and Refraction",
    "notes": "notes/class-10/science/light-reflection-and-refraction.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Physics · Ch 9",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Mirror formula for a lens?",
            "stamp": ("WRONG", "That's the mirror formula!"),
            "rule": ("Mirror: 1/v + 1/u = 1/f, m = −v/u", "Lens: 1/v − 1/u = 1/f, m = v/u"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Lens formula and magnification?",
                      "wrong": "<s>1/v + 1/u = 1/f</s>, <s>m = −v/u</s>",
                      "right": "<mark>1/v − 1/u = 1/f</mark>, <mark>m = v/u</mark>",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("MIRROR", "LENS"),
                      "svg_right": svg_right("MIRROR", "LENS")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-seven!", "Top board-exam mistakes · #57"),
                ("hook", "Mirror formula for a lens?", "Mirror formula for a lens?"),
                ("setup", "Lens formula and magnification?", "Lens formula and magnification?"),
                ("wrong", "Students copy the mirror formula, with a plus. Wrong!",
                 "Lens: 1/v + 1/u = 1/f? WRONG!"),
                ("right", "For a lens, one by v minus one by u. And m is v by u.",
                 "Lens: 1/v − 1/u = 1/f, m = v/u"),
                ("done", "Minus in the formula, none in m!", "Lens formula ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Physics · Ch 9",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "लेंस में मिरर का फ़ॉर्मूला?",
            "stamp": ("गलत!", "ये तो मिरर का फ़ॉर्मूला है!"),
            "rule": ("मिरर: 1/v + 1/u = 1/f, m = −v/u", "लेंस: 1/v − 1/u = 1/f, m = v/u"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "लेंस फ़ॉर्मूला और मैग्निफ़िकेशन?",
                      "wrong": "<s>1/v + 1/u = 1/f</s>, <s>m = −v/u</s>",
                      "right": "<mark>1/v − 1/u = 1/f</mark>, <mark>m = v/u</mark>",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("मिरर", "लेंस"),
                      "svg_right": svg_right("मिरर", "लेंस")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी सेवन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #57"),
                ("hook", "लेंस में मिरर का फ़ॉर्मूला?", "लेंस में मिरर का फ़ॉर्मूला?"),
                ("setup", "लेंस का फ़ॉर्मूला और मैग्निफ़िकेशन?", "लेंस फ़ॉर्मूला और मैग्निफ़िकेशन?"),
                ("wrong", "स्टूडेंट्स प्लस वाला मिरर फ़ॉर्मूला लिख देते हैं। गलत!",
                 "लेंस: 1/v + 1/u = 1/f? गलत!"),
                ("right", "लेंस में, वन बाय वी माइनस वन बाय यू। और एम बराबर वी बाय यू।",
                 "लेंस: 1/v − 1/u = 1/f, m = v/u"),
                ("done", "फ़ॉर्मूले में माइनस, एम में नहीं!", "लेंस फ़ॉर्मूला ✓"),
            ],
        },
    },
}
