# Campaign reel #21 — 90+ Score Hack — the 25–5 focus cycle (25 min focus, 5 min break, ×4, then a longer break).
# Sample evening computed in Python: focus 5:00, 5:30, 6:00, 6:30 (25 min each, 5-min breaks between) → ends 6:55, 4 × 25 = 100 min.
REEL = {
    "n": 21,
    "id": "focus-cycle-25-5",
    "date": "2026-12-18",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "Twenty-five minutes on. Five minutes off.",
         "cap": "25 minutes on. 5 minutes off.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "25 minutes on. 5 minutes off."}},
        {"say": "Pick one task. Focus for twenty-five minutes. Five-minute break, away from your phone. Repeat four times.",
         "cap": "Pick one task. Focus for 25 minutes. 5-minute break, away from your phone. Repeat 4 times.",
         "card": {"type": "chain", "title": "One focus cycle",
                  "items": [["Pick one task", "e.g. one Maths exercise"], ["Focus 25 min", "Only that task"],
                            ["Break 5 min", "Stretch, water, no phone"], ["Repeat × 4", "Then a longer break"]]}},
        {"say": "Start at five. By six fifty-five, that's one hundred minutes of real focus.",
         "cap": "Start at 5:00. By 6:55, that's 100 minutes of real focus.",
         "card": {"type": "worked", "title": "Sample evening",
                  "lines": [["5:00", "Focus 1 · break at 5:25"], ["5:30", "Focus 2 · break at 5:55"],
                            ["6:00", "Focus 3 · break at 6:25"], ["6:30", "Focus 4 · ends 6:55"],
                            ["Total", "100 min focus → long break"]]}},
        {"say": "One task, phone away, every round.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "One task. Phone away. Every round."}},
        {"say": "Save this routine, and find more study tips on CBSE Mock.",
         "cap": "Save this routine — more study tips on CBSEMock",
         "card": {"type": "end", "cta": "Save your routine", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Studying for hours but focusing for minutes? ⏱️\n\n"
                "Try the 25–5 cycle: 25 minutes on one task → 5-minute break away from the phone → repeat 4 times → longer break.\n"
                "📌 Start at 5:00 and you've done 100 focused minutes by 6:55.\n\n"
                "Save this routine + more study tips 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#StudyTips", "#Pomodoro", "#StudyRoutine"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "पच्चीस मिनट पढ़ाई। पाँच मिनट ब्रेक।",
             "cap": "25 मिनट पढ़ाई। 5 मिनट ब्रेक।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "25 मिनट पढ़ाई। 5 मिनट ब्रेक।"}},
            {"say": "एक काम चुनो। पच्चीस मिनट सिर्फ़ उसी पर ध्यान। फिर पाँच मिनट का ब्रेक, फ़ोन से दूर। ऐसा चार बार करो।",
             "cap": "एक काम चुनो। 25 मिनट सिर्फ़ उसी पर ध्यान। फिर 5 मिनट का ब्रेक, फ़ोन से दूर। ऐसा 4 बार करो।",
             "card": {"type": "chain", "title": "एक फ़ोकस साइकिल",
                      "items": [["एक काम चुनो", "जैसे मैथ्स की एक्सरसाइज़"], ["25 मिनट फ़ोकस", "सिर्फ़ वही काम"],
                                ["5 मिनट ब्रेक", "स्ट्रेच, पानी, फ़ोन नहीं"], ["4 बार दोहराओ", "फिर एक लंबा ब्रेक"]]}},
            {"say": "शाम पाँच बजे शुरू करो। छह बजकर पचपन मिनट तक, सौ मिनट की असली पढ़ाई।",
             "cap": "शाम 5:00 बजे शुरू करो। 6:55 तक, 100 मिनट की असली पढ़ाई।",
             "card": {"type": "worked", "title": "एक शाम का प्लान",
                      "lines": [["5:00", "फ़ोकस 1 · ब्रेक 5:25 पर"], ["5:30", "फ़ोकस 2 · ब्रेक 5:55 पर"],
                                ["6:00", "फ़ोकस 3 · ब्रेक 6:25 पर"], ["6:30", "फ़ोकस 4 · 6:55 तक"],
                                ["कुल", "100 मिनट फ़ोकस → लंबा ब्रेक"]]}},
            {"say": "हर राउंड में एक ही काम, और फ़ोन दूर।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "एक काम। फ़ोन दूर। हर राउंड।"}},
            {"say": "ये रूटीन सेव कर लो, और स्टडी टिप्स सीबीएसई मॉक पर।",
             "cap": "ये रूटीन सेव करो — और स्टडी टिप्स CBSEMock पर",
             "card": {"type": "end", "cta": "अपना रूटीन सेव करो", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("घंटों बैठते हो, पर ध्यान कुछ ही मिनट टिकता है? ⏱️\n\n"
                    "25–5 साइकिल आज़माओ: 25 मिनट एक ही काम → 5 मिनट ब्रेक, फ़ोन से दूर → 4 बार → फिर लंबा ब्रेक।\n"
                    "📌 शाम 5:00 बजे शुरू करो, 6:55 तक 100 मिनट की फ़ोकस्ड पढ़ाई।\n\n"
                    "रूटीन सेव करो + और स्टडी टिप्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#StudyTips", "#CBSEHindi", "#StudyRoutine"],
    },
}
