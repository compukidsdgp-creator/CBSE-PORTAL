# Mistake Bank #52 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#1d4ed8"
_ORANGE = "#c2410c"
_SLATE = "#475569"


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            + body + '</svg>')


def _plant(x, top, base=180):
    # a simple pea plant: stem from the ground up to `top`, with pairs of leaves
    leaves = "".join(f'<ellipse cx="{x - 16}" cy="{y}" rx="17" ry="8" fill="#22c55e" transform="rotate(-30 {x - 16} {y})"/>'
                     f'<ellipse cx="{x + 16}" cy="{y + 12}" rx="17" ry="8" fill="#22c55e" transform="rotate(30 {x + 16} {y + 12})"/>'
                     for y in range(top + 12, base - 20, 36))
    return (f'<path d="M{x - 34} {base} H{x + 34}" stroke="#92400e" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{x} {base} V{top}" stroke="#15803d" stroke-width="7" stroke-linecap="round"/>' + leaves)


def _badge(cx, text, fill, edge, cy=100):
    return (f'<rect x="{cx - 75}" y="{cy - 46}" width="150" height="92" rx="20" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy + 20}" text-anchor="middle" font-size="58" font-weight="800" fill="{edge}">{text}</text>')


def _under(cx, text, col=_SLATE):
    return f'<text x="{cx}" y="222" text-anchor="middle" font-size="28" font-weight="700" fill="{col}">{text}</text>'


def svg_wrong(tall, short, note):
    # the student's version: tall TT, short SS — two unrelated letters
    return _svg(_plant(80, 24) + _badge(215, "TT", "#dbeafe", _BLUE) + _under(150, tall)
                + _plant(445, 120) + _badge(580, "SS", "#fee2e2", _RED) + _under(515, short)
                + f'<text x="830" y="128" text-anchor="middle" font-size="90" font-weight="800" fill="{_RED}">✕</text>'
                + f'<text x="830" y="222" text-anchor="middle" font-size="28" font-weight="700" fill="{_RED}">{note}</text>')


def svg_right(tall, short, note):
    # the fact: one gene for height → one letter; capital T dominant, small t recessive
    return _svg(_plant(80, 24) + _badge(215, "TT", "#dbeafe", _BLUE) + _under(150, tall, _BLUE)
                + _plant(445, 120) + _badge(580, "tt", "#ffedd5", _ORANGE) + _under(515, short, _ORANGE)
                + f'<text x="830" y="128" text-anchor="middle" font-size="90" font-weight="800" fill="{_GREEN}">✓</text>'
                + f'<text x="830" y="222" text-anchor="middle" font-size="28" font-weight="700" fill="{_GREEN}">{note}</text>')


REEL = {
    "id": "class10-biology-one-gene-one-letter",
    "number": 52,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Tall is T, so short is S?",
            "stamp": ("WRONG", "One gene = one letter!"),
            "rule": ("One gene, one letter", "T = dominant · t = recessive"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "Write the genes of a pure tall and a pure short pea plant.",
                      "wrong": "Tall TT, short <s>SS</s>",
                      "right": "Tall TT, short <mark>tt</mark>: same letter, small for recessive",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("tall", "short", "two genes?"),
                      "svg_right": svg_right("tall: T dominant", "short: t recessive", "one gene")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-two!", "Top board-exam mistakes · #52"),
                ("hook", "Tall is T, so short is S?", "Tall = T, so short = S?"),
                ("setup", "Write the genes for pure tall and pure short.", "Genes of pure tall and pure short?"),
                ("wrong", "Many students write, T T and S S. Wrong!", "“TT and SS” — WRONG!"),
                ("right", "One gene, one letter: capital T for tall, small t for short.",
                 "One gene, one letter: TT (tall), tt (short)"),
                ("done", "Same letter, different case!", "Same letter ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "लंबा T, तो बौना S?",
            "stamp": ("गलत!", "एक जीन = एक अक्षर!"),
            "rule": ("एक जीन, एक अक्षर", "T = डॉमिनेंट · t = रिसेसिव"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "शुद्ध लंबे और शुद्ध बौने मटर के पौधे के जीन लिखो।",
                      "wrong": "लंबा TT, बौना <s>SS</s>",
                      "right": "लंबा TT, बौना <mark>tt</mark>: वही अक्षर, रिसेसिव के लिए स्मॉल",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("लंबा", "बौना", "दो जीन?"),
                      "svg_right": svg_right("लंबा: T डॉमिनेंट", "बौना: t रिसेसिव", "एक जीन")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी टू!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #52"),
                ("hook", "लंबे के लिए टी, तो बौने के लिए एस?", "लंबा = T, तो बौना = S?"),
                ("setup", "शुद्ध लंबे और शुद्ध बौने पौधे के जीन लिखो।", "शुद्ध लंबे और बौने पौधे के जीन?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, टी टी और एस एस। गलत!", "“TT और SS” — गलत!"),
                ("right", "एक जीन, एक ही अक्षर। लंबे के लिए कैपिटल टी, बौने के लिए स्मॉल टी।",
                 "एक जीन, एक अक्षर: TT (लंबा), tt (बौना)"),
                ("done", "अक्षर वही, साइज़ अलग!", "अक्षर वही ✓"),
            ],
        },
    },
}
