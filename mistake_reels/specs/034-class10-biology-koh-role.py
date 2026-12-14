# Mistake Bank #34 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _sub2(size=17):
    return f'<tspan font-size="{size}" baseline-shift="-6">2</tspan>'


# bell jar on a glass plate, potted plant inside, watch glass of KOH beside it
_JAR = (f'<rect x="40" y="196" width="360" height="12" rx="4" fill="#cbd5e1" stroke="{_INK}" stroke-width="2"/>'
        f'<path d="M60 196 V92 Q60 14 220 14 Q380 14 380 92 V196" fill="#e0f2fe" fill-opacity=".55" stroke="#0369a1" stroke-width="5"/>'
        f'<rect x="210" y="4" width="20" height="12" rx="4" fill="#0369a1"/>'
        # pot
        f'<path d="M100 196 L110 150 H180 L190 196 Z" fill="#b45309" stroke="{_INK}" stroke-width="3"/>'
        # stem and leaves
        f'<path d="M145 150 V70" stroke="#166534" stroke-width="6"/>'
        f'<ellipse cx="118" cy="100" rx="28" ry="12" fill="#22c55e" stroke="#166534" stroke-width="3" transform="rotate(-25 118 100)"/>'
        f'<ellipse cx="172" cy="84" rx="28" ry="12" fill="#22c55e" stroke="#166534" stroke-width="3" transform="rotate(25 172 84)"/>'
        f'<ellipse cx="145" cy="62" rx="14" ry="22" fill="#22c55e" stroke="#166534" stroke-width="3"/>'
        # watch glass of KOH
        f'<path d="M252 168 Q310 216 368 168 Z" fill="#f1f5f9" stroke="{_INK}" stroke-width="3"/>'
        f'<text x="310" y="229" text-anchor="middle" font-size="22" font-weight="800" fill="{_INK}">KOH</text>')

# front: the student's version — KOH gives the plant oxygen
KOH_SVG_WRONG = _svg(
    _JAR
    + f'<path d="M264 162 Q236 118 196 104" fill="none" stroke="{_RED}" stroke-width="5" stroke-dasharray="10 7"/>'
    + f'<path d="M196 104 l16 -4 l-6 14 z" fill="{_RED}"/>'
    + f'<text x="252" y="96" text-anchor="middle" font-size="24" font-weight="800" fill="{_RED}">O{_sub2()}?</text>'
    + f'<text x="680" y="100" text-anchor="middle" font-size="36" font-weight="800" fill="{_RED}">KOH gives</text>'
    + f'<text x="680" y="150" text-anchor="middle" font-size="36" font-weight="800" fill="{_RED}">the plant oxygen? ✕</text>')

# back: the fact — KOH absorbs CO₂ from the jar, so that leaf makes no starch
_CO2 = "".join(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="25" font-weight="800" fill="#475569">CO{_sub2(17)}</text>'
               for x, y in ((245, 62), (330, 86), (275, 124)))
KOH_SVG_RIGHT = _svg(
    _JAR + _CO2
    + f'<path d="M330 98 Q340 130 318 152" fill="none" stroke="{_GREEN}" stroke-width="5"/><path d="M312 142 l2 16 l13 -9 z" fill="{_GREEN}"/>'
    + f'<text x="680" y="70" text-anchor="middle" font-size="34" font-weight="800" fill="{_GREEN}">KOH absorbs CO{_sub2(22)} ✓</text>'
    + f'<text x="680" y="124" text-anchor="middle" font-size="28" font-weight="700" fill="{_INK}">no CO{_sub2(18)} in the jar</text>'
    + f'<text x="680" y="170" text-anchor="middle" font-size="28" font-weight="700" fill="{_INK}">→ leaf has no starch</text>'
    + f'<text x="680" y="214" text-anchor="middle" font-size="24" font-weight="700" fill="#475569">(iodine: no blue-black)</text>')

REEL = {
    "id": "class10-biology-koh-role",
    "number": 34,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": KOH_SVG_WRONG, "svg_right": KOH_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "KOH gives the plant oxygen?",
            "stamp": ("WRONG", "KOH absorbs CO₂!"),
            "rule": ("KOH absorbs CO₂", "No CO₂ → no starch"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Why is KOH kept in the bell jar?",
                      "wrong": "<s>To give the plant oxygen</s>",
                      "right": "KOH <mark>absorbs CO₂</mark>, so that leaf makes no starch",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-four!", "Top board-exam mistakes · #34"),
                ("hook", "K O H gives the plant oxygen?", "KOH gives the plant oxygen?"),
                ("setup", "Why is K O H kept in the bell jar?", "Why is KOH kept in the bell jar?"),
                ("wrong", "To give the plant oxygen? Wrong!", "“To give oxygen” — WRONG!"),
                ("right", "K O H absorbs carbon dioxide, so that leaf makes no starch.",
                 "KOH absorbs CO₂ → that leaf makes no starch"),
                ("done", "So C O two is needed!", "CO₂ is necessary ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "KOH पौधे को ऑक्सीजन देता है?",
            "stamp": ("गलत!", "KOH CO₂ सोखता है!"),
            "rule": ("KOH → CO₂ सोखता है", "CO₂ नहीं → स्टार्च नहीं"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "बेल जार में KOH क्यों रखते हैं?",
                      "wrong": "<s>पौधे को ऑक्सीजन देने के लिए</s>",
                      "right": "KOH <mark>CO₂ सोखता है</mark>, इसलिए उस पत्ती में स्टार्च नहीं बनता",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी फ़ोर!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #34"),
                ("hook", "क्या के ओ एच पौधे को ऑक्सीजन देता है?", "KOH पौधे को ऑक्सीजन देता है?"),
                ("setup", "बेल जार में के ओ एच क्यों रखते हैं?", "बेल जार में KOH क्यों रखते हैं?"),
                ("wrong", "पौधे को ऑक्सीजन देने के लिए? गलत!", "“ऑक्सीजन देने के लिए” — गलत!"),
                ("right", "के ओ एच कार्बन डाइऑक्साइड सोख लेता है, इसलिए उस पत्ती में स्टार्च नहीं बनता।",
                 "KOH CO₂ सोखता है → उस पत्ती में स्टार्च नहीं"),
                ("done", "यानी सी ओ टू ज़रूरी है!", "CO₂ ज़रूरी है ✓"),
            ],
        },
    },
}
