# Campaign reel #17 — 90+ Score Hack — turn every heading into a question (heading → question → answer from memory → check).
REEL = {
    "n": 17,
    "id": "headings-into-questions",
    "date": "2026-12-14",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "Turn every heading into a question.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "Turn every heading into a question."}},
        {"say": "Read a heading. Make it a question. Answer from memory. Then check the book.",
         "card": {"type": "chain", "title": "Heading to answer",
                  "items": [["Heading", "Spot it in the chapter"], ["Question", "Rewrite it as a question"],
                            ["Answer", "From memory, book closed"], ["Check", "Open the book, fix gaps"]]}},
        {"say": "So, Ohm's law becomes: what does Ohm's law state? Answer before you look.",
         "cap": "So, “Ohm's law” becomes: What does Ohm's law state? Answer before you look.",
         "card": {"type": "worked", "title": "Class 10 Science example",
                  "lines": [["Heading", "Ohm's law"], ["Question", "What does Ohm's law state?"],
                            ["Answer", "V ∝ I, temp. constant"]]}},
        {"say": "Can't answer a question? That's the exact part to revise.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Can't answer it? Revise that part."}},
        {"say": "Try one chapter today, with study tips on CBSE Mock.",
         "cap": "Try one chapter today, with study tips on CBSEMock",
         "card": {"type": "end", "cta": "Try one chapter today", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Reading headings and moving on? 📖\n\n"
                "Turn every heading into a question: Heading → Question → Answer from memory → Check the book.\n"
                "❓ Can't answer it? That's exactly the part to revise.\n\n"
                "More study tips 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#StudyTips", "#ActiveRecall", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "हर हेडिंग को एक सवाल बना दो।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "हर हेडिंग को सवाल बनाओ।"}},
            {"say": "हेडिंग पढ़ो। उसे सवाल बनाओ। किताब बंद करके याद से जवाब दो। फिर किताब से चेक करो।",
             "card": {"type": "chain", "title": "हेडिंग से जवाब तक",
                      "items": [["हेडिंग", "चैप्टर में ढूँढो"], ["सवाल", "हेडिंग को सवाल बनाओ"],
                                ["जवाब", "किताब बंद, याद से"], ["चेक", "किताब खोलो, कमी सुधारो"]]}},
            {"say": "जैसे, ओम का नियम बन जाएगा: ओम का नियम क्या कहता है? देखने से पहले जवाब दो।",
             "cap": "जैसे, “ओम का नियम” बनेगा: ओम का नियम क्या कहता है? देखने से पहले जवाब दो।",
             "card": {"type": "worked", "title": "क्लास 10 साइंस का उदाहरण",
                      "lines": [["हेडिंग", "ओम का नियम"], ["सवाल", "ओम का नियम क्या कहता है?"],
                                ["जवाब", "V ∝ I, तापमान स्थिर"]]}},
            {"say": "जिस सवाल का जवाब नहीं आया, बस वही हिस्सा दोबारा पढ़ो।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "जवाब नहीं आया? वही हिस्सा रिवाइज़ करो।"}},
            {"say": "आज ही एक चैप्टर पर आज़माओ, और स्टडी टिप्स सीबीएसई मॉक पर।",
             "cap": "आज ही एक चैप्टर पर आज़माओ — और स्टडी टिप्स CBSEMock पर",
             "card": {"type": "end", "cta": "आज एक चैप्टर पर आज़माओ", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("हेडिंग पढ़कर आगे बढ़ जाते हो? 📖\n\n"
                    "हर हेडिंग को सवाल बनाओ: हेडिंग → सवाल → याद से जवाब → किताब से चेक।\n"
                    "❓ जवाब नहीं आया? बस वही हिस्सा रिवाइज़ करो।\n\n"
                    "और स्टडी टिप्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#StudyTips", "#CBSEHindi", "#Class10"],
    },
}
