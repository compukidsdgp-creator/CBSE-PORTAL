# Mistake Bank #55 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_ORANGE = "#ea580c"
_SLATE = "#475569"
_CELL = ("#ccfbf1", "#0f766e")     # bacterium: fill, edge


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0f172a"/></marker></defs>'
            + body + '</svg>')


def _bac(cx, cy, w=190, h=70):
    fill, edge = _CELL
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
            f'<path d="M{cx - 48} {cy} q24 -18 48 0 t48 0" fill="none" stroke="{edge}" stroke-width="5" stroke-linecap="round"/>')


def _change(cx, cy, r=20):
    # a small triangle = one tiny change from a DNA-copying error
    return f'<path d="M{cx} {cy - r} L{cx + r} {cy + r * 0.75} L{cx - r} {cy + r * 0.75}z" fill="{_ORANGE}" stroke="#9a3412" stroke-width="3"/>'


def _t(x, y, text, col=_INK, size=28, weight=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{col}">{text}</text>'


def _split(parent):
    # parent bacterium on the left, arrows to two daughter cells
    return (_bac(130, 105, 210, 84) + _t(130, 190, parent, _SLATE, 28)
            + '<path d="M245 88 L345 52" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'
            + '<path d="M245 122 L345 172" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'
            + _bac(470, 45) + _bac(470, 180))


def svg_wrong(parent, same):
    # the student's version: two perfect copies
    return _svg(_split(parent) + _t(690, 132, "= =", _RED, 64, 800) + _t(690, 200, same, _RED, 28)
                + f'<text x="870" y="142" text-anchor="middle" font-size="96" font-weight="800" fill="{_RED}">✕</text>')


def svg_right(parent, tiny, same):
    # the fact: nearly the same, but one daughter carries a tiny copying change
    return _svg(_split(parent) + _change(520, 180)
                + '<path d="M555 180 L640 180" stroke="#9a3412" stroke-width="4" marker-end="url(#a)"/>'
                + _t(790, 192, tiny, _ORANGE, 34, 800)
                + _t(790, 58, same, _GREEN, 34, 800))


REEL = {
    "id": "class10-biology-asexual-variation",
    "number": 55,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Asexual offspring never vary?",
            "stamp": ("WRONG", "Minor variations still arise!"),
            "rule": ("DNA copying is never perfect", "Asexual: minor · Sexual: more"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Are daughter bacteria exact copies?",
                      "wrong": "Yes, <s>exact copies</s>",
                      "right": "No: DNA copying is not perfect, so <mark>minor variations</mark> arise",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("bacterium", "exact copies?"),
                      "svg_right": svg_right("bacterium", "tiny change", "nearly the same")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-five!", "Top board-exam mistakes · #55"),
                ("hook", "Asexual offspring never vary?", "Asexual offspring never vary?"),
                ("setup", "A bacterium splits in two. Are the daughters exact copies?",
                 "Bacterium splits in two: exact copies?"),
                ("wrong", "Many students write, yes, exact copies. Wrong!", "“Yes, exact copies” — WRONG!"),
                ("right", "DNA copying is never perfect. So minor variations still arise.",
                 "DNA copying isn't perfect → minor variations"),
                ("done", "Variation builds up slowly!", "Minor variation ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "अलैंगिक जनन में कोई विभिन्नता नहीं?",
            "stamp": ("गलत!", "थोड़ी विभिन्नता आती ही है!"),
            "rule": ("DNA की कॉपी कभी पूरी सही नहीं", "अलैंगिक: थोड़ी · लैंगिक: ज़्यादा"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "क्या नए बैक्टीरिया हूबहू कॉपी हैं?",
                      "wrong": "हाँ, <s>हूबहू कॉपी</s>",
                      "right": "नहीं: DNA की कॉपी पूरी सही नहीं होती, इसलिए <mark>थोड़ी विभिन्नता</mark> आती है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("बैक्टीरिया", "हूबहू कॉपी?"),
                      "svg_right": svg_right("बैक्टीरिया", "छोटा बदलाव", "लगभग एक जैसे")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी फ़ाइव!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #55"),
                ("hook", "अलैंगिक जनन में कोई विभिन्नता नहीं?", "अलैंगिक जनन में कोई विभिन्नता नहीं?"),
                ("setup", "एक बैक्टीरिया दो में बँटता है। क्या दोनों हूबहू कॉपी हैं?",
                 "बैक्टीरिया दो में बँटा: हूबहू कॉपी?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, हाँ, हूबहू कॉपी। गलत!", "“हाँ, हूबहू कॉपी” — गलत!"),
                ("right", "डी एन ए की कॉपी कभी पूरी तरह सही नहीं होती। इसलिए थोड़ी विभिन्नता आती ही है।",
                 "DNA की कॉपी पूरी सही नहीं → थोड़ी विभिन्नता"),
                ("done", "विभिन्नता धीरे-धीरे जमा होती है!", "थोड़ी विभिन्नता ✓"),
            ],
        },
    },
}
