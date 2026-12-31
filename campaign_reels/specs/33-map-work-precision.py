# Campaign reel #33 — Beat the Timer — Map work precision, Class 10 Social Science (2026–27 map list).
# Map-list check: CBSE Social Science (087) curriculum, Class X "MAP WORK", Geography Ch. 3 Water Resources,
#  "Locating and Labeling": Salal, Sardar Sarovar, Bhakra Nangal, Hirakund, Tehri, Nagarjun Sagar, Rana Pratap Sagar,
#  Tungabhadra (cbseacademic.nic.in Social_Science_Sec_2025-26.pdf; the same eight dams in the 2026–27 list as
#  reproduced by successcds.net and collegedunia.com, and in this repo's 2026–27 map-work notes).
#  Q1: Sardar Sarovar is the listed dam on the Narmada, in Gujarat; Bhakra Nangal (Satluj), Salal (Chenab) and
#      Rana Pratap Sagar (Chambal, Rajasthan) are all on the list but on other rivers. Exactly one option fits.
#  Q2: Tehri is on the Bhagirathi in Uttarakhand; Bhakra Nangal is HP–Punjab, Salal is J&K. Exactly one option fits.
#  Hirakund avoided: the CBSE list's spelling differs from the usual "Hirakud", which would clash with "check spelling".
#  No marks figures used (2026–27 map-mark split reported differently by sources).
REEL = {
    "n": 33,
    "id": "map-work-precision",
    "date": "2027-01-05",
    "pillar": "Beat the Timer",
    "voice": "af_heart", "speed": 1.12,
    "dest": "cbse-class-10-social-science-mock-tests.html",
    "beats": [
        {"say": "Map questions? Locate, label, check spelling.",
         "card": {"type": "title", "kicker": "BEAT THE TIMER · SST 10", "big": "Map questions: locate, label, check spelling."}},
        {"say": "One. A dam on the Narmada, in Gujarat?",
         "cap": "1. A dam on the Narmada, in Gujarat?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q1. Which listed dam is on the Narmada, in Gujarat?",
                  "opts": ["Sardar Sarovar", "Bhakra Nangal", "Salal", "Rana Pratap Sagar"], "ans": 0}},
        {"say": "Two. Tehri Dam. Which state do you mark?",
         "cap": "2. Tehri Dam. Which state do you mark?",
         "hold": 1.3,
         "card": {"type": "quiz", "q": "Q2. Tehri Dam: in which state do you mark it?",
                  "opts": ["Himachal Pradesh", "Uttarakhand", "Punjab", "Jammu and Kashmir"], "ans": 1}},
        {"say": "Sardar Sarovar. And Tehri, on the Bhagirathi, in Uttarakhand.",
         "card": {"type": "worked", "title": "Why?",
                  "lines": [["Q1 · A", "Sardar Sarovar · Narmada"], ["Q2 · B", "Uttarakhand · Bhagirathi"],
                            ["", "Got 2/2?"]]}},
        {"say": "Mark the exact spot. Add the symbol asked. Write the name neatly, spelt right.",
         "card": {"type": "chain", "title": "On the map",
                  "items": [["Locate", "Right state, exact spot"], ["Label", "Symbol + neat name"],
                            ["Check", "Spelling as in the list"]]}},
        {"say": "Practise map questions on CBSE Mock.",
         "cap": "Practise map questions on CBSEMock",
         "card": {"type": "end", "cta": "Practise SST map questions", "url": "cbsemock.org.in"}},
    ],
    "caption": ("Map questions: locate, label, check spelling 🗺️ Class 10 SST\n\n"
                "Q1. Which dam is on the Narmada, in Gujarat? Q2. Tehri Dam — which state do you mark?\n"
                "Answers in the reel ✅ Mark the exact spot, add the symbol asked, write the name neatly.\n\n"
                "Class 10 Social Science mock tests 👉 link in bio (cbsemock.org.in/go)"),
    "hashtags": ["#CBSE2027", "#BoardExam", "#Class10SST", "#MapWork", "#Class10"],
    # Hindi version — same cards, natural spoken Hindi (Indic Parler-TTS voice "rohit", made on GitHub Actions)
    "hi": {
        "voice": "rohit", "engine": "parler", "speed": 1.05,
        "beats": [
            {"say": "मैप वाले सवाल? लोकेट करो, लेबल करो, स्पेलिंग चेक करो।",
             "card": {"type": "title", "kicker": "BEAT THE TIMER · SST 10", "big": "मैप सवाल: लोकेट, लेबल, स्पेलिंग चेक।"}},
            {"say": "पहला। गुजरात में, नर्मदा पर बना बांध कौन-सा?",
             "cap": "1. गुजरात में, नर्मदा पर बना बांध कौन-सा?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q1. लिस्ट का कौन-सा बांध गुजरात में, नर्मदा नदी पर है?",
                      "opts": ["सरदार सरोवर", "भाखड़ा नांगल", "सलाल", "राणा प्रताप सागर"], "ans": 0}},
            {"say": "दूसरा। टिहरी बांध। किस राज्य में मार्क करोगे?",
             "cap": "2. टिहरी बांध। किस राज्य में मार्क करोगे?",
             "hold": 1.3,
             "card": {"type": "quiz", "q": "Q2. टिहरी बांध को किस राज्य में मार्क करोगे?",
                      "opts": ["हिमाचल प्रदेश", "उत्तराखंड", "पंजाब", "जम्मू और कश्मीर"], "ans": 1}},
            {"say": "सरदार सरोवर। और टिहरी, भागीरथी पर, उत्तराखंड में।",
             "card": {"type": "worked", "title": "क्यों?",
                      "lines": [["Q1 · A", "सरदार सरोवर · नर्मदा"], ["Q2 · B", "उत्तराखंड · भागीरथी"],
                                ["", "2/2 मिले?"]]}},
            {"say": "सही जगह निशान लगाओ। बताया गया सिंबल बनाओ। नाम साफ़ लिखो, सही स्पेलिंग में।",
             "card": {"type": "chain", "title": "मैप पर",
                      "items": [["लोकेट", "सही राज्य, सही जगह"], ["लेबल", "सिंबल + साफ़ नाम"],
                                ["चेक", "लिस्ट जैसी स्पेलिंग"]]}},
            {"say": "मैप वाले सवालों की प्रैक्टिस करो, सीबीएसई मॉक पर।",
             "cap": "मैप वाले सवालों की प्रैक्टिस करो — CBSEMock",
             "card": {"type": "end", "cta": "SST मैप सवालों की प्रैक्टिस", "url": "cbsemock.org.in"}},
        ],
        "caption": ("मैप सवाल: लोकेट, लेबल, स्पेलिंग चेक 🗺️ क्लास 10 SST\n\n"
                    "Q1. गुजरात में नर्मदा पर कौन-सा बांध है? Q2. टिहरी बांध — किस राज्य में मार्क करोगे?\n"
                    "जवाब रील में ✅ सही जगह निशान, बताया गया सिंबल, साफ़ नाम।\n\n"
                    "क्लास 10 सोशल साइंस मॉक टेस्ट 👉 link in bio (cbsemock.org.in/go)"),
        "hashtags": ["#CBSE2027", "#BoardExam", "#Class10SST", "#CBSEHindi", "#MapWork"],
    },
}
