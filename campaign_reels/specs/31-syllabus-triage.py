# Campaign reel #31 — Exam Rescue — behind on syllabus? Triage it: list every pending chapter, start with the
# prerequisites, then the high-weightage chapters you can manage (unit-wise marks are listed in each subject's CBSE
# curriculum 2026–27 on cbseacademic.nic.in), short daily blocks, one practice slot every day. Calm tone, no fear
# language, no numbers or claims beyond that.
REEL = {
    "n": 31,
    "id": "syllabus-triage",
    "date": "2027-01-01",
    "pillar": "Exam Rescue",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "Behind schedule? Don't plan twelve-hour days.",
         "cap": "Behind schedule? Don't plan 12-hour days.",
         "card": {"type": "title", "kicker": "EXAM RESCUE", "big": "Behind schedule? Don't plan 12-hour days."}},
        {"say": "List every pending chapter. Prerequisites first, then doable high-weightage chapters.",
         "card": {"type": "chain", "title": "Triage your syllabus",
                  "items": [["List what's pending", "Every chapter left"], ["Prerequisites first", "What later topics need"],
                            ["High marks, doable", "Check unit-wise marks"]]}},
        {"say": "Study in short, focused blocks, and keep one practice slot every day.",
         "card": {"type": "list", "title": "Every day", "numbered": False,
                  "items": ["Short, focused blocks", "Breaks between blocks", "One practice slot"]}},
        {"say": "Small, steady blocks finish chapters.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Small, steady blocks finish chapters."}},
        {"say": "Share this with a friend, and find study notes on CBSE Mock.",
         "cap": "Share this with a friend — study notes on CBSEMock",
         "card": {"type": "end", "cta": "Share with a friend", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Behind on syllabus? Don't plan 12-hour days. 🧭\n\n"
                "Triage it: list every pending chapter → start with the prerequisites → then the high-weightage chapters "
                "you can manage (unit-wise marks are in the CBSE syllabus).\n"
                "⏱️ Short, focused daily blocks + one practice slot every day.\n\n"
                "Share with a friend who needs it · study notes 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#ExamRescue", "#StudyPlan", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "सिलेबस पीछे है? बारह घंटे का प्लान मत बनाओ।",
             "cap": "सिलेबस पीछे है? 12 घंटे का प्लान मत बनाओ।",
             "card": {"type": "title", "kicker": "EXAM RESCUE", "big": "सिलेबस पीछे? 12 घंटे का प्लान नहीं।"}},
            {"say": "बचे चैप्टर लिखो। पहले बेसिक्स, जिन पर आगे के टॉपिक टिके हैं, फिर ज़्यादा मार्क्स वाले आसान चैप्टर।",
             "card": {"type": "chain", "title": "सिलेबस को छाँटो",
                      "items": [["बचे चैप्टर लिखो", "हर बचा हुआ चैप्टर"], ["पहले बेसिक्स", "जिन पर आगे के टॉपिक टिके"],
                                ["ज़्यादा मार्क्स, आसान", "यूनिट-वाइज़ मार्क्स देखो"]]}},
            {"say": "छोटे, फ़ोकस्ड ब्लॉक में पढ़ो, और रोज़ एक प्रैक्टिस स्लॉट रखो।",
             "card": {"type": "list", "title": "हर दिन", "numbered": False,
                      "items": ["छोटे, फ़ोकस्ड ब्लॉक", "ब्लॉक के बीच ब्रेक", "एक प्रैक्टिस स्लॉट"]}},
            {"say": "छोटे, लगातार ब्लॉक से ही चैप्टर पूरे होते हैं।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "छोटे, लगातार ब्लॉक से चैप्टर पूरे।"}},
            {"say": "दोस्त के साथ शेयर करो, और स्टडी नोट्स देखो सीबीएसई मॉक पर।",
             "cap": "दोस्त के साथ शेयर करो — स्टडी नोट्स CBSEMock पर",
             "card": {"type": "end", "cta": "दोस्त के साथ शेयर करो", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("सिलेबस पीछे है? 12 घंटे पढ़ने का प्लान मत बनाओ। 🧭\n\n"
                    "सिलेबस को छाँटो: बचे हुए चैप्टर लिखो → पहले बेसिक्स, जिन पर आगे के टॉपिक टिके हैं → फिर ज़्यादा "
                    "मार्क्स वाले आसान चैप्टर (यूनिट-वाइज़ मार्क्स CBSE सिलेबस में दिए हैं)।\n"
                    "⏱️ हर दिन छोटे, फ़ोकस्ड ब्लॉक + एक प्रैक्टिस स्लॉट।\n\n"
                    "दोस्त के साथ शेयर करो · स्टडी नोट्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#ExamRescue", "#CBSEHindi", "#StudyPlan"],
    },
}
