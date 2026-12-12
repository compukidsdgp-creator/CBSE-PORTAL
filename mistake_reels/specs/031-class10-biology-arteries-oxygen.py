# Mistake Bank #31 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_OXY = "#dc2626"      # oxygenated blood
_DEOXY = "#2563eb"    # deoxygenated blood


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _o2():
    return 'O<tspan font-size="17" baseline-shift="-6">2</tspan>'


def _vessels(pul_col, pul_note, aor_col, aor_note):
    """Heart in the middle; pulmonary artery to the lungs (left) and aorta to the body (right) — both point away."""
    lab = f'font-size="24" font-weight="800" fill="{_INK}"'
    end = f'font-size="32" font-weight="800" fill="{_INK}"'
    return (f'<rect x="400" y="62" width="160" height="96" rx="40" fill="#fecaca" stroke="{_INK}" stroke-width="4"/>'
            f'<text x="480" y="121" text-anchor="middle" font-size="32" font-weight="800" fill="{_INK}">Heart</text>'
            # pulmonary artery: heart → lungs
            f'<path d="M396 110 H196" stroke="{pul_col}" stroke-width="10"/>'
            f'<path d="M200 92 L168 110 L200 128 Z" fill="{pul_col}"/>'
            f'<text x="282" y="80" text-anchor="middle" {lab}>pulmonary artery</text>'
            f'<text x="90" y="121" text-anchor="middle" {end}>Lungs</text>'
            f'<text x="282" y="158" text-anchor="middle" font-size="24" font-weight="800" fill="{pul_col}">{pul_note}</text>'
            # aorta: heart → body
            f'<path d="M564 110 H764" stroke="{aor_col}" stroke-width="10"/>'
            f'<path d="M760 92 L792 110 L760 128 Z" fill="{aor_col}"/>'
            f'<text x="678" y="80" text-anchor="middle" {lab}>aorta</text>'
            f'<text x="866" y="121" text-anchor="middle" {end}>Body</text>'
            f'<text x="678" y="158" text-anchor="middle" font-size="24" font-weight="800" fill="{aor_col}">{aor_note}</text>')


# front: the student's version — every artery carries oxygenated blood
ART_SVG_WRONG = _svg(
    _vessels(_RED, f'{_o2()}-rich? ✕', _OXY, f'{_o2()}-rich')
    + f'<text x="480" y="214" text-anchor="middle" font-size="30" font-weight="700" fill="{_RED}">every artery carries {_o2()}-rich blood? ✕</text>')

# back: the fact — arteries carry blood away from the heart; the pulmonary artery's blood is deoxygenated
ART_SVG_RIGHT = _svg(
    _vessels(_DEOXY, 'deoxygenated', _OXY, 'oxygenated')
    + f'<text x="480" y="214" text-anchor="middle" font-size="30" font-weight="700" fill="{_GREEN}">both carry blood AWAY from the heart ✓</text>')

REEL = {
    "id": "class10-biology-arteries-oxygen",
    "number": 31,
    "subject_key": "class10/science", "chapter": 5, "chapter_title": "Life Processes",
    "notes": "notes/class-10/science/life-processes.html",
    "scene": {"type": "flip", "svg_wrong": ART_SVG_WRONG, "svg_right": ART_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Arteries always carry oxygen?",
            "stamp": ("WRONG", "Pulmonary artery carries<br>deoxygenated blood!"),
            "rule": ("Artery = away from the heart", "Pulmonary artery: deoxygenated"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "What is an artery?",
                      "wrong": "A vessel that <s>always carries oxygenated blood</s>",
                      "right": "A vessel that carries blood <mark>away from the heart</mark>",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-one!", "Top board-exam mistakes · #31"),
                ("hook", "Arteries always carry oxygen?", "Arteries always carry oxygen?"),
                ("setup", "What is an artery?", "What is an artery?"),
                ("wrong", "A vessel carrying oxygenated blood? Wrong!", "“Carries oxygenated blood” — WRONG!"),
                ("right", "Arteries carry blood away from the heart. The pulmonary artery carries deoxygenated blood.",
                 "Away from the heart · pulmonary artery: deoxygenated"),
                ("done", "Artery means away!", "Artery = away ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 5",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "आर्टरी में हमेशा ऑक्सीजन?",
            "stamp": ("गलत!", "पल्मोनरी आर्टरी में<br>डीऑक्सीजनेटेड ब्लड!"),
            "rule": ("आर्टरी = हार्ट से दूर", "पल्मोनरी आर्टरी: डीऑक्सीजनेटेड"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "आर्टरी क्या है?",
                      "wrong": "जो <s>हमेशा ऑक्सीजन वाला ब्लड</s> ले जाए",
                      "right": "जो ब्लड को <mark>हार्ट से दूर</mark> ले जाए",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी वन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #31"),
                ("hook", "क्या आर्टरी में हमेशा ऑक्सीजन वाला ब्लड होता है?", "आर्टरी में हमेशा ऑक्सीजन?"),
                ("setup", "आर्टरी क्या है?", "आर्टरी क्या है?"),
                ("wrong", "ऑक्सीजन वाला ब्लड ले जाने वाली नली? गलत!", "“ऑक्सीजन वाला ब्लड ले जाए” — गलत!"),
                ("right", "आर्टरी ब्लड को हार्ट से दूर ले जाती है। पल्मोनरी आर्टरी में डीऑक्सीजनेटेड ब्लड होता है।",
                 "हार्ट से दूर · पल्मोनरी आर्टरी: डीऑक्सीजनेटेड"),
                ("done", "आर्टरी मतलब हार्ट से दूर!", "आर्टरी = हार्ट से दूर ✓"),
            ],
        },
    },
}
