# Mistake Bank #27 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _tube(x, foam, scum):
    """A wide test tube of hard water centred at x. foam = rows of lather bubbles; scum = grey curdy layer on the water."""
    w, top, bot, water = 100, 56, 222, 132
    r = w // 2
    body = f'<path d="M{x - r} {water} V{bot - r} a{r} {r} 0 0 0 {w} 0 V{water} Z" fill="#bfdbfe"/>'
    for i in range(foam):
        for dx in (-33, -11, 11, 33):
            body += f'<circle cx="{x + dx + (5 if i % 2 else 0)}" cy="{water - 9 - i * 17}" r="11" fill="#fff" stroke="#94a3b8" stroke-width="2"/>'
    if scum:
        body += (f'<path d="M{x - r} {water} q12.5 -12 25 0 q12.5 -12 25 0 q12.5 -12 25 0 q12.5 -12 25 0 V{water + 18} H{x - r} Z" fill="#78716c"/>'
                 + "".join(f'<circle cx="{x + dx}" cy="{water + 34 + dy}" r="6" fill="#78716c"/>' for dx, dy in ((-22, 0), (14, 10), (-4, 26))))
    body += f'<path d="M{x - r} {top} V{bot - r} a{r} {r} 0 0 0 {w} 0 V{top}" fill="none" stroke="{_INK}" stroke-width="5"/>'
    return body


def _side(x, name, status, col):
    return (f'<text x="{x}" y="128" font-size="40" font-weight="800" fill="{_INK}">{name}</text>'
            f'<text x="{x}" y="178" font-size="32" font-weight="800" fill="{col}">{status}</text>')


_HEAD = '<text x="480" y="30" text-anchor="middle" font-size="28" font-weight="700" fill="#1e3a8a">in hard water (Ca²⁺, Mg²⁺)</text>'

# front: the student's picture — scum blamed on the detergent
SCUM_SVG_WRONG = _svg(_HEAD + _tube(100, 4, False) + _side(170, "Soap", "lather?", _RED)
                      + _tube(560, 1, True) + _side(630, "Detergent", "scum? ✕", _RED))

# back: the fact — soap gives scum and little lather; detergent still lathers
SCUM_SVG_RIGHT = _svg(_HEAD + _tube(100, 1, True) + _side(170, "Soap", "scum ✓", _GREEN)
                      + _tube(560, 4, False) + _side(630, "Detergent", "lather ✓", _GREEN))

REEL = {
    "id": "class10-chemistry-soap-scum",
    "number": 27,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": SCUM_SVG_WRONG, "svg_right": SCUM_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Detergents forming scum",
            "stamp": ("WRONG", "Soap forms scum,<br>not detergent!"),
            "rule": ("Soap + hard water → scum", "Detergents work in hard water"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which forms scum in hard water?",
                      "wrong": "Detergent — <s>it forms scum</s>",
                      "right": "<mark>Soap</mark> forms scum with Ca²⁺ and Mg²⁺. Detergents don’t.",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-seven!", "Top board-exam mistakes · #27"),
                ("hook", "Detergents forming scum?", "Detergents forming scum?"),
                ("setup", "Which one forms scum in hard water?", "Which forms scum in hard water?"),
                ("wrong", "Many students say detergent. Wrong!", "“Detergent forms scum” — WRONG!"),
                ("right", "Soap forms scum with calcium and magnesium ions. Detergents don't.",
                 "Soap + Ca²⁺ / Mg²⁺ → scum · detergents don’t"),
                ("done", "So detergents work in hard water!", "Detergents work in hard water ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "डिटर्जेंट से स्कम बनना?",
            "stamp": ("गलत!", "स्कम साबुन बनाता है,<br>डिटर्जेंट नहीं!"),
            "rule": ("साबुन + हार्ड वॉटर → स्कम", "डिटर्जेंट → स्कम नहीं"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "हार्ड वॉटर में स्कम कौन बनाता है?",
                      "wrong": "डिटर्जेंट — <s>वो स्कम बनाता है</s>",
                      "right": "<mark>साबुन</mark> Ca²⁺ और Mg²⁺ के साथ स्कम बनाता है। डिटर्जेंट नहीं।",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी सेवन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #27"),
                ("hook", "डिटर्जेंट से स्कम बनना?", "डिटर्जेंट से स्कम बनना?"),
                ("setup", "हार्ड वॉटर में स्कम कौन बनाता है?", "हार्ड वॉटर में स्कम कौन बनाता है?"),
                ("wrong", "बहुत से स्टूडेंट्स कहते हैं डिटर्जेंट। गलत!", "“डिटर्जेंट स्कम बनाता है” — गलत!"),
                ("right", "स्कम साबुन बनाता है, कैल्शियम और मैग्नीशियम आयन के साथ। डिटर्जेंट नहीं।",
                 "साबुन + Ca²⁺ / Mg²⁺ → स्कम · डिटर्जेंट नहीं"),
                ("done", "इसलिए डिटर्जेंट हार्ड वॉटर में भी काम करता है!", "डिटर्जेंट हार्ड वॉटर में भी काम करता है ✓"),
            ],
        },
    },
}
