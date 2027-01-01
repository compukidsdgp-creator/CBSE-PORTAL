# Mistake Bank #54 — generic "flip" scene.
import math

_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_SLATE = "#475569"
_YEL = ("#fde047", "#a16207")      # yellow seed: fill, edge
_GRN = ("#86efac", "#15803d")      # green seed


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>')


def _seed(cx, cy, round_, colour, r=44):
    fill, edge = colour
    if round_:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
    # wrinkled seed: a wavy outline
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        rr = r * (0.88 + 0.12 * math.cos(9 * a))
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{edge}" stroke-width="5" stroke-linejoin="round"/>'


def _t(x, y, text, col=_INK, size=28, weight=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{col}">{text}</text>'


def svg_wrong(ry, wg, note):
    # the student's version: only the two parental types
    return _svg(_seed(150, 92, True, _YEL, 58) + _t(150, 196, ry, _SLATE)
                + _seed(390, 92, False, _GRN, 58) + _t(390, 196, wg, _SLATE)
                + _t(640, 118, "?", _RED, 90, 800)
                + f'<text x="850" y="120" text-anchor="middle" font-size="90" font-weight="800" fill="{_RED}">✕</text>'
                + _t(850, 196, note, _RED, 28))


def svg_right(ry, rg, wy, wg, new):
    # F₂: all four types, 9 : 3 : 3 : 1; the middle two are new combinations
    seeds = [(True, _YEL, "9", ry, False), (True, _GRN, "3", rg, True),
             (False, _YEL, "3", wy, True), (False, _GRN, "1", wg, False)]
    out = ""
    for i, (rd, col, n, lab, is_new) in enumerate(seeds):
        cx = 120 + i * 240
        if is_new:
            out += (f'<rect x="{cx - 50}" y="4" width="100" height="34" rx="17" fill="{_GREEN}"/>'
                    + _t(cx, 30, new, "#fff", 22, 800))
        out += _seed(cx, 96, rd, col, 52) + _t(cx, 113, n, _INK, 48, 800) + _t(cx, 182, lab, _SLATE, 25)
    return _svg(out + _t(480, 224, "9 : 3 : 3 : 1", _GREEN, 32, 800))


REEL = {
    "id": "class10-biology-dihybrid-new-combinations",
    "number": 54,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Forgetting the new combinations",
            "stamp": ("WRONG", "F₂ has four kinds of seeds!"),
            "rule": ("Dihybrid F₂ = 9 : 3 : 3 : 1", "Shape and colour: independent"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "RRYY × rryy: seed types in F₂?",
                      "wrong": "<s>Only round yellow and wrinkled green</s>",
                      "right": "Four types, <mark>9 : 3 : 3 : 1</mark>, including two new combinations",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("round yellow", "wrinkled green", "only 2?"),
                      "svg_right": svg_right("round yellow", "round green", "wrinkled yellow", "wrinkled green", "NEW")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-four!", "Top board-exam mistakes · #54"),
                ("hook", "Forgetting the new combinations!", "Forgetting the new combinations!"),
                ("setup", "Round yellow crossed with wrinkled green. Which seeds appear in F two?",
                 "Round yellow × wrinkled green: F₂ seeds?"),
                ("wrong", "Only round yellow and wrinkled green? Wrong!", "“Only the parent types” — WRONG!"),
                ("right", "Round green and wrinkled yellow appear too. Nine, three, three, one.",
                 "+ round green & wrinkled yellow → 9 : 3 : 3 : 1"),
                ("done", "Traits are inherited independently!", "Independent inheritance ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "नए कॉम्बिनेशन भूल जाना",
            "stamp": ("गलत!", "F₂ में चार तरह के बीज!"),
            "rule": ("डाइहाइब्रिड F₂ = 9 : 3 : 3 : 1", "आकार और रंग: स्वतंत्र वंशागति"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "RRYY × rryy: F₂ में कौन से बीज?",
                      "wrong": "<s>सिर्फ़ गोल पीले और झुर्रीदार हरे</s>",
                      "right": "चार तरह के, <mark>9 : 3 : 3 : 1</mark>, दो नए कॉम्बिनेशन के साथ",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("गोल पीला", "झुर्रीदार हरा", "सिर्फ़ 2?"),
                      "svg_right": svg_right("गोल पीला", "गोल हरा", "झुर्रीदार पीला", "झुर्रीदार हरा", "नया")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी फ़ोर!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #54"),
                ("hook", "नए कॉम्बिनेशन भूल जाना!", "नए कॉम्बिनेशन भूल जाना!"),
                ("setup", "गोल पीले और झुर्रीदार हरे बीज का क्रॉस। एफ़ टू में कौन से बीज आते हैं?",
                 "गोल पीला × झुर्रीदार हरा: F₂ में कौन से बीज?"),
                ("wrong", "सिर्फ़ गोल पीले और झुर्रीदार हरे? गलत!", "“सिर्फ़ माता-पिता वाले” — गलत!"),
                ("right", "गोल हरे और झुर्रीदार पीले बीज भी आते हैं। नौ, तीन, तीन, एक।",
                 "+ गोल हरा और झुर्रीदार पीला → 9 : 3 : 3 : 1"),
                ("done", "दोनों गुण स्वतंत्र रूप से आगे जाते हैं!", "स्वतंत्र वंशागति ✓"),
            ],
        },
    },
}
