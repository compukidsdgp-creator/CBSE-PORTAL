# Mistake Bank #35 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_GREY = "#64748b"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


def _box(x, y, w, label, fill, stroke):
    return (f'<rect x="{x - w // 2}" y="{y - 30}" width="{w}" height="60" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
            f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-size="26" font-weight="800" fill="{_INK}">{label}</text>')


def _arrow(d, col, mid, dash=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<defs><marker id="{mid}" markerUnits="userSpaceOnUse" markerWidth="22" markerHeight="22" refX="14" refY="11" orient="auto">'
            f'<path d="M0 0 L22 11 L0 22z" fill="{col}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="6"{da} marker-end="url(#{mid})"/>')


# hand at a flame (receptor), spinal cord, arm muscle (effector), brain on top
_FLAME = ('<path d="M70 196 Q48 170 62 142 Q70 156 78 150 Q74 128 92 112 Q92 140 108 150 Q118 172 96 196 Z" '
          'fill="#f97316" stroke="#c2410c" stroke-width="3"/>')
_PARTS = (_FLAME
          + _box(200, 170, 150, "hand", "#fde68a", "#b45309")
          + _box(480, 170, 210, "spinal cord", "#e0e7ff", "#4338ca")
          + _box(800, 170, 170, "muscle", "#fecaca", "#b91c1c")
          + _box(480, 42, 150, "brain", "#f5d0fe", "#a21caf"))

# front: the student's version — the message goes through the brain
REFLEX_SVG_WRONG = _svg(
    _PARTS
    + _arrow("M240 138 Q300 50 392 46", _RED, "rw1")
    + _arrow("M568 46 Q690 50 760 128", _RED, "rw2")
    + f'<text x="480" y="112" text-anchor="middle" font-size="30" font-weight="800" fill="{_RED}">via the brain? ✕</text>')

# back: the fact — the connection is made in the spinal cord; the brain is informed afterwards
REFLEX_SVG_RIGHT = _svg(
    _PARTS
    + _arrow("M277 170 H362", _GREEN, "rr1")
    + _arrow("M587 170 H702", _GREEN, "rr2")
    + _arrow("M480 138 V84", _GREY, "rr3", "9 7")
    + f'<text x="506" y="118" font-size="24" font-weight="700" fill="{_GREY}">brain told later</text>'
    + f'<text x="480" y="226" text-anchor="middle" font-size="26" font-weight="800" fill="{_GREEN}">connection made in the spinal cord ✓</text>')

REEL = {
    "id": "class10-biology-reflex-spinal-cord",
    "number": 35,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": REFLEX_SVG_WRONG, "svg_right": REFLEX_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Reflexes run by the brain?",
            "stamp": ("WRONG", "Reflex connection is in<br>the spinal cord!"),
            "rule": ("Reflex arc → spinal cord", "Brain is informed later"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Hand pulled away from a flame: where is the connection made?",
                      "wrong": "<s>The brain</s> sends the message to the muscle",
                      "right": "In the <mark>spinal cord</mark>; the brain is told later",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-five!", "Top board-exam mistakes · #35"),
                ("hook", "Reflex actions run by the brain?", "Reflex actions run by the brain?"),
                ("setup", "You touch a flame and your hand jerks back. Who decides?",
                 "Hand jerks away from a flame — who decides?"),
                ("wrong", "The brain? Wrong! Thinking is too slow.", "“The brain” — WRONG! Too slow."),
                ("right", "The spinal cord makes the connection. The brain learns later.",
                 "Connection made in the spinal cord → brain informed later"),
                ("done", "Reflex? Think spinal cord!", "Reflex → spinal cord ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रिफ्लेक्स एक्शन दिमाग से?",
            "stamp": ("गलत!", "रिफ्लेक्स का कनेक्शन<br>मेरुरज्जु में!"),
            "rule": ("रिफ्लेक्स आर्क → मेरुरज्जु", "दिमाग को खबर बाद में"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "आग से हाथ हटाना: कनेक्शन कहाँ बनता है?",
                      "wrong": "<s>दिमाग</s> मांसपेशी को संदेश भेजता है",
                      "right": "<mark>मेरुरज्जु (spinal cord)</mark> में; दिमाग को बाद में खबर",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी फ़ाइव!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #35"),
                ("hook", "क्या रिफ्लेक्स एक्शन दिमाग चलाता है?", "रिफ्लेक्स एक्शन दिमाग से?"),
                ("setup", "आग छूते ही हाथ झट से हट जाता है। ये फ़ैसला कौन करता है?",
                 "आग छूते ही हाथ हटा — फ़ैसला कौन करता है?"),
                ("wrong", "दिमाग? गलत! सोचने में बहुत देर लगती है।", "“दिमाग” — गलत! बहुत धीमा।"),
                ("right", "कनेक्शन स्पाइनल कॉर्ड, यानी मेरुरज्जु में बनता है। दिमाग को बाद में पता चलता है।",
                 "कनेक्शन मेरुरज्जु में → दिमाग को खबर बाद में"),
                ("done", "रिफ्लेक्स यानी स्पाइनल कॉर्ड!", "रिफ्लेक्स → मेरुरज्जु ✓"),
            ],
        },
    },
}
