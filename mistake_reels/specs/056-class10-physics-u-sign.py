# Mistake Bank #56 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_SLATE = "#475569"
_BLUE = "#1d4ed8"


def _t(x, y, text, col=_INK, size=28, weight=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{col}">{text}</text>'


def _svg(label, col, mark, light, obj):
    # principal axis, concave mirror facing the object (pole P), object on the left, u measured from P
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<path d="M30 140 H920" stroke="#94a3b8" stroke-width="3"/>'
            '<path d="M690 52 Q742 140 690 228" fill="none" stroke="#0f172a" stroke-width="8" stroke-linecap="round"/>'
            + _t(745, 128, "P", _INK, 30)
            + '<path d="M300 140 V78" stroke="#ea580c" stroke-width="7"/><path d="M284 84 L300 56 L316 84z" fill="#ea580c"/>'
            + _t(300, 40, obj, "#ea580c", 30)
            + '<path d="M420 92 H560" stroke="#1d4ed8" stroke-width="5"/><path d="M556 80 L580 92 L556 104z" fill="#1d4ed8"/>'
            + _t(500, 66, light, _BLUE, 30)
            + _t(110, 118, "−", _RED, 72, 800) + _t(860, 118, "+", _GREEN, 72, 800)
            + '<path d="M300 196 H716 M300 180 V212 M716 180 V212" stroke="#0f172a" stroke-width="4"/>'
            + '<rect x="378" y="170" width="260" height="54" rx="10" fill="#fffdf6"/>'
            + _t(508, 210, label, col, 38, 800)
            + (_t(840, 214, "✕", _RED, 60, 800) if mark else "")
            + '</svg>')


REEL = {
    "id": "class10-physics-u-sign",
    "number": 56,
    "subject_key": "class10/science", "chapter": 9, "chapter_title": "Light – Reflection and Refraction",
    "notes": "notes/class-10/science/light-reflection-and-refraction.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Physics · Ch 9",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Wrong sign for u",
            "stamp": ("WRONG", "u is always negative!"),
            "rule": ("Measure from the pole", "Object on the left → u negative"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Object 20 cm in front of a mirror: u = ?",
                      "wrong": "u = <s>+20 cm</s>",
                      "right": "<mark>u = −20 cm</mark>: object on the left, so u is negative",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": _svg("u = +20 cm", _RED, True, "incident light", "object"),
                      "svg_right": _svg("u = −20 cm", _GREEN, False, "incident light", "object")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-six!", "Top board-exam mistakes · #56"),
                ("hook", "Wrong sign for u!", "Wrong sign for u!"),
                ("setup", "Object twenty centimetres in front of a mirror. What is u?",
                 "Object 20 cm in front of a mirror: u = ?"),
                ("wrong", "Many students write, plus twenty. Wrong!", "“u = +20 cm” — WRONG!"),
                ("right", "The object is on the left, against the light. So u is minus twenty.",
                 "Object on the left → u = −20 cm"),
                ("done", "u is always negative!", "u always negative ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Physics · Ch 9",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "u का गलत साइन",
            "stamp": ("गलत!", "u हमेशा नेगेटिव होता है!"),
            "rule": ("दूरी पोल से नापो", "ऑब्जेक्ट बाईं ओर → u नेगेटिव"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "ऑब्जेक्ट मिरर से 20 cm आगे: u = ?",
                      "wrong": "u = <s>+20 cm</s>",
                      "right": "<mark>u = −20 cm</mark>: ऑब्जेक्ट बाईं ओर, इसलिए u नेगेटिव",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": _svg("u = +20 cm", _RED, True, "आपतित प्रकाश", "ऑब्जेक्ट"),
                      "svg_right": _svg("u = −20 cm", _GREEN, False, "आपतित प्रकाश", "ऑब्जेक्ट")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी सिक्स!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #56"),
                ("hook", "यू का गलत साइन!", "u का गलत साइन!"),
                ("setup", "ऑब्जेक्ट मिरर से ट्वेंटी सेंटीमीटर आगे है। यू कितना?",
                 "ऑब्जेक्ट मिरर से 20 cm आगे: u = ?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, प्लस ट्वेंटी। गलत!", "“u = +20 cm” — गलत!"),
                ("right", "ऑब्जेक्ट बाईं ओर है, लाइट की उल्टी दिशा में। इसलिए यू माइनस ट्वेंटी।",
                 "ऑब्जेक्ट बाईं ओर → u = −20 cm"),
                ("done", "यू हमेशा नेगेटिव!", "u हमेशा नेगेटिव ✓"),
            ],
        },
    },
}
