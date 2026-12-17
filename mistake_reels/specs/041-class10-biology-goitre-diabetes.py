# Mistake Bank #41 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _arrow(d, col, mid):
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="18" refY="15" orient="auto">'
            f'<path d="M0 0 L30 15 L0 30z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" marker-end="url(#{mid})"/>')


def _box(x, y, w, h, text, fill, edge, col, size=30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{edge}" stroke-width="4"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}">{text}</text>')


_IOD = ("#ede9fe", "#6d28d9", _INK)
_INS = ("#e0f2fe", "#0369a1", _INK)

# front: the student's version — lack of iodine linked to diabetes
GOITRE_SVG_WRONG = _svg(_box(60, 62, 300, 96, "iodine ↓", *_IOD, 40) + _arrow("M382 110 H544", _RED, "gw1")
                        + _box(572, 62, 328, 96, "diabetes? ✕", "#fee2e2", _RED, _RED, 40))

# back: the fact — two separate chains
GOITRE_SVG_RIGHT = _svg(
    _box(20, 16, 220, 84, "iodine ↓", *_IOD, 34) + _arrow("M254 58 H334", _GREEN, "gr1")
    + _box(354, 16, 252, 84, "thyroxin ↓", *_IOD, 34) + _arrow("M620 58 H700", _GREEN, "gr2")
    + _box(720, 16, 220, 84, "goitre ✓", "#dcfce7", _GREEN, _GREEN, 34)
    + _box(20, 130, 220, 84, "insulin ↓", *_INS, 34) + _arrow("M254 172 H334", _GREEN, "gr3")
    + _box(354, 130, 252, 84, "blood sugar ↑", *_INS, 29) + _arrow("M620 172 H700", _GREEN, "gr4")
    + _box(720, 130, 220, 84, "diabetes", "#dcfce7", _GREEN, _GREEN, 34))

REEL = {
    "id": "class10-biology-goitre-diabetes",
    "number": 41,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": GOITRE_SVG_WRONG, "svg_right": GOITRE_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Goitre and diabetes mixed up?",
            "stamp": ("WRONG", "Lack of iodine = goitre!"),
            "rule": ("Lack of iodine → goitre", "Lack of insulin → diabetes"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which disease is caused by lack of iodine?",
                      "wrong": "<s>Diabetes</s>",
                      "right": "<mark>Goitre</mark>: less iodine, so less thyroxin",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number forty-one!", "Top board-exam mistakes · #41"),
                ("hook", "Goitre and diabetes mixed up?", "Goitre and diabetes mixed up?"),
                ("setup", "Which disease is caused by lack of iodine?", "Which disease is caused by lack of iodine?"),
                ("wrong", "Diabetes? Wrong!", "“Diabetes” — WRONG!"),
                ("right", "Less iodine means less thyroxin: that's goitre. Too little insulin causes diabetes.",
                 "Iodine ↓ → thyroxin ↓ → goitre. Insulin ↓ → diabetes"),
                ("done", "Iodine, goitre. Insulin, diabetes!", "Iodine → goitre, insulin → diabetes ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "गॉयटर और डायबिटीज़ में गड़बड़?",
            "stamp": ("गलत!", "आयोडीन की कमी = गॉयटर!"),
            "rule": ("आयोडीन की कमी → गॉयटर", "इंसुलिन की कमी → डायबिटीज़"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "आयोडीन की कमी से कौन सी बीमारी होती है?",
                      "wrong": "<s>डायबिटीज़ (diabetes)</s>",
                      "right": "<mark>गॉयटर (goitre)</mark>: आयोडीन कम, तो थायरॉक्सिन कम",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़ॉर्टी वन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #41"),
                ("hook", "गॉयटर और डायबिटीज़ में गड़बड़?", "गॉयटर और डायबिटीज़ में गड़बड़?"),
                ("setup", "आयोडीन की कमी से कौन सी बीमारी होती है?", "आयोडीन की कमी से कौन सी बीमारी होती है?"),
                ("wrong", "डायबिटीज़? गलत!", "“डायबिटीज़” — गलत!"),
                ("right", "आयोडीन कम, तो थायरॉक्सिन कम, और गॉयटर हो जाता है। इंसुलिन की कमी से डायबिटीज़ होती है।",
                 "आयोडीन ↓ → थायरॉक्सिन ↓ → गॉयटर। इंसुलिन ↓ → डायबिटीज़"),
                ("done", "आयोडीन से गॉयटर, इंसुलिन से डायबिटीज़!", "आयोडीन → गॉयटर, इंसुलिन → डायबिटीज़ ✓"),
            ],
        },
    },
}
