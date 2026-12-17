# Campaign reel #22 — 90+ Score Hack — spaced revision: same day, next day, after 3 days, after 7 days.
# The worked example counts every gap from the day the chapter was studied (checked with Python datetime):
# Monday + 0 = Monday, + 1 = Tuesday, + 3 = Thursday, + 7 = next Monday.
REEL = {
    "n": 22,
    "id": "spaced-revision-4-touches",
    "date": "2026-12-21",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "One revision is not enough.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "One revision is not enough."}},
        {"say": "Revise the same day. The next day. After three days. And after seven days.",
         "cap": "Revise the same day. The next day. After 3 days. And after 7 days.",
         "card": {"type": "chain", "title": "One chapter, 4 touches",
                  "items": [["Same day", "Recall the main ideas"], ["Next day", "Recall before you look"],
                            ["After 3 days", "Fix what you forgot"], ["After 7 days", "One final check"]]}},
        {"say": "Studied it on Monday? Revise Monday, Tuesday, Thursday, and next Monday.",
         "card": {"type": "worked", "title": "Studied on Monday?",
                  "lines": [["1", "Monday"], ["2", "Tuesday"], ["3", "Thursday"], ["4", "Next Monday"]]}},
        {"say": "Each time, solve one question without your notes.",
         "card": {"type": "recap", "kicker": "EVERY TOUCH", "big": "Solve one question. No notes."}},
        {"say": "Save this sequence, and find more study tips on CBSE Mock.",
         "cap": "Save this sequence and find more study tips on CBSEMock",
         "card": {"type": "end", "cta": "Save the sequence", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Revised a chapter once and forgot it a week later? 🧠\n\n"
                "Touch it 4 times: same day → next day → after 3 days → after 7 days. Solve one question each time, without notes.\n"
                "📌 Studied on Monday? Revise Monday, Tuesday, Thursday and next Monday.\n\n"
                "Save the sequence + more study tips 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#SpacedRevision", "#StudyTips", "#RevisionTips"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "सिर्फ़ एक बार रिवीज़न काफ़ी नहीं है।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "एक बार रिवीज़न काफ़ी नहीं है।"}},
            {"say": "उसी दिन रिवाइज़ करो। फिर अगले दिन। फिर तीन दिन बाद। और फिर सात दिन बाद।",
             "cap": "उसी दिन रिवाइज़ करो। फिर अगले दिन। फिर 3 दिन बाद। और फिर 7 दिन बाद।",
             "card": {"type": "chain", "title": "एक चैप्टर, 4 रिवीज़न",
                      "items": [["उसी दिन", "मेन बातें याद करो"], ["अगले दिन", "देखने से पहले याद करो"],
                                ["3 दिन बाद", "जो भूले, उसे ठीक करो"], ["7 दिन बाद", "एक आख़िरी चेक"]]}},
            {"say": "सोमवार को पढ़ा? तो रिवीज़न सोमवार, मंगलवार, गुरुवार, और अगले सोमवार।",
             "card": {"type": "worked", "title": "सोमवार को पढ़ा?",
                      "lines": [["1", "सोमवार"], ["2", "मंगलवार"], ["3", "गुरुवार"], ["4", "अगला सोमवार"]]}},
            {"say": "हर बार एक सवाल हल करो, बिना नोट्स देखे।",
             "card": {"type": "recap", "kicker": "हर बार", "big": "एक सवाल हल करो। बिना नोट्स।"}},
            {"say": "ये सीक्वेंस सेव कर लो, और स्टडी टिप्स सीबीएसई मॉक पर।",
             "cap": "ये सीक्वेंस सेव करो — और स्टडी टिप्स CBSEMock पर",
             "card": {"type": "end", "cta": "ये सीक्वेंस सेव करो", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("चैप्टर एक बार रिवाइज़ किया और हफ़्ते भर में भूल गए? 🧠\n\n"
                    "4 बार दोहराओ: उसी दिन → अगले दिन → 3 दिन बाद → 7 दिन बाद। हर बार एक सवाल, बिना नोट्स देखे।\n"
                    "📌 सोमवार को पढ़ा? रिवीज़न सोमवार, मंगलवार, गुरुवार और अगले सोमवार।\n\n"
                    "सीक्वेंस सेव करो + और स्टडी टिप्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#SpacedRevision", "#CBSEHindi", "#StudyTips"],
    },
}
