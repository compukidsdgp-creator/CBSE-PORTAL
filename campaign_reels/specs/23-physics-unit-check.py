# Campaign reel #23 — Beat the Timer — Physics unit check, Class 12 (2026–27 syllabus).
# Syllabus check (Physics_SecP2_2026-27.pdf, Class XII 2026-27): Ch-3 "electrical resistivity and conductivity";
#  Ch-2 "Electric potential, potential difference"; Ch-9 "power of a lens".
# Units (Q1, Q2 dimension-checked in Python; exactly one option matches each):
#  Q1 ρ = RA/l → Ω m²/m = Ω m.  Q2 V = W/q → J/C = volt (N/C is electric field, J is energy, F is capacitance).
#  Q3 P = 1/f with f in metres → m⁻¹ = dioptre (D); watt is the unit of the other "power" (energy per second).
REEL = {
    "n": 23,
    "id": "physics-unit-check",
    "date": "2026-12-22",
    "pillar": "Beat the Timer",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-12-physics-mock-papers.html",
    "beats": [
        {"say": "Name the S I unit before time runs out.",
         "cap": "Name the SI unit before time runs out.",
         "card": {"type": "title", "kicker": "BEAT THE TIMER · PHYSICS 12", "big": "Name the SI unit before time runs out."}},
        {"say": "One. The S I unit of resistivity?",
         "cap": "1. The SI unit of resistivity?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q1. What is the SI unit of resistivity?",
                  "opts": ["Ω", "Ω/m", "Ω m", "S/m"], "ans": 2}},
        {"say": "Two. The S I unit of electric potential?",
         "cap": "2. The SI unit of electric potential?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q2. What is the SI unit of electric potential?",
                  "opts": ["volt (V)", "joule (J)", "N/C", "farad (F)"], "ans": 0}},
        {"say": "Three. The S I unit of power of a lens?",
         "cap": "3. The SI unit of power of a lens?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q3. What is the SI unit of power of a lens?",
                  "opts": ["watt (W)", "metre (m)", "joule (J)", "dioptre (D)"], "ans": 3}},
        {"say": "Forgot a unit? Get it from the formula.",
         "card": {"type": "worked", "title": "Get units from formulas",
                  "lines": [["Q1 · C", "ρ = RA/l → Ω m"], ["Q2 · A", "V = W/q → J/C = V"],
                            ["Q3 · D", "P = 1/f → 1/m = D"], ["", "Got 3/3?"]]}},
        {"say": "Comment your answers below!",
         "card": {"type": "end", "cta": "Comment your answers", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Can you name 3 SI units before the timer runs out? ⏱️\n\n"
                "Q1. Resistivity? Q2. Electric potential? Q3. Power of a lens?\n"
                "Forgot a unit? Get it from the formula ✅ Comment your answers 👇\n\n"
                "Class 12 Physics mock papers 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Physics", "#SIUnits", "#QuickQuiz"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "टाइम ख़त्म होने से पहले एस आई यूनिट बताओ।",
             "cap": "टाइम ख़त्म होने से पहले SI यूनिट बताओ।",
             "card": {"type": "title", "kicker": "BEAT THE TIMER · फ़िज़िक्स 12", "big": "टाइम ख़त्म होने से पहले SI यूनिट बताओ।"}},
            {"say": "पहला। रेज़िस्टिविटी की एस आई यूनिट?",
             "cap": "1. रेज़िस्टिविटी की SI यूनिट?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q1. रेज़िस्टिविटी (प्रतिरोधकता) की SI यूनिट क्या है?",
                      "opts": ["Ω", "Ω/m", "Ω m", "S/m"], "ans": 2}},
            {"say": "दूसरा। इलेक्ट्रिक पोटेंशियल की एस आई यूनिट?",
             "cap": "2. इलेक्ट्रिक पोटेंशियल की SI यूनिट?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q2. इलेक्ट्रिक पोटेंशियल (विद्युत विभव) की SI यूनिट क्या है?",
                      "opts": ["वोल्ट (V)", "जूल (J)", "N/C", "फ़ैरड (F)"], "ans": 0}},
            {"say": "तीसरा। लेंस की पावर की एस आई यूनिट?",
             "cap": "3. लेंस की पावर की SI यूनिट?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q3. लेंस की पावर (क्षमता) की SI यूनिट क्या है?",
                      "opts": ["वाट (W)", "मीटर (m)", "जूल (J)", "डायऑप्टर (D)"], "ans": 3}},
            {"say": "यूनिट भूल गए? फ़ॉर्मूले से निकाल लो।",
             "card": {"type": "worked", "title": "फ़ॉर्मूले से यूनिट निकालो",
                      "lines": [["Q1 · C", "ρ = RA/l → Ω m"], ["Q2 · A", "V = W/q → J/C = V"],
                                ["Q3 · D", "P = 1/f → 1/m = D"], ["", "3/3 हुए?"]]}},
            {"say": "अपने जवाब कमेंट में बताओ!",
             "card": {"type": "end", "cta": "अपने जवाब कमेंट करो", "url": "cbsemock.org.in"}},
        ],
        "caption": ("टाइमर ख़त्म होने से पहले 3 SI यूनिट बता पाओगे? ⏱️\n\n"
                    "Q1. रेज़िस्टिविटी? Q2. इलेक्ट्रिक पोटेंशियल? Q3. लेंस की पावर?\n"
                    "यूनिट भूल गए? फ़ॉर्मूले से निकाल लो ✅ जवाब कमेंट करो 👇\n\n"
                    "क्लास 12 फ़िज़िक्स मॉक पेपर 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class12Physics", "#CBSEHindi", "#QuickQuiz"],
    },
}
