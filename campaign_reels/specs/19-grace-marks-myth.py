# Campaign reel #19 — Board FAQ — grace marks: myth vs reality (no automatic bonus; plan to earn every mark).
# Sources: CBSE FAQ (cbse.gov.in/cbsenew/documents/FAQ_04022025_21022025.pdf, Q6: grace marks are a discretionary
# decision, "may be taken"); no specific moderation numbers stated, per the plan note.
REEL = {
    "n": 19,
    "id": "grace-marks-myth",
    "date": "2026-12-16",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Planning to pass on grace marks?",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "Planning to pass on grace marks?"}},
        {"say": "Myth: everyone gets free bonus marks. Reality: no automatic bonus. CBSE's own policy decides.",
         "cap": "Myth: free bonus marks for all. Reality: no automatic bonus. CBSE's policy decides.",
         "card": {"type": "compare", "wrong": ["Myth", "Everyone gets free bonus marks."],
                  "right": ["Reality", "No automatic bonus. CBSE's policy decides."]}},
        {"say": "So earn them. Show every step. Attempt every question. Practise past papers.",
         "card": {"type": "list", "title": "Earn it instead", "numbered": False,
                  "items": ["Show every step", "Attempt every question", "Practise past papers"]}},
        {"say": "Don't count on grace marks. Plan to earn every mark.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Don't count on grace. Earn every mark."}},
        {"say": "Practise free mock papers on CBSE Mock.",
         "cap": "Practise free mock papers on CBSEMock",
         "card": {"type": "end", "cta": "Practise to earn it", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Planning to pass on grace marks? 🤔\n\n"
                "Myth: everyone gets free bonus marks. Reality: there is no automatic bonus — results follow "
                "CBSE's evaluation and moderation policy.\n"
                "✍️ Show every step · Attempt every question · Practise past papers\n\n"
                "Free mock papers 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#GraceMarks", "#Class10", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "ग्रेस मार्क्स के भरोसे पास होने का प्लान है?",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "ग्रेस मार्क्स के भरोसे पास होना है?"}},
            {"say": "मिथ: सबको फ़्री बोनस नंबर मिलते हैं। सच: कोई ऑटोमैटिक बोनस नहीं। सीबीएसई की पॉलिसी तय करती है।",
             "cap": "मिथ: सबको फ़्री बोनस नंबर मिलते हैं। सच: कोई ऑटोमैटिक बोनस नहीं। CBSE की पॉलिसी तय करती है।",
             "card": {"type": "compare", "wrong": ["मिथ", "सबको फ़्री बोनस नंबर मिलते हैं।"],
                      "right": ["सच", "कोई ऑटोमैटिक बोनस नहीं। CBSE की पॉलिसी तय करती है।"]}},
            {"say": "तो नंबर ख़ुद कमाओ। हर स्टेप लिखो। हर सवाल अटेम्प्ट करो। पिछले पेपर्स हल करो।",
             "card": {"type": "list", "title": "नंबर ख़ुद कमाओ", "numbered": False,
                      "items": ["हर स्टेप लिखो", "हर सवाल अटेम्प्ट करो", "पिछले पेपर्स हल करो"]}},
            {"say": "ग्रेस मार्क्स के भरोसे मत रहो। हर नंबर ख़ुद कमाओ।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "ग्रेस के भरोसे नहीं। हर नंबर कमाओ।"}},
            {"say": "फ़्री मॉक पेपर्स से प्रैक्टिस करो, सीबीएसई मॉक पर।",
             "cap": "फ़्री मॉक पेपर्स से प्रैक्टिस करो — CBSEMock",
             "card": {"type": "end", "cta": "प्रैक्टिस करो, नंबर कमाओ", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("ग्रेस मार्क्स के भरोसे पास होने का प्लान है? 🤔\n\n"
                    "मिथ: सबको फ़्री बोनस नंबर मिलते हैं। सच: कोई ऑटोमैटिक बोनस नहीं — रिज़ल्ट CBSE की "
                    "इवैल्यूएशन और मॉडरेशन पॉलिसी से बनता है।\n"
                    "✍️ हर स्टेप लिखो · हर सवाल अटेम्प्ट करो · पिछले पेपर्स हल करो\n\n"
                    "फ़्री मॉक पेपर्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#GraceMarks", "#CBSEHindi", "#Class10"],
    },
}
