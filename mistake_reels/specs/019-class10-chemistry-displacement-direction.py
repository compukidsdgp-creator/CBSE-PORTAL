# Mistake Bank #19 — generic "flip" scene.
_SERIES = ["K", "Na", "Ca", "Mg", "Al", "Zn", "Fe", "Pb", "H", "Cu", "Hg", "Ag", "Au"]


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<defs><marker id="g" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" refX="6" refY="5" orient="auto">'
            '<path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker>'
            '<marker id="r" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" refX="6" refY="5" orient="auto">'
            '<path d="M0 0 L10 5 L0 10z" fill="#b91c1c"/></marker></defs>' + body + '</svg>')


def _strip():
    """Reactivity series (NCERT), most reactive on the left; Fe and Cu highlighted."""
    out = ""
    for i, s in enumerate(_SERIES):
        x = 30 + i * 70
        hot = s in ("Fe", "Cu")
        fill = "#ea580c" if s == "Cu" else ("#475569" if s == "Fe" else "#e2e8f0")
        out += (f'<rect x="{x}" y="92" width="64" height="58" rx="10" fill="{fill}"/>'
                f'<text x="{x + 32}" y="132" text-anchor="middle" font-size="28" font-weight="800" '
                f'fill="{"#fff" if hot else "#334155"}">{s}</text>')
    out += ('<text x="30" y="182" font-size="22" font-weight="700" fill="#64748b">more reactive</text>'
            '<text x="930" y="182" text-anchor="end" font-size="22" font-weight="700" fill="#64748b">less reactive</text>'
            '<path d="M200 175 H760" stroke="#94a3b8" stroke-width="3" marker-end="url(#g)" opacity="0.7"/>')
    return out


_FE_X, _CU_X = 30 + 6 * 70 + 32, 30 + 9 * 70 + 32   # centres of the Fe and Cu tiles

# front: the mistake — copper "pushing out" iron (arrow from Cu back to Fe)
DISP_SVG_WRONG = _svg(
    _strip()
    + f'<path d="M{_CU_X} 86 C{_CU_X} 48, {_FE_X} 48, {_FE_X} 80" fill="none" stroke="#b91c1c" stroke-width="6" marker-end="url(#r)"/>'
    + f'<text x="{(_FE_X + _CU_X) // 2}" y="34" text-anchor="middle" font-size="28" font-weight="800" fill="#b91c1c">Cu displaces Fe? ✕</text>'
    + '<text x="480" y="222" text-anchor="middle" font-size="26" font-weight="700" fill="#b91c1c">Cu + FeSO₄ → CuSO₄ + Fe ✕</text>')

# back: only the more reactive Fe displaces Cu; Cu in FeSO₄ shows no change (NCERT)
DISP_SVG_RIGHT = _svg(
    _strip()
    + f'<path d="M{_FE_X} 86 C{_FE_X} 48, {_CU_X} 48, {_CU_X} 80" fill="none" stroke="#15803d" stroke-width="6" marker-end="url(#g)"/>'
    + f'<text x="{(_FE_X + _CU_X) // 2}" y="34" text-anchor="middle" font-size="28" font-weight="800" fill="#15803d">Fe displaces Cu ✓</text>'
    + '<text x="480" y="222" text-anchor="middle" font-size="26" font-weight="700" fill="#15803d">Cu + FeSO₄ → no reaction</text>')

REEL = {
    "id": "class10-chemistry-displacement-direction",
    "number": 19,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": DISP_SVG_WRONG, "svg_right": DISP_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Copper displacing iron",
            "stamp": ("WRONG", "Copper is less<br>reactive than iron!"),
            "rule": ("A metal displaces only metals below it", "Cu + FeSO₄ → no reaction"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Copper strip in iron sulphate solution: what happens?",
                      "wrong": "<s>Cu + FeSO₄ → CuSO₄ + Fe</s>",
                      "right": "<mark>No reaction</mark>: Cu is less reactive than Fe. Only Fe + CuSO₄ → FeSO₄ + Cu",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number nineteen!", "Top board-exam mistakes · #19"),
                ("hook", "Copper displacing iron!", "Copper displacing iron!"),
                ("setup", "A copper strip in iron sulphate solution. What happens?", "Copper strip in FeSO₄ solution: what happens?"),
                ("wrong", "Copper sulphate and iron form? Wrong!", "“Cu + FeSO₄ → CuSO₄ + Fe” — WRONG!"),
                ("right", "Copper is less reactive than iron, so no reaction. Only iron displaces copper.",
                 "Cu is less reactive than Fe → no reaction. Only Fe + CuSO₄ works"),
                ("done", "Only a more reactive metal displaces!", "More reactive metal displaces ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "कॉपर से आयरन को डिस्प्लेस कराना",
            "stamp": ("गलत!", "कॉपर, आयरन से<br>कम रिएक्टिव है!"),
            "rule": ("मेटल सिर्फ़ अपने से नीचे वाले को हटाता है", "Cu + FeSO₄ → कोई रिएक्शन नहीं"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "आयरन सल्फ़ेट के घोल में कॉपर की पट्टी: क्या होगा?",
                      "wrong": "<s>Cu + FeSO₄ → CuSO₄ + Fe</s>",
                      "right": "<mark>कोई रिएक्शन नहीं</mark>: Cu, Fe से कम रिएक्टिव है। सिर्फ़ Fe + CuSO₄ → FeSO₄ + Cu",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर नाइनटीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #19"),
                ("hook", "कॉपर से आयरन को डिस्प्लेस कराना!", "कॉपर से आयरन को डिस्प्लेस कराना!"),
                ("setup", "आयरन सल्फ़ेट के घोल में कॉपर की पट्टी। क्या होगा?", "FeSO₄ के घोल में कॉपर की पट्टी: क्या होगा?"),
                ("wrong", "कॉपर सल्फ़ेट और आयरन बनेगा? गलत!", "“Cu + FeSO₄ → CuSO₄ + Fe” — गलत!"),
                ("right", "कॉपर, आयरन से कम रिएक्टिव है, इसलिए कोई रिएक्शन नहीं। सिर्फ़ आयरन, कॉपर को हटाता है।",
                 "Cu, Fe से कम रिएक्टिव → कोई रिएक्शन नहीं। सिर्फ़ Fe + CuSO₄"),
                ("done", "ज़्यादा रिएक्टिव मेटल ही डिस्प्लेस करता है!", "ज़्यादा रिएक्टिव मेटल ही हटाता है ✓"),
            ],
        },
    },
}
