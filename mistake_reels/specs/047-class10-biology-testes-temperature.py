# Mistake Bank #47 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#1d4ed8"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


def _thermo(x, level, col, label):
    """Thermometer at x: tube 30..170, bulb at 190; level = mercury top (smaller y = hotter)."""
    return (f'<rect x="{x - 14}" y="20" width="28" height="160" rx="14" fill="#fff" stroke="{_INK}" stroke-width="4"/>'
            f'<rect x="{x - 7}" y="{level}" width="14" height="{186 - level}" fill="{col}"/>'
            f'<circle cx="{x}" cy="192" r="24" fill="{col}" stroke="{_INK}" stroke-width="4"/>'
            f'<text x="{x + 34}" y="{level + 9}" font-size="26" font-weight="800" fill="{col}">{label}</text>')


# Shield = "protection" (the student's reason)
_SHIELD = ('<path d="M200 22 L290 54 V118 Q290 184 200 214 Q110 184 110 118 V54 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="5"/>'
           '<path d="M164 122 L192 150 L240 96" fill="none" stroke="#64748b" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')

# front: the student's version — testes outside for protection
TESTES_SVG_WRONG = _svg(_SHIELD + _box(380, 70, 550, 92, "outside for protection? ✕", "#fee2e2", _RED, _RED, 34))

# back: the fact — the scrotum is cooler than the body; sperm formation needs that lower temperature
TESTES_SVG_RIGHT = _svg(_thermo(90, 40, _RED, "body") + _thermo(290, 100, _BLUE, "scrotum")
                        + _box(470, 24, 460, 86, "lower temperature ✓", "#dbeafe", _BLUE, _BLUE, 32)
                        + _box(470, 122, 460, 86, "sperm formation ✓", "#dcfce7", _GREEN, _GREEN, 32))

REEL = {
    "id": "class10-biology-testes-temperature",
    "number": 47,
    "subject_key": "class10/science", "chapter": 7, "chapter_title": "How do Organisms Reproduce?",
    "notes": "notes/class-10/science/how-do-organisms-reproduce.html",
    "scene": {"type": "flip", "svg_wrong": TESTES_SVG_WRONG, "svg_right": TESTES_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Testes outside for protection?",
            "stamp": ("WRONG", "It's about temperature!"),
            "rule": ("Scrotum = lower temperature", "Needed for sperm formation"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Why are the testes in the scrotum, outside the abdomen?",
                      "wrong": "<s>For protection</s>",
                      "right": "Sperm formation needs a <mark>lower temperature</mark> than normal body temperature",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-seven!", "Top board-exam mistakes · #47"),
                ("hook", "Testes outside the body, for protection?", "Testes outside for protection?"),
                ("setup", "Why are the testes in the scrotum?", "Why are the testes in the scrotum?"),
                ("wrong", "Many students write, for protection. Wrong!", "“For protection” — WRONG!"),
                ("right", "Sperm formation needs a temperature lower than normal body temperature.",
                 "Sperm formation needs a LOWER temperature"),
                ("done", "It's all about temperature!", "Lower temperature ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 7",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "टेस्टिस बाहर सुरक्षा के लिए?",
            "stamp": ("गलत!", "वजह है तापमान!"),
            "rule": ("स्क्रोटम = कम तापमान", "स्पर्म बनने के लिए ज़रूरी"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "टेस्टिस पेट के बाहर, स्क्रोटम में क्यों होते हैं?",
                      "wrong": "<s>सुरक्षा के लिए</s>",
                      "right": "स्पर्म बनने के लिए शरीर के सामान्य तापमान से <mark>कम तापमान</mark> चाहिए",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी सेवन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #47"),
                ("hook", "टेस्टिस शरीर के बाहर, सुरक्षा के लिए?", "टेस्टिस बाहर सुरक्षा के लिए?"),
                ("setup", "टेस्टिस स्क्रोटम में क्यों होते हैं?", "टेस्टिस स्क्रोटम में क्यों होते हैं?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, सुरक्षा के लिए। गलत!", "“सुरक्षा के लिए” — गलत!"),
                ("right", "स्पर्म बनने के लिए, शरीर के तापमान से कम तापमान चाहिए।",
                 "स्पर्म बनने के लिए कम तापमान चाहिए"),
                ("done", "असली वजह है, तापमान!", "कम तापमान ✓"),
            ],
        },
    },
}
