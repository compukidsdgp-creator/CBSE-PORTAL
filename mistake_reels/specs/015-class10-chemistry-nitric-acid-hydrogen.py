# Mistake Bank #15 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, w, fill, stroke, text, size, col, label="", lcol=_INK):
    return (f'<rect x="{x}" y="50" width="{w}" height="110" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="122" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>'
            + (f'<text x="{x + w / 2}" y="205" text-anchor="middle" font-size="26" font-weight="700" fill="{lcol}">{label}</text>' if label else ""))


def _arrow(x1, x2):
    return (f'<path d="M{x1} 105 H{x2 - 18}" stroke="{_INK}" stroke-width="6"/>'
            f'<path d="M{x2 - 20} 92 L{x2} 105 L{x2 - 20} 118z" fill="{_INK}"/>')


def _mark(cx, sym, col):
    return (f'<circle cx="{cx}" cy="52" r="24" fill="{col}"/>'
            f'<text x="{cx}" y="63" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">{sym}</text>')


# front: the mistake — hydrogen written as a product
NITRIC_SVG_WRONG = _svg(
    _box(10, 120, "#e2e8f0", "#475569", "Zn", 52, _INK, "zinc", "#334155")
    + f'<text x="155" y="122" text-anchor="middle" font-size="52" font-weight="800" fill="{_INK}">+</text>'
    + _box(180, 180, "#fef9c3", "#a16207", "HNO₃", 48, "#a16207", "nitric acid", "#a16207")
    + _arrow(370, 440)
    + _box(450, 300, "#f1f5f9", "#475569", "Zn(NO₃)₂", 46, _INK, "zinc nitrate", "#334155")
    + f'<text x="776" y="122" text-anchor="middle" font-size="52" font-weight="800" fill="{_INK}">+</text>'
    + _box(802, 148, "#fee2e2", "#dc2626", "H₂", 52, "#b91c1c", "hydrogen?", "#b91c1c")
    + _mark(926, "✕", "#dc2626")
)

# back: HNO₃ oxidises H₂ to water and is itself reduced to an oxide of nitrogen (NCERT)
NITRIC_SVG_RIGHT = _svg(
    _box(20, 150, "#f1f5f9", "#94a3b8", "H₂", 56, "#94a3b8", "hydrogen", "#64748b")
    + '<path d="M40 150 L150 60" stroke="#dc2626" stroke-width="7" stroke-linecap="round"/>'
    + '<text x="298" y="80" text-anchor="middle" font-size="23" font-weight="800" fill="#a16207">oxidised by HNO₃</text>'
    + _arrow(190, 410)
    + _box(420, 180, "#dcfce7", "#16a34a", "H₂O", 56, "#15803d", "water", "#15803d")
    + _mark(600, "✓", "#16a34a")
    + '<text x="790" y="92" text-anchor="middle" font-size="26" font-weight="700" fill="#334155">HNO₃ is reduced to</text>'
    + '<text x="790" y="140" text-anchor="middle" font-size="36" font-weight="800" fill="#a16207">N₂O / NO / NO₂</text>'
)

REEL = {
    "id": "class10-chemistry-nitric-acid-hydrogen",
    "number": 15,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": NITRIC_SVG_WRONG, "svg_right": NITRIC_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Hydrogen from nitric acid",
            "stamp": ("WRONG", "Nitric acid gives<br>no hydrogen!"),
            "rule": ("HNO₃ oxidises H₂ to water", "H₂ only with Mg, Mn (very dilute)"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Zinc + dilute nitric acid: is H₂ given off?",
                      "wrong": "Zn + 2HNO₃ → Zn(NO₃)₂ + <s>H₂</s>",
                      "right": "<mark>No H₂</mark> — HNO₃ oxidises it to water",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number fifteen!", "Top board-exam mistakes · #15"),
                ("hook", "Hydrogen from nitric acid!", "Hydrogen from nitric acid!"),
                ("setup", "Zinc and dilute nitric acid. Hydrogen?", "Zn + dilute HNO₃: is H₂ given off?"),
                ("wrong", "Zinc nitrate plus hydrogen? Wrong!", "“Zn(NO₃)₂ + H₂” — WRONG!"),
                ("right", "Nitric acid is a strong oxidiser. It turns hydrogen into water.",
                 "HNO₃ is a strong oxidiser → H₂ becomes water"),
                ("done", "No hydrogen from nitric acid!", "No H₂ from HNO₃ ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "नाइट्रिक एसिड से हाइड्रोजन",
            "stamp": ("गलत!", "नाइट्रिक एसिड से<br>हाइड्रोजन नहीं निकलती!"),
            "rule": ("HNO₃, H₂ को पानी बना देता है", "H₂ सिर्फ़ Mg, Mn से (बहुत तनु HNO₃)"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "ज़िंक + तनु नाइट्रिक एसिड: क्या H₂ निकलेगी?",
                      "wrong": "Zn + 2HNO₃ → Zn(NO₃)₂ + <s>H₂</s>",
                      "right": "<mark>H₂ नहीं</mark> — HNO₃ उसे पानी बना देता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #15"),
                ("hook", "नाइट्रिक एसिड से हाइड्रोजन निकालना!", "नाइट्रिक एसिड से हाइड्रोजन निकालना!"),
                ("setup", "ज़िंक और डाइल्यूट नाइट्रिक एसिड। क्या हाइड्रोजन निकलेगी?", "Zn + तनु HNO₃: क्या H₂ निकलेगी?"),
                ("wrong", "ज़िंक नाइट्रेट और हाइड्रोजन? गलत!", "“Zn(NO₃)₂ + H₂” — गलत!"),
                ("right", "नाइट्रिक एसिड स्ट्रॉन्ग ऑक्सीडाइज़र है। वो हाइड्रोजन को पानी बना देता है।",
                 "HNO₃ स्ट्रॉन्ग ऑक्सीडाइज़र → H₂ पानी बन जाती है"),
                ("done", "नाइट्रिक एसिड से हाइड्रोजन नहीं!", "HNO₃ से H₂ नहीं ✓"),
            ],
        },
    },
}
