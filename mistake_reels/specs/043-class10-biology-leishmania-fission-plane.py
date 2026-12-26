# Mistake Bank #43 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _cut(x1, y1, x2, y2, col):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="6" stroke-dasharray="12 9"/>'


def _label(x, text, col, size=30):
    return f'<text x="{x}" y="218" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>'


# Amoeba: irregular lobed cell with a nucleus
_AMOEBA = ('<path d="M140 100 C138 52 188 28 230 42 C272 22 322 52 306 96 C332 132 290 178 240 166 C198 186 148 162 160 130 C130 124 134 110 140 100 Z"'
           ' fill="#cffafe" stroke="#0e7490" stroke-width="4"/><circle cx="226" cy="104" r="15" fill="#0e7490"/>')
_AMOEBA_CUTS = (_cut(226, 22, 226, 186, _GREEN) + _cut(150, 42, 302, 166, _GREEN) + _cut(150, 166, 302, 42, _GREEN))

# Leishmania: spindle-shaped cell with a nucleus and a whip-like flagellum at one end
_LEISH = ('<path d="M520 100 C560 52 740 52 800 100 C740 148 560 148 520 100 Z" fill="#fef3c7" stroke="#b45309" stroke-width="4"/>'
          '<circle cx="640" cy="100" r="17" fill="#b45309"/>'
          '<path d="M800 100 q20 -24 40 0 t40 0 t40 0" fill="none" stroke="#b45309" stroke-width="5"/>'
          '<text x="862" y="62" text-anchor="middle" font-size="22" font-weight="700" fill="#92400e">flagellum</text>')

# front: the student's version — Leishmania split in any plane, like Amoeba
LEISH_SVG_WRONG = _svg(_AMOEBA + _AMOEBA_CUTS + _label(226, "Amoeba: any plane", _INK)
                       + _LEISH + _cut(660, 34, 660, 166, _RED) + _cut(585, 40, 735, 160, _RED) + _cut(585, 160, 735, 40, _RED)
                       + _label(680, "Leishmania: any plane? ✕", _RED))

# back: the fact — one definite (lengthwise) plane, set by the flagellum end
LEISH_SVG_RIGHT = _svg(_AMOEBA + _AMOEBA_CUTS + _label(226, "Amoeba: any plane", _INK)
                       + _LEISH + _cut(496, 100, 812, 100, _GREEN)
                       + _label(680, "Leishmania: definite plane ✓", _GREEN))

REEL = {
    "id": "class10-biology-leishmania-fission-plane",
    "number": 43,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": LEISH_SVG_WRONG, "svg_right": LEISH_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Leishmania splits in any plane?",
            "stamp": ("WRONG", "Leishmania: a definite plane!"),
            "rule": ("Amoeba → splits in any plane", "Leishmania → a definite plane"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Binary fission: Amoeba splits in any plane. And Leishmania?",
                      "wrong": "<s>Any plane, like Amoeba</s>",
                      "right": "A <mark>definite plane</mark>, set by its flagellum",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-three!", "Top board-exam mistakes · #43"),
                ("hook", "Leishmania splits in any plane?", "Leishmania splits in any plane?"),
                ("setup", "In binary fission, Amoeba can split in any plane.", "Binary fission: Amoeba splits in any plane"),
                ("wrong", "So Leishmania does too? Wrong!", "“Leishmania too” — WRONG!"),
                ("right", "Leishmania has a whip-like flagellum at one end. It splits in a definite plane.",
                 "Flagellum at one end → Leishmania splits in a definite plane"),
                ("done", "Leishmania: definite plane!", "Leishmania: definite plane ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "लीशमैनिया किसी भी प्लेन में बँटता है?",
            "stamp": ("गलत!", "लीशमैनिया: एक निश्चित प्लेन!"),
            "rule": ("अमीबा → किसी भी प्लेन में", "लीशमैनिया → निश्चित प्लेन में"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "बाइनरी फ़िशन: अमीबा किसी भी प्लेन में बँटता है। और Leishmania?",
                      "wrong": "<s>अमीबा की तरह किसी भी प्लेन में</s>",
                      "right": "<mark>निश्चित प्लेन</mark> में, फ़्लैजेलम के हिसाब से",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी थ्री!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #43"),
                ("hook", "लीशमैनिया किसी भी प्लेन में बँटता है?", "लीशमैनिया किसी भी प्लेन में बँटता है?"),
                ("setup", "बाइनरी फ़िशन में अमीबा किसी भी प्लेन में बँट सकता है।", "बाइनरी फ़िशन: अमीबा किसी भी प्लेन में बँटता है"),
                ("wrong", "तो लीशमैनिया भी? गलत!", "“लीशमैनिया भी” — गलत!"),
                ("right", "लीशमैनिया के एक सिरे पर फ़्लैजेलम होता है, इसलिए ये एक निश्चित प्लेन में बँटता है।",
                 "एक सिरे पर फ़्लैजेलम → लीशमैनिया निश्चित प्लेन में बँटता है"),
                ("done", "अमीबा किसी भी प्लेन में, लीशमैनिया निश्चित प्लेन में!", "लीशमैनिया: निश्चित प्लेन ✓"),
            ],
        },
    },
}
