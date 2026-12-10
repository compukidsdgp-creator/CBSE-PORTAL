# Campaign reel #18 — Beat the Timer — 3-question rapid quiz, Class 10 Science (2026–27 syllabus).
# Syllabus check (10_Science_SYLLABUS_2026_27_EM.pdf, annual syllabus 2026-27):
#  Q1 Ch-2 Acids, Bases and Salts: "concept of pH scale ... importance of pH in everyday life".
#     Lemon juice is acidic (pH < 7); baking soda solution and milk of magnesia are basic (pH > 7); pure water = 7.
#  Q2 Ch-9 Light: "centre of curvature, principal axis, principal focus, focal length". NCERT: R = 2f → f = 20/2 = 10 cm
#     (checked in Python; exactly one option is 10 cm).
#  Q3 Ch-5 Life Processes: "excretion in plants and animals" — in humans the kidneys filter blood to form urine.
#  Avoided Electricity: the teachers' note says "Electric Effects of Electric Current will not be assessed".
REEL = {
    "n": 18,
    "id": "science-10-rapid-quiz",
    "date": "2026-12-15",
    "pillar": "Beat the Timer",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-10-science-mock-tests.html",
    "beats": [
        {"say": "Three quick questions. Can you get all three?",
         "card": {"type": "title", "kicker": "BEAT THE TIMER · SCIENCE 10", "big": "3 quick questions. Can you get 3/3?"}},
        {"say": "One. Which of these has a p H below seven?",
         "cap": "1. Which of these has a pH below 7?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q1. Which of these has a pH less than 7?",
                  "opts": ["Baking soda solution", "Lemon juice", "Pure water", "Milk of magnesia"], "ans": 1}},
        {"say": "Two. A mirror has R of twenty centimetres. Focal length?",
         "cap": "2. A mirror has R = 20 cm. Focal length?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q2. A spherical mirror has radius of curvature R = 20 cm. Its focal length?",
                  "opts": ["40 cm", "20 cm", "5 cm", "10 cm"], "ans": 3}},
        {"say": "Three. Which organ filters blood to make urine?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q3. In humans, which organ filters blood to make urine?",
                  "opts": ["Liver", "Lungs", "Kidney", "Heart"], "ans": 2}},
        {"say": "Lemon juice is acidic. f equals R by two. Kidneys filter blood.",
         "cap": "Lemon juice is acidic. f = R ÷ 2. Kidneys filter blood.",
         "card": {"type": "worked", "title": "Why?",
                  "lines": [["Q1 · B", "Lemon juice is acidic"], ["Q2 · D", "f = R ÷ 2 = 10 cm"],
                            ["Q3 · C", "Kidneys filter blood"], ["", "Got 3/3?"]]}},
        {"say": "Comment your score below!",
         "card": {"type": "end", "cta": "Comment your score", "url": "cbsemock.org.in"}},
    ],
    "caption": ("3 quick Class 10 Science questions. Can you get 3/3? ⏱️\n\n"
                "Q1. Which has pH < 7? Q2. R = 20 cm → focal length? Q3. Which organ filters blood to make urine?\n"
                "Answers in the reel ✅ Comment your score 👇\n\n"
                "Class 10 Science mock tests 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#QuickQuiz", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "तीन फटाफट सवाल। तीनों सही कर पाओगे?",
             "card": {"type": "title", "kicker": "BEAT THE TIMER · साइंस 10", "big": "3 फटाफट सवाल। 3/3 कर पाओगे?"}},
            {"say": "पहला। इनमें से किसका पी एच सात से कम है?",
             "cap": "1. इनमें से किसका pH 7 से कम है?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q1. इनमें से किसका pH 7 से कम है?",
                      "opts": ["बेकिंग सोडा का घोल", "नींबू का रस", "शुद्ध पानी", "मिल्क ऑफ़ मैग्नीशिया"], "ans": 1}},
            {"say": "दूसरा। गोलीय दर्पण का आर बीस सेंटीमीटर है। फ़ोकस दूरी कितनी?",
             "cap": "2. गोलीय दर्पण का R = 20 cm. फ़ोकस दूरी कितनी?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q2. गोलीय दर्पण की वक्रता त्रिज्या R = 20 cm है। फ़ोकस दूरी?",
                      "opts": ["40 cm", "20 cm", "5 cm", "10 cm"], "ans": 3}},
            {"say": "तीसरा। कौन-सा अंग खून छानकर मूत्र बनाता है?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q3. मनुष्य में कौन-सा अंग रक्त छानकर मूत्र बनाता है?",
                      "opts": ["लिवर (यकृत)", "फेफड़े", "किडनी (वृक्क)", "हृदय"], "ans": 2}},
            {"say": "नींबू का रस अम्लीय है। एफ़ बराबर आर बटा दो। और किडनी खून छानती है।",
             "cap": "नींबू का रस अम्लीय है। f = R ÷ 2. किडनी खून छानती है।",
             "card": {"type": "worked", "title": "क्यों?",
                      "lines": [["Q1 · B", "नींबू का रस अम्लीय है"], ["Q2 · D", "f = R ÷ 2 = 10 cm"],
                                ["Q3 · C", "किडनी रक्त छानती है"], ["", "3/3 मिले?"]]}},
            {"say": "अपना स्कोर कमेंट करो!",
             "card": {"type": "end", "cta": "अपना स्कोर कमेंट करो", "url": "cbsemock.org.in"}},
        ],
        "caption": ("क्लास 10 साइंस के 3 फटाफट सवाल। 3/3 कर पाओगे? ⏱️\n\n"
                    "Q1. किसका pH 7 से कम? Q2. R = 20 cm → फ़ोकस दूरी? Q3. कौन-सा अंग रक्त छानकर मूत्र बनाता है?\n"
                    "जवाब रील में ✅ अपना स्कोर कमेंट करो 👇\n\n"
                    "क्लास 10 साइंस मॉक टेस्ट 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#CBSEHindi", "#Class10"],
    },
}
