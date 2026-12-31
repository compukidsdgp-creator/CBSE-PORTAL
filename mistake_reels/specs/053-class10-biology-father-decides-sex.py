# Mistake Bank #53 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_PINK = "#be185d"
_BLUE = "#1d4ed8"
_SLATE = "#475569"


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0f172a"/></marker></defs>'
            + body + '</svg>')


def _egg(cx, cy, r=40):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fce7f3" stroke="{_PINK}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" font-size="40" font-weight="800" fill="{_PINK}">X</text>')


def _sperm(cx, cy, letter, col):
    # head with the chromosome letter, and a wavy tail to the left
    return (f'<path d="M{cx - 30} {cy} q-14 -14 -28 0 t-28 0 t-28 0" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="32" ry="26" fill="#dbeafe" stroke="{col}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy + 12}" text-anchor="middle" font-size="34" font-weight="800" fill="{col}">{letter}</text>')


def _t(x, y, text, col=_INK, size=30, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="700" fill="{col}">{text}</text>'


def svg_wrong(mother, choice, note):
    # the student's version: the mother picks boy or girl
    return _svg(_egg(130, 100, 62) + _t(130, 212, mother, _PINK, 28)
                + f'<path d="M220 100 L330 100" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'
                + _t(575, 116, choice, _RED, 44)
                + f'<text x="850" y="130" text-anchor="middle" font-size="90" font-weight="800" fill="{_RED}">✕</text>'
                + _t(850, 212, note, _RED, 28))


def svg_right(egg, sperm, girl, boy):
    # the fact: every egg is X; an X-sperm gives XX (girl), a Y-sperm gives XY (boy)
    def row(cy, letter, col, child, out):
        return (_egg(110, cy, 36) + _t(200, cy + 12, "+", _INK, 44) + _sperm(350, cy, letter, col)
                + f'<path d="M410 {cy} L500 {cy}" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'
                + _t(590, cy + 16, child, col, 46) + _t(680, cy + 12, out, col, 34, "start"))
    return _svg(_t(110, 26, egg, _PINK, 26) + _t(330, 26, sperm, _BLUE, 26)
                + row(80, "X", _PINK, "XX", girl) + row(176, "Y", _BLUE, "XY", boy))


REEL = {
    "id": "class10-biology-father-decides-sex",
    "number": 53,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "The mother decides boy or girl?",
            "stamp": ("WRONG", "The father's sperm decides!"),
            "rule": ("Egg: always X · Sperm: X or Y", "XX = girl · XY = boy"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Who decides whether the baby is a boy or a girl?",
                      "wrong": "<s>The mother</s>",
                      "right": "The <mark>father's sperm</mark>: every egg has X; sperm has X or Y",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("mother", "boy or girl?", "not her!"),
                      "svg_right": svg_right("egg", "sperm", "girl", "boy")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-three!", "Top board-exam mistakes · #53"),
                ("hook", "Does the mother decide the baby's sex?", "Mother decides the baby's sex?"),
                ("setup", "Boy or girl: whose chromosome decides?", "Boy or girl: whose chromosome decides?"),
                ("wrong", "Many students write, the mother's. Wrong!", "“The mother decides” — WRONG!"),
                ("right", "Every egg carries X. A sperm carries X or Y. So the father's sperm decides.",
                 "Egg: always X · Sperm: X or Y → father decides"),
                ("done", "The sperm decides!", "Sperm decides ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "लड़का या लड़की, माँ तय करती है?",
            "stamp": ("गलत!", "पिता का शुक्राणु तय करता है!"),
            "rule": ("अंडाणु: हमेशा X · शुक्राणु: X या Y", "XX = लड़की · XY = लड़का"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "बच्चा लड़का होगा या लड़की, ये कौन तय करता है?",
                      "wrong": "<s>माँ</s>",
                      "right": "<mark>पिता का शुक्राणु</mark>: हर अंडाणु में X; शुक्राणु में X या Y",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("माँ", "लड़का या लड़की?", "माँ नहीं!"),
                      "svg_right": svg_right("अंडाणु", "शुक्राणु", "लड़की", "लड़का")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी थ्री!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #53"),
                ("hook", "क्या बच्चे का लिंग माँ तय करती है?", "बच्चे का लिंग माँ तय करती है?"),
                ("setup", "लड़का होगा या लड़की, ये किसका क्रोमोसोम तय करता है?", "लड़का या लड़की: किसका क्रोमोसोम तय करता है?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, माँ का। गलत!", "“माँ तय करती है” — गलत!"),
                ("right", "हर अंडाणु में एक्स होता है। शुक्राणु में एक्स या वाई। इसलिए पिता का शुक्राणु तय करता है।",
                 "अंडाणु: हमेशा X · शुक्राणु: X या Y → पिता तय करता है"),
                ("done", "शुक्राणु तय करता है!", "शुक्राणु तय करता है ✓"),
            ],
        },
    },
}
