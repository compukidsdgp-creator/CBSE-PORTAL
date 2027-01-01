# Campaign reel #34 — Board FAQ — using the 15-minute reading time to decide (OR options, order), not to write.
# Source: the instruction printed on CBSE board question papers (e.g. cbse.gov.in/cbsenew/question-paper/2020/X/
#  Assamese.pdf): "15 minute time has been allotted to read this question paper. The question paper will be distributed
#  at 10.15 a.m. From 10.15 a.m. to 10.30 a.m., the students will read the question paper only and will not write any
#  answer on the answer-book during this period." 2027: papers start 10:30 AM (CBSE date sheet, 06.11.2026, see reel
#  #32); 15-minute reading time 10:15–10:30 AM reported for 2027 (pw.live, 18 Nov 2026). The reel gives no clock
#  times, only "15 minutes before writing starts". Plan note: no "+15 marks"; no writing on the question paper during
#  reading time, so the reel says "no writing at all" and formulas are recalled "in your head".
REEL = {
    "n": 34,
    "id": "reading-time",
    "date": "2027-01-06",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Use reading time to decide, not just read.",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "Use reading time to decide, not just read."}},
        {"say": "You get the paper fifteen minutes before writing starts. No writing then. Just read and think.",
         "cap": "You get the paper 15 minutes before writing starts. No writing then. Just read and think.",
         "card": {"type": "compare", "wrong": ["Not allowed", "Writing anything — answers or notes."],
                  "right": ["Allowed", "Reading the whole paper and thinking."]}},
        {"say": "Read the whole paper. Choose your OR options. Plan the order. Recall formulas in your head.",
         "card": {"type": "chain", "title": "Use the 15 minutes",
                  "items": [["Read it all", "Every section, end to end"], ["Choose OR options", "Decide each one now"],
                            ["Plan the order", "Which section first"], ["Recall formulas", "In your head, no writing"]]}},
        {"say": "Decide first, then write.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Decide first. Then write."}},
        {"say": "Try a timed paper, free, on CBSE Mock.",
         "cap": "Try a timed paper free on CBSEMock",
         "card": {"type": "end", "cta": "Try a timed paper", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("15 minutes of reading time — are you just reading? ⏳\n\n"
                "You can't write answers in reading time, so use it to decide: read the whole paper, choose your "
                "OR options, plan the order, recall formulas in your head.\n\n"
                "Try a timed paper 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#ReadingTime", "#ExamTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "रीडिंग टाइम में सिर्फ़ पढ़ो मत, फ़ैसला करो।",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "रीडिंग टाइम: सिर्फ़ पढ़ो मत, तय करो।"}},
            {"say": "लिखना शुरू होने से पंद्रह मिनट पहले पेपर मिलता है। तब कुछ नहीं लिखना। बस पढ़ो और सोचो।",
             "cap": "लिखना शुरू होने से 15 मिनट पहले पेपर मिलता है। तब कुछ नहीं लिखना। बस पढ़ो और सोचो।",
             "card": {"type": "compare", "wrong": ["मना है", "कुछ भी लिखना — जवाब या नोट्स।"],
                      "right": ["कर सकते हो", "पूरा पेपर पढ़ना और सोचना।"]}},
            {"say": "पूरा पेपर पढ़ो। ऑर ऑप्शन चुनो। क्रम तय करो। फ़ॉर्मूले मन में दोहरा लो।",
             "cap": "पूरा पेपर पढ़ो। OR ऑप्शन चुनो। क्रम तय करो। फ़ॉर्मूले मन में दोहराओ।",
             "card": {"type": "chain", "title": "15 मिनट ऐसे लगाओ",
                      "items": [["पूरा पेपर पढ़ो", "हर सेक्शन, शुरू से आख़िर"], ["OR ऑप्शन चुनो", "हर एक अभी तय करो"],
                                ["क्रम तय करो", "कौन-सा सेक्शन पहले"], ["फ़ॉर्मूले याद करो", "मन में, लिखना नहीं"]]}},
            {"say": "पहले तय करो, फिर लिखो।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "पहले तय करो। फिर लिखो।"}},
            {"say": "सीबीएसई मॉक पर टाइम्ड पेपर दो, बिल्कुल फ़्री।",
             "cap": "CBSEMock पर टाइम्ड पेपर दो — फ़्री",
             "card": {"type": "end", "cta": "टाइम्ड पेपर दो", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("15 मिनट का रीडिंग टाइम — सिर्फ़ पढ़ते हो? ⏳\n\n"
                    "रीडिंग टाइम में जवाब नहीं लिख सकते, तो इसे फ़ैसले के लिए लगाओ: पूरा पेपर पढ़ो, OR ऑप्शन चुनो, "
                    "क्रम तय करो, फ़ॉर्मूले मन में दोहराओ।\n\n"
                    "टाइम्ड पेपर दो 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#ReadingTime", "#CBSEHindi", "#Class10"],
    },
}
