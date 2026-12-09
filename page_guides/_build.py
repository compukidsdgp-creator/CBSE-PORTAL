"""Source of the page guides (owner reviews each before it goes live). Run: python3 page_guides/_build.py
Facts: CBSE curriculum 2026-27 (cbseacademic.nic.in/web_material/CurriculumMain27/…) and CBSE's 2026-27 exam scheme.
"""
import json
from pathlib import Path

D = Path(__file__).resolve().parent
S = "https://cbsemock.org.in/"
CUR = "https://cbseacademic.nic.in/web_material/CurriculumMain27/"


def a(path, text):
    return f'<a href="{S}{path}">{text}</a>'


def table(head, rows, num=()):
    th = "".join(f'<th{" class=\"n\"" if i in num else ""}>{h}</th>' for i, h in enumerate(head))
    tr = "".join("<tr>" + "".join(f'<td{" class=\"n\"" if i in num else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="pg-tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def src(pdf, label):
    return f'<p class="pg-src">Source: <a href="{CUR}{pdf}" rel="nofollow noopener">CBSE {label} curriculum 2026–27</a>. Marks and paper design as published by CBSE; check the official circulars for any later change.</p>'


import re as _re


def _cta(part, hindi):
    links = _re.findall(r'<a href="([^"]+)">([^<]+)</a>', part)
    btns = "".join(f'<a class="{"pg-primary" if i == 0 else ""}" href="{u}">{t[:1].upper() + t[1:]} →</a>' for i, (u, t) in enumerate(links))
    return f'<h3>{"आगे बढ़ें" if hindi else "Keep going"}</h3><div class="pg-cta">{btns}</div>'


def guide(h2, lead, *parts):
    hindi = any("\u0900" <= ch <= "\u097f" for ch in h2)
    parts = list(parts)
    for i in range(len(parts) - 1, -1, -1):                 # the closing "go next" paragraph becomes 3D buttons
        if parts[i].startswith("<p>") and "<a href" in parts[i] and "pg-src" not in parts[i]:
            parts[i] = _cta(parts[i], hindi)
            break
    for i in range(1, len(parts)):                           # ✕ markers only on the "where students lose marks" list
        if parts[i].startswith("<ul>") and ("lose marks" in parts[i - 1] or "कटते" in parts[i - 1]):
            parts[i] = '<ul class="pg-x">' + parts[i][4:]
    kicker = "बोर्ड परीक्षा गाइड · 2026–27" if hindi else ("Board exam guide · 2026–27" if "2026–27" in h2 else "How it works")
    return (f'<section class="pg-guide" id="exam-guide"><div class="pg-card"><span class="pg-kicker">{kicker}</span><h2>{h2}</h2>'
            f'<p class="pg-lead">{lead}</p>' + "".join(parts) + "</div></section>")


SCI_PATTERN = table(["Section", "Questions", "Type", "Marks"],
                    [["A", "16", "Multiple choice, including assertion–reason", "16 × 1"],
                     ["B", "5", "Very short answer", "5 × 2"],
                     ["C", "7", "Short answer", "7 × 3"],
                     ["D", "2", "Case-based (passage or data with sub-questions)", "2 × 4"],
                     ["E", "3", "Long answer", "3 × 5"],
                     ["", "<b>33</b>", "3 hours, internal choice in several questions", "<b>70</b>"]])

G = {}

G["cbse-class-12-physics-mock-papers"] = dict(page="cbse-class-12-physics-mock-papers.html",
    title="Class 12 Physics — board paper guide 2026–27", html=guide(
    "How the Class 12 Physics board paper works in 2026–27",
    "The Physics theory paper carries 70 marks in 3 hours; practicals add 30. Optics and electromagnetic waves together carry the most marks (18), so they deserve the most practice time.",
    "<h3>Marks by unit</h3>",
    table(["Units", "Chapters", "Marks"],
          [["Electrostatics + Current Electricity", "Electric Charges and Fields; Potential and Capacitance; Current Electricity", "16"],
           ["Magnetic Effects + EMI and AC", "Moving Charges and Magnetism; Magnetism and Matter; Electromagnetic Induction; Alternating Current", "17"],
           ["EM Waves + Optics", "Electromagnetic Waves; Ray Optics and Optical Instruments; Wave Optics", "18"],
           ["Dual Nature + Atoms and Nuclei", "Dual Nature of Radiation and Matter; Atoms; Nuclei", "12"],
           ["Electronic Devices", "Semiconductor Electronics", "7"],
           ["<b>Total</b>", "", "<b>70</b>"]], num=(2,)),
    "<h3>Paper pattern</h3>", SCI_PATTERN,
    "<p>CBSE's question design for 2026–27: about 38% remembering and understanding, 32% applying, and 30% analysing, evaluating and creating. Almost a third of the paper tests whether you can use a law in an unfamiliar situation, not just recall it.</p>",
    "<h3>How to use these 15 papers</h3>",
    ol(["Take one full paper a week under a 3-hour timer; check it against the answers shown after you submit.",
        "Mark every lost mark as a concept gap, a calculation slip or a missing step, and revise the chapter behind the concept gaps first.",
        "In the last month, take two papers a week and practise the case-based questions in Section D separately: they reward careful reading.",
        f"Keep the formulas in front of you while revising, not while testing — the {a('formula-board/', 'formula board')} has one card per chapter."]),
    "<h3>Where students lose marks</h3>",
    ul(["Writing the final number without the formula and substitution — steps carry marks.",
        "Missing or wrong SI units, and sign-convention errors in lens and mirror problems.",
        "Ray diagrams without arrows, or with the image formed in the wrong place.",
        "Derivations that skip the starting assumption or the labelled diagram.",
        "Assertion–reason questions answered from the assertion alone, without checking whether the reason explains it."]),
    f"<p>Revise a chapter in the {a('notes/class-12/physics/', 'Class 12 Physics notes')}, try the experiment in the {a('virtual-labs/physics/', 'physics virtual labs')}, then come back for a paper.</p>",
    src("SecPart2/Physics_SecP2_2026-27.pdf", "Physics (042)")))

G["cbse-class-12-chemistry-mock-papers"] = dict(page="cbse-class-12-chemistry-mock-papers.html",
    title="Class 12 Chemistry — board paper guide 2026–27", html=guide(
    "How the Class 12 Chemistry board paper works in 2026–27",
    "The Chemistry theory paper carries 70 marks in 3 hours; practicals add 30. Marks are spread across ten units, with Electrochemistry (9) and Aldehydes, Ketones and Carboxylic Acids (8) carrying the most.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"],
          [["Solutions", "7"], ["Electrochemistry", "9"], ["Chemical Kinetics", "7"], ["d- and f-Block Elements", "7"],
           ["Coordination Compounds", "7"], ["Haloalkanes and Haloarenes", "6"], ["Alcohols, Phenols and Ethers", "6"],
           ["Aldehydes, Ketones and Carboxylic Acids", "8"], ["Amines", "6"], ["Biomolecules", "7"], ["<b>Total</b>", "<b>70</b>"]], num=(1,)),
    "<h3>Paper pattern</h3>", SCI_PATTERN,
    "<p>CBSE's design: 40% remembering and understanding, 30% applying, 30% analysing, evaluating and creating. There is no overall choice, but about a third of the questions in every section offer an internal choice.</p>",
    "<h3>How to use these 15 papers</h3>",
    ol(["Take one full paper a week in 3 hours, then check every answer and note the reactions you could not complete.",
        "Keep a one-page sheet of named reactions and conversions; add each one you miss in a paper.",
        "Physical chemistry (Solutions, Electrochemistry, Kinetics) is about a third of the paper and rewards practice: redo every numerical you got wrong the next day.",
        "In the last month, two papers a week, and time Section A to about 20 minutes."]),
    "<h3>Where students lose marks</h3>",
    ul(["Organic conversions without reagents and conditions written over the arrow.",
        "Wrong IUPAC names, especially for compounds with two functional groups.",
        "Rate-constant units that do not match the order of the reaction.",
        "Nernst-equation answers with the wrong number of electrons or a sign error in E°cell.",
        "Coordination compounds: wrong oxidation state, or hybridisation stated without the magnetic behaviour it implies."]),
    f"<p>Revise in the {a('notes/class-12/chemistry/', 'Class 12 Chemistry notes')} and try the reactions in the {a('virtual-labs/chemistry/', 'chemistry virtual labs')} before the next paper.</p>",
    src("SecPart2/Chemistry_SecP2_2026-27.pdf", "Chemistry (043)")))

G["cbse-class-12-biology-mock-papers"] = dict(page="cbse-class-12-biology-mock-papers.html",
    title="Class 12 Biology — board paper guide 2026–27", html=guide(
    "How the Class 12 Biology board paper works in 2026–27",
    "The Biology theory paper carries 70 marks in 3 hours; practicals add 30. Genetics and Evolution alone carries 20 marks — more than any other unit — and it matters just as much for NEET.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Chapters", "Marks"],
          [["Reproduction", "Sexual Reproduction in Flowering Plants; Human Reproduction; Reproductive Health", "16"],
           ["Genetics and Evolution", "Principles of Inheritance and Variation; Molecular Basis of Inheritance; Evolution", "20"],
           ["Biology and Human Welfare", "Human Health and Diseases; Microbes in Human Welfare", "12"],
           ["Biotechnology and its Applications", "Principles and Processes; Applications", "12"],
           ["Ecology and Environment", "Organisms and Populations; Ecosystem; Biodiversity and its Conservation", "10"],
           ["<b>Total</b>", "", "<b>70</b>"]], num=(2,)),
    "<h3>Paper pattern</h3>", SCI_PATTERN,
    "<p>CBSE's design: 50% knowledge and understanding, 30% application, 20% analysing, evaluating and creating. Half the paper rewards precise NCERT knowledge, so exact terms matter.</p>",
    "<h3>How to use these 15 papers</h3>",
    ol(["Take one full paper a week in 3 hours and check each answer against NCERT wording.",
        "List every term you got wrong (vector, plasmid, restriction enzyme…) and revise those lines in NCERT the same day.",
        "Practise the diagrams you would be asked to draw — pollen grain, embryo sac, sectional view of testis and ovary, DNA replication fork — until each takes under 3 minutes.",
        "In the last month, two papers a week; spend 10 minutes after each on the case-based questions you found slow."]),
    "<h3>Where students lose marks</h3>",
    ul(["Diagrams without labels, or with labels pointing to the wrong part.",
        "Vague answers where NCERT uses a precise term (for example “sperm-producing cell” instead of “spermatogonium”).",
        "Genetics crosses without the Punnett square, gametes or the ratio stated.",
        "Scientific names not underlined when handwritten.",
        "Biotechnology steps written out of order."]),
    f"<p>Use the {a('virtual-labs/biology/', 'biology virtual labs')} for the practical-based questions, and the {a('pyq/', 'PYQ Zone')} for NEET-level genetics practice.</p>",
    src("SecPart2/Biology_SecP2_2026-27.pdf", "Biology (044)")))

G["cbse-class-12-maths-mock-papers"] = dict(page="cbse-class-12-maths-mock-papers.html",
    title="Class 12 Mathematics — board paper guide 2026–27", html=guide(
    "How the Class 12 Mathematics board paper works in 2026–27",
    "The Mathematics paper carries 80 marks in 3 hours, with 20 more from internal assessment. Calculus alone is worth 35 marks — almost half the paper.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"],
          [["Relations and Functions", "8"], ["Algebra (Matrices, Determinants)", "10"], ["Calculus", "35"],
           ["Vectors and Three-Dimensional Geometry", "14"], ["Linear Programming", "5"], ["Probability", "8"], ["<b>Total</b>", "<b>80</b>"]], num=(1,)),
    "<h3>Paper pattern</h3>",
    table(["Section", "Questions", "Type", "Marks"],
          [["A", "20", "Multiple choice, including 2 assertion–reason", "20 × 1"], ["B", "5", "Very short answer", "5 × 2"],
           ["C", "6", "Short answer", "6 × 3"], ["D", "4", "Long answer", "4 × 5"], ["E", "3", "Case-based", "3 × 4"],
           ["", "<b>38</b>", "3 hours", "<b>80</b>"]]),
    "<p>CBSE's design: 55% remembering and understanding, 25% applying, 20% analysing, evaluating and creating. So more than half the marks come from standard, well-practised question types — the fastest gains come from accuracy, not from hard problems.</p>",
    "<h3>How to use these 15 papers</h3>",
    ol(["Take one full paper a week in 3 hours; aim to finish Section A in about 25 minutes.",
        "Redo every wrong question the next day without looking at the solution — that is where marks are won back.",
        "Give Calculus two practice sessions for every one on another unit until your integration is reliable.",
        "In the last month, two papers a week, and check every Linear Programming answer at all corner points."]),
    "<h3>Where students lose marks</h3>",
    ul(["Forgetting the constant of integration, or the limits after a substitution in a definite integral.",
        "Not checking domain restrictions in inverse trigonometric functions.",
        "Linear programming answers that skip a corner point or the unbounded-region check.",
        "Conditional probability written without defining the events first.",
        "Skipping steps in 5-mark questions — the method carries most of the marks."]),
    f"<p>Revise a chapter in the {a('notes/class-12/maths/', 'Class 12 Maths notes')} or see it move in the {a('virtual-labs/mathematics/', 'maths virtual labs')}, then take the next paper.</p>",
    src("SecPart2/Maths_SecP2_2026-27.pdf", "Mathematics (041)")))

G["cbse-class-12-english-core-mock-papers"] = dict(page="cbse-class-12-english-core-mock-papers.html",
    title="Class 12 English Core — board paper guide 2026–27", html=guide(
    "How the Class 12 English Core board paper works in 2026–27",
    "The English Core paper carries 80 marks in 3 hours, with 20 more for listening, speaking and a project. Half the paper — 40 marks — comes from the two textbooks, Flamingo and Vistas.",
    "<h3>Marks by section</h3>",
    table(["Section", "What is asked", "Marks"],
          [["A · Reading", "An unseen passage (12) and a case-based factual passage with data or a chart (10)", "22"],
           ["B · Creative writing", "Notice (4), invitation or reply (4), letter (5), article or report (5)", "18"],
           ["C · Literature", "Extracts from Flamingo poetry and prose and from Vistas; short answers (40–50 words); two long answers (120–150 words)", "40"],
           ["<b>Written paper</b>", "", "<b>80</b>"], ["Internal assessment", "Listening and speaking (10), project (10)", "20"]], num=(2,)),
    "<h3>How to use these practice papers</h3>",
    ol(["Write one full paper a week in 3 hours, by hand — word limits feel different on paper.",
        "Check writing tasks against the format: a notice needs a heading, date and issuing authority; a letter needs the sender's and receiver's addresses, date, subject and closing.",
        "For literature, practise answering in your own words with one detail from the text; memorised summaries lose marks.",
        "Time yourself: about 40 minutes for reading, 45 for writing and the rest for literature."]),
    "<h3>Where students lose marks</h3>",
    ul(["Going far over or under the word limit in writing tasks.",
        "Missing format elements in the notice, invitation or letter.",
        "Reading answers copied as long phrases from the passage instead of answering the question.",
        "Long answers that retell the story without addressing the question's angle (a character's change, a theme).",
        "Spelling and grammar slips in an otherwise good answer."]),
    f"<p>For the other subjects, start from the {a('mock-zone/', 'Mock Zone')} or the {a('study-zone/', 'Study Zone')}.</p>",
    src("SecPart2/English_core_SecP2_2026-27.pdf", "English Core (301)")))


TWO_EXAMS = ("<p>From 2026, Class 10 has two board exams: the main exam in February, which every student takes, and an optional "
             "second exam in May for improving up to three subjects among Science, Mathematics, Social Science and the languages. "
             "Both cover the full syllabus, so these papers serve either attempt.</p>")

G["cbse-class-10-science-mock-tests"] = dict(page="cbse-class-10-science-mock-tests.html",
    title="Class 10 Science — board paper guide 2026–27", html=guide(
    "How the Class 10 Science board paper works in 2026–27",
    "The Science paper carries 80 marks in 3 hours, with 20 more from internal assessment. Chemistry (Chemical Substances) and Biology (World of Living) carry 25 marks each — 50 of the 80.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"],
          [["Chemical Substances: Nature and Behaviour", "25"], ["World of Living", "25"], ["Natural Phenomena (light)", "12"],
           ["Effects of Current", "13"], ["Natural Resources (our environment)", "5"], ["<b>Total</b>", "<b>80</b>"]], num=(1,)),
    "<h3>Paper pattern</h3>",
    table(["Section", "Questions", "Type", "Marks"],
          [["A", "20", "Multiple choice, including assertion–reason", "20 × 1"], ["B", "6", "Very short answer", "6 × 2"],
           ["C", "7", "Short answer", "7 × 3"], ["D", "3", "Long answer", "3 × 5"], ["E", "3", "Case-based", "3 × 4"],
           ["", "<b>39</b>", "3 hours, about a third of the questions with an internal choice", "<b>80</b>"]]),
    "<p>CBSE's design: 50% knowledge and understanding, 30% application, 20% analysing and evaluating. The 2026–27 curriculum also lists a few topics that are assessed only in school, not in the board paper — check the list with your teacher before you revise them for the exam.</p>",
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["Take one full paper a week in 3 hours and check it with the answers shown after you submit.",
        "Split your mistakes into Physics, Chemistry and Biology — most students are weak in one, and that is where the next week goes.",
        "Practise the diagrams that are asked again and again: human eye, refraction through a lens, the heart, the nephron, and the electrolysis set-up.",
        "In the last month, two papers a week."]),
    "<h3>Where students lose marks</h3>",
    ul(["Chemical equations that are not balanced or miss the physical states.",
        "Ray diagrams without arrows, or with the image on the wrong side of the lens.",
        "Numericals on electricity without units, or with series and parallel rules mixed up.",
        "Biology answers that use everyday words where NCERT uses a term.",
        "Case-based answers written from memory instead of from the data given."]),
    f"<p>Revise in the {a('notes/class-10/science/', 'Class 10 Science notes')} and try the experiments in the {a('virtual-labs/', 'virtual labs')}.</p>",
    src("SecPart1/Science_SecP1_2026-27.pdf", "Science (086)")))

G["cbse-class-10-maths-standard-mock-tests"] = dict(page="cbse-class-10-maths-standard-mock-tests.html",
    title="Class 10 Mathematics Standard — board paper guide 2026–27", html=guide(
    "How the Class 10 Mathematics Standard paper works in 2026–27",
    "Mathematics Standard (041) carries 80 marks in 3 hours, with 20 more from internal assessment. Algebra is the largest unit at 20 marks, followed by Geometry at 15.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"],
          [["Number Systems", "6"], ["Algebra", "20"], ["Coordinate Geometry", "6"], ["Geometry", "15"], ["Trigonometry", "12"],
           ["Mensuration", "10"], ["Statistics and Probability", "11"], ["<b>Total</b>", "<b>80</b>"]], num=(1,)),
    "<h3>Paper pattern</h3>",
    table(["Section", "Questions", "Type", "Marks"],
          [["A", "20", "Multiple choice, including assertion–reason", "20 × 1"], ["B", "5", "Very short answer", "5 × 2"],
           ["C", "6", "Short answer", "6 × 3"], ["D", "4", "Long answer", "4 × 5"], ["E", "3", "Case-based", "3 × 4"],
           ["", "<b>38</b>", "3 hours", "<b>80</b>"]]),
    "<p>Standard and Basic share the same syllabus and pattern; the difference is the questions. In Standard, 43 marks test remembering and understanding, 19 applying and 18 analysing and evaluating, so it asks for more problem-solving than Basic. Choose Standard if you plan to take Mathematics in Class 11.</p>",
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["One full paper a week in 3 hours; finish Section A in about 25 minutes.",
        "Redo every wrong question the next day without looking at the solution.",
        "Keep a list of the identities and formulas you forgot in a paper, and revise only that list before the next one.",
        "In the last month, two papers a week."]),
    "<h3>Where students lose marks</h3>",
    ul(["Skipping steps in 3- and 5-mark questions — the method carries marks.",
        "Missing units in mensuration answers, or using diameter where the formula needs radius.",
        "Trigonometry proofs that work on both sides at once instead of from one side to the other.",
        "Probability answers not reduced to the simplest fraction.",
        "Quadratic word problems where the negative root is not rejected."]),
    f"<p>Revise in the {a('notes/class-10/maths/', 'Class 10 Maths notes')} and see the ideas move in the {a('virtual-labs/mathematics/', 'maths virtual labs')}.</p>",
    src("SecPart1/Maths_SecP1X_2026-27.pdf", "Mathematics (041/241)")))

G["cbse-class-10-maths-basic-mock-tests"] = dict(page="cbse-class-10-maths-basic-mock-tests.html",
    title="Class 10 Mathematics Basic — board paper guide 2026–27", html=guide(
    "How the Class 10 Mathematics Basic paper works in 2026–27",
    "Mathematics Basic (241) carries 80 marks in 3 hours, with 20 more from internal assessment. It has the same syllabus and units as Standard, but 60 of its 80 marks test remembering and understanding.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"],
          [["Number Systems", "6"], ["Algebra", "20"], ["Coordinate Geometry", "6"], ["Geometry", "15"], ["Trigonometry", "12"],
           ["Mensuration", "10"], ["Statistics and Probability", "11"], ["<b>Total</b>", "<b>80</b>"]], num=(1,)),
    "<p>The paper has 38 questions in five sections: 20 one-mark questions, 5 two-mark, 6 three-mark, 4 five-mark and 3 four-mark case studies. CBSE's design for Basic: 60 marks remembering and understanding, 12 applying and 8 analysing — so regular practice of standard questions pays off directly.</p>",
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["One full paper a week in 3 hours.",
        "Learn the formulas for areas, volumes, AP and trigonometric ratios first: they appear in almost every paper.",
        "Redo each wrong question the next day without the solution.",
        "Basic is the right choice if you will not take Mathematics in Class 11; it does not limit any other stream."]),
    "<h3>Where students lose marks</h3>",
    ul(["Writing only the answer — show each step, even in short questions.",
        "Mixing up the nth term and the sum formulas of an AP.",
        "Using the wrong trigonometric ratio for the angle given.",
        "Forgetting units, or squaring and cubing them wrongly, in mensuration.",
        "Statistics tables with class marks or cumulative frequencies added up wrongly."]),
    f"<p>Revise in the {a('notes/class-10/maths/', 'Class 10 Maths notes')} before the next paper.</p>",
    src("SecPart1/Maths_SecP1X_2026-27.pdf", "Mathematics (041/241)")))

G["cbse-class-10-social-science-mock-tests"] = dict(page="cbse-class-10-social-science-mock-tests.html",
    title="Class 10 Social Science — board paper guide 2026–27", html=guide(
    "How the Class 10 Social Science board paper works in 2026–27",
    "The Social Science paper carries 80 marks in 3 hours, with 20 more from internal assessment. History, Geography, Political Science and Economics carry 20 marks each, and 5 of those marks are map work.",
    "<h3>Marks by discipline</h3>",
    table(["Discipline", "Marks"], [["History (including 2 marks of map work)", "20"], ["Geography (including 3 marks of map work)", "20"],
                                    ["Political Science", "20"], ["Economics", "20"], ["<b>Total</b>", "<b>80</b>"]], num=(1,)),
    "<h3>Paper pattern</h3>",
    table(["Type", "Questions", "Marks"], [["Multiple choice", "20 × 1", "20"], ["Short answer", "4 × 2", "8"], ["Short answer", "5 × 3", "15"],
                                          ["Case-based", "3 × 4", "12"], ["Long answer", "4 × 5", "20"], ["Map pointing", "", "5"], ["<b>Total</b>", "", "<b>80</b>"]], num=(2,)),
    "<p>CBSE gives half of the marks in 2026–27 to analysing, evaluating and creating — the paper rewards explaining causes and effects more than repeating facts.</p>",
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["One full paper a week in 3 hours; keep 10 minutes for the map.",
        "After each paper, list the chapters behind your lost marks and revise those first.",
        "Practise the map items on a blank outline map of India every week — they are the surest 5 marks.",
        "In the last month, two papers a week."]),
    "<h3>Where students lose marks</h3>",
    ul(["Five-mark answers written as one paragraph instead of 5 clear points with a short introduction.",
        "Case-based answers taken from memory instead of the passage.",
        "Map features marked roughly or without labels.",
        "Economics answers without the key terms (GDP, formal sector, credit) the question expects.",
        "Mixing up events and dates in nationalism chapters."]),
    f"<p>For other subjects, start from the {a('mock-zone/', 'Mock Zone')}.</p>",
    src("SecPart1/SocialScience_SecP1X_2026-27.pdf", "Social Science (087)")))


G["cbse-class-10-english-language-literature-mock-tests"] = dict(page="cbse-class-10-english-language-literature-mock-tests.html",
    title="Class 10 English Language and Literature — board paper guide 2026–27", html=guide(
    "How the Class 10 English Language and Literature paper works in 2026–27",
    "English Language and Literature (184) carries 80 marks in 3 hours, with 20 more from internal assessment, including listening and speaking. Half the written paper — 40 marks — comes from First Flight and Footprints without Feet.",
    "<h3>Marks by section</h3>",
    table(["Section", "What is asked", "Marks"],
          [["Reading", "A discursive passage (400–450 words) and a case-based factual passage with visual data", "20"],
           ["Writing and grammar", "Grammar items (10) — tenses, modals, determiners, reported speech, subject–verb agreement; a formal letter and an analytical paragraph on a chart or graph (10)", "20"],
           ["Literature", "Reference-to-context extracts (10) and short and long answers (30) from both textbooks", "40"],
           ["<b>Written paper</b>", "", "<b>80</b>"], ["Internal assessment", "Including listening and speaking (5)", "20"]], num=(2,)),
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["Write one full paper a week by hand in 3 hours.",
        "For the analytical paragraph, practise one chart a week: introduce what it shows, describe the biggest changes with figures, end with a one-line conclusion.",
        "Revise one textbook chapter a day in the last month: its theme, its characters and one quotation-sized detail.",
        "Keep about 50 minutes for literature — it carries half the marks."]),
    "<h3>Where students lose marks</h3>",
    ul(["Formal letters missing the sender's address, date, subject line or proper closing.",
        "Analytical paragraphs that list every number instead of comparing the trends.",
        "Grammar answers changed in more than the one place asked.",
        "Literature answers that retell the story without answering the question's angle.",
        "Ignoring the word limit."]),
    f"<p>Other Class 10 subjects are in the {a('mock-zone/', 'Mock Zone')}.</p>",
    src("SecPart1/English_LL_SecP1_2026-27.pdf", "English Language and Literature (184)")))

G["cbse-class-10-english-communicative-mock-tests"] = dict(page="cbse-class-10-english-communicative-mock-tests.html",
    title="Class 10 English Communicative — board paper guide 2026–27", html=guide(
    "How the Class 10 English Communicative paper works in 2026–27",
    "English Communicative (101) carries 80 marks in 3 hours, with 20 more from internal assessment. Reading and writing carry 22 marks each, grammar 10 and the literature reader 26.",
    "<h3>Marks by section</h3>",
    table(["Section", "What is asked", "Marks"],
          [["A · Reading", "Two unseen passages (up to 750 words in all) with objective, very short and short answers", "22"],
           ["B · Writing", "A short task such as a leave application (3), a factual description (4), a formal letter (7), an article from verbal cues (8)", "22"],
           ["C · Grammar", "Gap filling (3), editing or omission (4), reordering or transforming sentences (3)", "10"],
           ["D · Literature", "Two of three extracts (8), five of six short answers of 30–40 words (10), one long answer of about 150 words (8)", "26"],
           ["<b>Written paper</b>", "", "<b>80</b>"]], num=(2,)),
    "<p>The prescribed books are CBSE's Interact in English series: Main Course Book, Literature Reader and Workbook. Listening and speaking are assessed in school.</p>",
    TWO_EXAMS,
    "<h3>How to use these papers</h3>",
    ol(["One full paper a week by hand in 3 hours.",
        "Practise each writing format once a fortnight; the formal letter and the article are worth 15 marks together.",
        "Do the grammar section first in practice papers until you can finish it in 12 minutes.",
        "Revise one Literature Reader chapter a day in the last month."]),
    "<h3>Where students lose marks</h3>",
    ul(["Formal letters without the correct format or a clear subject line.",
        "Articles without a title or the writer's name.",
        "Editing answers that copy the wrong word instead of writing the correction.",
        "Long literature answers that miss the question's focus.",
        "Writing far beyond the word limit."]),
    f"<p>Other Class 10 subjects are in the {a('mock-zone/', 'Mock Zone')}.</p>",
    src("SecPart1/English_Communicative_SecP1_2026-27.pdf", "English Communicative (101)")))

G["cbse-class-10-hindi-course-a-mock-tests"] = dict(page="cbse-class-10-hindi-course-a-mock-tests.html",
    title="कक्षा 10 हिंदी कोर्स A — बोर्ड प्रश्न-पत्र गाइड 2026–27", html=guide(
    "कक्षा 10 हिंदी कोर्स A का बोर्ड प्रश्न-पत्र 2026–27 में कैसा होता है",
    "हिंदी कोर्स A (कोड 002) का लिखित प्रश्न-पत्र 80 अंकों का और 3 घंटे का होता है; 20 अंक आंतरिक मूल्यांकन के होते हैं। प्रश्न-पत्र में अपठित गद्यांश, व्याकरण, पाठ्यपुस्तक क्षितिज और पूरक पुस्तक कृतिका, तथा रचनात्मक लेखन से प्रश्न आते हैं।",
    "<p>2026 से कक्षा 10 में दो बोर्ड परीक्षाएँ हैं: फ़रवरी की मुख्य परीक्षा सभी के लिए अनिवार्य है, और मई की दूसरी परीक्षा वैकल्पिक है, जिसमें विज्ञान, गणित, सामाजिक विज्ञान और भाषाओं में से अधिकतम तीन विषयों में अंक सुधारे जा सकते हैं। दोनों परीक्षाएँ पूरे पाठ्यक्रम से होती हैं।</p>",
    "<h3>इन अभ्यास-पत्रों का उपयोग कैसे करें</h3>",
    ol(["हर सप्ताह एक पूरा प्रश्न-पत्र हाथ से, 3 घंटे में लिखें।",
        "अपठित गद्यांश पहले पढ़ें, फिर प्रश्न; उत्तर अपने शब्दों में दें, गद्यांश की पंक्तियाँ ज्यों-की-त्यों न उतारें।",
        "व्याकरण के हर अध्याय — पदबंध, रचना के आधार पर वाक्य-भेद, वाच्य, पद-परिचय, अलंकार — का एक अभ्यास हर सप्ताह करें।",
        "आख़िरी महीने में क्षितिज और कृतिका का एक-एक पाठ रोज़ दोहराएँ: लेखक, मुख्य भाव और एक उदाहरण।"]),
    "<h3>अंक कहाँ कटते हैं</h3>",
    ul(["पत्र-लेखन में प्रारूप अधूरा होना — पता, दिनांक, विषय, संबोधन और समापन ज़रूरी हैं।",
        "शब्द-सीमा से बहुत अधिक या बहुत कम लिखना।",
        "वर्तनी और मात्रा की गलतियाँ, विशेषकर अनुस्वार और अनुनासिक में।",
        "काव्यांश के प्रश्नों में केवल अर्थ लिखना, भाव या शिल्प पर ध्यान न देना।",
        "पाठ से जुड़े उत्तरों में पाठ का कोई उदाहरण न देना।"]),
    f"<p>बाकी विषयों के अभ्यास-पत्र {a('mock-zone/', 'Mock Zone')} में हैं।</p>",
    '<p class="pg-src">स्रोत: CBSE परीक्षा योजना 2026–27 (कक्षा 10: लिखित 80 + आंतरिक मूल्यांकन 20)। प्रश्न-पत्र की विस्तृत योजना के लिए CBSE का आधिकारिक पाठ्यक्रम और नमूना प्रश्न-पत्र देखें।</p>'))

G["cbse-class-10-computer-applications-mock-tests"] = dict(page="cbse-class-10-computer-applications-mock-tests.html",
    title="Class 10 Computer Applications — board paper guide 2026–27", html=guide(
    "How the Class 10 Computer Applications paper works in 2026–27",
    "Computer Applications (165) is split evenly: a 2-hour theory paper of 50 marks and a practical of 50. HTML is half the theory paper.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"], [["Networking", "15"], ["HTML", "25"], ["Cyber ethics", "10"], ["<b>Theory total</b>", "<b>50</b>"],
                              ["Practical: lab test — build a web page from a given design", "20"],
                              ["Practical: report file (at least 10 HTML pages) and viva", "20"], ["Practical: project", "10"],
                              ["<b>Practical total</b>", "<b>50</b>"]], num=(1,)),
    TWO_EXAMS.replace("Science, Mathematics, Social Science and the languages", "Science, Mathematics, Social Science and the languages (Computer Applications is not one of them)"),
    "<h3>How to use these papers</h3>",
    ol(["Take a full theory paper every week in 2 hours.",
        "Type out every HTML answer you got wrong and open it in a browser — seeing the result fixes tags faster than rereading.",
        "Build one small page a week from a sketch: headings, a list, a table with merged cells, an image, a link and a form. That is the lab test.",
        "Learn networking terms in pairs that are often confused: LAN and WAN, HTTP and HTTPS, star and bus topology."]),
    "<h3>Where students lose marks</h3>",
    ul(["Missing closing tags, or nesting them in the wrong order.",
        "Table questions that get rowspan and colspan the wrong way round.",
        "Image tags without the src attribute, or with the wrong attribute names.",
        "Ordered-list type and start attributes confused.",
        "Cyber-ethics answers that name a term without explaining it with an example."]),
    f"<p>Try the coding labs in the {a('virtual-labs/computer-science/', 'computer science virtual labs')}.</p>",
    src("SecPart1/Computer_Applications_SecP1X_2026-27.pdf", "Computer Applications (165)")))

G["cbse-class-12-english-elective-practice-papers"] = dict(page="cbse-class-12-english-elective-practice-papers.html",
    title="Class 12 English Elective — board paper guide 2026–27", html=guide(
    "How the Class 12 English Elective paper works in 2026–27",
    "English Elective (001) carries 80 marks in the written paper and 20 for a seminar assessed in school. Reading and creative writing carry 20 marks each; the Kaleidoscope textbook 22 and the novel 10.",
    "<h3>Marks by section</h3>",
    table(["Section", "What is asked", "Marks"],
          [["Reading", "An unseen prose passage, a poem and a case-based passage with data — all multiple choice", "20"],
           ["Applied grammar", "Sentence transformation, multiple choice", "8"],
           ["Creative writing", "Three discursive or interpretative tasks and one essay, article, report or speech, 120–150 words each", "20"],
           ["Kaleidoscope", "Prose and poetry extracts, short answers and a long answer", "22"],
           ["Fiction", "Short answers and a long answer on the novel", "10"],
           ["<b>Written paper</b>", "", "<b>80</b>"], ["Seminar", "Book or film review, reading, presentation with discussion", "20"]], num=(2,)),
    "<p>The novel is one of two by R. K. Narayan: A Tiger for Malgudi or The Financial Expert, as chosen by your school.</p>",
    "<h3>How to use these practice papers</h3>",
    ol(["Write one paper a week by hand in 3 hours.",
        "For creative writing, plan for two minutes before writing: a clear position, three points, a conclusion.",
        "Read each Kaleidoscope text twice: once for what happens, once for how it is written — tone, imagery, structure.",
        "Keep a one-page note per novel chapter: events, the turning point, and what it shows about the main character."]),
    "<h3>Where students lose marks</h3>",
    ul(["Discursive answers that describe instead of argue.",
        "Poetry answers that paraphrase without commenting on technique.",
        "Novel answers that confuse events across chapters.",
        "Word limits ignored in 5-mark answers.",
        "Grammar transformations that change the meaning of the sentence."]),
    f"<p>English Core students: see the {a('cbse-class-12-english-core-mock-papers.html', 'English Core practice papers')}.</p>",
    src("SecPart2/English_elective_SecP2_2026-27.pdf", "English Elective (001)")))

G["cbse-class-12-informatics-practices-practice-papers"] = dict(page="cbse-class-12-informatics-practices-practice-papers.html",
    title="Class 12 Informatics Practices — board paper guide 2026–27", html=guide(
    "How the Class 12 Informatics Practices paper works in 2026–27",
    "Informatics Practices (065) has a 70-mark theory paper and a 30-mark practical. Pandas with data visualisation and SQL carry 25 marks each — 50 of the 70.",
    "<h3>Marks by unit</h3>",
    table(["Unit", "Marks"], [["Data Handling using Pandas and Data Visualisation", "25"], ["Database Query using SQL", "25"],
                              ["Introduction to Computer Networks", "10"], ["Societal Impacts", "10"], ["<b>Theory total</b>", "<b>70</b>"]], num=(1,)),
    table(["Practical", "Marks"], [["Programs using Pandas and Matplotlib", "8"], ["SQL queries", "7"],
                                   ["Practical file (at least 15 Pandas, 4 Matplotlib programs and 15 SQL queries)", "5"],
                                   ["Project", "5"], ["Viva", "5"], ["<b>Total</b>", "<b>30</b>"]], num=(1,)),
    "<h3>How to use these practice papers</h3>",
    ol(["Take one full theory paper a week in 3 hours.",
        "Run every Pandas and SQL answer you got wrong — on your computer or in our coding labs — and compare the output with the expected one.",
        "Practise reading code: many questions ask for the output of a few lines, so trace them by hand first, then run them.",
        "Learn the networking and societal-impact terms with one example each; they are 20 quick marks.",
        "Before the practical, check that your file has every required program and that your project runs from start to finish on the school computer."]),
    "<h3>Where students lose marks</h3>",
    ul(["Mixing up loc and iloc, or forgetting that loc slicing includes the end label.",
        "Using WHERE where HAVING is needed after GROUP BY.",
        "Forgetting that aggregate functions skip NULL values.",
        "Charts without a title, axis labels or a legend when the question asks for them.",
        "Network answers that confuse topologies or devices (hub, switch, router)."]),
    f"<p>Practise Python and SQL in the browser in the {a('virtual-labs/computer-science/', 'computer science virtual labs')}.</p>",
    src("SecPart2/Informatics_Practices_SecP2_2026-27.pdf", "Informatics Practices (065)")))

G["cbse-class-12-physical-education-practice-papers"] = dict(page="cbse-class-12-physical-education-practice-papers.html",
    title="Class 12 Physical Education — board paper guide 2026–27", html=guide(
    "How the Class 12 Physical Education paper works in 2026–27",
    "Physical Education (048) has a 70-mark theory paper and a 30-mark practical assessed in school. The theory paper covers ten units, and many questions ask you to apply them to a real sporting situation.",
    "<h3>The ten units</h3>",
    ol(["Management of Sporting Events", "Children and Women in Sports", "Yoga as Preventive Measure for Lifestyle Disease",
        "Physical Education and Sports for Children with Special Needs", "Sports and Nutrition", "Test and Measurement in Sports",
        "Physiology and Injuries in Sports", "Biomechanics and Sports", "Psychology and Sports", "Training in Sports"]),
    "<h3>Practical (30 marks)</h3>",
    table(["Component", "Marks"], [["Physical fitness test", "6"], ["Proficiency in games and sports", "7"], ["Yogic practices", "7"],
                                   ["Record file", "5"], ["Viva", "5"], ["<b>Total</b>", "<b>30</b>"]], num=(1,)),
    "<h3>How to use these practice papers</h3>",
    ol(["Take one full paper a week in 3 hours.",
        "For every asana, learn its procedure, benefits and contraindications together — questions often ask for all three.",
        "Learn the fitness tests with what each one measures and how it is scored.",
        "Practise drawing fixtures (knock-out and league) until you can do one without errors in five minutes."]),
    "<h3>Where students lose marks</h3>",
    ul(["Knock-out fixtures with the wrong number of byes or byes placed in the wrong half.",
        "Asana answers that list benefits but forget contraindications.",
        "Biomechanics answers without a sporting example of the law or principle.",
        "Training-method answers that confuse interval, fartlek and circuit training.",
        "Long answers written as one block instead of clear points."]),
    f"<p>Other Class 12 subjects are in the {a('mock-zone/', 'Mock Zone')}.</p>",
    src("SecPart2/PhysicalEducation_SecP2_2026-27.pdf", "Physical Education (048)")))

G["cbse-class-12-bengali-practice-papers"] = dict(page="cbse-class-12-bengali-practice-papers.html",
    title="Class 12 Bengali — board paper guide 2026–27", html=guide(
    "How the Class 12 Bengali paper works in 2026–27",
    "Bengali (105) carries 80 marks in the written paper and 20 in school, for a project and for speaking and listening. Literature is the largest section, at 43 marks.",
    "<h3>Marks by section</h3>",
    table(["Section", "What is asked", "Marks"],
          [["A · Reading", "Two unseen passages with multiple-choice questions", "10"],
           ["B · Grammar", "Dhwanitattwa, Shabdarthotattwa, proverbs and idioms", "15"],
           ["C · Literature", "Prose, poetry, international poetry, drama (Nana Ranger Din) and the supplementary reader (Daakghar)", "43"],
           ["D · Creative writing", "Report writing and advertisement writing", "12"],
           ["<b>Written paper</b>", "", "<b>80</b>"], ["Internal", "Project (10) and speaking and listening (10)", "20"]], num=(2,)),
    "<p>Answer length matters: about 120–130 words for a 5-mark answer, 50–60 for 3 marks and 25–30 for 2 marks. Examiners reward answers that stay on the question and quote the text briefly, so plan each long answer in two or three lines before writing it.</p>",
    "<h3>How to use these practice papers</h3>",
    ol(["Write one paper a week by hand in 3 hours.",
        "Revise one prose piece or poem a day in the last month: the writer, the central idea and one line you can quote.",
        "Practise one report and one advertisement each week; both follow a fixed layout.",
        "Do a grammar set every week — it is 15 marks for exact rules."]),
    "<h3>Where students lose marks</h3>",
    ul(["Answers much longer or shorter than the word guide for the marks.",
        "Reports without a headline, place and date.",
        "Advertisements without the essential details (what, where, contact).",
        "Literature answers that summarise the text without answering the question.",
        "Spelling slips in otherwise correct answers."]),
    f"<p>Other Class 12 subjects are in the {a('mock-zone/', 'Mock Zone')}.</p>",
    src("SecPart2/Bengali_SecP2_2026-27.pdf", "Bengali (105)")))

G["pyq"] = dict(page="pyq/index.html", title="PYQ Zone — how to use previous-year questions", html=guide(
    "How to use JEE Main and NEET previous-year questions",
    "Previous-year questions show what the exam actually asks: the topics that come back, the level of difficulty and the traps examiners like. This zone adds one real JEE Main or NEET question every day, with its answer, a 10-second shortcut and the most common wrong answer explained.",
    "<h3>What each PYQ page gives you</h3>",
    ul(["The question exactly as asked, with the exam, year and shift.",
        "The answer, revealed only when you choose to see it.",
        "A shortcut that gets to the answer in seconds — and the full method, so you can check it.",
        "The trap: the option most students pick, and why it is wrong.",
        "A one-minute 3D video in English and in Hindi."]),
    "<h3>How to practise with PYQs</h3>",
    ol(["Try the question first with a timer — about 2 minutes for JEE Main, about 1 minute for NEET.",
        "Only then open the answer. If you were wrong, read the trap before the method: it usually shows the exact slip.",
        "Write the shortcut in a notebook under the chapter name; revise that notebook every Sunday.",
        "After every 10 PYQs from a chapter, take a timed test on that chapter to see whether the ideas stick."]),
    "<h3>Board exams and PYQs together</h3>",
    "<p>Most JEE Main and NEET questions are built on the Class 11 and 12 NCERT syllabus that the board exam also tests. Revising a chapter for the board and then doing its PYQs is the most efficient way to prepare for both.</p>",
    f"<p>For board practice, use the {a('mock-zone/', 'Mock Zone')}; for quick revision, the {a('formula-board/', 'formula board')}.</p>"))

G["weekly-focus"] = dict(page="weekly-focus/index.html", title="Weekly Focus — what it is and how to use it", html=guide(
    "How Weekly Focus works",
    "Every week, Weekly Focus picks one topic that CBSE board papers ask about again and again, and teaches it in one sitting: the idea, the reasoning a board answer needs, revision points, board-style questions and a short quiz.",
    "<h3>What a week's lesson contains</h3>",
    ul(["A real-life question that shows why the topic matters.",
        "The concept explained step by step, in NCERT terms.",
        "Revision points you can read again the night before the exam.",
        "Board-style questions with answers.",
        "An interactive quiz to check yourself."]),
    "<h3>How to use it</h3>",
    ol(["Read the lesson once without notes, then try the quiz.",
        "Write the revision points in your own notebook under the chapter name.",
        "Try the board-style questions on paper, then check the answers.",
        "Come back after a week and take the quiz again: if you still score well, the topic is learnt.",
        "If you score poorly the second time, read the concept section again and redo only the questions you missed."]),
    "<h3>Why one topic a week works</h3>",
    "<p>Board preparation fails most often not for lack of material but for lack of depth: students read many chapters once and remember little. One topic a week, studied properly and tested a week later, builds the kind of understanding the 30–50% of marks for application and analysis now reward. Over a school year that is around forty high-yield topics learnt for good.</p>",
    "<p>A new topic arrives each week across Class 10 and Class 12 subjects. Share the lesson with classmates — explaining a topic to someone else is one of the best ways to remember it.</p>",
    f"<p>For full chapters, see the {a('study-zone/', 'Study Zone')}; for practice papers, the {a('mock-zone/', 'Mock Zone')}.</p>"))


G["pyq-papers-today"] = dict(page="pyq-papers/today.html", title="Today's free mock papers — how to use them", html=guide(
    "How to use today's free mock papers",
    "Every day this page offers fresh CBSE-pattern practice papers as PDFs you can download and print — for Class 10 Mathematics and Science and Class 12 Physics, Chemistry, Mathematics and Biology. Each paper follows the current board pattern, so writing it is the closest thing to a board exam you can do at home.",
    "<h3>How to get the most from a paper</h3>",
    ol(["Print it, or open it on a second screen, and write your answers on paper — the board exam is handwritten, and your speed on paper is what counts.",
        "Set a timer for the full exam time: 3 hours for every subject listed here.",
        "Do not check a single answer until the time is up.",
        "Mark your paper honestly, then list each lost mark as a concept gap, a calculation slip or a missing step.",
        "Revise the concept gaps the same week, and take the next paper only after that."]),
    "<p>The subjects rotate, so check back daily: a different pair of papers is usually posted each day, and each one is a complete paper with every section of the board pattern rather than a short chapter test.</p>",
    "<h3>How often</h3>",
    "<p>One full paper per subject a week is enough for most of the year. In the last six weeks before the exam, move to two a week. More papers without reviewing your mistakes adds little: the review is where marks are won.</p>",
    "<h3>Online papers with instant answers</h3>",
    f"<p>If you would rather practise on screen, the {a('mock-zone/', 'Mock Zone')} has 15 papers per subject with answers shown as soon as you submit, and the {a('free-mock-papers/', 'free mock papers')} page collects every paper in one place.</p>"))


G["mock-zone"] = dict(page="mock-zone/index.html", title="Mock Zone — how to practise with board-pattern papers", html=guide(
    "How to get the most from the Mock Zone",
    "Every subject page in the Mock Zone has a set of full-length papers built on the CBSE 2026–27 pattern — the same sections, marks, question types and internal choices as the official sample paper. Writing full papers under exam conditions is the single most reliable way to raise board marks, because it trains speed, stamina and answer presentation together.",
    "<h3>What you will find inside each subject</h3>",
    ul(["Up to 15 practice papers, written so that questions do not repeat from paper to paper.",
        "A timer that runs for the real exam duration.",
        "Model answers and marking points shown after you submit, so you can mark your own work honestly.",
        "An exam guide on each page: marks by unit, the paper pattern and the mistakes that cost the most marks."]),
    "<h3>A simple plan that works</h3>",
    ol(["Choose your class group, then your subject.",
        "From now until six weeks before the exam, write one full paper per subject each week.",
        "After each paper, list every lost mark as a concept gap, a calculation slip or a missing step, and revise the concept gaps before the next paper.",
        "In the last six weeks, move to two papers a week and keep the same honest review."]),
    "<p>If you are short of time, a half paper (Sections A–C) under a strict timer is still far better practice than reading notes alone.</p>",
    f"<p>Revise first in the {a('study-zone/', 'Study Zone')}, then come back to the Mock Zone to test yourself.</p>"))

G["mock-zone-classes-9-10"] = dict(page="mock-zone/classes-9-10.html", title="Mock Zone Class 10 — choosing and using the papers", html=guide(
    "Class 10 practice papers: where to start",
    "These pages cover the Class 10 board subjects: Science, Mathematics Standard and Basic, Social Science, English Language and Literature, English Communicative, Hindi Course A, Computer Applications and Artificial Intelligence. Each follows the CBSE 2026–27 paper pattern for that subject.",
    "<h3>Which subjects to practise first</h3>",
    ul(["<b>Mathematics and Science</b> — 80-mark papers with the most problem-solving; regular timed practice makes the biggest difference here.",
        "<b>Social Science</b> — half of the 2026–27 paper rewards analysis and evaluation, so practise writing structured 3- and 5-mark answers, plus the map.",
        "<b>English and Hindi</b> — practise the writing formats (letters, analytical paragraphs) on paper; they are quick marks once the format is automatic."]),
    "<h3>Two board exams from 2026</h3>",
    "<p>Class 10 now has a compulsory main board exam in February and an optional second exam in May to improve up to three subjects. Both cover the full syllabus, so the same papers prepare you for either attempt.</p>",
    "<h3>Mathematics: Standard or Basic?</h3>",
    "<p>Both have the same syllabus and paper pattern; Standard asks for more problem-solving. Choose Standard if you plan to take Mathematics in Class 11.</p>",
    "<h3>Make every paper count</h3>",
    "<p>Write the paper in one sitting with the timer running, then mark it honestly against the model answers. Note each lost mark as a concept gap, a calculation slip or a missing step, and revise the concept gaps before the next paper. One carefully reviewed paper a week does more than three papers rushed through.</p>",
    f"<p>Need to revise a chapter first? Open the {a('notes/class-10/science/', 'Class 10 Science notes')} or the {a('notes/class-10/maths/', 'Class 10 Maths notes')}.</p>"))

G["mock-zone-classes-11-12"] = dict(page="mock-zone/classes-11-12.html", title="Mock Zone Class 12 — choosing and using the papers", html=guide(
    "Class 12 practice papers: where to start",
    "These pages cover the Class 12 board subjects, from Physics, Chemistry, Mathematics and Biology to English, Computer Science, Informatics Practices, Physical Education and Bengali. Every paper follows the CBSE 2026–27 design for its subject.",
    "<h3>Science students: plan the three big papers</h3>",
    ul(["<b>Physics and Chemistry</b> — 70-mark theory papers with 33 questions in five sections; about a third of the marks test applying a concept in a new situation.",
        "<b>Mathematics</b> — 80 marks, with Calculus alone worth 35; accuracy in standard questions brings the quickest gains.",
        "<b>Biology</b> — 70 marks; Genetics and Evolution carries 20 and rewards exact NCERT terms and labelled diagrams."]),
    "<h3>Preparing for boards and entrance exams together</h3>",
    "<p>JEE Main and NEET questions are built on the same Class 11–12 NCERT syllabus. Write a board paper each week, and add the daily previous-year questions in the PYQ Zone for the entrance-exam angle.</p>",
    "<h3>Make every paper count</h3>",
    ol(["Write the full paper in one sitting with the timer.",
        "Mark it honestly against the model answers.",
        "Revise the chapters behind your lost marks before the next paper."]),
    "<p>Keep a single notebook of every mistake from every paper, grouped by chapter. In the final fortnight, revising that notebook is worth more than starting new material, because it targets exactly the questions you are most likely to get wrong.</p>",
    f"<p>Start with the {a('cbse-class-12-physics-mock-papers.html', 'Class 12 Physics papers')} or the {a('pyq/', 'PYQ Zone')}.</p>"))

G["study-zone"] = dict(page="study-zone/index.html", title="Study Zone — how to revise a chapter well", html=guide(
    "How to use the Study Zone",
    "The Study Zone is where you learn a chapter properly before you test yourself. For each subject it brings together chapter notes written to the CBSE 2026–27 syllabus, formula summaries, quizzes and links to the matching practice papers and virtual labs.",
    "<h3>A four-step way to revise any chapter</h3>",
    ol(["<b>Read</b> the NCERT chapter once, then the chapter notes, which put the ideas in order and add the reasoning a board answer needs.",
        "<b>Recall</b>: close the notes and write the key definitions, formulas and diagrams from memory.",
        "<b>Practise</b> the worked board questions — cover the model answer and attempt it first.",
        "<b>Test</b>: take a quiz or a full paper in the Mock Zone within a week."]),
    "<h3>What makes these notes different</h3>",
    ul(["Only what the 2026–27 syllabus examines — deleted topics are left out.",
        "Labelled diagrams in the form CBSE asks you to draw them.",
        "A common-mistakes table for every chapter: what students write, and what earns the marks."]),
    "<h3>Learning beyond the notes</h3>",
    "<p>Some ideas are easier to see than to read. Pair the notes with the Virtual Labs for practical-based chapters, the formula board for quick revision, and the Weekly Knowledge Booster for the assertion–reason and case-based questions that now make up a large part of every paper.</p>",
    f"<p>Choose your class group above, or go straight to the {a('notes/class-12/physics/', 'Class 12 Physics notes')}.</p>"))

G["study-zone-classes-9-10"] = dict(page="study-zone/classes-9-10.html", title="Study Zone Class 10 — what to study and how", html=guide(
    "Studying for Class 10 boards with these resources",
    "Class 10 is the first board exam, and the subjects with the most marks to gain from steady revision are Science and Mathematics. These pages give you chapter notes, formulas and practice for each Class 10 subject on the CBSE 2026–27 syllabus.",
    "<h3>Where the marks are</h3>",
    ul(["<b>Science</b>: Chemistry and Biology carry 25 marks each in the 80-mark paper — half the theory marks.",
        "<b>Mathematics</b>: Algebra is the largest unit at 20 marks, then Geometry at 15.",
        "<b>Social Science</b>: four disciplines of 20 marks each, including 5 marks of map work."]),
    "<h3>A weekly rhythm</h3>",
    ol(["Two chapters a week per main subject: read, then make your own one-page summary.",
        "One timed practice paper per subject every week from the Mock Zone.",
        "Ten minutes a day on the formula and definition lists — little and often beats long sessions."]),
    "<p>With two board exams from 2026 (February, and an optional May exam to improve up to three subjects), steady preparation now pays off twice.</p>",
    "<p>Language papers reward practice too: write one letter or analytical paragraph a week, and check it against the format and word limit. These are dependable marks once the format becomes automatic.</p>",
    f"<p>Start with the {a('notes/class-10/science/', 'Class 10 Science notes')} or the {a('notes/class-10/maths/', 'Class 10 Maths notes')}.</p>"))

G["study-zone-classes-11-12"] = dict(page="study-zone/classes-11-12.html", title="Study Zone Class 12 — what to study and how", html=guide(
    "Studying for Class 12 boards with these resources",
    "Class 12 marks decide college admissions, and the core science subjects reward deep understanding over memorising. These pages collect chapter notes, formulas and revision material for Class 12 subjects, all on the CBSE 2026–27 syllabus.",
    "<h3>High-weight areas to master first</h3>",
    ul(["<b>Physics</b>: Optics with EM waves (18 marks) and Magnetism with EMI and AC (17).",
        "<b>Chemistry</b>: Electrochemistry (9) and Aldehydes, Ketones and Carboxylic Acids (8); physical chemistry is about a third of the paper.",
        "<b>Mathematics</b>: Calculus, 35 of the 80 marks.",
        "<b>Biology</b>: Genetics and Evolution, 20 of the 70 marks."]),
    "<h3>Board and entrance preparation together</h3>",
    "<p>Revise a chapter for the board, then try its JEE Main or NEET previous-year questions: the syllabus is the same, and the shift from board-style to MCQ-style thinking is best made chapter by chapter.</p>",
    "<h3>A weekly rhythm for Class 12</h3>",
    ol(["Finish two chapters a week in each main subject: read, summarise on one page, and practise the worked questions.",
        "Write one full practice paper per subject every week from the Mock Zone, with the timer.",
        "Spend ten minutes a day on formulas, reactions and definitions — short daily revision keeps them ready for the exam.",
        "Before each school test, revise from your own mistakes list rather than rereading whole chapters."]),
    f"<p>Start with the {a('notes/class-12/physics/', 'Class 12 Physics notes')}, the {a('notes/class-12/chemistry/', 'Chemistry notes')} or the {a('pyq/', 'PYQ Zone')}.</p>"))

G["virtual-labs"] = dict(page="virtual-labs/index.html", title="Virtual Labs — how they help with practicals", html=guide(
    "How to use the Virtual Labs",
    "The Virtual Labs let you perform CBSE practicals on screen: set up the apparatus, change one variable, take readings and record them in an observation table, as you would in the school laboratory. They are made for revision and understanding, not to replace your practical classes.",
    "<h3>What each lab includes</h3>",
    ul(["The aim, apparatus, theory, procedure, precautions and sources of error.",
        "An interactive set-up driven by the real law, reaction or algorithm, with realistic small errors in readings.",
        "An observation table you fill in, with a check that explains what went wrong.",
        "Graphs where the practical needs them, the result with percentage error, and viva questions.",
        "A printable practical record."]),
    "<h3>Getting ready for the practical exam</h3>",
    ol(["Do the virtual experiment once before the school practical, to know the steps.",
        "Answer the viva questions aloud — the viva carries marks in every science practical.",
        "Before the exam, redo the labs you found hardest and check your record file against the printable record."]),
    "<p>New and rebuilt labs are added every week across Physics, Chemistry, Biology, Mathematics, Computer Science and AI.</p>",
    "<p>The labs work on a phone as well as a computer, and your progress is remembered on your device, so you can start an experiment in class and finish it at home.</p>",
    f"<p>Start with the {a('virtual-labs/physics/', 'physics labs')} or the {a('virtual-labs/chemistry/', 'chemistry labs')}.</p>"))

G["booster"] = dict(page="booster/index.html", title="Weekly Knowledge Booster — how to use it", html=guide(
    "How to use the Weekly Knowledge Booster",
    "Every Monday the Booster takes one chapter per subject and sets the question types CBSE now uses most: assertion–reason, case studies, higher-order thinking (HOTS), competency-based and knowledge questions — 56 in all, each with a model answer.",
    "<h3>Why these question types</h3>",
    "<p>CBSE's 2026–27 papers give 30–50% of the marks to applying, analysing and evaluating. Assertion–reason and case-based questions test exactly that, and they are where many students lose easy marks by reading too quickly.</p>",
    "<h3>A 45-minute weekly routine</h3>",
    ol(["Do the 10 assertion–reason questions in 10 minutes; check each against its explanation, not just the letter.",
        "Do two of the four case studies with a timer, writing full answers.",
        "Pick five HOTS questions and plan each answer in two or three lines.",
        "Note every question you got wrong under the chapter name; revisit that list before the next test."]),
    "<p>You can practise online or print the set. Past weeks stay available, so you can work through earlier chapters too.</p>",
    "<h3>Reading assertion–reason questions correctly</h3>",
    "<p>Decide first whether the assertion is true, then whether the reason is true, and only then whether the reason actually explains the assertion. Most wrong answers come from skipping the last step: two true statements are not automatically linked.</p>",
    f"<p>For full papers, go to the {a('mock-zone/', 'Mock Zone')}; to revise a chapter, the {a('study-zone/', 'Study Zone')}.</p>"))

for k, v in G.items():
    (D / f"{k}.json").write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n")
print(len(G), "guides written")
