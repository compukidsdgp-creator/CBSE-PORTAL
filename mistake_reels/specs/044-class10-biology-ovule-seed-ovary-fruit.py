# Mistake Bank #44 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="16" refY="13" orient="auto">'
            f'<path d="M0 0 L26 13 L0 26z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="7" marker-end="url(#{mid})"/>')


def _box(x, y, w, h, text, fill, edge, col, size=32):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


# Pistil: stigma, style, swollen ovary holding two ovules
_PISTIL = ('<ellipse cx="200" cy="26" rx="34" ry="13" fill="#fde68a" stroke="#a16207" stroke-width="4"/>'
           '<rect x="191" y="38" width="18" height="68" fill="#bbf7d0" stroke="#15803d" stroke-width="4"/>'
           '<ellipse cx="200" cy="150" rx="78" ry="50" fill="#bbf7d0" stroke="#15803d" stroke-width="4"/>'
           '<ellipse cx="172" cy="150" rx="14" ry="19" fill="#fef3c7" stroke="#a16207" stroke-width="4"/>'
           '<ellipse cx="228" cy="150" rx="14" ry="19" fill="#fef3c7" stroke="#a16207" stroke-width="4"/>'
           '<path d="M74 96 L160 140" stroke="#0f172a" stroke-width="3"/>'
           '<text x="62" y="88" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">ovule</text>'
           '<text x="200" y="226" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">ovary</text>')

# front: the student's version — ovary becomes the seed
SEED_SVG_WRONG = _svg(_PISTIL + _arrow("M284 150 H446", _RED, "sw1")
                      + _box(466, 104, 460, 92, "ovary → seed? ✕", "#fee2e2", _RED, _RED, 36))

# back: the fact — ovule → seed, ovary → fruit
SEED_SVG_RIGHT = _svg(_PISTIL + _arrow("M244 138 L446 70", _GREEN, "sr1") + _arrow("M284 168 L446 166", _GREEN, "sr2")
                      + _box(466, 24, 460, 88, "ovule → seed ✓", "#dcfce7", _GREEN, _GREEN, 34)
                      + _box(466, 122, 460, 88, "ovary → fruit ✓", "#dcfce7", _GREEN, _GREEN, 34))

REEL = {
    "id": "class10-biology-ovule-seed-ovary-fruit",
    "number": 44,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": SEED_SVG_WRONG, "svg_right": SEED_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "The ovary becomes the seed?",
            "stamp": ("WRONG", "Ovule → seed, ovary → fruit!"),
            "rule": ("Ovule → seed", "Ovary → fruit"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "After fertilisation, which part of the flower becomes the seed?",
                      "wrong": "<s>The ovary becomes the seed</s>",
                      "right": "The <mark>ovule</mark> becomes the seed; the ovary becomes the fruit",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-four!", "Top board-exam mistakes · #44"),
                ("hook", "The ovary becomes the seed?", "The ovary becomes the seed?"),
                ("setup", "After fertilisation, which part of the flower becomes the seed?",
                 "After fertilisation: which part becomes the seed?"),
                ("wrong", "Many students say the ovary. Wrong!", "“The ovary” — WRONG!"),
                ("right", "The ovule becomes the seed. The ovary becomes the fruit.", "Ovule → seed · Ovary → fruit"),
                ("done", "Ovule, seed. Ovary, fruit!", "Ovule → seed, ovary → fruit ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "ओवरी से बीज बनता है?",
            "stamp": ("गलत!", "ओव्यूल → बीज, ओवरी → फल!"),
            "rule": ("ओव्यूल (बीजांड) → बीज", "ओवरी (अंडाशय) → फल"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "फ़र्टिलाइज़ेशन के बाद, फूल का कौन-सा भाग बीज बनता है?",
                      "wrong": "<s>ओवरी से बीज बनता है</s>",
                      "right": "<mark>ओव्यूल</mark> से बीज बनता है, ओवरी से फल",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी फ़ोर!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #44"),
                ("hook", "ओवरी से बीज बनता है?", "ओवरी से बीज बनता है?"),
                ("setup", "फ़र्टिलाइज़ेशन के बाद, फूल का कौन सा भाग बीज बनता है?",
                 "फ़र्टिलाइज़ेशन के बाद: बीज किससे बनता है?"),
                ("wrong", "बहुत से स्टूडेंट्स कहते हैं, ओवरी। गलत!", "“ओवरी से” — गलत!"),
                ("right", "ओव्यूल से बीज बनता है, और ओवरी से फल बनता है।", "ओव्यूल → बीज · ओवरी → फल"),
                ("done", "ओव्यूल से बीज, ओवरी से फल!", "ओव्यूल → बीज, ओवरी → फल ✓"),
            ],
        },
    },
}
