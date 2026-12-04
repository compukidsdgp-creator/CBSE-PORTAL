# Mistake Bank #22 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _flame(x, sooty):
    """Burner at the bottom (y 196–226) with a flame above it.
    Clean: small blue flame. Sooty: taller yellow flame with black smoke above the tip."""
    out = f'<rect x="{x - 24}" y="196" width="48" height="30" rx="5" fill="#475569"/>'
    if sooty:
        out += (f'<path d="M{x} 196 C{x - 48} 168 {x - 34} 112 {x} 58 C{x + 34} 112 {x + 48} 168 {x} 196 Z" fill="#f59e0b"/>'
                f'<path d="M{x} 192 C{x - 24} 172 {x - 16} 134 {x} 104 C{x + 16} 134 {x + 24} 172 {x} 192 Z" fill="#fde047"/>'
                + "".join(f'<circle cx="{x + dx}" cy="{cy}" r="{r}" fill="#1f2937" opacity="0.85"/>'
                          for dx, cy, r in ((-6, 46, 11), (10, 30, 13), (-10, 14, 10), (14, 8, 8))))
    else:
        out += (f'<path d="M{x} 196 C{x - 34} 174 {x - 24} 130 {x} 86 C{x + 24} 130 {x + 34} 174 {x} 196 Z" fill="#3b82f6"/>'
                f'<path d="M{x} 192 C{x - 16} 176 {x - 11} 150 {x} 128 C{x + 11} 150 {x + 16} 176 {x} 192 Z" fill="#bfdbfe"/>')
    return out


def _label(x, l1, l2, l3, col):
    return (f'<text x="{x}" y="92" font-size="30" font-weight="800" fill="{_INK}">{l1}</text>'
            f'<text x="{x}" y="132" font-size="26" font-weight="600" fill="#475569">{l2}</text>'
            f'<text x="{x}" y="178" font-size="28" font-weight="800" fill="{col}">{l3}</text>')


# front: the mistake — a saturated hydrocarbon drawn with a yellow, sooty flame
FLAME_SVG_WRONG = _svg(
    _flame(330, True)
    + _label(410, "Saturated", "(C–C single bonds only)", "“Sooty flame”? ✕", "#b91c1c"))

# back: NCERT — saturated → clean (blue) flame; unsaturated → yellow flame with black smoke
FLAME_SVG_RIGHT = _svg(
    _flame(90, False) + _label(160, "Saturated", "C–C single bonds", "Clean blue flame", "#1d4ed8")
    + _flame(560, True) + _label(630, "Unsaturated", "C=C or C≡C", "Yellow, sooty", "#b45309"))

REEL = {
    "id": "class10-chemistry-sooty-flame",
    "number": 22,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": FLAME_SVG_WRONG, "svg_right": FLAME_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Saturated vs unsaturated flames",
            "stamp": ("WRONG", "Saturated burns with<br>a clean flame!"),
            "rule": ("Saturated → clean blue flame", "Unsaturated → yellow, sooty"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which hydrocarbons burn with a sooty flame?",
                      "wrong": "“<s>Saturated</s> hydrocarbons burn with a sooty flame”",
                      "right": "<mark>Unsaturated</mark> → yellow, sooty flame. Saturated → clean blue flame",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-two!", "Top board-exam mistakes · #22"),
                ("hook", "Saturated versus unsaturated flames!", "Saturated vs unsaturated flames!"),
                ("setup", "Which hydrocarbons burn with a sooty flame?", "Which hydrocarbons burn with a sooty flame?"),
                ("wrong", "Many students write, saturated. Wrong!", "“Saturated” — WRONG!"),
                ("right", "Saturated burns with a clean blue flame. Unsaturated gives a yellow, sooty flame.",
                 "Saturated → clean blue flame · Unsaturated → yellow, sooty"),
                ("done", "Unsaturated means sooty!", "Unsaturated = sooty ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "सैचुरेटेड और अनसैचुरेटेड की लौ",
            "stamp": ("गलत!", "सैचुरेटेड की लौ<br>साफ़ होती है!"),
            "rule": ("सैचुरेटेड → साफ़ नीली लौ", "अनसैचुरेटेड → पीली, धुएँ वाली"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "कौन से हाइड्रोकार्बन धुएँ वाली लौ से जलते हैं?",
                      "wrong": "“<s>सैचुरेटेड</s> हाइड्रोकार्बन धुएँ वाली लौ देते हैं”",
                      "right": "<mark>अनसैचुरेटेड</mark> → पीली, धुएँ वाली लौ। सैचुरेटेड → साफ़ नीली लौ",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी टू!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #22"),
                ("hook", "सैचुरेटेड और अनसैचुरेटेड की लौ!", "सैचुरेटेड और अनसैचुरेटेड की लौ!"),
                ("setup", "कौन से हाइड्रोकार्बन धुएँ वाली लौ से जलते हैं?", "कौन देता है धुएँ वाली लौ?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, सैचुरेटेड। गलत!", "“सैचुरेटेड” — गलत!"),
                ("right", "सैचुरेटेड, साफ़ नीली लौ से जलते हैं। अनसैचुरेटेड, पीली और धुएँ वाली लौ देते हैं।",
                 "सैचुरेटेड → साफ़ नीली लौ · अनसैचुरेटेड → पीली, धुएँ वाली"),
                ("done", "अनसैचुरेटेड मतलब धुआँ!", "अनसैचुरेटेड = धुआँ ✓"),
            ],
        },
    },
}
