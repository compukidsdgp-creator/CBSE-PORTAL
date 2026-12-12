# Mistake Bank #30 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_FAT = "#facc15"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(x1, x2, y, label, col):
    """Horizontal arrow from x1 to x2 at height y, with its label above."""
    return (f'<path d="M{x1} {y} H{x2 - 14}" stroke="{col}" stroke-width="5"/>'
            f'<path d="M{x2 - 18} {y - 12} L{x2} {y} L{x2 - 18} {y + 12} Z" fill="{col}"/>'
            f'<text x="{(x1 + x2) // 2}" y="{y - 22}" text-anchor="middle" font-size="28" font-weight="800" fill="{col}">{label}</text>')


_GLOBULE = (f'<circle cx="96" cy="104" r="70" fill="{_FAT}" stroke="{_INK}" stroke-width="4"/>'
            f'<text x="96" y="114" text-anchor="middle" font-size="30" font-weight="800" fill="{_INK}">fat</text>')

_DROPLETS = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{_FAT}" stroke="{_INK}" stroke-width="3"/>'
                    for x, y, r in [(332, 78, 17), (372, 70, 14), (410, 84, 16), (344, 118, 15), (386, 112, 17),
                                    (424, 124, 13), (356, 152, 14), (398, 150, 15)])

# front: the student's version — bile itself digests the fat
BILE_SVG_WRONG = _svg(
    _GLOBULE + _arrow(186, 340, 104, "bile", _INK)
    + f'<text x="360" y="96" font-size="38" font-weight="800" fill="{_RED}">fatty acids</text>'
    + f'<text x="360" y="140" font-size="38" font-weight="800" fill="{_RED}">+ glycerol ✕</text>'
    + f'<text x="480" y="216" text-anchor="middle" font-size="30" font-weight="700" fill="{_RED}">bile digests fat? ✕</text>')

# back: the fact — bile salts emulsify, lipase (pancreas) digests
BILE_SVG_RIGHT = _svg(
    _GLOBULE + _arrow(180, 306, 104, "bile", _GREEN) + _DROPLETS
    + _arrow(446, 572, 104, "lipase", _GREEN)
    + f'<text x="586" y="96" font-size="34" font-weight="800" fill="{_GREEN}">fatty acids</text>'
    + f'<text x="586" y="138" font-size="34" font-weight="800" fill="{_GREEN}">+ glycerol ✓</text>'
    + f'<text x="480" y="216" text-anchor="middle" font-size="30" font-weight="700" fill="{_GREEN}">bile emulsifies · lipase digests ✓</text>')

REEL = {
    "id": "class10-biology-bile-enzyme",
    "number": 30,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": BILE_SVG_WRONG, "svg_right": BILE_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Bile digests fats?",
            "stamp": ("WRONG", "Bile has no enzyme!"),
            "rule": ("Bile emulsifies fats (no enzyme)", "Lipase digests them"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "What does bile do to fats?",
                      "wrong": "Bile <s>digests fats</s>",
                      "right": "Bile <mark>emulsifies</mark> fats; lipase digests them",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty!", "Top board-exam mistakes · #30"),
                ("hook", "Bile digests fats?", "Bile digests fats?"),
                ("setup", "What does bile do to fats?", "What does bile do to fats?"),
                ("wrong", "Bile digests them? Wrong! Bile has no enzyme.", "Bile digests fats? WRONG — no enzyme!"),
                ("right", "Bile salts break fat into small droplets. Lipase then digests them.",
                 "Bile emulsifies fat · lipase digests it"),
                ("done", "Bile emulsifies, lipase digests!", "Bile emulsifies, lipase digests ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "बाइल फ़ैट पचाता है?",
            "stamp": ("गलत!", "बाइल में कोई<br>एंज़ाइम नहीं!"),
            "rule": ("बाइल: फ़ैट की छोटी बूंदें", "लाइपेज़: फ़ैट का पाचन"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "बाइल फ़ैट के साथ क्या करता है?",
                      "wrong": "बाइल <s>फ़ैट पचाता है</s>",
                      "right": "बाइल फ़ैट को <mark>छोटी बूंदों</mark> में तोड़ता है; लाइपेज़ पचाता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #30"),
                ("hook", "बाइल फ़ैट पचाता है?", "बाइल फ़ैट पचाता है?"),
                ("setup", "बाइल फ़ैट के साथ क्या करता है?", "बाइल फ़ैट के साथ क्या करता है?"),
                ("wrong", "फ़ैट पचाता है? गलत! बाइल में कोई एंज़ाइम नहीं होता।", "बाइल फ़ैट पचाता है? गलत — एंज़ाइम नहीं!"),
                ("right", "बाइल सॉल्ट्स फ़ैट को छोटी छोटी बूंदों में तोड़ते हैं। फिर लाइपेज़ उन्हें पचाता है।",
                 "बाइल: फ़ैट की छोटी बूंदें · लाइपेज़: पाचन"),
                ("done", "बाइल तोड़ता है, लाइपेज़ पचाता है!", "बाइल तोड़ता है, लाइपेज़ पचाता है ✓"),
            ],
        },
    },
}
