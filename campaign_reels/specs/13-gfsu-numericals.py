# Campaign reel #13 — Beat the Timer — G-F-S-U for numericals: Given (SI units) → Formula → Substitute → Unit.
# Guardrail (plan note): no "80% of marks before the calculation". Worked example checked in Python:
# I = 500 mA = 500/1000 = 0.5 A; P = V × I = 220 × 0.5 = 110 W.
# Syllabus check: CBSE 2026–27 Class 10 Science, Chapter 11 Electricity — "Electric power, interrelation between P, V, I and R"
# (10_Science_SYLLABUS_2026_27_EM.pdf).
REEL = {
    "n": 13,
    "id": "gfsu-numericals",
    "date": "2026-12-08",
    "pillar": "Beat the Timer",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-10-science-mock-tests.html",
    "beats": [
        {"say": "Stuck on a numerical? G, F, S, U.",
         "card": {"type": "title", "kicker": "BEAT THE TIMER · SCIENCE 10", "big": "Stuck on a numerical? Use G-F-S-U."}},
        {"say": "Given, in S I units. Formula. Substitute. Unit.",
         "cap": "Given (in SI units). Formula. Substitute. Unit.",
         "card": {"type": "chain", "title": "G-F-S-U",
                  "items": [["Given", "values in SI units"], ["Formula", "the one that links them"],
                            ["Substitute", "put the values in"], ["Unit", "on the final answer"]]}},
        {"say": "500 milliamps at 220 volts. So I is zero point five amps. P equals V times I. 110 watts.",
         "cap": "500 mA at 220 V → I = 0.5 A. P = V × I = 110 W",
         "card": {"type": "worked", "title": "Bulb: 220 V, 500 mA. Find P.",
                  "lines": [["G", "V = 220 V"], ["G", "I = 500 mA = 0.5 A"], ["F", "P = V × I"],
                            ["S", "P = 220 × 0.5"], ["U", "P = 110 W"]]}},
        {"say": "Given, formula, substitute, unit. Every numerical.",
         "card": {"type": "recap", "kicker": "EVERY NUMERICAL", "big": "Given. Formula. Substitute. Unit."}},
        {"say": "Practise Class 10 numericals on CBSE Mock.",
         "cap": "Practise Class 10 numericals on CBSEMock",
         "card": {"type": "end", "cta": "Practise Class 10 numericals", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Stuck on a numerical? Use G-F-S-U. ⏱️\n\n"
                "Given (in SI units) → Formula → Substitute → Unit.\n"
                "Bulb: 220 V, 500 mA → I = 0.5 A → P = V × I = 220 × 0.5 = 110 W ✅\n\n"
                "Class 10 Science mock tests 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#Numericals", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "न्यूमेरिकल में अटके? जी एफ़ एस यू।",
             "card": {"type": "title", "kicker": "BEAT THE TIMER · साइंस 10", "big": "न्यूमेरिकल में अटके? G\u2060-\u2060F\u2060-\u2060S\u2060-\u2060U लगाओ।"}},
            {"say": "गिवन, एस आई यूनिट में। फ़ॉर्मूला। वैल्यू रखो। यूनिट।",
             "cap": "गिवन (SI यूनिट में)। फ़ॉर्मूला। वैल्यू रखो। यूनिट।",
             "card": {"type": "chain", "title": "G-F-S-U",
                      "items": [["गिवन", "वैल्यू SI यूनिट में"], ["फ़ॉर्मूला", "जो इन्हें जोड़ता है"],
                                ["वैल्यू रखो", "फ़ॉर्मूले में रखो"], ["यूनिट", "फ़ाइनल आंसर के साथ"]]}},
            {"say": "दो सौ बीस वोल्ट पर पाँच सौ मिलीएम्पियर। यानी आई, शून्य दशमलव पाँच एम्पियर। पी बराबर वी गुणा आई। एक सौ दस वॉट।",
             "cap": "220 V पर 500 mA → I = 0.5 A. P = V × I = 110 W",
             "card": {"type": "worked", "title": "बल्ब: 220 V, 500 mA. P ज्ञात करो।",
                      "lines": [["G", "V = 220 V"], ["G", "I = 500 mA = 0.5 A"], ["F", "P = V × I"],
                                ["S", "P = 220 × 0.5"], ["U", "P = 110 W"]]}},
            {"say": "गिवन, फ़ॉर्मूला, वैल्यू, यूनिट। हर न्यूमेरिकल में।",
             "card": {"type": "recap", "kicker": "हर न्यूमेरिकल में", "big": "गिवन। फ़ॉर्मूला। वैल्यू। यूनिट।"}},
            {"say": "क्लास दस के न्यूमेरिकल्स की प्रैक्टिस करो, सीबीएसई मॉक पर।",
             "cap": "क्लास 10 न्यूमेरिकल्स की प्रैक्टिस — CBSEMock पर",
             "card": {"type": "end", "cta": "क्लास 10 न्यूमेरिकल्स प्रैक्टिस", "url": "cbsemock.org.in"}},
        ],
        "caption": ("न्यूमेरिकल में अटक गए? G-F-S-U लगाओ। ⏱️\n\n"
                    "गिवन (SI यूनिट में) → फ़ॉर्मूला → वैल्यू रखो → यूनिट।\n"
                    "बल्ब: 220 V, 500 mA → I = 0.5 A → P = V × I = 220 × 0.5 = 110 W ✅\n\n"
                    "क्लास 10 साइंस मॉक टेस्ट 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#CBSEHindi", "#Class10"],
    },
}
