# Campaign reel #27 — 90+ Score Hack — your 7-day revision map: every day three blocks in three different subjects
# (one weak topic, one practice set, one recall session), written down for the whole week. A study strategy only —
# no claims or numbers. The Monday example uses Class 12 Physics, Maths and Chemistry (all in the 2026–27 scheme).
REEL = {
    "n": 27,
    "id": "7-day-revision-map",
    "date": "2026-12-28",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "weekly-focus/",
    "beats": [
        {"say": "Your revision plan is too vague.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "Your revision plan is too vague."}},
        {"say": "Every day, three blocks in three subjects: a weak topic, a practice set, and a recall session.",
         "card": {"type": "chain", "title": "Daily: 3 blocks, 3 subjects",
                  "items": [["Weak topic", "The one you keep avoiding"], ["Practice set", "Timed questions"],
                            ["Recall session", "From memory, no notes"]]}},
        {"say": "Monday: a weak topic in Physics, a Maths practice set, and Chemistry recall.",
         "card": {"type": "worked", "title": "Monday, for example",
                  "lines": [["1", "Physics: weak topic"], ["2", "Maths: practice set"],
                            ["3", "Chemistry: recall session"]]}},
        {"say": "Write all seven days down, before the week starts.",
         "cap": "Write all 7 days down, before the week starts.",
         "card": {"type": "recap", "kicker": "WRITE IT DOWN", "big": "Plan all 7 days in advance."}},
        {"say": "Save this plan, and get this week's focus topic on CBSE Mock.",
         "cap": "Save this plan and get this week's focus topic on CBSEMock",
         "card": {"type": "end", "cta": "Save this plan", "url": "cbsemock.org.in/weekly-focus"}},
    ],
    "caption": ("Is your revision plan just \"revise Physics this week\"? 🗓️\n\n"
                "Make it a map: every day, 3 blocks in 3 subjects — one weak topic, one practice set, one recall session.\n"
                "📌 Monday: Physics weak topic · Maths practice set · Chemistry recall. Write all 7 days before the week starts.\n\n"
                "Save this plan + this week's focus topic 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#RevisionPlan", "#StudyTips", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "तुम्हारा रिवीज़न प्लान साफ़ नहीं है।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "तुम्हारा रिवीज़न प्लान साफ़ नहीं है।"}},
            {"say": "हर दिन, तीन सब्जेक्ट, तीन ब्लॉक: एक कमज़ोर टॉपिक, एक प्रैक्टिस सेट, और एक रिकॉल सेशन।",
             "card": {"type": "chain", "title": "हर दिन: 3 ब्लॉक, 3 सब्जेक्ट",
                      "items": [["कमज़ोर टॉपिक", "जिससे तुम बचते हो"], ["प्रैक्टिस सेट", "टाइम लगाकर सवाल"],
                                ["रिकॉल सेशन", "याद से, बिना नोट्स"]]}},
            {"say": "जैसे सोमवार को: फ़िज़िक्स का कमज़ोर टॉपिक, मैथ्स का प्रैक्टिस सेट, और केमिस्ट्री का रिकॉल।",
             "card": {"type": "worked", "title": "उदाहरण: सोमवार",
                      "lines": [["1", "फ़िज़िक्स: कमज़ोर टॉपिक"], ["2", "मैथ्स: प्रैक्टिस सेट"],
                                ["3", "केमिस्ट्री: रिकॉल सेशन"]]}},
            {"say": "हफ़्ता शुरू होने से पहले, सातों दिन का प्लान लिख लो।",
             "card": {"type": "recap", "kicker": "लिख लो", "big": "सातों दिन पहले से प्लान करो।"}},
            {"say": "ये प्लान सेव कर लो, और इस हफ़्ते का फ़ोकस टॉपिक सीबीएसई मॉक पर।",
             "cap": "ये प्लान सेव करो — और इस हफ़्ते का फ़ोकस टॉपिक CBSEMock पर",
             "card": {"type": "end", "cta": "ये प्लान सेव करो", "url": "cbsemock.org.in/weekly-focus"}},
        ],
        "caption": ("तुम्हारा रिवीज़न प्लान बस \"इस हफ़्ते फ़िज़िक्स\" है? 🗓️\n\n"
                    "इसे मैप बनाओ: हर दिन 3 सब्जेक्ट में 3 ब्लॉक — एक कमज़ोर टॉपिक, एक प्रैक्टिस सेट, एक रिकॉल सेशन।\n"
                    "📌 सोमवार: फ़िज़िक्स कमज़ोर टॉपिक · मैथ्स प्रैक्टिस सेट · केमिस्ट्री रिकॉल। हफ़्ता शुरू होने से पहले सातों दिन लिख लो।\n\n"
                    "प्लान सेव करो + इस हफ़्ते का फ़ोकस टॉपिक 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#RevisionPlan", "#CBSEHindi", "#StudyTips"],
    },
}
