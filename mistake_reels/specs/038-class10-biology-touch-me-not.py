# Mistake Bank #38 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#0369a1"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="18" refY="15" orient="auto">'
            f'<path d="M0 0 L30 15 L0 30z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" marker-end="url(#{mid})"/>')


def _leaf(x, y, scale, folded):
    """A row of paired leaflets on one stalk: spread open, or folded forward along a drooping stalk."""
    tilt, n = (74 if folded else 12), 7
    pairs = "".join(
        f'<g transform="translate({44 + i * 30} 0)">'
        f'<ellipse cx="0" cy="-34" rx="11" ry="32" transform="rotate({tilt})" fill="#4ade80" stroke="#166534" stroke-width="3"/>'
        f'<ellipse cx="0" cy="34" rx="11" ry="32" transform="rotate({-tilt})" fill="#4ade80" stroke="#166534" stroke-width="3"/></g>'
        for i in range(n))
    return (f'<g transform="translate({x} {y}) scale({scale}) rotate({18 if folded else 0})">{pairs}'
            f'<path d="M0 0 H{44 + (n - 1) * 30 + 8}" stroke="#92400e" stroke-width="7" stroke-linecap="round"/></g>')


# front: the student's version — the folding is put down to growth
MIMOSA_SVG_WRONG = _svg(
    _leaf(40, 90, 1.1, False) + _leaf(620, 62, 1.1, True)
    + _arrow("M385 90 H560", _RED, "mw1")
    + f'<text x="478" y="62" text-anchor="middle" font-size="30" font-weight="800" fill="{_INK}">touch</text>'
    + f'<text x="478" y="142" text-anchor="middle" font-size="32" font-weight="800" fill="{_RED}">growth? ✕</text>'
    + f'<text x="180" y="214" text-anchor="middle" font-size="28" font-weight="800" fill="{_INK}">open</text>'
    + f'<text x="750" y="214" text-anchor="middle" font-size="28" font-weight="800" fill="{_INK}">folded</text>')


def _drop(x, y):
    return f'<path d="M{x} {y} q-15 22 0 32 q15 -10 0 -32z" fill="#38bdf8" stroke="{_BLUE}" stroke-width="2"/>'


# back: the fact — cells at the base of the leaflets lose water and go limp, so the leaflets fold
_FULL = (f'<rect x="262" y="34" width="130" height="126" rx="34" fill="#7dd3fc" stroke="#166534" stroke-width="8"/>'
         f'<circle cx="327" cy="97" r="15" fill="#166534"/>')
_LIMP = (f'<path d="M586 56 Q640 84 694 56 Q676 98 694 140 Q640 116 586 140 Q604 98 586 56 Z" fill="#e0f2fe" stroke="#166534" '
         f'stroke-width="8" stroke-linejoin="round"/><circle cx="640" cy="98" r="13" fill="#166534"/>')
MIMOSA_SVG_RIGHT = _svg(
    _leaf(14, 97, 0.85, False) + _FULL
    + _arrow("M420 97 H556", _GREEN, "mr1")
    + _drop(455, 38) + _drop(488, 28) + _drop(521, 38)
    + _LIMP + _leaf(722, 72, 0.85, True)
    + f'<text x="327" y="206" text-anchor="middle" font-size="28" font-weight="800" fill="{_INK}">cell full</text>'
    + f'<text x="488" y="150" text-anchor="middle" font-size="28" font-weight="800" fill="{_GREEN}">water out</text>'
    + f'<text x="640" y="206" text-anchor="middle" font-size="28" font-weight="800" fill="{_INK}">cell limp</text>')

REEL = {
    "id": "class10-biology-touch-me-not",
    "number": 38,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": MIMOSA_SVG_WRONG, "svg_right": MIMOSA_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Touch-me-not folding is a tropism?",
            "stamp": ("WRONG", "There is no growth here!"),
            "rule": ("Touch-me-not → water change", "Tropism → directional growth"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Why do touch-me-not leaves fold when touched?",
                      "wrong": "<s>Due to growth (a tropism)</s>",
                      "right": "<mark>No growth</mark>: cells lose water and change shape",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-eight!", "Top board-exam mistakes · #38"),
                ("hook", "Touch-me-not folding is a tropism?", "Touch-me-not folding is a tropism?"),
                ("setup", "Why do its leaves fold when touched?", "Why do its leaves fold when touched?"),
                ("wrong", "Because of growth? Wrong!", "“Because of growth” — WRONG!"),
                ("right", "There is no growth. The cells lose water and change shape.", "No growth: the cells lose water and change shape"),
                ("done", "Water change, not growth!", "Water change, not growth ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "छुई-मुई का मुड़ना ट्रॉपिज़्म है?",
            "stamp": ("गलत!", "यहाँ कोई ग्रोथ नहीं होती!"),
            "rule": ("छुई-मुई → पानी में बदलाव", "ट्रॉपिज़्म → दिशा में ग्रोथ"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "छूने पर छुई-मुई की पत्तियाँ क्यों मुड़ जाती हैं?",
                      "wrong": "<s>ग्रोथ की वजह से (tropism)</s>",
                      "right": "<mark>ग्रोथ नहीं</mark>: सेल्स पानी खोकर आकार बदलती हैं",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी एट!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #38"),
                ("hook", "क्या छुई-मुई का मुड़ना ट्रॉपिज़्म है?", "छुई-मुई का मुड़ना ट्रॉपिज़्म है?"),
                ("setup", "छूने पर इसकी पत्तियाँ क्यों मुड़ जाती हैं?", "छूने पर इसकी पत्तियाँ क्यों मुड़ जाती हैं?"),
                ("wrong", "ग्रोथ की वजह से? गलत!", "“ग्रोथ की वजह से” — गलत!"),
                ("right", "यहाँ कोई ग्रोथ नहीं होती। सेल्स पानी खोकर अपना आकार बदलती हैं।",
                 "ग्रोथ नहीं: सेल्स पानी खोकर आकार बदलती हैं"),
                ("done", "याद रखो, पानी का बदलाव, ग्रोथ नहीं!", "पानी का बदलाव, ग्रोथ नहीं ✓"),
            ],
        },
    },
}
