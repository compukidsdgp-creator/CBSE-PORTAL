# Mistake Bank #37 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"


def _svg(body):
    return '<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>'


# side view of the brain, front on the left: large cerebrum, cerebellum low at the back, brain stem below
_BRAIN = ('<path d="M470 140 L484 226 H524 L528 140 Z" fill="#e2e8f0" stroke="#475569" stroke-width="4"/>'
          '<ellipse cx="582" cy="166" rx="66" ry="40" fill="#a7f3d0" stroke="#047857" stroke-width="4"/>'
          '<path d="M526 154 Q582 140 640 154 M518 168 Q582 158 646 168 M526 184 Q582 176 636 184" fill="none" stroke="#047857" stroke-width="3"/>'
          '<path d="M352 146 Q306 128 318 88 Q326 44 384 30 Q430 4 490 12 Q556 8 600 42 Q654 66 646 112 Q640 140 596 136 '
          'Q556 134 530 148 Q480 168 440 152 Q398 166 352 146 Z" fill="#fbcfe8" stroke="#be185d" stroke-width="4"/>'
          '<path d="M372 60 Q398 78 384 104 M440 34 Q432 62 462 76 M512 34 Q498 58 520 84 M578 54 Q556 74 580 100 '
          'M420 126 Q460 102 510 120" fill="none" stroke="#be185d" stroke-width="4" stroke-linecap="round"/>')


def _side(x, anchor, l1, l2, c1, c2, y):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="30" font-weight="800" fill="{c1}">{l1}</text>'
            f'<text x="{x}" y="{y + 36}" text-anchor="{anchor}" font-size="26" font-weight="700" fill="{c2}">{l2}</text>')


_LEAD = (f'<path d="M262 82 H340" stroke="{_INK}" stroke-width="4"/><circle cx="342" cy="82" r="6" fill="{_INK}"/>'
         f'<path d="M698 166 H620" stroke="{_INK}" stroke-width="4"/><circle cx="618" cy="166" r="6" fill="{_INK}"/>')

# front: the student's version — the two jobs swapped
BRAIN_SVG_WRONG = _svg(_BRAIN + _LEAD
                       + _side(250, "end", "Cerebrum", "balance? ✕", _INK, _RED, 80)
                       + _side(710, "start", "Cerebellum", "thinking? ✕", _INK, _RED, 164))

# back: the fact
BRAIN_SVG_RIGHT = _svg(_BRAIN + _LEAD
                       + _side(250, "end", "Cerebrum", "thinking ✓", _INK, _GREEN, 80)
                       + _side(710, "start", "Cerebellum", "balance ✓", _INK, _GREEN, 164))

REEL = {
    "id": "class10-biology-cerebrum-cerebellum",
    "number": 37,
    "subject_key": "class10/science", "chapter": 6, "chapter_title": "Control and Coordination",
    "notes": "notes/class-10/science/control-and-coordination.html",
    "scene": {"type": "flip", "svg_wrong": BRAIN_SVG_WRONG, "svg_right": BRAIN_SVG_RIGHT},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Cerebrum and cerebellum swapped?",
            "stamp": ("WRONG", "Balance = cerebellum!"),
            "rule": ("Cerebrum → thinking", "Cerebellum → posture, balance"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Which part of the brain maintains balance?",
                      "wrong": "<s>The cerebrum</s>",
                      "right": "The <mark>cerebellum</mark>: posture, balance, precision",
                      "wrong_label": "What students write", "right_label": "Write this instead"},
            "beats": [
                ("intro", "Top board exam mistake, number thirty-seven!", "Top board-exam mistakes · #37"),
                ("hook", "Cerebrum and cerebellum swapped?", "Cerebrum and cerebellum swapped?"),
                ("setup", "Which part of the brain maintains balance?", "Which part of the brain maintains balance?"),
                ("wrong", "The cerebrum? Wrong!", "“The cerebrum” — WRONG!"),
                ("right", "The cerebellum maintains posture and balance. The cerebrum is for thinking.",
                 "Cerebellum = posture and balance, Cerebrum = thinking"),
                ("done", "Cerebrum thinks, cerebellum balances!", "Cerebrum thinks, cerebellum balances ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 6",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "सेरीब्रम और सेरिबेलम में गड़बड़?",
            "stamp": ("गलत!", "बैलेंस = सेरिबेलम!"),
            "rule": ("सेरीब्रम → सोचना", "सेरिबेलम → पोस्चर, बैलेंस"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "दिमाग का कौन सा हिस्सा बैलेंस बनाए रखता है?",
                      "wrong": "<s>सेरीब्रम (cerebrum)</s>",
                      "right": "<mark>सेरिबेलम (cerebellum)</mark>: पोस्चर और बैलेंस",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो"},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर थर्टी सेवन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #37"),
                ("hook", "सेरीब्रम और सेरिबेलम में गड़बड़?", "सेरीब्रम और सेरिबेलम में गड़बड़?"),
                ("setup", "दिमाग का कौन सा हिस्सा शरीर का बैलेंस बनाए रखता है?", "दिमाग का कौन सा हिस्सा बैलेंस बनाए रखता है?"),
                ("wrong", "सेरीब्रम? गलत!", "“सेरीब्रम” — गलत!"),
                ("right", "पोस्चर और बैलेंस सेरिबेलम संभालता है। सेरीब्रम सोचने का काम करता है।",
                 "सेरिबेलम = पोस्चर और बैलेंस, सेरीब्रम = सोचना"),
                ("done", "सेरीब्रम सोचे, सेरिबेलम बैलेंस रखे!", "सेरीब्रम सोचे, सेरिबेलम बैलेंस रखे ✓"),
            ],
        },
    },
}
