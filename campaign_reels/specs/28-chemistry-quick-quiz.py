# Campaign reel #28 — Beat the Timer — Chemistry quick quiz, Class 12 (2026–27 syllabus).
# Syllabus check (cbseacademic.nic.in Chemistry_SecP2_2026-27.pdf, Class XII, theory 70 marks):
#  Q1 Unit 1 Solutions: "Colligative Properties and Determination of Molar Mass". NCERT: the four colligative
#     properties are relative lowering of vapour pressure, elevation of boiling point, depression of freezing point
#     and osmotic pressure; viscosity, density and surface tension are not colligative. Exactly one option fits.
#  Q2 Unit 2 Electrochemistry: "Electrochemical Cells, Galvanic Cells". In a galvanic cell oxidation occurs at the
#     anode, reduction at the cathode; the salt bridge and voltmeter are not electrodes. Exactly one option fits.
#  Q3 Unit 3 Chemical Kinetics: "integrated rate equations" (NCERT 3.3: first-order half-life t½ = 0.693/k).
#     Python: 0.693 / 0.0693 = 10.0 s (ln 2 / 0.0693 = 10.002 s); the other options are 10×, 1/10 and 1/100 of it.
#  Avoided the formative-only Class XII topics (Surface Chemistry, Isolation of Elements, Polymers, Everyday Life).
REEL = {
    "n": 28,
    "id": "chemistry-quick-quiz",
    "date": "2026-12-29",
    "pillar": "Beat the Timer",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-12-chemistry-mock-papers.html",
    "beats": [
        {"say": "Three seconds per question. Ready?",
         "card": {"type": "title", "kicker": "BEAT THE TIMER · CHEMISTRY 12", "big": "3 seconds per question. Ready?"}},
        {"say": "One. Which of these is a colligative property?",
         "cap": "1. Which of these is a colligative property?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q1. Which of these is a colligative property?",
                  "opts": ["Viscosity", "Osmotic pressure", "Density", "Surface tension"], "ans": 1}},
        {"say": "Two. In a galvanic cell, oxidation happens at the?",
         "cap": "2. In a galvanic cell, oxidation happens at the…",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q2. In a galvanic cell, oxidation takes place at the…",
                  "opts": ["Cathode", "Salt bridge", "Anode", "Voltmeter"], "ans": 2}},
        {"say": "Three. First order, k is point zero six nine three. Half-life?",
         "cap": "3. First order, k = 0.0693 s⁻¹. Half-life?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q3. First-order reaction, k\u00a0=\u00a00.0693\u00a0s⁻¹. Its half-life t½?",
                  "opts": ["10 s", "100 s", "1 s", "0.1 s"], "ans": 0}},
        {"say": "Particle count. The anode. And point six nine three by k.",
         "cap": "Particle count. The anode. And 0.693 ÷ k.",
         "card": {"type": "worked", "title": "Why?",
                  "lines": [["Q1 · B", "Depends on particle count"], ["Q2 · C", "Oxidation at the anode"],
                            ["Q3 · A", "t½ = 0.693/k = 10 s"], ["", "Got 3/3?"]]}},
        {"say": "Comment your score!",
         "cap": "Comment your score /3!",
         "card": {"type": "end", "cta": "Comment your score /3", "url": "cbsemock.org.in"}},
    ],
    "caption": ("3 seconds per question — ready? ⏱️ Class 12 Chemistry\n\n"
                "Q1. Which is a colligative property? Q2. Oxidation happens at which electrode? "
                "Q3. First order, k = 0.0693 s⁻¹ → half-life?\n"
                "Answers in the reel ✅ Comment your score /3 👇\n\n"
                "Class 12 Chemistry mock papers 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Chemistry", "#QuickQuiz", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "हर सवाल के लिए तीन सेकंड। तैयार हो?",
             "card": {"type": "title", "kicker": "BEAT THE TIMER · केमिस्ट्री 12", "big": "हर सवाल के 3 सेकंड। तैयार?"}},
            {"say": "पहला। इनमें से कौन-सा कोलिगेटिव गुण है?",
             "cap": "1. इनमें से कौन-सा कोलिगेटिव गुण है?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q1. इनमें से कौन-सा कोलिगेटिव (अणुसंख्य) गुण है?",
                      "opts": ["विस्कॉसिटी (श्यानता)", "ऑस्मोटिक प्रेशर", "डेंसिटी (घनत्व)", "सरफ़ेस टेंशन"], "ans": 1}},
            {"say": "दूसरा। गैल्वेनिक सेल में ऑक्सीकरण कहाँ होता है?",
             "cap": "2. गैल्वेनिक सेल में ऑक्सीकरण कहाँ होता है?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q2. गैल्वेनिक सेल में ऑक्सीकरण (oxidation) कहाँ होता है?",
                      "opts": ["कैथोड", "सॉल्ट ब्रिज", "ऐनोड", "वोल्टमीटर"], "ans": 2}},
            {"say": "तीसरा। फ़र्स्ट ऑर्डर, के है पॉइंट ज़ीरो सिक्स नाइन थ्री। हाफ़-लाइफ़?",
             "cap": "3. फ़र्स्ट ऑर्डर, k = 0.0693 s⁻¹. हाफ़-लाइफ़?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q3. फ़र्स्ट ऑर्डर रिएक्शन, k\u00a0=\u00a00.0693\u00a0s⁻¹. हाफ़-लाइफ़ t½?",
                      "opts": ["10 s", "100 s", "1 s", "0.1 s"], "ans": 0}},
            {"say": "कणों की संख्या। ऐनोड। और पॉइंट सिक्स नाइन थ्री बटा के।",
             "cap": "कणों की संख्या। ऐनोड। और 0.693 ÷ k.",
             "card": {"type": "worked", "title": "क्यों?",
                      "lines": [["Q1 · B", "कणों की संख्या पर निर्भर"], ["Q2 · C", "ऑक्सीकरण ऐनोड पर"],
                                ["Q3 · A", "t½ = 0.693/k = 10 s"], ["", "3/3 मिले?"]]}},
            {"say": "अपना स्कोर कमेंट करो!",
             "cap": "अपना स्कोर /3 कमेंट करो!",
             "card": {"type": "end", "cta": "अपना स्कोर /3 कमेंट करो", "url": "cbsemock.org.in"}},
        ],
        "caption": ("हर सवाल के 3 सेकंड — तैयार? ⏱️ क्लास 12 केमिस्ट्री\n\n"
                    "Q1. कौन-सा कोलिगेटिव गुण है? Q2. ऑक्सीकरण किस इलेक्ट्रोड पर होता है? "
                    "Q3. फ़र्स्ट ऑर्डर, k = 0.0693 s⁻¹ → हाफ़-लाइफ़?\n"
                    "जवाब रील में ✅ अपना स्कोर /3 कमेंट करो 👇\n\n"
                    "क्लास 12 केमिस्ट्री मॉक पेपर 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Chemistry", "#CBSEHindi", "#QuickQuiz"],
    },
}
