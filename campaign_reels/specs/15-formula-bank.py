# Campaign reel #15 — 90+ Score Hack — one formula page per chapter: formula, symbols, unit, one example.
REEL = {
    "n": 15,
    "id": "formula-bank",
    "date": "2026-12-10",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "formula-board/",
    "beats": [
        {"say": "One page per chapter. Every formula.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "One page per chapter. Every formula."}},
        {"say": "With each formula, write what every symbol means, its unit, and one quick example.",
         "card": {"type": "list", "title": "For every formula, write",
                  "items": ["The formula", "What each symbol means", "Its unit", "One quick example"]}},
        {"say": "Lens power: P equals one over f, with f in metres. Fifty centimetres gives plus two dioptres.",
         "cap": "Lens power: P = 1/f, f in metres. 50 cm → +2 D",
         "card": {"type": "worked", "title": "Light: power of a lens",
                  "lines": [["Formula", "P = 1 / f"], ["Symbols", "P power, f focal length"],
                            ["Unit", "D (dioptre), f in metres"], ["Example", "f = +50 cm = +0.5 m"],
                            ["", "P = 1 / 0.5 m = +2 D"]]}},
        {"say": "Forgot a formula while practising? Add it to the page that day.",
         "card": {"type": "recap", "kicker": "KEEP IT GROWING", "big": "Update it every time you practise."}},
        {"say": "Open the Formula Board on CBSE Mock.",
         "cap": "Open the Formula Board on CBSEMock",
         "card": {"type": "end", "cta": "Open the Formula Board", "url": "cbsemock.org.in/formula-board"}},
    ],
    "caption": ("Formulas scattered across five notebooks? 📚\n\n"
                "Make one page per chapter: formula, what each symbol means, its unit and one example.\n"
                "✍️ Add to it every time practice shows you a formula you forgot.\n\n"
                "Open the Formula Board 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#FormulaSheet", "#StudyTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "हर चैप्टर का एक पेज। उसमें सारे फ़ॉर्मूले।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "हर चैप्टर, एक पेज। हर फ़ॉर्मूला।"}},
            {"say": "हर फ़ॉर्मूले के साथ लिखो, हर सिंबल का मतलब, उसकी यूनिट, और एक छोटा सा उदाहरण।",
             "cap": "हर फ़ॉर्मूले के साथ लिखो: सिंबल का मतलब, यूनिट और एक छोटा उदाहरण",
             "card": {"type": "list", "title": "हर फ़ॉर्मूले के साथ लिखो",
                      "items": ["फ़ॉर्मूला", "हर सिंबल का मतलब", "उसकी यूनिट", "एक छोटा उदाहरण"]}},
            {"say": "लेंस की क्षमता: पी बराबर एक बटा एफ़, एफ़ मीटर में। पचास सेंटीमीटर, यानी प्लस दो डायॉप्टर।",
             "cap": "लेंस की क्षमता: P = 1/f, f मीटर में। 50 cm → +2 D",
             "card": {"type": "worked", "title": "प्रकाश: लेंस की क्षमता",
                      "lines": [["फ़ॉर्मूला", "P = 1 / f"], ["सिंबल", "P क्षमता, f फ़ोकस दूरी"],
                                ["यूनिट", "D (डायॉप्टर), f मीटर में"], ["उदाहरण", "f = +50 cm = +0.5 m"],
                                ["", "P = 1 / 0.5 m = +2 D"]]}},
            {"say": "प्रैक्टिस में कोई फ़ॉर्मूला भूल गए? उसी दिन उसे इस पेज पर जोड़ दो।",
             "card": {"type": "recap", "kicker": "पेज बढ़ाते रहो", "big": "हर प्रैक्टिस के बाद अपडेट करो।"}},
            {"say": "सीबीएसई मॉक पर फ़ॉर्मूला बोर्ड खोलो।",
             "cap": "CBSEMock पर फ़ॉर्मूला बोर्ड खोलो",
             "card": {"type": "end", "cta": "फ़ॉर्मूला बोर्ड खोलो", "url": "cbsemock.org.in/formula-board"}},
        ],
        "caption": ("फ़ॉर्मूले पाँच कॉपियों में बिखरे हैं? 📚\n\n"
                    "हर चैप्टर का एक पेज बनाओ: फ़ॉर्मूला, हर सिंबल का मतलब, उसकी यूनिट और एक उदाहरण।\n"
                    "✍️ प्रैक्टिस में जो फ़ॉर्मूला भूलो, उसे उसी दिन जोड़ो।\n\n"
                    "फ़ॉर्मूला बोर्ड 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#FormulaSheet", "#CBSEHindi", "#Class10"],
    },
}
