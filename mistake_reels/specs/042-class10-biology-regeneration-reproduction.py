# Mistake Bank #42 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="18" refY="15" orient="auto">'
            f'<path d="M0 0 L30 15 L0 30z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" marker-end="url(#{mid})"/>')


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


def _worm(x, y, s=1.0):
    """A flatworm (Planaria): arrow-shaped head with two eyespots, tapering tail; x,y = head tip, length 300*s."""
    p = (f"M{x} {y} L{x + 36 * s} {y - 34 * s} L{x + 48 * s} {y - 24 * s} C{x + 120 * s} {y - 36 * s} {x + 240 * s} {y - 30 * s} {x + 300 * s} {y}"
         f" C{x + 240 * s} {y + 30 * s} {x + 120 * s} {y + 36 * s} {x + 48 * s} {y + 24 * s} L{x + 36 * s} {y + 34 * s} Z")
    return (f'<path d="{p}" fill="#a16207" stroke="#713f12" stroke-width="3"/>'
            f'<circle cx="{x + 34 * s}" cy="{y - 10 * s}" r="{6 * s}" fill="#fff"/><circle cx="{x + 34 * s}" cy="{y + 10 * s}" r="{6 * s}" fill="#fff"/>')


_WORM_CUT = (_worm(30, 105) + '<path d="M128 55 V155 M228 55 V155" stroke="#e11d48" stroke-width="5" stroke-dasharray="10 8"/>'
             '<text x="178" y="200" text-anchor="middle" font-size="30" font-weight="700" fill="#0f172a">cut into pieces ✂</text>')
_THREE = "".join(_worm(390, y, .5) for y in (40, 110, 180))

# front: the student's version — regrowing pieces called reproduction
REGEN_SVG_WRONG = _svg(_WORM_CUT + _arrow("M330 110 H372", _RED, "rw1") + _THREE + _arrow("M560 110 H600", _RED, "rw2")
                       + _box(620, 62, 320, 96, "reproduction? ✕", "#fee2e2", _RED, _RED, 34))

# back: the fact — that is regeneration, not the normal way to reproduce
REGEN_SVG_RIGHT = _svg(_WORM_CUT + _arrow("M330 110 H372", _GREEN, "rr1") + _THREE + _arrow("M560 110 H600", _GREEN, "rr2")
                       + _box(620, 20, 320, 88, "regeneration ✓", "#dcfce7", _GREEN, _GREEN, 34)
                       + '<text x="780" y="150" text-anchor="middle" font-size="25" font-weight="700" fill="#0f172a">not the normal way</text>'
                       '<text x="780" y="182" text-anchor="middle" font-size="25" font-weight="700" fill="#0f172a">to reproduce</text>')

REEL = {
    "id": "class10-biology-regeneration-reproduction",
    "number": 42,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": REGEN_SVG_WRONG, "svg_right": REGEN_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Regeneration is reproduction?",
            "stamp": ("WRONG", "Regeneration ≠ reproduction!"),
            "rule": ("Regeneration = regrowing parts", "Not the same as reproduction"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Each piece of a cut Planaria grows into a whole worm. Reproduction?",
                      "wrong": "Planaria <s>reproduces by regeneration</s>",
                      "right": "It's <mark>regeneration</mark>, not the normal way to reproduce",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-two!", "Top board-exam mistakes · #42"),
                ("hook", "Regeneration is reproduction?", "Regeneration is reproduction?"),
                ("setup", "Cut Planaria into pieces: each piece grows into a whole worm.",
                 "Cut Planaria into pieces → each grows into a whole worm"),
                ("wrong", "Planaria reproduces by regeneration? Wrong!", "“Reproduces by regeneration” — WRONG!"),
                ("right", "That's regeneration. It isn't reproduction: organisms don't normally depend on being cut up.",
                 "Regeneration, not reproduction: organisms don't depend on being cut up"),
                ("done", "Regrowing isn't reproducing!", "Regrowing ≠ reproducing ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रीजेनरेशन ही रिप्रोडक्शन है?",
            "stamp": ("गलत!", "रीजेनरेशन ≠ रिप्रोडक्शन!"),
            "rule": ("रीजेनरेशन = खोए हिस्से फिर उगाना", "ये रिप्रोडक्शन नहीं है"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "कटे Planaria का हर टुकड़ा पूरा कीड़ा बनता है। क्या ये रिप्रोडक्शन है?",
                      "wrong": "Planaria <s>रीजेनरेशन से रिप्रोडक्शन करता है</s>",
                      "right": "ये <mark>रीजेनरेशन</mark> है, रिप्रोडक्शन का सामान्य तरीका नहीं",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी टू!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #42"),
                ("hook", "रीजेनरेशन ही रिप्रोडक्शन है?", "रीजेनरेशन ही रिप्रोडक्शन है?"),
                ("setup", "प्लेनेरिया को टुकड़ों में काटो, तो हर टुकड़ा पूरा कीड़ा बन जाता है।",
                 "Planaria के टुकड़े → हर टुकड़ा पूरा कीड़ा"),
                ("wrong", "तो प्लेनेरिया रीजेनरेशन से रिप्रोडक्शन करता है? गलत!", "“रीजेनरेशन से रिप्रोडक्शन” — गलत!"),
                ("right", "ये रीजेनरेशन है, रिप्रोडक्शन नहीं। जीव आम तौर पर कटकर रिप्रोडक्शन नहीं करते।",
                 "ये रीजेनरेशन है — जीव कटकर रिप्रोडक्शन नहीं करते"),
                ("done", "दोबारा उगना, रिप्रोडक्शन नहीं!", "रीजेनरेशन ≠ रिप्रोडक्शन ✓"),
            ],
        },
    },
}
