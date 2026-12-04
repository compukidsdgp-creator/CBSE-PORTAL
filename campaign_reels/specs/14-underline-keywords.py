# Campaign reel #14 — Mistake Fix — use the question's key terms and NCERT keywords; underline them neatly.
# Guardrail (plan note): never promise "more generous marking" — framed only as making each point easy to find.
# Source: CBSE marking schemes' general instructions — "The Marking scheme carries only suggested value points for the
# answers" (cbseacademic.nic.in); CBSE OSM FAQ (cbse.gov.in, FAQ-OSM_18052026.pdf, Q17): examiners evaluate "as per the
# steps given in the Marking Scheme". Class 12 scripts are scanned (OSM), so the tip says "same pen" — no pencil/colours.
# Example: Class 10 Science Ch. 5 Life Processes (photosynthesis) — in the 2026–27 syllabus.
# CTA: free-mock-papers/ has question papers only (no model answers), so the CTA says "practise", not "read model answers".
REEL = {
    "n": 14,
    "id": "underline-keywords",
    "date": "2026-12-09",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "free-mock-papers/",
    "beats": [
        {"say": "Make your answer easy to mark.",
         "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "Make your answer easy to mark."}},
        {"say": "Same idea. Only one uses the exact terms, so each key point is easy to spot.",
         "card": {"type": "compare", "wrong": ["Vague words", "Plants make food from sunlight."],
                  "right": ["Key terms used", "Photosynthesis: chlorophyll, light, CO₂ + water → glucose"]}},
        {"say": "Spot the key terms. Answer with them, plus NCERT keywords. Then underline them neatly.",
         "card": {"type": "chain", "title": "Do this every answer",
                  "items": [["Read the question", "spot its key terms"], ["Answer with them", "+ NCERT keywords"],
                            ["Underline neatly", "same pen, use a ruler"]]}},
        {"say": "Key terms only. Not whole lines.",
         "card": {"type": "recap", "kicker": "REMEMBER", "big": "Key terms only. Not whole lines."}},
        {"say": "Practise it on a free mock paper, on CBSE Mock.",
         "cap": "Practise it on a free mock paper — CBSEMock",
         "card": {"type": "end", "cta": "Practise on a free mock paper", "url": "cbsemock.org.in/free-mock-papers"}},
    ],
    "caption": ("Is your answer easy to mark? ✍️\n\n"
                "Use the key terms from the question and the NCERT keywords — then underline them neatly with the same pen. "
                "Key terms only, not whole lines.\n\n"
                "Practise on a free mock paper 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#ExamTips", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "अपना जवाब जाँचने में आसान बनाओ।",
             "card": {"type": "title", "kicker": "MISTAKE FIX", "big": "जवाब ऐसा लिखो, जो जाँचना आसान हो।"}},
            {"say": "बात एक ही है, पर एक जवाब में सही शब्द हैं, तो हर की-पॉइंट तुरंत दिखता है।",
             "card": {"type": "compare", "wrong": ["गोलमोल शब्द", "पौधे धूप से खाना बनाते हैं।"],
                      "right": ["सही की-टर्म्स", "प्रकाश संश्लेषण: क्लोरोफ़िल, प्रकाश, CO₂ + पानी → ग्लूकोज़"]}},
            {"say": "सवाल के की-वर्ड्स पहचानो। जवाब में वही और एनसीईआरटी के की-वर्ड्स लिखो। फिर उसी पेन से साफ़ अंडरलाइन करो।",
             "card": {"type": "chain", "title": "हर जवाब में ऐसे करो",
                      "items": [["सवाल पढ़ो", "उसके की-वर्ड्स पहचानो"], ["वही शब्द लिखो", "+ NCERT के की-वर्ड्स"],
                                ["साफ़ अंडरलाइन", "उसी पेन से, स्केल से"]]}},
            {"say": "सिर्फ़ की-वर्ड्स। पूरी लाइनें नहीं।",
             "card": {"type": "recap", "kicker": "याद रखो", "big": "सिर्फ़ की-वर्ड्स। पूरी लाइन नहीं।"}},
            {"say": "फ़्री मॉक पेपर पर प्रैक्टिस करो, सीबीएसई मॉक पर।",
             "cap": "फ़्री मॉक पेपर पर प्रैक्टिस करो — CBSEMock",
             "card": {"type": "end", "cta": "फ़्री मॉक पेपर से प्रैक्टिस", "url": "cbsemock.org.in/free-mock-papers"}},
        ],
        "caption": ("क्या आपका जवाब जाँचने में आसान है? ✍️\n\n"
                    "सवाल के की-वर्ड्स और NCERT के की-वर्ड्स जवाब में लिखो — फिर उसी पेन से साफ़ अंडरलाइन करो। "
                    "सिर्फ़ की-वर्ड्स, पूरी लाइनें नहीं।\n\n"
                    "फ़्री मॉक पेपर से प्रैक्टिस 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#AnswerWriting", "#CBSEHindi", "#Class10"],
    },
}
