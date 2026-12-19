# Campaign reel #25 — Mistake Fix — Estimate before calculating (Class 12 Physics numericals).
# Syllabus check: CBSE Class 12 Physics 2026–27, Ch-2 Electrostatic Potential and Capacitance — "Parallel plate capacitor"
#  (adda247 2026–27 syllabus page, published 28 Oct 2026; same chapter as Physics_SecP2_2026-27.pdf used for reel #23).
# Worked example computed in Python: C = ε0·A/d, ε0 = 8.85e-12 F/m, A = 0.02 m², d = 2 mm = 2e-3 m
#  A/d = 10 → estimate 1e-11 × 10 = 1e-10 F; exact C = 8.85e-11 F (≈ 88.5 pF).
#  Mistake: d left as 2 (mm not converted) → 8.85e-14 F, exactly 1000× too small.
REEL = {
    "n": 25,
    "id": "estimate-before-calculating",
    "date": "2026-12-24",
    "pillar": "Mistake Fix",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-12-physics-mock-papers.html",
    "beats": [
        {"say": "Guess the answer before you calculate.",
         "card": {"type": "title", "kicker": "MISTAKE FIX · PHYSICS 12", "big": "Guess the answer before you calculate."}},
        {"say": "A over d is ten. Epsilon nought, about ten to the minus eleven. So expect ten to the minus ten farads.",
         "cap": "A/d = 10, ε₀ ≈ 10⁻¹¹ → expect C ≈ 10⁻¹⁰ F",
         "card": {"type": "worked", "title": "Estimate C = ε₀A/d first",
                  "lines": [["Given", "A = 0.02 m², d = 2 mm"], ["A/d", "0.02 ÷ 0.002 = 10"],
                            ["ε₀", "≈ 10⁻¹¹ F/m"], ["Guess", "C ≈ 10⁻¹⁰ F"]]}},
        {"say": "Leave d in millimetres: ten to the minus fourteen. A thousand times off. Use metres, and it fits.",
         "cap": "d in mm → 10⁻¹⁴ F, 1000× off. d in metres → 8.85 × 10⁻¹¹ F ✓",
         "card": {"type": "compare", "wrong": ["d = 2 (mm)", "C = 8.85 × 10⁻¹⁴ F — 1000× too small"],
                  "right": ["d = 2 × 10⁻³ m", "C = 8.85 × 10⁻¹¹ F — fits the guess"]}},
        {"say": "Far off? Check units and powers of ten.",
         "card": {"type": "recap", "kicker": "IF IT'S FAR OFF", "big": "Check units and powers of ten."}},
        {"say": "Practise Physics numericals on CBSE Mock.",
         "cap": "Practise Physics numericals on CBSEMock",
         "card": {"type": "end", "cta": "Practise Physics 12 numericals", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Do you guess the answer before you calculate? 🎯\n\n"
                "Estimate first: A/d = 10, ε₀ ≈ 10⁻¹¹ → C ≈ 10⁻¹⁰ F.\n"
                "Got 10⁻¹⁴ F? You left d in mm. In metres: C = 8.85 × 10⁻¹¹ F ✅\n"
                "Far off from your guess → check units and powers of ten.\n\n"
                "Class 12 Physics mock papers 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Physics", "#Numericals", "#Class12"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "कैलकुलेट करने से पहले जवाब का अंदाज़ा लगाओ।",
             "card": {"type": "title", "kicker": "MISTAKE FIX · फ़िज़िक्स 12", "big": "कैलकुलेशन से पहले जवाब का अंदाज़ा लगाओ।"}},
            {"say": "ए बटा डी दस। एप्सिलॉन नॉट, करीब दस की घात माइनस ग्यारह। तो जवाब, दस की घात माइनस दस फ़ैरड।",
             "cap": "A/d = 10, ε₀ ≈ 10⁻¹¹ → जवाब C ≈ 10⁻¹⁰ F",
             "card": {"type": "worked", "title": "पहले C = ε₀A/d का अंदाज़ा",
                      "lines": [["गिवन", "A = 0.02 m², d = 2 mm"], ["A/d", "0.02 ÷ 0.002 = 10"],
                                ["ε₀", "≈ 10⁻¹¹ F/m"], ["अंदाज़ा", "C ≈ 10⁻¹⁰ F"]]}},
            {"say": "डी मिलीमीटर में छोड़ा, तो दस की घात माइनस चौदह। हज़ार गुना गलत। मीटर में बदलो, जवाब फ़िट।",
             "cap": "d mm में → 10⁻¹⁴ F, 1000 गुना गलत। d मीटर में → 8.85 × 10⁻¹¹ F ✓",
             "card": {"type": "compare", "wrong": ["d = 2 (mm में)", "C = 8.85 × 10⁻¹⁴ F — 1000 गुना छोटा"],
                      "right": ["d = 2 × 10⁻³ m", "C = 8.85 × 10⁻¹¹ F — अंदाज़े से मेल"]}},
            {"say": "जवाब बहुत अलग आए? यूनिट और दस की घात चेक करो।",
             "card": {"type": "recap", "kicker": "जवाब बहुत अलग आए?", "big": "यूनिट और दस की घात चेक करो।"}},
            {"say": "फ़िज़िक्स के न्यूमेरिकल्स की प्रैक्टिस करो, सीबीएसई मॉक पर।",
             "cap": "फ़िज़िक्स न्यूमेरिकल्स की प्रैक्टिस — CBSEMock पर",
             "card": {"type": "end", "cta": "फ़िज़िक्स न्यूमेरिकल्स प्रैक्टिस", "url": "cbsemock.org.in"}},
        ],
        "caption": ("कैलकुलेट करने से पहले जवाब का अंदाज़ा लगाते हो? 🎯\n\n"
                    "पहले अंदाज़ा: A/d = 10, ε₀ ≈ 10⁻¹¹ → C ≈ 10⁻¹⁰ F.\n"
                    "10⁻¹⁴ F आया? d को mm में ही छोड़ दिया। मीटर में: C = 8.85 × 10⁻¹¹ F ✅\n"
                    "अंदाज़े से बहुत अलग → यूनिट और दस की घात चेक करो।\n\n"
                    "क्लास 12 फ़िज़िक्स मॉक पेपर्स 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Physics", "#CBSEHindi", "#Class12"],
    },
}
