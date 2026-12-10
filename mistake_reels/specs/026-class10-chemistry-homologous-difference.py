# Mistake Bank #26 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub(n):
    return f'<tspan font-size="34" baseline-shift="-10">{n}</tspan>'


# the alcohol series from the notes: CH₃OH (32 u), C₂H₅OH (46 u), C₃H₇OH (60 u)
_MEMBERS = [(160, f'CH{_sub(3)}OH', "32 u"), (480, f'C{_sub(2)}H{_sub(5)}OH', "46 u"), (800, f'C{_sub(3)}H{_sub(7)}OH', "60 u")]


def _series(gap_text, gap_col):
    body = ""
    for x, f, m in _MEMBERS:
        body += (f'<text x="{x}" y="150" text-anchor="middle" font-size="56" font-weight="700" fill="{_INK}">{f}</text>'
                 f'<text x="{x}" y="214" text-anchor="middle" font-size="38" font-weight="700" fill="#1e3a8a">{m}</text>')
    for x in (320, 640):        # arrows between members, with the step written above
        body += (f'<path d="M{x - 36} 135 H{x + 26}" stroke="{gap_col}" stroke-width="5"/>'
                 f'<path d="M{x + 18} 124 L{x + 38} 135 L{x + 18} 146 Z" fill="{gap_col}"/>'
                 f'<text x="{x}" y="80" text-anchor="middle" font-size="40" font-weight="800" fill="{gap_col}">{gap_text}</text>')
    return body


# front: the mistake — "+ CH₃ / 12 u" between members
HOMO_SVG_WRONG = _svg(_series(f'+CH{_sub(3)}?', _RED)
                      + f'<text x="480" y="34" text-anchor="middle" font-size="30" font-weight="700" fill="{_RED}">not CH₃, not 12 u ✕</text>')

# back: the fix — "+ CH₂" between members, 14 u each step
HOMO_SVG_RIGHT = _svg(_series(f'+CH{_sub(2)}', _GREEN)
                      + f'<text x="480" y="34" text-anchor="middle" font-size="30" font-weight="700" fill="{_GREEN}">each step: –CH₂– = 14 u ✓</text>')

REEL = {
    "id": "class10-chemistry-homologous-difference",
    "number": 26,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": HOMO_SVG_WRONG, "svg_right": HOMO_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Wrong step in a homologous series",
            "stamp": ("WRONG", "The step is –CH₂–,<br>not CH₃!"),
            "rule": ("Next member = + CH₂", "Mass goes up by 14 u"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "How do successive members of a homologous series differ?",
                      "wrong": "By <s>CH₃</s>, or by <s>12 u</s>",
                      "right": "By <mark>–CH₂–, i.e. 14 u</mark>",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-six!", "Top board-exam mistakes · #26"),
                ("hook", "Wrong step in a homologous series!", "Wrong step in a homologous series!"),
                ("setup", "How do the next members differ?", "How do successive members differ?"),
                ("wrong", "Many write C H three, or twelve u. Wrong!", "“By CH₃” or “by 12 u” — WRONG!"),
                ("right", "They differ by C H two. Twelve plus two, fourteen u.", "They differ by –CH₂–: 12 + 2 = 14 u"),
                ("done", "C H two, fourteen u!", "–CH₂– = 14 u ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "होमोलोगस सीरीज़ में गलत अंतर",
            "stamp": ("गलत!", "अंतर –CH₂– का है,<br>CH₃ का नहीं!"),
            "rule": ("अगला मेंबर = + CH₂", "मास 14 u बढ़ता है"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "होमोलोगस सीरीज़ के लगातार मेंबर्स में कितना अंतर होता है?",
                      "wrong": "<s>CH₃</s> का, या <s>12 u</s> का",
                      "right": "<mark>–CH₂– का, यानी 14 u</mark>",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी सिक्स!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #26"),
                ("hook", "होमोलोगस सीरीज़ में गलत अंतर!", "होमोलोगस सीरीज़ में गलत अंतर!"),
                ("setup", "अगले मेंबर में कितना अंतर होता है?", "लगातार मेंबर्स में कितना अंतर?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं सी एच थ्री, या ट्वेल्व यू। गलत!", "“CH₃ का” या “12 u का” — गलत!"),
                ("right", "अंतर सी एच टू का है। ट्वेल्व प्लस टू, यानी फ़ोर्टीन यू।", "अंतर –CH₂– का: 12 + 2 = 14 u"),
                ("done", "सी एच टू, फ़ोर्टीन यू!", "–CH₂– = 14 u ✓"),
            ],
        },
    },
}
