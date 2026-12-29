# Mistake Bank #48 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


_ARROW = ('<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0f172a"/></marker></defs>'
          '<path d="M370 115 H452" stroke="#0f172a" stroke-width="6" marker-end="url(#a)"/>')

# front: the student's version — pills / copper-T protect against HIV
STD_SVG_WRONG = _svg(_ARROW
                     + _box(30, 24, 320, 84, "oral pills", "#f1f5f9", _INK, _INK, 32)
                     + _box(30, 122, 320, 84, "copper-T", "#f1f5f9", _INK, _INK, 32)
                     + _box(480, 70, 450, 92, "stop HIV? ✕", "#fee2e2", _RED, _RED, 36))

# back: the fact — pills and copper-T only prevent pregnancy; barrier (condom) helps prevent STDs
STD_SVG_RIGHT = _svg(_box(30, 24, 430, 84, "oral pills ✕", "#fee2e2", _RED, _RED, 36)
                     + _box(500, 24, 430, 84, "copper-T ✕", "#fee2e2", _RED, _RED, 36)
                     + _box(130, 128, 700, 90, "condom (barrier) ✓", "#dcfce7", _GREEN, _GREEN, 38))

REEL = {
    "id": "class10-biology-barrier-std",
    "number": 48,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": STD_SVG_WRONG, "svg_right": STD_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Pills protect against HIV?",
            "stamp": ("WRONG", "Only barrier methods help!"),
            "rule": ("Pills, copper-T: no STD protection", "Only barrier methods help"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which contraceptive method helps prevent STDs like HIV?",
                      "wrong": "<s>Oral pills and copper-T</s>",
                      "right": "Only <mark>barrier methods</mark> such as condoms help prevent STDs",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-eight!", "Top board-exam mistakes · #48"),
                ("hook", "Pills and copper-T protect against H I V?", "Pills protect against HIV?"),
                ("setup", "Which contraceptive helps prevent sexually transmitted diseases?", "Which method helps prevent STDs?"),
                ("wrong", "Many students write, oral pills or copper-T. Wrong!", "“Oral pills, copper-T” — WRONG!"),
                ("right", "Only barrier methods, like condoms, help prevent these diseases.",
                 "Only BARRIER methods (condoms) help prevent STDs"),
                ("done", "Barrier methods only!", "Barrier methods ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "पिल्स HIV से बचाती हैं?",
            "stamp": ("गलत!", "सिर्फ़ बैरियर तरीके बचाते हैं!"),
            "rule": ("पिल्स, कॉपर-T: STD से बचाव नहीं", "सिर्फ़ बैरियर तरीके बचाते हैं"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "HIV जैसे यौन संचारित रोगों (STD) से कौन सा तरीका बचाता है?",
                      "wrong": "<s>ओरल पिल्स और कॉपर-T</s>",
                      "right": "सिर्फ़ <mark>बैरियर तरीके</mark>, जैसे कंडोम, STD से बचाव में मदद करते हैं",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी एट!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #48"),
                ("hook", "पिल्स और कॉपर टी, एच आई वी से बचाते हैं?", "पिल्स HIV से बचाती हैं?"),
                ("setup", "यौन संचारित रोगों से कौन सा तरीका बचाता है?", "STD से कौन सा तरीका बचाता है?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, ओरल पिल्स या कॉपर टी। गलत!", "“ओरल पिल्स, कॉपर-T” — गलत!"),
                ("right", "सिर्फ़ बैरियर तरीके, जैसे कंडोम, इन रोगों से बचाव में मदद करते हैं।",
                 "सिर्फ़ बैरियर तरीके (कंडोम) STD से बचाते हैं"),
                ("done", "सिर्फ़ बैरियर तरीके!", "बैरियर तरीके ✓"),
            ],
        },
    },
}
