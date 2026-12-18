# Campaign reel #24 — Board FAQ — attempted both OR (internal choice) options: what CBSE counts.
# Source: CBSE circular dated 04.06.2026 on totaling of marks when extra questions are attempted (Class XII, summer
#  2026), cbse.gov.in/cbsenew/documents/Circular_Total_04062026_HINDI.pdf: as a matter of policy CBSE "has always"
#  taken the best marks obtained; for an internal choice (its example: Q.31 (a) OR (b)) the better of the two marks is
#  counted and the other is asterisked and left out of the total. Scope kept to Class 12 + internal (OR) choice only;
#  the circular does not cover "attempt any N" sections, so the reel does not mention them.
REEL = {
    "n": 24,
    "id": "both-or-options",
    "date": "2026-12-23",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "mock-zone/",
    "beats": [
        {"say": "Wrote both OR options?",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "Wrote both OR options?"}},
        {"say": "As per CBSE's 2026 clarification for Class 12, both are not added. Only the better-scoring answer counts.",
         "cap": "CBSE's 2026 clarification (Class 12): both aren't added. Only the better-scoring answer counts.",
         "card": {"type": "compare", "wrong": ["Myth", "Both answers get added up."],
                  "right": ["CBSE's 2026 clarification", "Only the better-scoring answer counts."]}},
        {"say": "But the extra answer eats your time. Read both. Pick the one you know. Write it well.",
         "card": {"type": "list", "title": "Choose fast", "numbered": True,
                  "items": ["Read both options", "Pick the one you know", "Write it well"]}},
        {"say": "So pick one, and give it your best.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Pick one. Write it well."}},
        {"say": "Practise choosing fast with mock tests on CBSE Mock.",
         "cap": "Practise choosing fast with mock tests on CBSEMock",
         "card": {"type": "end", "cta": "Practise choosing fast", "url": "cbsemock.org.in/mock-zone"}},
    ],
    "caption": ("Wrote both OR options in the board paper? 🤔\n\n"
                "As per CBSE's 2026 clarification (Class 12), both answers are not added — only the better-scoring "
                "one is counted. But the extra answer costs you time.\n"
                "✍️ Read both · Pick the one you know · Write it well\n\n"
                "Practise choosing fast 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#InternalChoice", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "दोनों ऑर ऑप्शन लिख दिए?",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "दोनों OR ऑप्शन लिख दिए?"}},
            {"say": "सीबीएसई के दो हज़ार छब्बीस के क्लैरिफ़िकेशन से, क्लास बारह में दोनों नहीं जुड़ते। ज़्यादा नंबर वाला ही गिना जाता है।",
             "cap": "CBSE के 2026 क्लैरिफ़िकेशन (क्लास 12) के हिसाब से दोनों जवाब नहीं जुड़ते। ज़्यादा नंबर वाला ही गिना जाता है।",
             "card": {"type": "compare", "wrong": ["मिथ", "दोनों जवाबों के नंबर जुड़ते हैं।"],
                      "right": ["CBSE का 2026 क्लैरिफ़िकेशन", "सिर्फ़ ज़्यादा नंबर वाला जवाब गिना जाता है।"]}},
            {"say": "पर एक्स्ट्रा जवाब टाइम खाता है। दोनों पढ़ो, जो आता है वो चुनो, अच्छे से लिखो।",
             "card": {"type": "list", "title": "जल्दी चुनो", "numbered": True,
                      "items": ["दोनों ऑप्शन पढ़ो", "जो अच्छा आता है, चुनो", "उसे अच्छे से लिखो"]}},
            {"say": "तो एक ही चुनो, और अच्छे से लिखो।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "एक चुनो। अच्छे से लिखो।"}},
            {"say": "सीबीएसई मॉक पर जल्दी चुनने की प्रैक्टिस करो।",
             "cap": "CBSEMock पर जल्दी चुनने की प्रैक्टिस करो",
             "card": {"type": "end", "cta": "जल्दी चुनने की प्रैक्टिस", "url": "cbsemock.org.in/mock-zone"}},
        ],
        "caption": ("बोर्ड पेपर में दोनों OR ऑप्शन लिख दिए? 🤔\n\n"
                    "CBSE के 2026 क्लैरिफ़िकेशन (क्लास 12) के हिसाब से दोनों जवाब जुड़ते नहीं — सिर्फ़ ज़्यादा नंबर "
                    "वाला जवाब गिना जाता है। लेकिन एक्स्ट्रा जवाब में टाइम जाता है।\n"
                    "✍️ दोनों पढ़ो · जो आता है वो चुनो · अच्छे से लिखो\n\n"
                    "जल्दी चुनने की प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#InternalChoice", "#CBSEHindi", "#Class12"],
    },
}
