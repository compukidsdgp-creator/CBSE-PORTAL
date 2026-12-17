# Mistake Bank #40 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="18" refY="15" orient="auto">'
            f'<path d="M0 0 L30 15 L0 30z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" marker-end="url(#{mid})"/>')


def _pot(x):
    return (f'<path d="M{x - 42} 176 H{x + 42} L{x + 30} 226 H{x - 30} Z" fill="#c2410c" stroke="#7c2d12" stroke-width="4" stroke-linejoin="round"/>'
            f'<rect x="{x - 50}" y="164" width="100" height="18" rx="5" fill="#ea580c" stroke="#7c2d12" stroke-width="4"/>')


def _leaf(x, y, rot, size, fill):
    """One leaf joined to the stem at (x, y); rot 0 = pointing right, positive = drooping on the right-hand side."""
    return (f'<path transform="translate({x} {y}) rotate({rot}) scale({size})" d="M0 0 Q30 -26 72 0 Q30 26 0 0 Z M0 0 H58" '
            f'fill="{fill}" stroke="#166534" stroke-width="3.5" stroke-linejoin="round"/>')


def _plant(x, top, pairs, fill):
    """Healthy plant: upright stem from the pot to `top`, leaves pointing up and out at each height in `pairs`."""
    return (f'<path d="M{x} 164 V{top}" stroke="#166534" stroke-width="8" stroke-linecap="round"/>'
            + "".join(_leaf(x, y, -28, 0.9, fill) + _leaf(x, y, -152, 0.9, fill) for y in pairs)
            + _leaf(x, top + 4, -90, 0.5, fill) + _pot(x))


def _wilted(x):
    """Same height as the starting plant, leaves hanging down."""
    f = "#bef264"
    return (f'<path d="M{x} 164 Q{x - 4} 110 {x + 4} 84 Q{x + 12} 58 {x + 34} 64" fill="none" stroke="#166534" stroke-width="8" stroke-linecap="round"/>'
            + _leaf(x, 124, 62, 0.8, f) + _leaf(x, 124, 118, 0.8, f) + _leaf(x + 3, 90, 60, 0.8, f) + _leaf(x + 3, 90, 122, 0.8, f)
            + _leaf(x + 34, 64, 76, 0.5, f) + _pot(x))


def _mid(col, mid, verdict):
    return (f'<text x="480" y="78" text-anchor="middle" font-size="32" font-weight="800" fill="{_INK}">abscisic acid</text>'
            + _arrow("M340 112 H612", col, mid)
            + f'<text x="480" y="166" text-anchor="middle" font-size="32" font-weight="800" fill="{col}">{verdict}</text>')


# front: the student's version — abscisic acid makes the plant grow
ABA_SVG_WRONG = _svg(_plant(190, 78, (130, 100), "#4ade80") + _mid(_RED, "ab1", "grows taller? ✕")
                     + _plant(770, 34, (136, 100, 64), "#4ade80"))

# back: the fact — growth inhibited, leaves wilt
ABA_SVG_RIGHT = _svg(_plant(190, 78, (130, 100), "#4ade80") + _mid(_GREEN, "ab2", "leaves wilt ✓") + _wilted(770))

REEL = {
    "id": "class10-biology-abscisic-acid",
    "number": 40,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": ABA_SVG_WRONG, "svg_right": ABA_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Abscisic acid promotes growth?",
            "stamp": ("WRONG", "Abscisic acid inhibits growth!"),
            "rule": ("Auxin, gibberellin → promote", "Abscisic acid → inhibits"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which plant hormones promote growth?",
                      "wrong": "Auxin, gibberellin, <s>abscisic acid</s>",
                      "right": "Auxin, gibberellin. Abscisic acid <mark>inhibits</mark> growth",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty!", "Top board-exam mistakes · #40"),
                ("hook", "Abscisic acid promotes growth?", "Abscisic acid promotes growth?"),
                ("setup", "Which plant hormones promote growth?", "Which plant hormones promote growth?"),
                ("wrong", "Auxin, gibberellin and abscisic acid? Wrong!", "“Auxin, gibberellin, abscisic acid” — WRONG!"),
                ("right", "Abscisic acid inhibits growth. Its effects include wilting of leaves.",
                 "Abscisic acid inhibits growth; effects include wilting of leaves"),
                ("done", "Abscisic acid slows growth!", "Abscisic acid = growth inhibitor ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "एब्सिसिक एसिड ग्रोथ बढ़ाता है?",
            "stamp": ("गलत!", "एब्सिसिक एसिड ग्रोथ रोकता है!"),
            "rule": ("ऑक्सिन, जिबरेलिन → ग्रोथ बढ़ाएँ", "एब्सिसिक एसिड → ग्रोथ रोके"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "कौन से प्लांट हार्मोन ग्रोथ बढ़ाते हैं?",
                      "wrong": "ऑक्सिन, जिबरेलिन, <s>एब्सिसिक एसिड</s>",
                      "right": "ऑक्सिन, जिबरेलिन। एब्सिसिक एसिड ग्रोथ <mark>रोकता है</mark>",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #40"),
                ("hook", "क्या एब्सिसिक एसिड ग्रोथ बढ़ाता है?", "एब्सिसिक एसिड ग्रोथ बढ़ाता है?"),
                ("setup", "कौन से प्लांट हार्मोन ग्रोथ बढ़ाते हैं?", "कौन से प्लांट हार्मोन ग्रोथ बढ़ाते हैं?"),
                ("wrong", "ऑक्सिन, जिबरेलिन और एब्सिसिक एसिड? गलत!", "“ऑक्सिन, जिबरेलिन, एब्सिसिक एसिड” — गलत!"),
                ("right", "एब्सिसिक एसिड ग्रोथ रोकता है। इससे पत्तियाँ मुरझा जाती हैं।",
                 "एब्सिसिक एसिड ग्रोथ रोकता है, पत्तियाँ मुरझाती हैं"),
                ("done", "याद रखो, एब्सिसिक एसिड ग्रोथ रोकता है!", "एब्सिसिक एसिड = ग्रोथ रोके ✓"),
            ],
        },
    },
}
