# Mistake Bank #14 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, w, fill, stroke, text, size, col, label, lcol):
    return (f'<rect x="{x}" y="50" width="{w}" height="110" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="122" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>'
            f'<text x="{x + w / 2}" y="205" text-anchor="middle" font-size="26" font-weight="700" fill="{lcol}">{label}</text>')


def _steam(x):
    """Three wavy steam lines above the steam box."""
    return "".join(f'<path d="M{x + dx} 44 q-10 -10 0 -20 q10 -10 0 -20" fill="none" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>'
                   for dx in (-34, 0, 34))


def _eq(product, pfill, pstroke, pcol, plabel, mark, mcol):
    body = (
        _box(10, 140, "#e2e8f0", "#475569", "Fe", 52, _INK, "iron", "#334155")
        + f'<text x="178" y="122" text-anchor="middle" font-size="52" font-weight="800" fill="{_INK}">+</text>'
        + _box(206, 190, "#e0f2fe", "#0369a1", "H₂O(g)", 44, "#0369a1", "steam", "#0369a1") + _steam(301)
        + '<path d="M408 105 H478" stroke="#0f172a" stroke-width="6"/><path d="M476 92 L496 105 L476 118z" fill="#0f172a"/>'
        + _box(506, 250, pfill, pstroke, product, 48, pcol, plabel, pcol)
        + f'<text x="782" y="122" text-anchor="middle" font-size="52" font-weight="800" fill="{_INK}">+</text>'
        + _box(808, 142, "#f1f5f9", "#475569", "H₂", 52, _INK, "hydrogen", "#334155")
        + f'<circle cx="740" cy="52" r="24" fill="{mcol}"/><text x="740" y="63" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">{mark}</text>'
    )
    return _svg(body)


# front: hydroxide (the mistake)
STEAM_SVG_WRONG = _eq("Fe(OH)₂", "#fee2e2", "#dc2626", "#b91c1c", "hydroxide?", "✕", "#dc2626")
# back: oxide (NCERT: 3Fe + 4H₂O → Fe₃O₄ + 4H₂)
STEAM_SVG_RIGHT = _eq("Fe₃O₄", "#dcfce7", "#16a34a", "#15803d", "metal oxide", "✓", "#16a34a")

REEL = {
    "id": "class10-chemistry-steam-oxide",
    "number": 14,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": STEAM_SVG_WRONG, "svg_right": STEAM_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Wrong product with steam",
            "stamp": ("WRONG", "Steam gives the oxide,<br>not the hydroxide!"),
            "rule": ("Metal + steam → oxide + H₂", "3Fe + 4H₂O → Fe₃O₄ + 4H₂"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Iron + steam: complete the equation.",
                      "wrong": "3Fe + 4H₂O → <s>3Fe(OH)₂</s> + H₂",
                      "right": "3Fe + 4H₂O → <mark>Fe₃O₄</mark> + 4H₂",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number fourteen!", "Top board-exam mistakes · #14"),
                ("hook", "Wrong product when metals meet steam!", "Wrong product when metals meet steam!"),
                ("setup", "Iron reacts with steam. What forms?", "Iron + steam → ?"),
                ("wrong", "Iron hydroxide and hydrogen? Wrong!", "“Fe(OH)₂ + H₂” — WRONG!"),
                ("right", "With steam, metals give the oxide. Iron gives its oxide, plus hydrogen.",
                 "Steam gives the oxide: 3Fe + 4H₂O → Fe₃O₄ + 4H₂"),
                ("done", "Steam makes oxides!", "Steam → oxide ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "भाप के साथ गलत प्रोडक्ट",
            "stamp": ("गलत!", "भाप से ऑक्साइड बनता है,<br>हाइड्रॉक्साइड नहीं!"),
            "rule": ("मेटल + भाप → ऑक्साइड + H₂", "3Fe + 4H₂O → Fe₃O₄ + 4H₂"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "आयरन + भाप (steam): समीकरण पूरा करो।",
                      "wrong": "3Fe + 4H₂O → <s>3Fe(OH)₂</s> + H₂",
                      "right": "3Fe + 4H₂O → <mark>Fe₃O₄</mark> + 4H₂",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ोर्टीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #14"),
                ("hook", "भाप के साथ गलत प्रोडक्ट!", "भाप (steam) के साथ गलत प्रोडक्ट!"),
                ("setup", "आयरन भाप से रिएक्ट करता है। क्या बनता है?", "आयरन + भाप → ?"),
                ("wrong", "आयरन हाइड्रॉक्साइड और हाइड्रोजन? गलत!", "“Fe(OH)₂ + H₂” — गलत!"),
                ("right", "भाप से मेटल का ऑक्साइड बनता है। एफ ई थ्री ओ फ़ोर, और हाइड्रोजन।",
                 "भाप से ऑक्साइड: 3Fe + 4H₂O → Fe₃O₄ + 4H₂"),
                ("done", "भाप से ऑक्साइड!", "भाप → ऑक्साइड ✓"),
            ],
        },
    },
}
