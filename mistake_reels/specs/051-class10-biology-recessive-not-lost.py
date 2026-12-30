# Mistake Bank #51 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#1d4ed8"
_ORANGE = "#c2410c"
_SLATE = "#475569"


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">'
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0f172a"/></marker></defs>'
            + body + '</svg>')


def _cell(cx, r, text, fill, edge, size, under="", col=None, cy=92):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy + size * .36:.0f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col or edge}">{text}</text>'
            + (f'<text x="{cx}" y="206" text-anchor="middle" font-size="28" font-weight="700" fill="{_SLATE}">{under}</text>' if under else ""))


def _arrow(x1, x2, y=92):
    return f'<path d="M{x1} {y} L{x2} {y}" stroke="#0f172a" stroke-width="5" marker-end="url(#a)"/>'


def svg_wrong(tall, short, f1, gone):
    # the student's version: tall × short → F₁ keeps only T; the t is "destroyed"
    return _svg(_cell(80, 58, "TT", "#dbeafe", _BLUE, 44, tall)
                + '<text x="175" y="108" text-anchor="middle" font-size="48" font-weight="800" fill="#0f172a">×</text>'
                + _cell(270, 58, "tt", "#ffedd5", _ORANGE, 44, short)
                + _arrow(340, 440)
                + _cell(530, 70, "T", "#fee2e2", _RED, 54, f1)
                + f'<text x="690" y="122" text-anchor="middle" font-size="96" font-weight="800" fill="{_RED}" opacity=".55">t</text>'
                + f'<path d="M650 52 L730 132" stroke="{_RED}" stroke-width="9" stroke-linecap="round"/>'
                + f'<text x="690" y="206" text-anchor="middle" font-size="28" font-weight="700" fill="{_RED}">{gone}</text>'
                + f'<text x="860" y="128" text-anchor="middle" font-size="90" font-weight="800" fill="{_RED}">✕</text>')


def svg_right(f1, hidden, f2, again):
    # the fact: F₁ is Tt (t hidden) → F₂ TT, Tt, Tt, tt (short plants return)
    def g(cx, text, fill, edge):
        return _cell(cx, 48, text, fill, edge, 38, cy=112)
    return _svg(f'<text x="95" y="30" text-anchor="middle" font-size="32" font-weight="800" fill="#0f172a">{f1}</text>'
                + _cell(95, 58, 'T<tspan fill="#c2410c">t</tspan>', "#dcfce7", _GREEN, 48, cy=112)
                + f'<text x="95" y="212" text-anchor="middle" font-size="28" font-weight="700" fill="{_SLATE}">{hidden}</text>'
                + _arrow(166, 256, 112)
                + f'<text x="560" y="30" text-anchor="middle" font-size="32" font-weight="800" fill="#0f172a">{f2}</text>'
                + g(335, "TT", "#dbeafe", _BLUE) + g(485, "Tt", "#dcfce7", _GREEN) + g(635, "Tt", "#dcfce7", _GREEN)
                + '<circle cx="785" cy="112" r="60" fill="none" stroke="#c2410c" stroke-width="4" stroke-dasharray="8 6"/>'
                + _cell(785, 48, "tt", "#ffedd5", _ORANGE, 38, cy=112)
                + f'<text x="785" y="212" text-anchor="middle" font-size="28" font-weight="700" fill="{_ORANGE}">{again}</text>'
                + f'<text x="910" y="134" text-anchor="middle" font-size="60" font-weight="800" fill="{_GREEN}">✓</text>')


REEL = {
    "id": "class10-biology-recessive-not-lost",
    "number": 51,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Recessive trait is lost?",
            "stamp": ("WRONG", "Hidden, not lost!"),
            "rule": ("Recessive = hidden, not lost", "It reappears in F₂ (tt)"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "TT × tt gives all tall F₁. What happened to shortness?",
                      "wrong": "<s>It is destroyed in F₁</s>",
                      "right": "<mark>Present but not expressed</mark> in Tt; it reappears in F₂",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("tall", "short", "F₁ tall", "destroyed?"),
                      "svg_right": svg_right("F₁", "t hidden", "F₂", "short again")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty-one!", "Top board-exam mistakes · #51"),
                ("hook", "Is the recessive trait lost?", "Recessive trait is lost?"),
                ("setup", "Tall crossed with short: every F one plant is tall. Where's shortness?", "Tall × short → all tall F₁. Where's shortness?"),
                ("wrong", "Many students write, it's destroyed. Wrong!", "“Shortness is destroyed” — WRONG!"),
                ("right", "It's still in T t, just not expressed. It returns in F two.",
                 "Present in Tt, not expressed → reappears in F₂"),
                ("done", "Hidden, not lost!", "Hidden, not lost ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "रिसेसिव लक्षण खो गया?",
            "stamp": ("गलत!", "छुपा है, खोया नहीं!"),
            "rule": ("रिसेसिव = छुपा, खोया नहीं", "F₂ में फिर दिखता है (tt)"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "TT × tt से F₁ में सब लंबे। बौनापन कहाँ गया?",
                      "wrong": "<s>F₁ में नष्ट हो गया</s>",
                      "right": "Tt में <mark>मौजूद, पर दिखता नहीं</mark>; F₂ में वापस आता है",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("लंबा", "बौना", "F₁ लंबा", "नष्ट?"),
                      "svg_right": svg_right("F₁", "t छुपा है", "F₂", "फिर बौना")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी वन!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #51"),
                ("hook", "क्या रिसेसिव लक्षण खो जाता है?", "रिसेसिव लक्षण खो गया?"),
                ("setup", "लंबे और बौने पौधे का क्रॉस। एफ़ वन में सब लंबे। बौनापन कहाँ गया?", "लंबा × बौना → F₁ में सब लंबे। बौनापन कहाँ?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, वो नष्ट हो गया। गलत!", "“बौनापन नष्ट हो गया” — गलत!"),
                ("right", "वो जीन मौजूद है, बस दिखता नहीं। एफ़ टू में बौने पौधे फिर आते हैं।",
                 "Tt में मौजूद, पर दिखता नहीं → F₂ में वापस"),
                ("done", "छुपा है, खोया नहीं!", "छुपा, खोया नहीं ✓"),
            ],
        },
    },
}
