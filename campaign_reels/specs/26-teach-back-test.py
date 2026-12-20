# Campaign reel #26 — 90+ Score Hack — the teach-back test: explain a topic aloud without notes, as if to a
# younger student; the places you get stuck are what to revise. A study strategy only — no claims or numbers.
REEL = {
    "n": 26,
    "id": "teach-back-test",
    "date": "2026-12-25",
    "pillar": "90+ Score Hack",
    "voice": "af_heart", "speed": 1.12,
    "dest": "study-zone/",
    "beats": [
        {"say": "Can you teach it in thirty seconds?",
         "cap": "Can you teach it in 30 seconds?",
         "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "Can you teach it in 30 seconds?"}},
        {"say": "Close your notes. Explain it aloud to a younger student. Note where you get stuck.",
         "card": {"type": "chain", "title": "The teach-back test",
                  "items": [["Close notes", "Book shut, phone away"], ["Explain aloud", "As if to a younger student"],
                            ["Note the gaps", "Mark where you get stuck"]]}},
        {"say": "Can you give the definition, the formula with its unit, and one example?",
         "card": {"type": "list", "title": "Can you explain…", "numbered": False,
                  "items": ["The definition", "The formula + unit", "One example"]}},
        {"say": "Wherever you get stuck, that is exactly what to revise.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Where you get stuck = revise that."}},
        {"say": "Try it now, and find more study tips on CBSE Mock.",
         "cap": "Try it now and find more study tips on CBSEMock",
         "card": {"type": "end", "cta": "Try it now", "url": "cbsemock.org.in/study-zone"}},
    ],
    "caption": ("Can you teach today's topic in 30 seconds — without notes? 🗣️\n\n"
                "Explain it aloud as if to a younger student: the definition, the formula with its unit, one example. "
                "Wherever you get stuck is exactly what to revise.\n\n"
                "Try it now + more study tips 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#TeachBack", "#StudyTips", "#RevisionTips"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "क्या तुम ये टॉपिक तीस सेकंड में समझा सकते हो?",
             "cap": "क्या तुम ये टॉपिक 30 सेकंड में समझा सकते हो?",
             "card": {"type": "title", "kicker": "90+ SCORE HACK", "big": "30 सेकंड में समझा सकते हो?"}},
            {"say": "नोट्स बंद करो। ज़ोर से समझाओ, जैसे किसी छोटे स्टूडेंट को पढ़ा रहे हो। जहाँ अटको, वहाँ निशान लगाओ।",
             "card": {"type": "chain", "title": "टीच-बैक टेस्ट",
                      "items": [["नोट्स बंद", "किताब बंद, फ़ोन दूर"], ["ज़ोर से समझाओ", "जैसे छोटे स्टूडेंट को"],
                                ["गैप पकड़ो", "जहाँ अटको, निशान लगाओ"]]}},
            {"say": "क्या तुम डेफ़िनिशन, फ़ॉर्मूला और उसकी यूनिट, और एक उदाहरण बता सकते हो?",
             "card": {"type": "list", "title": "क्या तुम बता सकते हो…", "numbered": False,
                      "items": ["डेफ़िनिशन", "फ़ॉर्मूला + यूनिट", "एक उदाहरण"]}},
            {"say": "जहाँ भी अटकते हो, बस वही रिवाइज़ करना है।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "जहाँ अटके, वही रिवाइज़ करो।"}},
            {"say": "अभी ट्राई करो, और ज़्यादा स्टडी टिप्स सीबीएसई मॉक पर।",
             "cap": "अभी ट्राई करो — और स्टडी टिप्स CBSEMock पर",
             "card": {"type": "end", "cta": "अभी ट्राई करो", "url": "cbsemock.org.in/study-zone"}},
        ],
        "caption": ("आज का टॉपिक 30 सेकंड में, बिना नोट्स, समझा सकते हो? 🗣️\n\n"
                    "ज़ोर से समझाओ, जैसे किसी छोटे स्टूडेंट को: डेफ़िनिशन, फ़ॉर्मूला और यूनिट, एक उदाहरण। "
                    "जहाँ अटको, वही रिवाइज़ करना है।\n\n"
                    "अभी ट्राई करो + और स्टडी टिप्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#TeachBack", "#CBSEHindi", "#StudyTips"],
    },
}
