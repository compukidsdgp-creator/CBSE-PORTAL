# Campaign reel #16 — Mistake Fix — presentation that is easy to mark: headings, points, spacing, labelled diagram,
# boxed final answer, shown side by side against a wall of text.
# Guardrail (plan note): no "extra marks" numbers — framed only as making every point easy to find, never as a reward.
# Source: CBSE marking schemes' general instructions — "The Marking scheme carries only suggested value points for the
# answers" (cbseacademic.nic.in); CBSE OSM FAQ (cbse.gov.in, FAQ-OSM_18052026.pdf, Q17): examiners evaluate "as per the
# steps given in the Marking Scheme". No claim about how examiners reward layout.
# CTA: free-mock-papers/ has question papers only (no model answers), so the CTA says "practise", not "see model answers".
REEL = {
    "n": 16,
    "id": "easy-to-mark-presentation",
    "date": "2026-12-11",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Same answer. Which one is easier to mark?",
         "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "Same answer. Which is easier to mark?"}},
        {"say": "One is a wall of text. The other shows each point at a glance.",
         "card": {"type": "compare", "wrong": ["Wall of text", "One long paragraph, no gaps, key points buried."],
                  "right": ["Easy to mark", "Heading, short points, labelled diagram, boxed answer."]}},
        {"say": "A heading. Short, spaced points. A labelled diagram. Box the final answer.",
         "card": {"type": "list", "title": "Lay out every answer", "numbered": False,
                  "items": ["A clear heading", "Short, spaced points", "A labelled diagram", "Box the final answer"]}},
        {"say": "Make every point easy to find.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Make every point easy to find."}},
        {"say": "Practise neat answers on a free mock paper, on CBSE Mock.",
         "cap": "Practise neat answers on a free mock paper — CBSEMock",
         "card": {"type": "end", "cta": "Practise neat answers", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Same answer — which one is easier to mark? 👀\n\n"
                "Swap the wall of text for a heading, short spaced points, a labelled diagram and a boxed final answer. "
                "Make every point easy to find.\n\n"
                "Practise neat answers on a free mock paper 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#ExamTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "जवाब एक ही है। बताओ, कौन-सा जाँचना आसान है?",
             "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "जवाब एक। कौन-सा जाँचना आसान?"}},
            {"say": "एक में सब कुछ ठुँसा है। दूसरे में हर पॉइंट एक नज़र में दिखता है।",
             "card": {"type": "compare", "wrong": ["लंबा पैराग्राफ़", "कोई गैप नहीं, ज़रूरी पॉइंट्स अंदर दबे हुए।"],
                      "right": ["जाँचना आसान", "हेडिंग, छोटे पॉइंट्स, लेबल वाला डायग्राम, बॉक्स में जवाब।"]}},
            {"say": "हेडिंग लगाओ। छोटे पॉइंट्स, बीच में जगह। लेबल वाला डायग्राम। और फ़ाइनल आंसर बॉक्स में।",
             "card": {"type": "list", "title": "हर जवाब ऐसे सजाओ", "numbered": False,
                      "items": ["साफ़ हेडिंग", "छोटे, अलग-अलग पॉइंट्स", "लेबल वाला डायग्राम", "फ़ाइनल आंसर बॉक्स में"]}},
            {"say": "हर पॉइंट ऐसा लिखो कि आसानी से दिख जाए।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "हर पॉइंट आसानी से दिखे।"}},
            {"say": "साफ़ जवाबों की प्रैक्टिस करो, फ़्री, सीबीएसई मॉक पर।",
             "cap": "फ़्री मॉक पेपर पर साफ़ जवाबों की प्रैक्टिस — CBSEMock",
             "card": {"type": "end", "cta": "साफ़ जवाबों की प्रैक्टिस", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("जवाब एक ही — कौन-सा जाँचना आसान? 👀\n\n"
                    "लंबे पैराग्राफ़ की जगह हेडिंग, छोटे पॉइंट्स, लेबल वाला डायग्राम और बॉक्स में फ़ाइनल आंसर लिखो। "
                    "हर पॉइंट आसानी से दिखे।\n\n"
                    "फ़्री मॉक पेपर पर प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#CBSEHindi", "#Class10"],
    },
}
