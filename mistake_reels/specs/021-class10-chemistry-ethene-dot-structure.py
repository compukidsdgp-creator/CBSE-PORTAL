# Mistake Bank #21 — generic "flip" scene.
import math

_INK = "#0f172a"
_CX, _HX = "#b91c1c", "#1d4ed8"          # electron of carbon = red cross, electron of hydrogen = blue dot (as in the notes)
_C1, _C2 = (400, 118), (560, 118)
_H = [((310, 40), _C1), ((310, 196), _C1), ((650, 40), _C2), ((650, 196), _C2)]


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _cross(x, y):
    return (f'<path d="M{x - 6} {y - 6} L{x + 6} {y + 6} M{x - 6} {y + 6} L{x + 6} {y - 6}" '
            f'stroke="{_CX}" stroke-width="3.5" stroke-linecap="round"/>')


def _dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{_HX}"/>'


def _ch_pair(h, c):
    """Shared pair on a C–H bond: one carbon electron (×) and one hydrogen electron (•), side by side across the bond."""
    mx, my = (h[0] + c[0]) / 2, (h[1] + c[1]) / 2
    dx, dy = c[0] - h[0], c[1] - h[1]
    n = math.hypot(dx, dy)
    px, py = -dy / n * 10, dx / n * 10
    return _cross(round(mx + px, 1), round(my + py, 1)) + _dot(round(mx - px, 1), round(my - py, 1))


def _cc(pairs):
    """Shared pairs between the two carbons: each pair = two carbon electrons (× ×)."""
    ys = [118] if pairs == 1 else [104, 132]
    return "".join(_cross(466, y) + _cross(494, y) for y in ys)


def _atoms():
    out = "".join(f'<text x="{x}" y="{y + 17}" text-anchor="middle" font-size="48" font-weight="700" fill="{_INK}">C</text>'
                  for x, y in (_C1, _C2))
    out += "".join(f'<text x="{x}" y="{y + 15}" text-anchor="middle" font-size="42" font-weight="700" fill="{_INK}">H</text>'
                   for (x, y), _ in _H)
    return out


def _ethene(pairs, ok):
    col = "#15803d" if ok else "#b91c1c"
    n = 8 if ok else 6
    body = (f'<circle cx="{_C1[0]}" cy="{_C1[1]}" r="92" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="8 7"/>'
            + _atoms() + "".join(_ch_pair(h, c) for h, c in _H) + _cc(pairs))
    body += (f'<text x="30" y="104" font-size="30" font-weight="800" fill="{col}">C{"=" if ok else "–"}C:</text>'
             f'<text x="30" y="144" font-size="30" font-weight="800" fill="{col}">{pairs} shared pair{"s" if pairs > 1 else ""}</text>'
             f'<text x="700" y="104" font-size="30" font-weight="800" fill="{col}">each C:</text>'
             f'<text x="700" y="144" font-size="30" font-weight="800" fill="{col}">{n} electrons {"✓" if ok else "✕"}</text>')
    body += (_cross(708, 200) + '<text x="722" y="208" font-size="22" fill="#475569">carbon</text>'
             + _dot(816, 200) + '<text x="828" y="208" font-size="22" fill="#475569">hydrogen</text>')
    return _svg(body)


# front: the mistake — one shared pair between the carbons, so each C shows only 6 electrons
ETHENE_SVG_WRONG = _ethene(1, False)
# back: NCERT ethene, H₂C=CH₂ — two shared pairs, 8 electrons round each carbon
ETHENE_SVG_RIGHT = _ethene(2, True)

REEL = {
    "id": "class10-chemistry-ethene-dot-structure",
    "number": 21,
    "subject_key": "class10/science", "chapter": 4, "chapter_title": "Carbon and its Compounds",
    "notes": "notes/class-10/science/carbon-and-its-compounds.html",
    "scene": {"type": "flip", "svg_wrong": ETHENE_SVG_WRONG, "svg_right": ETHENE_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Wrong electron dots in ethene",
            "stamp": ("WRONG", "Each carbon needs<br>8 electrons!"),
            "rule": ("Count 8 electrons round each C", "C=C: 2 shared pairs · C≡C: 3"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Electron dot structure of ethene, C₂H₄",
                      "wrong": "<s>One shared pair</s> between the carbons",
                      "right": "<mark>Two shared pairs</mark> (C=C): each carbon has 8 electrons",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number twenty-one!", "Top board-exam mistakes · #21"),
                ("hook", "Wrong electron dots in ethene!", "Wrong electron dots in ethene!"),
                ("setup", "Draw the electron dot structure of ethene.", "Electron dot structure of ethene, C₂H₄"),
                ("wrong", "One shared pair between the carbons? Wrong!", "“One shared pair between the carbons” — WRONG!"),
                ("right", "The carbons share two pairs. Now each carbon has eight electrons.",
                 "2 shared pairs (C=C) → each C has 8 electrons"),
                ("done", "Count eight around every carbon!", "8 around every C ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Chemistry · Ch 4",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "एथीन में गलत इलेक्ट्रॉन डॉट",
            "stamp": ("गलत!", "हर कार्बन को<br>8 इलेक्ट्रॉन चाहिए!"),
            "rule": ("हर C के चारों ओर 8 इलेक्ट्रॉन", "C=C: 2 शेयर्ड पेयर · C≡C: 3"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "एथीन, C₂H₄ का इलेक्ट्रॉन डॉट स्ट्रक्चर",
                      "wrong": "कार्बन के बीच <s>एक शेयर्ड पेयर</s>",
                      "right": "<mark>दो शेयर्ड पेयर</mark> (C=C): हर कार्बन पर 8 इलेक्ट्रॉन",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर ट्वेंटी वन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #21"),
                ("hook", "एथीन में गलत इलेक्ट्रॉन डॉट!", "एथीन में गलत इलेक्ट्रॉन डॉट!"),
                ("setup", "एथीन का इलेक्ट्रॉन डॉट स्ट्रक्चर बनाओ।", "एथीन (C₂H₄) का इलेक्ट्रॉन डॉट स्ट्रक्चर"),
                ("wrong", "दोनों कार्बन के बीच सिर्फ़ एक शेयर्ड पेयर? गलत!", "“C–C में एक शेयर्ड पेयर” — गलत!"),
                ("right", "दोनों कार्बन, दो पेयर शेयर करते हैं। अब हर कार्बन के पास आठ इलेक्ट्रॉन हैं।",
                 "2 शेयर्ड पेयर (C=C) → हर C पर 8 इलेक्ट्रॉन"),
                ("done", "हर कार्बन के चारों ओर आठ गिनो!", "हर C पर 8 ✓"),
            ],
        },
    },
}
