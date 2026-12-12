# Campaign reel #20 — Mistake Fix — Diagram questions: draw, label, title, then explain.
# Presented as an answer-writing strategy only. Guardrail (plan note): no fixed marks per diagram, no marks claims at all.
# Generic (no specific diagram) so it does not repeat reel #10 (ray-diagram arrows). Dest: Class 10 Science mock tests,
# shown as cbsemock.org.in with the page named in the CTA (as in reel #10).
REEL = {
    "n": 20,
    "id": "diagram-draw-label-explain",
    "date": "2026-12-17",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-10-science-mock-tests.html",
    "beats": [
        {"say": "Diagrams? Draw first, then explain.",
         "card": {"type": "title", "kicker": "MISTAKE FIX · SCIENCE 10", "big": "Diagrams: draw first, then explain."}},
        {"say": "Don't squeeze a rushed sketch in at the end. Draw it first, neatly, then write.",
         "card": {"type": "compare", "wrong": ["Sketch squeezed in last", "Long answer, then a tiny unlabelled sketch."],
                  "right": ["Diagram first", "Neat, labelled pencil diagram, then the explanation."]}},
        {"say": "Draw in pencil. Label with straight lines. Add a title. Then explain, using your labels.",
         "card": {"type": "chain", "title": "Diagram in 4 steps",
                  "items": [["Draw", "Neatly, in pencil"], ["Label", "Straight leader lines"],
                            ["Title", "Name the diagram"], ["Explain", "Refer to your labels"]]}},
        {"say": "Draw. Label. Title. Explain.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Draw. Label. Title. Explain."}},
        {"say": "Practise diagram questions in Class 10 Science mock tests on CBSE Mock.",
         "cap": "Practise diagram questions — Class 10 Science mock tests on CBSEMock",
         "card": {"type": "end", "cta": "Class 10 Science mock tests", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Diagram question? Draw first, then explain. ✏️\n\n"
                "Neat pencil diagram → labels with straight leader lines → a title → then the explanation, "
                "using your labels.\n\n"
                "Practise diagram questions in Class 10 Science mock tests 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#Diagrams", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "डायग्राम वाला सवाल? पहले बनाओ, फिर समझाओ।",
             "card": {"type": "title", "kicker": "मिस्टेक फ़िक्स · साइंस 10", "big": "पहले डायग्राम। फिर समझाओ।"}},
            {"say": "आख़िर में जल्दी-जल्दी छोटा-सा स्केच मत ठूँसो। पहले साफ़ डायग्राम बनाओ, फिर लिखो।",
             "card": {"type": "compare", "wrong": ["स्केच सबसे आख़िर में", "लंबा जवाब, फिर बिना लेबल का छोटा स्केच।"],
                      "right": ["पहले डायग्राम", "पेंसिल से साफ़, लेबल वाला डायग्राम, फिर समझाओ।"]}},
            {"say": "पेंसिल से बनाओ। सीधी लाइनों से लेबल करो। टाइटल लिखो। फिर अपने लेबल्स का नाम लेकर समझाओ।",
             "card": {"type": "chain", "title": "4 स्टेप में डायग्राम",
                      "items": [["बनाओ", "साफ़-साफ़, पेंसिल से"], ["लेबल करो", "सीधी लाइनों से"],
                                ["टाइटल", "डायग्राम का नाम लिखो"], ["समझाओ", "लेबल्स का नाम लेकर"]]}},
            {"say": "बनाओ। लेबल करो। टाइटल लिखो। समझाओ।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "बनाओ। लेबल। टाइटल। समझाओ।"}},
            {"say": "डायग्राम वाले सवालों की प्रैक्टिस करो, क्लास टेन साइंस मॉक टेस्ट में, सीबीएसई मॉक पर।",
             "cap": "डायग्राम वाले सवालों की प्रैक्टिस — क्लास 10 साइंस मॉक टेस्ट, CBSEMock",
             "card": {"type": "end", "cta": "क्लास 10 साइंस मॉक टेस्ट", "url": "cbsemock.org.in"}},
        ],
        "caption": ("डायग्राम वाला सवाल? पहले बनाओ, फिर समझाओ। ✏️\n\n"
                    "पेंसिल से साफ़ डायग्राम → सीधी लाइनों से लेबल → टाइटल → फिर लेबल्स का नाम लेकर समझाओ।\n\n"
                    "क्लास 10 साइंस मॉक टेस्ट में डायग्राम की प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class10Science", "#CBSEHindi", "#Class10"],
    },
}
