# Campaign reel #30 — Mistake Fix — writing too much for 2 marks: a rambling 2-mark answer vs two precise points
# with the key terms. A study strategy only — no claim about how many marks a long answer loses, no "+N marks".
# Example: Class 10 Science Ch. 1 (Chemical Reactions and Equations), NCERT in-text question "Why should a magnesium
# ribbon be cleaned before burning in air?" — Mg is coated with a layer of magnesium oxide; cleaning removes it so the
# ribbon burns readily. (Avoided the "red Sun at sunrise" example: the 2026–27 Class 10 Science syllabus excludes it.)
REEL = {
    "n": 30,
    "id": "too-much-for-2-marks",
    "date": "2026-12-31",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Long answers can hide the point.",
         "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "Long answers can hide the point."}},
        {"say": "Two marks: why clean a magnesium ribbon before burning it? Don't ramble. Give two precise points.",
         "card": {"type": "compare", "wrong": ["Rambling", "Magnesium is a shiny metal, it reacts, it burns…"],
                  "right": ["Two precise points", "Removes the MgO layer, so the ribbon burns easily."]}},
        {"say": "Read the marks first. Plan your key points. Use the key terms. Then stop, and move on.",
         "card": {"type": "list", "title": "Before you write", "numbered": True,
                  "items": ["Read the marks first", "Plan your key points", "Use the key terms", "Stop and move on"]}},
        {"say": "Precise beats long.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Precise beats long."}},
        {"say": "Practise short answers on a free mock paper, on CBSE Mock.",
         "cap": "Practise short answers on a free mock paper — CBSEMock",
         "card": {"type": "end", "cta": "Practise short answers", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Writing half a page for a 2-mark question? ✍️\n\n"
                "Long answers can hide the point. Read the marks, plan your key points, use the key terms — then stop.\n"
                "Precise beats long.\n\n"
                "Practise short answers on a free mock paper 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#Class10", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "लंबे जवाब में असली बात छिप जाती है।",
             "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "लंबे जवाब में बात छिप जाती है।"}},
            {"say": "दो नंबर का सवाल: मैग्नीशियम रिबन को जलाने से पहले साफ़ क्यों करते हैं? घुमा-फिराकर मत लिखो, दो सटीक पॉइंट्स लिखो।",
             "cap": "2 नंबर: मैग्नीशियम रिबन जलाने से पहले साफ़ क्यों? घुमा-फिराकर नहीं, दो सटीक पॉइंट्स लिखो",
             "card": {"type": "compare", "wrong": ["घुमा-फिराकर", "मैग्नीशियम चमकीली धातु है, रिएक्ट करती है, जलती है…"],
                      "right": ["दो सटीक पॉइंट्स", "MgO की परत हटती है, इसलिए रिबन आसानी से जलता है।"]}},
            {"say": "पहले नंबर देखो। ज़रूरी पॉइंट्स सोचो। सही की-वर्ड्स लिखो। फिर रुको, और आगे बढ़ो।",
             "card": {"type": "list", "title": "लिखने से पहले", "numbered": True,
                      "items": ["पहले नंबर देखो", "ज़रूरी पॉइंट्स सोचो", "सही की-वर्ड्स लिखो", "रुको, आगे बढ़ो"]}},
            {"say": "लंबा नहीं, सटीक लिखो।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "लंबा नहीं, सटीक लिखो।"}},
            {"say": "सीबीएसई मॉक पर फ़्री मॉक पेपर से छोटे जवाबों की प्रैक्टिस करो।",
             "cap": "CBSEMock पर फ़्री मॉक पेपर से छोटे जवाबों की प्रैक्टिस करो",
             "card": {"type": "end", "cta": "छोटे जवाबों की प्रैक्टिस", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("2 नंबर के सवाल के लिए आधा पेज लिख देते हो? ✍️\n\n"
                    "लंबे जवाब में असली बात छिप जाती है। नंबर देखो, ज़रूरी पॉइंट्स सोचो, सही की-वर्ड्स लिखो — फिर रुक जाओ।\n"
                    "लंबा नहीं, सटीक लिखो।\n\n"
                    "फ़्री मॉक पेपर पर छोटे जवाबों की प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#CBSEHindi", "#Class10"],
    },
}
