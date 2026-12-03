# Campaign reel #12 — Board FAQ — never leave a question blank: write what you know; partial answers can earn step marks.
# Guardrail (plan note): no "5 marks" or other number claims. Source: CBSE FAQ on On-Screen Marking (cbse.gov.in,
# FAQ-OSM_18052026.pdf, Q17): "Examiners evaluate the answer scripts as per the steps given in the Marking Scheme."
REEL = {
    "n": 12,
    "id": "never-leave-blank",
    "date": "2026-12-07",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "A blank answer can only score zero.",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "A blank answer can only score zero."}},
        {"say": "Left it blank? There is nothing to mark. Write what you know instead.",
         "card": {"type": "compare", "wrong": ["Left blank", "Nothing to mark. Zero."],
                  "right": ["Wrote what you know", "Formula, first steps, a diagram — something to mark."]}},
        {"say": "The formula. A definition. The first steps. Or a labelled diagram.",
         "card": {"type": "list", "title": "Write what you know", "numbered": False,
                  "items": ["The formula", "A key definition", "The first steps", "A labelled diagram"]}},
        {"say": "Marking schemes mark step by step, so partial answers can earn step marks.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Partial answers can earn step marks."}},
        {"say": "Try a timed mock, free, on CBSE Mock.",
         "cap": "Try a timed mock free on CBSEMock",
         "card": {"type": "end", "cta": "Try a timed mock", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Stuck on a question? Don't leave it blank. ✍️\n\n"
                "A blank answer can only score zero. Write what you know — the formula, a definition, the first steps or a labelled diagram. "
                "Partial answers can earn step marks.\n\n"
                "Try a timed mock free 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#StepMarking", "#ExamTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "खाली छोड़ा जवाब, सिर्फ़ ज़ीरो ही ला सकता है।",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "खाली जवाब = सिर्फ़ ज़ीरो।"}},
            {"say": "सवाल खाली छोड़ दिया? तो जाँचने को कुछ है ही नहीं। जो आता है, वो लिखो।",
             "card": {"type": "compare", "wrong": ["खाली छोड़ा", "जाँचने को कुछ नहीं। ज़ीरो।"],
                      "right": ["जो आता है, लिखा", "फ़ॉर्मूला, पहले स्टेप्स, डायग्राम — जाँचने को कुछ है।"]}},
            {"say": "फ़ॉर्मूला। कोई डेफ़िनेशन। पहले कुछ स्टेप्स। या लेबल किया हुआ डायग्राम।",
             "card": {"type": "list", "title": "जो आता है, लिखो", "numbered": False,
                      "items": ["फ़ॉर्मूला", "ज़रूरी डेफ़िनेशन", "पहले कुछ स्टेप्स", "लेबल वाला डायग्राम"]}},
            {"say": "मार्किंग स्कीम स्टेप के हिसाब से चलती है, इसलिए अधूरे जवाब पर भी स्टेप मार्क्स मिल सकते हैं।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "अधूरे जवाब पर भी स्टेप मार्क्स संभव।"}},
            {"say": "टाइम लगाकर मॉक दो, बिल्कुल फ़्री, सीबीएसई मॉक पर।",
             "cap": "टाइम लगाकर फ़्री मॉक दो — CBSEMock पर",
             "card": {"type": "end", "cta": "टाइम लगाकर मॉक दो", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("सवाल में अटक गए? खाली मत छोड़ो। ✍️\n\n"
                    "खाली जवाब सिर्फ़ ज़ीरो ला सकता है। जो आता है वो लिखो — फ़ॉर्मूला, डेफ़िनेशन, पहले स्टेप्स या लेबल वाला डायग्राम। "
                    "अधूरे जवाब पर भी स्टेप मार्क्स मिल सकते हैं।\n\n"
                    "फ़्री टाइम्ड मॉक 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#StepMarking", "#CBSEHindi", "#Class10"],
    },
}
