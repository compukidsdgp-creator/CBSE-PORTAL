# Mistake Bank #17 — generic "flip" scene.
_INK = "#0f172a"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _mark(cx, cy, sym, col):
    return (f'<circle cx="{cx}" cy="{cy}" r="22" fill="{col}"/>'
            f'<text x="{cx}" y="{cy + 10}" text-anchor="middle" font-size="30" font-weight="800" fill="#fff">{sym}</text>')


def _cell(anode_txt, cathode_txt, col, sym, mud):
    """Refining cell: thick block on the left = anode (+), thin strip on the right = cathode (−)."""
    return (
        # tank + electrolyte
        '<path d="M330 70 V215 H630 V70" fill="none" stroke="#475569" stroke-width="5"/>'
        '<rect x="333" y="100" width="294" height="112" fill="#bfdbfe" opacity="0.75"/>'
        '<text x="528" y="205" text-anchor="middle" font-size="18" font-weight="700" fill="#1e3a8a">acidified CuSO₄</text>'
        # anode: thick block
        '<rect x="365" y="30" width="62" height="150" rx="6" fill="#b45309" stroke="#78350f" stroke-width="3"/>'
        '<text x="396" y="26" text-anchor="middle" font-size="38" font-weight="800" fill="#b91c1c">+</text>'
        # cathode: thin strip
        '<rect x="560" y="30" width="14" height="150" rx="3" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>'
        '<text x="567" y="26" text-anchor="middle" font-size="40" font-weight="800" fill="#1d4ed8">−</text>'
        + ('<g fill="#57534e">' + "".join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x, y in
                                           [(372, 206), (386, 202), (400, 207), (414, 203), (428, 206)]) + '</g>'
           '<text x="322" y="214" text-anchor="end" font-size="20" font-weight="700" fill="#44403c">anode mud</text>'
           if mud else "")
        # labels + leader lines
        + '<path d="M300 100 H362" stroke="#334155" stroke-width="3"/><path d="M660 100 H577" stroke="#334155" stroke-width="3"/>'
        '<text x="160" y="80" text-anchor="middle" font-size="30" font-weight="800" fill="#334155">ANODE (+)</text>'
        f'<text x="160" y="128" text-anchor="middle" font-size="34" font-weight="800" fill="{col}">{anode_txt}</text>'
        '<text x="800" y="80" text-anchor="middle" font-size="30" font-weight="800" fill="#334155">CATHODE (−)</text>'
        f'<text x="800" y="128" text-anchor="middle" font-size="34" font-weight="800" fill="{col}">{cathode_txt}</text>'
        + _mark(160, 175, sym, col) + _mark(800, 175, sym, col)
    )


# front: the mistake — electrodes swapped
REFINE_SVG_WRONG = _svg(_cell("pure Cu?", "impure Cu?", "#b91c1c", "✕", False))

# back: impure copper = anode (thick block), pure copper = cathode (thin strip), acidified CuSO₄, anode mud (NCERT)
REFINE_SVG_RIGHT = _svg(_cell("impure Cu", "pure Cu", "#15803d", "✓", True))

REEL = {
    "id": "class10-chemistry-refining-electrodes",
    "number": 17,
    "subject_key": "class10/science", "chapter": 3, "chapter_title": "Metals and Non-metals",
    "notes": "notes/class-10/science/metals-and-non-metals.html",
    "scene": {"type": "flip", "svg_wrong": REFINE_SVG_WRONG, "svg_right": REFINE_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Swapping electrodes in refining",
            "stamp": ("WRONG", "Impure copper<br>is the anode!"),
            "rule": ("Anode = impure Cu (thick block)", "Cathode = pure Cu (thin strip)"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Electrolytic refining of copper: which copper is the anode?",
                      "wrong": "Anode = <s>pure copper</s>",
                      "right": "Anode = <mark>impure copper</mark>; pure copper is the cathode",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number seventeen!", "Top board-exam mistakes · #17"),
                ("hook", "Swapping electrodes in refining!", "Swapping electrodes in refining!"),
                ("setup", "Electrolytic refining of copper. Which copper is the anode?", "Refining copper: which copper is the anode?"),
                ("wrong", "Pure copper as anode? Wrong!", "“Pure copper as anode” — WRONG!"),
                ("right", "Impure copper is the anode. Pure copper collects on the cathode.",
                 "Impure Cu = anode · pure Cu collects on the cathode"),
                ("done", "Impure anode, pure cathode!", "Impure anode, pure cathode ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 3",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रिफ़ाइनिंग में इलेक्ट्रोड उल्टे",
            "stamp": ("गलत!", "अशुद्ध कॉपर<br>एनोड होता है!"),
            "rule": ("एनोड = अशुद्ध Cu (मोटा ब्लॉक)", "कैथोड = शुद्ध Cu (पतली पट्टी)"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "कॉपर की इलेक्ट्रोलिटिक रिफ़ाइनिंग: एनोड कौन सा कॉपर है?",
                      "wrong": "एनोड = <s>शुद्ध कॉपर</s>",
                      "right": "एनोड = <mark>अशुद्ध कॉपर</mark>; शुद्ध कॉपर कैथोड है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर सेवेनटीन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #17"),
                ("hook", "रिफ़ाइनिंग में इलेक्ट्रोड उल्टे लगाना!", "रिफ़ाइनिंग में इलेक्ट्रोड उल्टे लगाना!"),
                ("setup", "कॉपर की इलेक्ट्रोलिटिक रिफ़ाइनिंग। एनोड कौन सा कॉपर है?", "कॉपर की रिफ़ाइनिंग: एनोड कौन सा कॉपर है?"),
                ("wrong", "शुद्ध कॉपर को एनोड बनाया? गलत!", "“शुद्ध कॉपर एनोड” — गलत!"),
                ("right", "अशुद्ध कॉपर एनोड होता है। शुद्ध कॉपर कैथोड पर जमा होता है।",
                 "अशुद्ध Cu = एनोड · शुद्ध Cu कैथोड पर जमा होता है"),
                ("done", "अशुद्ध एनोड, शुद्ध कैथोड!", "अशुद्ध एनोड, शुद्ध कैथोड ✓"),
            ],
        },
    },
}
