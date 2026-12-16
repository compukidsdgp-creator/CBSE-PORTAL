# Mistake Bank #39 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


_P = ((520, 226), (520, 120), (500, 72), (392, 44))      # shoot: base → tip, bending left towards the light


def _pt(t, off):
    """Point on the shoot's curve, moved `off` px to the right-hand (shaded) side of the growing direction."""
    u = 1 - t
    x, y = (u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(*_P))
    dx, dy = (3 * u * u * (b - a) + 6 * u * t * (c - b) + 3 * t * t * (d - c) for a, b, c, d in zip(*_P))
    n = (dx * dx + dy * dy) ** 0.5
    return x - dy / n * off, y + dx / n * off


_CURVE = "M{} {} C{} {} {} {} {} {}".format(*(v for p in _P for v in p))
_SUN = ('<g stroke="#f59e0b" stroke-width="7" stroke-linecap="round">'
        '<path d="M90 24 V10 M90 156 V170 M24 90 H10 M43 43 L33 33 M43 137 L33 147 M137 43 L147 33 M137 137 L147 147"/></g>'
        '<circle cx="90" cy="90" r="46" fill="#fbbf24" stroke="#f59e0b" stroke-width="5"/>'
        '<defs><marker id="ray" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" refX="14" refY="12" orient="auto">'
        '<path d="M0 0 L24 12 L0 24z" fill="#f59e0b"/></marker></defs>'
        + "".join(f'<path d="M172 {y} H300" stroke="#f59e0b" stroke-width="6" marker-end="url(#ray)"/>' for y in (60, 97, 134)))
_SHOOT = (f'<path d="{_CURVE}" fill="none" stroke="#166534" stroke-width="72" stroke-linecap="round"/>'
          f'<path d="{_CURVE}" fill="none" stroke="#bbf7d0" stroke-width="63" stroke-linecap="round"/>')


def _auxin(off, col):
    pts = [(t, o) for o in (off, off * 0.35) for t in ((0.2, 0.35, 0.5, 0.64, 0.78, 0.92) if o == off else (0.28, 0.43, 0.57, 0.71, 0.85))]
    return "".join('<circle cx="{:.0f}" cy="{:.0f}" r="7" fill="{}"/>'.format(*_pt(t, o), col) for t, o in pts)


def _label(x, anchor, y, l1, l2, c2):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="30" font-weight="800" fill="{_INK}">{l1}</text>'
            f'<text x="{x}" y="{y + 36}" text-anchor="{anchor}" font-size="28" font-weight="800" fill="{c2}">{l2}</text>')


# front: the student's version — auxin (dots) drawn on the lit side
AUXIN_SVG_WRONG = _svg(_SUN + _SHOOT + _auxin(-20, _RED)
                       + _label(462, "end", 182, "lit side", "auxin here? ✕", _RED)
                       + f'<text x="590" y="120" font-size="30" font-weight="800" fill="{_INK}">shaded side</text>')

# back: the fact — auxin on the shaded side, whose cells grow longer
AUXIN_SVG_RIGHT = _svg(_SUN + _SHOOT + _auxin(20, _GREEN)
                       + f'<text x="462" y="200" text-anchor="end" font-size="30" font-weight="800" fill="{_INK}">lit side</text>'
                       + _label(590, "start", 92, "shaded side", "auxin here ✓", _GREEN)
                       + f'<text x="590" y="164" font-size="28" font-weight="800" fill="{_GREEN}">cells grow longer</text>')

REEL = {
    "id": "class10-biology-auxin-shaded-side",
    "number": 39,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": AUXIN_SVG_WRONG, "svg_right": AUXIN_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Auxin on the lit side?",
            "stamp": ("WRONG", "It goes to the shaded side!"),
            "rule": ("Auxin → shaded side", "Shoot → bends towards light"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Why does a shoot bend towards light?",
                      "wrong": "Auxin collects on the <s>lit side</s>",
                      "right": "Auxin moves to the <mark>shaded side</mark>; cells there grow longer",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-nine!", "Top board-exam mistakes · #39"),
                ("hook", "Auxin on the lit side?", "Auxin on the lit side?"),
                ("setup", "Why does a shoot bend towards light?", "Why does a shoot bend towards light?"),
                ("wrong", "Auxin collects on the lit side? Wrong!", "“Auxin collects on the lit side” — WRONG!"),
                ("right", "Auxin moves to the shaded side. Cells there grow longer.", "Auxin → shaded side, cells there grow longer"),
                ("done", "So the shoot bends towards light!", "Shoot bends towards light ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "ऑक्सिन रोशनी वाली तरफ़?",
            "stamp": ("गलत!", "ऑक्सिन छाया वाली तरफ़ जाता है!"),
            "rule": ("ऑक्सिन → छाया वाली तरफ़", "शूट → रोशनी की तरफ़ मुड़ता है"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "शूट रोशनी की तरफ़ क्यों मुड़ता है?",
                      "wrong": "ऑक्सिन <s>रोशनी वाली तरफ़</s> जमा होता है",
                      "right": "ऑक्सिन <mark>छाया वाली तरफ़</mark> जाता है; वहाँ सेल्स लंबी होती हैं",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी नाइन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #39"),
                ("hook", "क्या ऑक्सिन रोशनी वाली तरफ़ होता है?", "ऑक्सिन रोशनी वाली तरफ़?"),
                ("setup", "शूट रोशनी की तरफ़ क्यों मुड़ता है?", "शूट रोशनी की तरफ़ क्यों मुड़ता है?"),
                ("wrong", "ऑक्सिन रोशनी वाली तरफ़ जमा होता है? गलत!", "“ऑक्सिन रोशनी वाली तरफ़” — गलत!"),
                ("right", "ऑक्सिन छाया वाली तरफ़ जाता है। वहाँ की सेल्स ज़्यादा लंबी होती हैं।",
                 "ऑक्सिन → छाया वाली तरफ़, वहाँ की सेल्स ज़्यादा लंबी"),
                ("done", "इसलिए शूट रोशनी की तरफ़ मुड़ता है!", "शूट रोशनी की तरफ़ मुड़ता है ✓"),
            ],
        },
    },
}
