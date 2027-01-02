# Campaign reel #35 — Mistake Fix — missing units: a correct number with no unit vs the same answer with its unit,
# plus a quick unit check. No claim about how many marks a missing unit costs.
# Example: Class 10 Science Ch. 11 Electricity — "Electric power, interrelation between P, V, I and R" (2026–27
# syllabus; the official CBSE Class X Science SQP 2026–27 also has an electric-power question).
# Computed in Python: P = V × I = 220 V × 0.5 A = 110.0 W; unit check V × A = W.
REEL = {
    "n": 35,
    "id": "missing-units",
    "date": "2027-01-07",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-10-science-mock-tests.html",
    "beats": [
        {"say": "A number without a unit is incomplete.",
         "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "A number without a unit is incomplete."}},
        {"say": "A bulb on two hundred twenty volts draws zero point five amperes. Its power? Not just one hundred ten. One hundred ten watts.",
         "cap": "A bulb on 220 V draws 0.5 A. Its power? Not just 110. 110 W.",
         "card": {"type": "compare", "wrong": ["No unit", "P = 110"],
                  "right": ["With unit", "P = 220 V × 0.5 A = 110\u00a0W"]}},
        {"say": "Quick unit check: volt times ampere gives watt. So the unit fits.",
         "cap": "Quick unit check: V × A = W. So the unit fits.",
         "card": {"type": "worked", "title": "Quick unit check",
                  "lines": [["Formula", "P = V × I"], ["Values", "220 × 0.5 = 110"],
                            ["Units", "V × A = W"], ["Answer", "P = 110 W"]]}},
        {"say": "Number plus unit. Every single time.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Number + unit = complete answer."}},
        {"say": "Try a Class 10 Science numerical on CBSE Mock.",
         "cap": "Try a Class 10 Science numerical on CBSEMock",
         "card": {"type": "end", "cta": "Try a Class 10 Science numerical", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Got the number right… but forgot the unit? ⚡\n\n"
                "A correct number without a unit is incomplete.\n"
                "P = V × I = 220 V × 0.5 A = 110 W ✅ — and V × A = W, so the unit checks out.\n\n"
                "Try a Class 10 Science numerical 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#Electricity", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "यूनिट के बिना नंबर, अधूरा जवाब है।",
             "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "यूनिट के बिना जवाब अधूरा है।"}},
            {"say": "दो सौ बीस वोल्ट पर बल्ब, शून्य दशमलव पाँच एम्पियर लेता है। पावर कितनी? सिर्फ़ एक सौ दस नहीं, एक सौ दस वॉट।",
             "cap": "220 V पर बल्ब 0.5 A लेता है। पावर? सिर्फ़ 110 नहीं — 110 W",
             "card": {"type": "compare", "wrong": ["यूनिट नहीं", "P = 110"],
                      "right": ["यूनिट के साथ", "P = 220 V × 0.5 A = 110\u00a0W"]}},
            {"say": "झट से यूनिट चेक करो: वोल्ट गुणा एम्पियर, यानी वॉट। यूनिट सही है।",
             "cap": "झट से यूनिट चेक: V × A = W। यूनिट सही है।",
             "card": {"type": "worked", "title": "झट से यूनिट चेक",
                      "lines": [["फ़ॉर्मूला", "P = V × I"], ["वैल्यू", "220 × 0.5 = 110"],
                                ["यूनिट", "V × A = W"], ["जवाब", "P = 110 W"]]}},
            {"say": "नंबर के साथ यूनिट, हर बार।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "नंबर + यूनिट = पूरा जवाब।"}},
            {"say": "सीबीएसई मॉक पर क्लास टेन साइंस का एक न्यूमेरिकल सॉल्व करो।",
             "cap": "CBSEMock पर क्लास 10 साइंस का एक न्यूमेरिकल सॉल्व करो",
             "card": {"type": "end", "cta": "क्लास 10 साइंस न्यूमेरिकल सॉल्व करो", "url": "cbsemock.org.in"}},
        ],
        "caption": ("नंबर सही निकाला… पर यूनिट लिखना भूल गए? ⚡\n\n"
                    "यूनिट के बिना सही नंबर भी अधूरा जवाब है।\n"
                    "P = V × I = 220 V × 0.5 A = 110 W ✅ — और V × A = W, यानी यूनिट सही है।\n\n"
                    "क्लास 10 साइंस का न्यूमेरिकल सॉल्व करो 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#CBSEHindi", "#Class10"],
    },
}
