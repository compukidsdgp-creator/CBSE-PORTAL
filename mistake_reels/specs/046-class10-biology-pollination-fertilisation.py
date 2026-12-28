# Mistake Bank #46 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_AMBER = "#b45309"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


def _pin(x, y, n, col):
    return (f'<circle cx="{x}" cy="{y}" r="19" fill="{col}" stroke="#fff" stroke-width="4"/>'
            f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-size="25" font-weight="800" fill="#fff">{n}</text>')


# Pistil: stigma (with a pollen grain on it), style, ovary holding one ovule with its egg
_PISTIL = ('<ellipse cx="200" cy="34" rx="38" ry="13" fill="#fde68a" stroke="#a16207" stroke-width="4"/>'
           '<rect x="191" y="46" width="18" height="70" fill="#bbf7d0" stroke="#15803d" stroke-width="4"/>'
           '<ellipse cx="200" cy="160" rx="80" ry="48" fill="#bbf7d0" stroke="#15803d" stroke-width="4"/>'
           '<ellipse cx="200" cy="168" rx="22" ry="28" fill="#fef3c7" stroke="#a16207" stroke-width="4"/>'
           '<circle cx="200" cy="176" r="8" fill="#be185d"/>'
           '<circle cx="200" cy="16" r="12" fill="#facc15" stroke="#a16207" stroke-width="3"/>'
           '<text x="62" y="40" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">stigma</text>'
           '<text x="62" y="176" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">ovule</text>'
           '<path d="M98 170 L176 170" stroke="#0f172a" stroke-width="3"/>')

# pollen tube: from the grain down the style into the ovule
_TUBE = '<path d="M200 28 V140 Q200 152 200 160" fill="none" stroke="#a16207" stroke-width="5" stroke-dasharray="9 6"/>'

# front: the student's version — pollination = fusion of gametes
POLL_SVG_WRONG = _svg(_PISTIL
                      + _box(440, 70, 490, 92, "pollination = fusion? ✕", "#fee2e2", _RED, _RED, 36))

# back: ① pollen reaches the stigma (pollination), ② male germ cell fuses with the egg in the ovule (fertilisation)
POLL_SVG_RIGHT = _svg(_PISTIL + _TUBE + _pin(250, 18, "1", _AMBER) + _pin(250, 176, "2", _GREEN)
                      + _box(420, 24, 520, 86, "① pollen on stigma: pollination", "#fef3c7", _AMBER, _AMBER, 29)
                      + _box(420, 122, 520, 86, "② fuses with egg: fertilisation", "#dcfce7", _GREEN, _GREEN, 29))

REEL = {
    "id": "class10-biology-pollination-fertilisation",
    "number": 46,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": POLL_SVG_WRONG, "svg_right": POLL_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Pollination = fertilisation?",
            "stamp": ("WRONG", "Pollination only carries the pollen!"),
            "rule": ("Pollination = pollen to stigma", "Fertilisation = fusion with egg"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "What is pollination?",
                      "wrong": "<s>Fusion of male and female gametes</s>",
                      "right": "<mark>Transfer of pollen</mark> from anther to stigma; fusion in the ovule is fertilisation",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-six!", "Top board-exam mistakes · #46"),
                ("hook", "Pollination is not fertilisation!", "Pollination = fertilisation?"),
                ("setup", "What is pollination?", "What is pollination?"),
                ("wrong", "Many students write, fusion of gametes. Wrong!", "“Fusion of gametes” — WRONG!"),
                ("right", "Pollination carries pollen to the stigma. The male germ cell fusing with the egg is fertilisation.",
                 "Pollen → stigma = pollination · Fusion in ovule = fertilisation"),
                ("done", "Transfer first, then fusion!", "Transfer, then fusion ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "पॉलिनेशन = फ़र्टिलाइज़ेशन?",
            "stamp": ("गलत!", "पॉलिनेशन सिर्फ़ पोलन पहुँचाना है!"),
            "rule": ("पॉलिनेशन = पोलन स्टिग्मा तक", "फ़र्टिलाइज़ेशन = एग से मिलना"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "पॉलिनेशन क्या है?",
                      "wrong": "<s>नर और मादा गैमीट का मिलना</s>",
                      "right": "<mark>पोलन का स्टिग्मा तक पहुँचना</mark>; ओव्यूल में मिलना फ़र्टिलाइज़ेशन है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी सिक्स!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #46"),
                ("hook", "पॉलिनेशन और फ़र्टिलाइज़ेशन में गड़बड़!", "पॉलिनेशन = फ़र्टिलाइज़ेशन?"),
                ("setup", "पॉलिनेशन क्या है?", "पॉलिनेशन क्या है?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, गैमीट का मिलना। गलत!", "“गैमीट का मिलना” — गलत!"),
                ("right", "पॉलिनेशन मतलब पोलन का स्टिग्मा तक पहुँचना। ओव्यूल में मेल जर्म सेल का एग से मिलना, फ़र्टिलाइज़ेशन है।",
                 "पोलन → स्टिग्मा = पॉलिनेशन · ओव्यूल में मिलना = फ़र्टिलाइज़ेशन"),
                ("done", "पहले पहुँचना, फिर मिलना!", "पहले पहुँचना, फिर मिलना ✓"),
            ],
        },
    },
}
