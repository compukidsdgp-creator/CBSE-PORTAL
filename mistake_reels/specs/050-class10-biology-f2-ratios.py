# Mistake Bank #50 — generic "flip" scene.
_INK = "#0f172a"
_RED = "#b91c1c"
_GREEN = "#15803d"
_BLUE = "#1d4ed8"
_ORANGE = "#c2410c"
_SLATE = "#475569"


def _svg(body):
    return ('<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" font-family="Poppins,Inter,sans-serif">' + body + '</svg>')


def _cell(cx, text, fill, edge, col, under):
    return (f'<circle cx="{cx}" cy="88" r="62" fill="{fill}" stroke="{edge}" stroke-width="5"/>'
            f'<text x="{cx}" y="104" text-anchor="middle" font-size="46" font-weight="800" fill="{col}">{text}</text>'
            f'<text x="{cx}" y="196" text-anchor="middle" font-size="28" font-weight="700" fill="{_SLATE}">{under}</text>')


def _f2(tall, short, colour):
    cells = [("TT", tall), ("Tt", tall), ("Tt", tall), ("tt", short)]
    out = ""
    for i, (g, u) in enumerate(cells):
        fill, edge = colour(g)
        out += _cell(90 + i * 150, g, fill, edge, edge, u)
    return out


def svg_wrong(tall, short, label):
    # the student's version: calls 3 : 1 the genotype ratio
    return _svg(_f2(tall, short, lambda g: ("#fee2e2", _RED))
                + f'<text x="830" y="100" text-anchor="middle" font-size="64" font-weight="800" fill="{_RED}">3 : 1</text>'
                + f'<text x="830" y="160" text-anchor="middle" font-size="32" font-weight="700" fill="{_RED}">{label} ✕</text>')


def svg_right(tall, short, geno, pheno):
    col = {"TT": ("#dbeafe", _BLUE), "Tt": ("#dcfce7", _GREEN), "tt": ("#ffedd5", _ORANGE)}
    return _svg(_f2(tall, short, lambda g: col[g])
                + f'<text x="830" y="72" text-anchor="middle" font-size="50" font-weight="800" fill="{_GREEN}">1 : 2 : 1</text>'
                + f'<text x="830" y="108" text-anchor="middle" font-size="28" font-weight="700" fill="{_GREEN}">{geno}</text>'
                + f'<text x="830" y="176" text-anchor="middle" font-size="44" font-weight="800" fill="{_INK}">3 : 1</text>'
                + f'<text x="830" y="212" text-anchor="middle" font-size="28" font-weight="700" fill="{_SLATE}">{pheno}</text>')


REEL = {
    "id": "class10-biology-f2-ratios",
    "number": 50,
    "subject_key": "class10/science", "chapter": 8, "chapter_title": "Heredity",
    "notes": "notes/class-10/science/heredity.html",
    "scene": {"type": "flip"},
    "lang": {
        "en": {
            "voice": "af_heart", "speed": 1.15,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("TOP BOARD EXAM", "MISTAKES"),
            "title": "Mixing up the F₂ ratios",
            "stamp": ("WRONG", "3 : 1 is the phenotype ratio!"),
            "rule": ("Phenotype ratio = 3 : 1", "Genotype ratio = 1 : 2 : 1"),
            "cta": "📒 Full Mistake Bank · cbsemock.org.in",
            "scene": {"q": "TT × tt: write the F₂ genotypic ratio.",
                      "wrong": "<s>3 : 1</s>",
                      "right": "Genotypic: <mark>1 TT : 2 Tt : 1 tt</mark>",
                      "wrong_label": "What students write", "right_label": "Write this instead",
                      "svg_wrong": svg_wrong("tall", "short", "genotype?"),
                      "svg_right": svg_right("tall", "short", "genotype", "phenotype")},
            "beats": [
                ("intro", "Top board exam mistake, number fifty!", "Top board-exam mistakes · #50"),
                ("hook", "Mixing up the F two ratios!", "Mixing up the F₂ ratios!"),
                ("setup", "T T crossed with t t. The F two genotypic ratio?", "TT × tt: F₂ genotypic ratio?"),
                ("wrong", "Many students write, three to one. Wrong!", "“3 : 1” — WRONG!"),
                ("right", "That's the phenotypic ratio! Genotypic is one to two to one.",
                 "3 : 1 is phenotypic → genotypic 1 TT : 2 Tt : 1 tt"),
                ("done", "Genotype: one, two, one!", "1 : 2 : 1 ✓"),
            ],
        },
        "hi": {
            "voice": "rohit", "engine": "parler", "speed": 1.08,
            "badge": "Class 10 · Biology · Ch 8",
            "intro": ("बोर्ड एग्ज़ाम की", "टॉप गलतियाँ"),
            "title": "F₂ के रेशियो में गड़बड़?",
            "stamp": ("गलत!", "3 : 1 तो फ़ीनोटाइप रेशियो है!"),
            "rule": ("फ़ीनोटाइप रेशियो = 3 : 1", "जीनोटाइप रेशियो = 1 : 2 : 1"),
            "cta": "📒 पूरा Mistake Bank · cbsemock.org.in",
            "scene": {"q": "TT × tt: F₂ का जीनोटाइप रेशियो लिखो।",
                      "wrong": "<s>3 : 1</s>",
                      "right": "जीनोटाइप: <mark>1 TT : 2 Tt : 1 tt</mark>",
                      "wrong_label": "स्टूडेंट्स लिखते हैं", "right_label": "ऐसे लिखो",
                      "svg_wrong": svg_wrong("लंबा", "बौना", "जीनोटाइप?"),
                      "svg_right": svg_right("लंबा", "बौना", "जीनोटाइप", "फ़ीनोटाइप")},
            "beats": [
                ("intro", "बोर्ड एग्ज़ाम की टॉप गलती, नंबर फ़िफ़्टी!", "बोर्ड एग्ज़ाम की टॉप गलतियाँ · #50"),
                ("hook", "एफ़ टू के दोनों रेशियो में गड़बड़!", "F₂ के रेशियो में गड़बड़!"),
                ("setup", "लंबे और बौने पौधे का क्रॉस। एफ़ टू में जीनोटाइप रेशियो?", "TT × tt: F₂ का जीनोटाइप रेशियो?"),
                ("wrong", "बहुत से स्टूडेंट्स लिखते हैं, तीन अनुपात एक। गलत!", "“3 : 1” — गलत!"),
                ("right", "ये तो फ़ीनोटाइप रेशियो है! जीनोटाइप है, एक अनुपात दो अनुपात एक।",
                 "3 : 1 फ़ीनोटाइप है → जीनोटाइप 1 TT : 2 Tt : 1 tt"),
                ("done", "जीनोटाइप, एक दो एक!", "1 : 2 : 1 ✓"),
            ],
        },
    },
}
