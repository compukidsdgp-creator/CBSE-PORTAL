# Mistake Bank #16 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _mark(cx, cy, sym, col):
    return (f'<circle cx="{cx}" cy="{cy}" r="24" fill="{col}"/>'
            f'<text x="{cx}" y="{cy + 11}" text-anchor="middle" font-size="32" font-weight="800" fill="#fff">{sym}</text>')


def _row(y, name, ncol, nfill, ore, air, eqn):
    """One process row: name pill · ore + air · equation."""
    return (f'<rect x="10" y="{y}" width="250" height="90" rx="16" fill="{nfill}" stroke="{ncol}" stroke-width="4"/>'
            f'<text x="135" y="{y + 58}" text-anchor="middle" font-size="34" font-weight="800" fill="{ncol}">{name}</text>'
            f'<text x="285" y="{y + 38}" font-size="28" font-weight="800" fill="{_INK}">{ore}</text>'
            f'<text x="285" y="{y + 74}" font-size="26" font-weight="700" fill="#475569">{air}</text>'
            f'<text x="945" y="{y + 58}" text-anchor="end" font-size="30" font-weight="700" fill="{_INK}">{eqn}</text>')


# front: the mistake — a sulphide ore heated in air called "calcination"
ROAST_SVG_WRONG = _svg(
    '<rect x="20" y="45" width="230" height="120" rx="16" fill="#fef9c3" stroke="#a16207" stroke-width="4"/>'
    '<text x="135" y="112" text-anchor="middle" font-size="52" font-weight="800" fill="#a16207">ZnS</text>'
    '<text x="135" y="205" text-anchor="middle" font-size="26" font-weight="700" fill="#a16207">sulphide ore</text>'
    '<text x="355" y="98" text-anchor="middle" font-size="26" font-weight="700" fill="#334155">heat + air</text>'
    f'<path d="M270 120 H430" stroke="{_INK}" stroke-width="6"/><path d="M428 106 L450 120 L428 134z" fill="{_INK}"/>'
    '<rect x="470" y="45" width="440" height="120" rx="16" fill="#fee2e2" stroke="#dc2626" stroke-width="4"/>'
    '<text x="690" y="122" text-anchor="middle" font-size="50" font-weight="800" fill="#b91c1c">Calcination?</text>'
    + _mark(910, 45, "✕", "#dc2626")
)

# back: roasting = sulphide ore, excess air; calcination = carbonate ore, limited air (NCERT)
ROAST_SVG_RIGHT = _svg(
    _row(12, "Roasting", "#15803d", "#dcfce7", "sulphide ore", "excess air", "2ZnS + 3O₂ → 2ZnO + 2SO₂")
    + _row(126, "Calcination", "#1d4ed8", "#dbeafe", "carbonate ore", "limited air", "ZnCO₃ → ZnO + CO₂")
)

REEL = {
    "id": "class10-chemistry-roasting-calcination",
    "number": 16,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": ROAST_SVG_WRONG, "svg_right": ROAST_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Roasting vs calcination",
            "stamp": ("WRONG", "Calcination is for<br>carbonate ores!"),
            "rule": ("Roasting: sulphide ore, excess air", "Calcination: carbonate ore, limited air"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "ZnS heated strongly in excess air: what is this step?",
                      "wrong": "<s>Calcination</s>",
                      "right": "<mark>Roasting</mark> — sulphide ore, excess air",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number sixteen!", "Top board-exam mistakes · #16"),
                ("hook", "Mixing up roasting and calcination!", "Mixing up roasting and calcination!"),
                ("setup", "Zinc sulphide heated in air. What is it called?", "ZnS heated in air: what is it called?"),
                ("wrong", "Calcination? Wrong!", "“Calcination” — WRONG!"),
                ("right", "Sulphide ore in excess air is roasting. Carbonate ore in limited air is calcination.",
                 "Sulphide + excess air = roasting; carbonate + limited air = calcination"),
                ("done", "Sulphide, roast. Carbonate, calcine!", "Sulphide → roast · Carbonate → calcine ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रोस्टिंग और कैल्सिनेशन",
            "stamp": ("गलत!", "कैल्सिनेशन कार्बोनेट<br>अयस्क का होता है!"),
            "rule": ("रोस्टिंग: सल्फ़ाइड अयस्क, ज़्यादा हवा", "कैल्सिनेशन: कार्बोनेट अयस्क, कम हवा"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "ZnS को ज़्यादा हवा में तेज़ गर्म किया: ये कौन सा स्टेप है?",
                      "wrong": "<s>कैल्सिनेशन</s>",
                      "right": "<mark>रोस्टिंग</mark> — सल्फ़ाइड अयस्क, ज़्यादा हवा",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर सिक्सटीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #16"),
                ("hook", "रोस्टिंग और कैल्सिनेशन में कन्फ़्यूज़न!", "रोस्टिंग और कैल्सिनेशन में कन्फ़्यूज़न!"),
                ("setup", "ज़िंक सल्फ़ाइड को हवा में गर्म किया। इसे क्या कहते हैं?", "ZnS को हवा में गर्म किया: इसे क्या कहते हैं?"),
                ("wrong", "कैल्सिनेशन? गलत!", "“कैल्सिनेशन” — गलत!"),
                ("right", "सल्फ़ाइड अयस्क, ज़्यादा हवा में, रोस्टिंग। कार्बोनेट अयस्क, कम हवा में, कैल्सिनेशन।",
                 "सल्फ़ाइड + ज़्यादा हवा = रोस्टिंग; कार्बोनेट + कम हवा = कैल्सिनेशन"),
                ("done", "सल्फ़ाइड की रोस्टिंग, कार्बोनेट का कैल्सिनेशन!", "सल्फ़ाइड → रोस्टिंग · कार्बोनेट → कैल्सिनेशन ✓"),
            ],
        },
    },
}
