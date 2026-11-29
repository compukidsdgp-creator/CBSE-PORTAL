# Campaign reel #11 — 90+ Score Hack — revise each chapter in 3 passes (concepts → questions → only your mistakes).
REEL = {
    "n": 11,
    "id": "three-pass-revision",
    "date": "2026-12-04",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "Revise every chapter in three passes.",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "Revise every chapter in 3 passes."}},
        {"say": "Re-reading feels like work, but hides your gaps. Passes with a purpose show them.",
         "card": {"type": "compare", "wrong": ["Re-read and re-read", "Feels familiar. Gaps stay hidden."],
                  "right": ["3 passes, 3 jobs", "Each pass has one clear job."]}},
        {"say": "Pass one, concepts. Pass two, questions. Pass three, only your mistakes.",
         "card": {"type": "chain", "title": "One chapter, three passes",
                  "items": [["Pass 1: Concepts", "Understand the ideas"], ["Pass 2: Questions", "Solve without notes"],
                            ["Pass 3: Mistakes", "Redo only what went wrong"]]}},
        {"say": "The third pass is the shortest, because you only revisit what went wrong.",
         "card": {"type": "recap", "kicker": "WHY IT WORKS", "big": "Pass 3 targets only your weak spots."}},
        {"say": "Try it on your next chapter, with chapter practice on CBSE Mock.",
         "cap": "Try it on your next chapter with chapter practice on CBSEMock",
         "card": {"type": "end", "cta": "Try it on your next chapter", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Reading the same chapter again and again? 🔁\n\n"
                "Revise in 3 passes: concepts → questions → only your mistakes.\n"
                "🎯 The last pass is short because it targets only your weak spots.\n\n"
                "Chapter-wise practice 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#RevisionTips", "#StudyTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "हर चैप्टर का रिवीज़न, तीन राउंड में करो।",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "हर चैप्टर 3 राउंड में रिवाइज़ करो।"}},
            {"say": "बार-बार पढ़ने से कमज़ोरी छिपी रहती है। हर राउंड का एक काम हो, तो वो दिखती है।",
             "cap": "बार-बार पढ़ने से कमज़ोरी छिपी रहती है। हर राउंड का एक काम हो, तो वो दिखती है",
             "card": {"type": "compare", "wrong": ["बार-बार वही पढ़ना", "सब जाना-पहचाना लगता है। कमज़ोरी छिपी रहती है।"],
                      "right": ["3 राउंड, 3 काम", "हर राउंड का एक साफ़ काम।"]}},
            {"say": "पहला राउंड, कॉन्सेप्ट। दूसरा, सवाल। तीसरा, सिर्फ़ अपनी गलतियाँ।",
             "card": {"type": "chain", "title": "एक चैप्टर, तीन राउंड",
                      "items": [["राउंड 1: कॉन्सेप्ट", "आइडिया समझो"], ["राउंड 2: सवाल", "बिना नोट्स के हल करो"],
                                ["राउंड 3: गलतियाँ", "सिर्फ़ गलत सवाल सुधारो"]]}},
            {"say": "तीसरा राउंड सबसे छोटा होता है, क्योंकि उसमें सिर्फ़ वही दोहराते हो जो गलत हुआ।",
             "card": {"type": "recap", "kicker": "ये क्यों काम करता है", "big": "राउंड 3 सिर्फ़ कमज़ोर हिस्सों पर।"}},
            {"say": "अगले चैप्टर पर आज़माओ, सीबीएसई मॉक की चैप्टर प्रैक्टिस के साथ।",
             "cap": "अगले चैप्टर पर आज़माओ — CBSEMock की चैप्टर प्रैक्टिस के साथ",
             "card": {"type": "end", "cta": "अगले चैप्टर पर आज़माओ", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("एक ही चैप्टर बार-बार पढ़ रहे हो? 🔁\n\n"
                    "3 राउंड में रिवाइज़ करो: कॉन्सेप्ट → सवाल → सिर्फ़ अपनी गलतियाँ।\n"
                    "🎯 आख़िरी राउंड छोटा होता है, क्योंकि वो सिर्फ़ कमज़ोर हिस्सों पर होता है।\n\n"
                    "चैप्टर-वाइज़ प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#RevisionTips", "#CBSEHindi", "#Class10"],
    },
}
