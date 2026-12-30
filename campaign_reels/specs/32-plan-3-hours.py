# Campaign reel #32 — Board FAQ — how to plan 3 hours: ONE sample plan, explicitly not an official rule.
# Source: CBSE date sheet notice for Board Examinations 2027 (CBSE/Date Sheet/X-XII/2026-27, 06.11.2026; reported by
#  AIR, newsonair.gov.in, 06/07.11.2026): papers start at 10:30 AM; most run 10:30 AM–1:30 PM (3 hours), some
#  (e.g. painting, dance, some vocational subjects) 10:30 AM–12:30 PM. So the reel says "papers differ" and gives no
#  per-section minutes except the plan's "last 10–15 minutes to check". Reading time is only named, not timed (reel #34
#  covers it).
REEL = {
    "n": 32,
    "id": "plan-3-hours",
    "date": "2027-01-04",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Three hours. How should you split them?",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "3 hours. How should you split them?"}},
        {"say": "One sample plan. Reading time: choose your OR options. MCQs first, at a steady pace. "
                "Then short answers, then long. Keep the last ten to fifteen minutes to check.",
         "cap": "One sample plan: reading time → MCQs → short → long → last 10–15 min to check.",
         "card": {"type": "chain", "title": "One sample plan",
                  "items": [["Reading time", "Choose OR options, plan"], ["MCQs first", "Steady pace"],
                            ["Short, then long", "Section by section"], ["Last 10–15 min", "Check and fill gaps"]]}},
        {"say": "It's not an official rule. Papers differ by subject, so find your own split.",
         "card": {"type": "compare", "wrong": ["Not a rule", "One split fits every paper."],
                  "right": ["Your own split", "Papers differ. Test yours in a mock."]}},
        {"say": "Plan it, then test it.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Plan it. Test it."}},
        {"say": "Try a full timed mock, free, on CBSE Mock.",
         "cap": "Try a full timed mock free on CBSEMock",
         "card": {"type": "end", "cta": "Try a full timed mock", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("3 hours in the board exam — how should you split them? ⏱️\n\n"
                "One sample plan: reading time to choose OR options → MCQs at a steady pace → short answers → "
                "long answers → last 10–15 minutes to check.\n"
                "It's not an official rule — papers differ by subject, so test your own split.\n\n"
                "Try a full timed mock 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#TimeManagement", "#ExamTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "तीन घंटे। इन्हें कैसे बाँटोगे?",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "3 घंटे। कैसे बाँटोगे?"}},
            {"say": "एक सैंपल प्लान। रीडिंग टाइम में ऑर ऑप्शन चुनो। पहले एम सी क्यू, एक जैसी रफ़्तार से। "
                    "फिर छोटे जवाब, फिर लंबे। आख़िरी दस से पंद्रह मिनट चेक करने के लिए रखो।",
             "cap": "एक सैंपल प्लान: रीडिंग टाइम → MCQ → छोटे जवाब → लंबे जवाब → आख़िरी 10–15 मिनट चेकिंग",
             "card": {"type": "chain", "title": "एक सैंपल प्लान",
                      "items": [["रीडिंग टाइम", "OR ऑप्शन चुनो, प्लान करो"], ["पहले MCQ", "एक जैसी रफ़्तार"],
                                ["छोटे, फिर लंबे", "सेक्शन दर सेक्शन"], ["आख़िरी 10–15 मिनट", "चेक करो, कमी भरो"]]}},
            {"say": "ये कोई ऑफ़िशियल नियम नहीं है। हर विषय का पेपर अलग होता है, तो अपना बँटवारा ख़ुद तय करो।",
             "card": {"type": "compare", "wrong": ["नियम नहीं", "एक ही बँटवारा हर पेपर पर चले।"],
                      "right": ["अपना बँटवारा", "पेपर अलग होते हैं। मॉक में आज़माओ।"]}},
            {"say": "प्लान बनाओ, फिर आज़माओ।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "प्लान बनाओ। फिर आज़माओ।"}},
            {"say": "सीबीएसई मॉक पर फ़ुल टाइम्ड मॉक दो, बिल्कुल फ़्री।",
             "cap": "CBSEMock पर फ़ुल टाइम्ड मॉक दो — फ़्री",
             "card": {"type": "end", "cta": "फ़ुल टाइम्ड मॉक दो", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("बोर्ड एग्ज़ाम के 3 घंटे — कैसे बाँटोगे? ⏱️\n\n"
                    "एक सैंपल प्लान: रीडिंग टाइम में OR ऑप्शन चुनो → MCQ एक जैसी रफ़्तार से → छोटे जवाब → "
                    "लंबे जवाब → आख़िरी 10–15 मिनट चेकिंग।\n"
                    "ये ऑफ़िशियल नियम नहीं है — हर विषय का पेपर अलग होता है, अपना बँटवारा मॉक में आज़माओ।\n\n"
                    "फ़ुल टाइम्ड मॉक 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#TimeManagement", "#CBSEHindi", "#Class10"],
    },
}
