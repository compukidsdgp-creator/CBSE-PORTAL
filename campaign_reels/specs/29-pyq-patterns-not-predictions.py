# Campaign reel #29 — Board FAQ — previous-year papers: learn patterns, not predictions. Use PYQs to learn formats
# and question styles (sort by concept, solve without looking, note what each tested). A study strategy only — no
# exam-rule claims, no numbers, and nothing that implies any question will repeat (plan note).
REEL = {
    "n": 29,
    "id": "pyq-patterns-not-predictions",
    "date": "2026-12-30",
    "pillar": "Board FAQ",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Past papers won't predict your questions.",
         "card": {"type": "title", "kicker": "CBSE BOARD FAQ", "big": "PYQs won't predict your questions."}},
        {"say": "So don't hunt for repeats. Use past papers to learn the formats and the question styles.",
         "card": {"type": "compare", "wrong": ["Hunting repeats", "Searching for questions that may repeat."],
                  "right": ["Learning patterns", "Learn the formats and question styles."]}},
        {"say": "Sort the questions by concept. Solve them without looking. Then note what each one tested.",
         "card": {"type": "list", "title": "Use PYQs like this", "numbered": True,
                  "items": ["Sort by concept", "Solve without looking", "Note what each tested"]}},
        {"say": "Learn the pattern, not the paper.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Learn the pattern, not the paper."}},
        {"say": "Practise a full paper, free, on CBSE Mock.",
         "cap": "Practise a full paper free on CBSEMock",
         "card": {"type": "end", "cta": "Practise a paper", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Solving previous-year papers to “spot” this year's questions? 🤔\n\n"
                "PYQs can't tell you the exact questions — but they show you the formats and question styles.\n"
                "✍️ Sort by concept · Solve without looking · Note what each tested\n\n"
                "Practise a full paper free 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#PYQ", "#Class10", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "पिछले साल के पेपर से एग्ज़ाम के सवाल पता नहीं चलते।",
             "card": {"type": "title", "kicker": "CBSE बोर्ड FAQ", "big": "PYQs से एग्ज़ाम के सवाल पता नहीं चलते।"}},
            {"say": "तो रिपीट वाले सवाल मत ढूँढो। पुराने पेपर से फ़ॉर्मैट और सवालों का स्टाइल सीखो।",
             "card": {"type": "compare", "wrong": ["रिपीट ढूँढना", "ऐसे सवाल खोजना जो शायद दोबारा आएँ।"],
                      "right": ["पैटर्न समझना", "फ़ॉर्मैट और सवालों का स्टाइल सीखना।"]}},
            {"say": "सवालों को कॉन्सेप्ट के हिसाब से छाँटो। बिना देखे हल करो। फिर लिखो कि हर सवाल ने क्या टेस्ट किया।",
             "card": {"type": "list", "title": "PYQs ऐसे इस्तेमाल करो", "numbered": True,
                      "items": ["कॉन्सेप्ट के हिसाब से छाँटो", "बिना देखे हल करो", "लिखो: क्या टेस्ट हुआ"]}},
            {"say": "पेपर नहीं, पैटर्न सीखो।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "पेपर नहीं, पैटर्न सीखो।"}},
            {"say": "सीबीएसई मॉक पर फ़्री में पूरा पेपर प्रैक्टिस करो।",
             "cap": "CBSEMock पर फ़्री में पूरा पेपर प्रैक्टिस करो",
             "card": {"type": "end", "cta": "एक पेपर प्रैक्टिस करो", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("पिछले साल के पेपर से इस साल के सवाल “पकड़ने” की कोशिश? 🤔\n\n"
                    "PYQs से एग्ज़ाम के सवाल पता नहीं चलते — लेकिन फ़ॉर्मैट और सवालों का स्टाइल ज़रूर समझ आता है।\n"
                    "✍️ कॉन्सेप्ट से छाँटो · बिना देखे हल करो · लिखो क्या टेस्ट हुआ\n\n"
                    "फ़्री में पूरा पेपर प्रैक्टिस करो 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#PYQ", "#CBSEHindi", "#Class10"],
    },
}
