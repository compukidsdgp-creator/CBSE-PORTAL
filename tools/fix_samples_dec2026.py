"""One-off (9 Dec 2026): corrections after a full check of the "Sample questions with answers" on the Mock Zone pages,
plus the same errors in the older pages' own question pools and in the Chemistry bank. Run once from the repo root.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
E = html.escape


def mcq(n, q, opts, letter, expl=""):
    i = "ABCD".index(letter)
    lis = "".join(f"<li>{E(o)}</li>" for o in opts)
    tail = f" — {E(expl)}" if expl else ""
    return (f'<details><summary>Q{n}. {E(q)}</summary><ol type="A">{lis}</ol>'
            f'<p class="sc-ans"><b>Answer: ({letter}) {E(opts[i])}</b>{tail}</p></details>')


def sa(n, q, ans):
    return f'<details><summary>Q{n}. {E(q)}</summary><p class="sc-ans"><b>Model answer:</b> {E(ans)}</p></details>'


def edit_samples(page, changes, drop=()):
    p = ROOT / page
    s = p.read_text(encoding="utf-8")
    m = re.search(r'<section class="sc-wrap".*?</section>', s, re.S)
    sec = m.group(0)
    items = re.findall(r"<details>.*?</details>", sec, re.S)
    for idx, new in changes.items():
        items[idx - 1] = new
    keep = [it for k, it in enumerate(items, 1) if k not in drop]
    keep = [re.sub(r"<summary>Q\d+\.", f"<summary>Q{k}.", it, count=1) for k, it in enumerate(keep, 1)]
    first, last = sec.index("<details>"), sec.rindex("</details>") + len("</details>")
    p.write_text(s[:m.start()] + sec[:first] + "".join(keep) + sec[last:] + s[m.end():], encoding="utf-8")


def replace(page, pairs):
    p = ROOT / page
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            raise SystemExit(f"{page}: not found: {old[:70]}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")


def js(s):
    return s.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')


def pool_item(page, starts_with, new_obj):
    p = ROOT / page
    t = p.read_text(encoding="utf-8")
    i = t.find('{q:"' + starts_with)
    if i < 0:
        raise SystemExit(f"{page}: pool item not found: {starts_with[:60]}")
    depth, j, instr, esc = 0, i, False, False
    while True:
        ch = t[j]
        if instr:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == '"': instr = False
        else:
            if ch == '"': instr = True
            elif ch == "{": depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0: break
        j += 1
    p.write_text(t[:i] + new_obj + t[j + 1:], encoding="utf-8")


# ── Class 12 Physics ─────────────────────────────────────────────────────────
PH = "cbse-class-12-physics-mock-papers.html"
edit_samples(PH, {
    3: mcq(3, "A solid metallic cylinder is placed in a uniform magnetic field with its axis parallel to the field. If the field changes with time, the induced (eddy) currents in the cylinder flow:",
           ["along its axis", "in circular paths around its axis", "nowhere — no current is induced", "only along the curved surface, parallel to the axis"], "B",
           "the flux through every circular loop perpendicular to the axis changes, so an emf is induced around such loops and eddy currents circulate about the axis (Faraday–Lenz)."),
    8: mcq(8, "A superconductor placed in a magnetic field is cooled below its critical temperature. The magnetic field inside it:",
           ["increases", "stays the same", "becomes zero — the field is expelled", "reverses direction"], "C",
           "below the critical temperature a superconductor behaves as a perfect diamagnet and expels the magnetic field from its interior (Meissner effect)."),
    9: sa(9, "An electromagnetic wave of frequency ν = 10¹⁸ Hz travels through a medium at a speed of 2 × 10⁸ m/s. Find (i) the refractive index of the medium, (ii) the angular frequency ω.",
          "(i) n = c/v = (3 × 10⁸)/(2 × 10⁸) = 1.5\n(ii) ω = 2πν = 2π × 10¹⁸ ≈ 6.28 × 10¹⁸ rad/s. A frequency of 10¹⁸ Hz lies in the X-ray region."),
    11: sa(11, "[CBQ] Doping Silicon at a Chip Fab\nA semiconductor fab receives extremely pure silicon wafers. Engineers add tiny, controlled amounts of impurity atoms (about 1 impurity atom per 10⁷ silicon atoms) to create n-type and p-type regions.\n(i) Name one impurity used to make n-type silicon and state its valency. [1m]\n(ii) Why does a doped wafer conduct far better than pure silicon at room temperature, though the impurity is only 1 part in 10⁷? [1m]\n(iii) In p-type silicon, which charge carriers are in majority? Is the crystal as a whole charged? [1m]\n(iv) Where does the donor energy level lie in the energy band diagram of n-type silicon? [1m]",
           "(i) Phosphorus (or arsenic/antimony) — pentavalent (valency 5).\n(ii) Each donor atom easily gives one free electron at room temperature; 1 in 10⁷ of about 5 × 10²⁸ Si atoms per m³ gives about 5 × 10²¹ electrons per m³, far more than the intrinsic carrier density (about 10¹⁶ m⁻³).\n(iii) Holes are the majority carriers. The crystal is electrically neutral overall: the charge of the holes is balanced by the fixed negative acceptor ions.\n(iv) Just below the bottom of the conduction band (about 0.01–0.05 eV below it), inside the band gap."),
})
replace(PH, [("Permittivity of medium (C ∝ ε/K).", "Dielectric constant K of the medium between the plates (C ∝ K)."),
             ("Modern Physics and more with detai. Every paper", "Modern Physics and more, with detailed answers. Every paper")])

# ── Class 12 Chemistry ───────────────────────────────────────────────────────
CH = "cbse-class-12-chemistry-mock-papers.html"
edit_samples(CH, {
    2: mcq(2, "The IUPAC name of [Co(NH₃)₄Cl₂]⁺ is:",
           ["tetraamminedichloridocobalt(III) ion", "tetraaminedichlorocobalt(II) ion", "diamminetetrachlorocobaltate(III)", "tetrachlorodiamminecobalt(III)"], "A",
           "ligands in alphabetical order — ammine before chlorido; oxidation state of Co: x + 4(0) + 2(−1) = +1, so x = +3. The complex is a cation, so the name ends in cobalt(III) ion."),
    8: mcq(8, "The most common and stable oxidation state shown by the lanthanoids is:", ["+2", "+3", "+4", "+6"], "B",
           "all lanthanoids show +3; a few also show +2 (Eu, Yb) or +4 (Ce, Tb) when this gives an empty, half-filled or filled 4f subshell."),
    9: sa(9, "State Kohlrausch's law of independent migration of ions. How is it used to find the limiting molar conductivity of acetic acid?",
          "Kohlrausch's law: the limiting molar conductivity of an electrolyte is the sum of the limiting molar conductivities of its cation and anion, Λ°m = ν₊λ°₊ + ν₋λ°₋.\nAcetic acid is a weak electrolyte, so Λ°m cannot be found by extrapolation. Using strong electrolytes: Λ°m(CH₃COOH) = Λ°m(CH₃COONa) + Λ°m(HCl) − Λ°m(NaCl)."),
    10: sa(10, "(i) What is meant by the limiting molar conductivity of an electrolyte? (ii) Explain the significance of linkage isomerism with an example. (iii) Why do transition metals form coloured compounds?",
           "(i) Limiting molar conductivity (Λ°m) is the molar conductivity when the concentration approaches zero (infinite dilution), where the ions no longer interact with each other.\n(ii) Linkage isomers: an ambidentate ligand bonds through different atoms. [Co(NH₃)₅NO₂]²⁺ (N-bonded nitro) vs [Co(NH₃)₅ONO]²⁺ (O-bonded nitrito).\n(iii) Transition metal ions have partially filled d orbitals. d–d transitions absorb part of visible light, and the complementary colour is seen."),
})
SALT_OLD = "(i) Without salt bridge: charge builds up — anode becomes +ve (Zn²⁺ accumulate) and cathode −ve → cell potential drops to zero."
SALT_NEW = "(i) Without a salt bridge, the solution around the anode becomes positively charged (excess Zn²⁺) and the solution around the cathode negatively charged (excess SO₄²⁻), which stops the flow of electrons."
replace(CH, [(SALT_OLD, SALT_NEW)])
bank = ROOT / "mockzone_bank" / "cbse-class-12-chemistry-mock-papers.json"
bank.write_text(bank.read_text(encoding="utf-8").replace(SALT_OLD, SALT_NEW), encoding="utf-8")

# ── Class 12 Biology ─────────────────────────────────────────────────────────
replace("cbse-class-12-biology-mock-papers.html", [
    ("Agrobacterium tumefaciens is used as a natural genetic engineer. A gene of interest without the Ti plasmid is introduced into Agrobacterium. What happens?",
     "Agrobacterium tumefaciens is used as a natural genetic engineer. If the Agrobacterium strain used has lost its Ti plasmid, what happens when it infects plant cells?"),
    ("the number showing hybrid (Aa) phenotype:", "the number with the heterozygous (Aa) genotype:"),
    ("(ii) Identify type of mutation in each DNA sequence and state effect:\n   (a) 3&#x27;–TACAAAAAGAAGAAAAAGAAATT–5&#x27;",
     "(ii) Sequence (a) is part of a normal template strand and (b) is the same stretch after a mutation. Identify the mutation and state its effect:\n   (a) 3&#x27;–TACAAAAAGAAGAAAAAGAAATT–5&#x27;"),
    ("(ii) (a) Point mutation (substitution) — single nucleotide changed; may alter one amino acid (missense) or create stop codon (nonsense).\n(b) Deletion/Frameshift mutation — one nucleotide deleted; changes reading frame of all downstream codons → drastically alters protein.",
     "(ii) (b) has one base fewer than (a): one A has been deleted near the end. This is a frameshift (deletion) mutation — every codon read after the deletion changes (here AAA becomes AAT), so the amino acids from that point on are altered and the protein may not work."),
])

# ── Class 10 Mathematics Standard ────────────────────────────────────────────
MS = "cbse-class-10-maths-standard-mock-tests.html"
replace(MS, [('{q:"If HCF(a,b) = 12 and a × b = 1800, then LCM(a,b) = ?",opts:["A. 150","B. 90","C. 180","D. 216"],ans:"A. 150 — LCM = (a×b)/HCF = 1800/12 = 150"}',
              '{q:"If HCF(a,b) = 12 and a × b = 2160, then LCM(a,b) = ?",opts:["A. 150","B. 90","C. 180","D. 216"],ans:"C. 180 — LCM = (a×b)/HCF = 2160/12 = 180"}')])
edit_samples(MS, {
    1: mcq(1, "If HCF(a,b) = 12 and a × b = 2160, then LCM(a,b) = ?", ["150", "90", "180", "216"], "C", "LCM = (a × b)/HCF = 2160/12 = 180."),
    2: mcq(2, "The graph of y = p(x), where p(x) is a polynomial, is given. The number of zeroes of p(x) is the number of points at which the graph:",
           ["lies above the x-axis", "meets the y-axis", "cuts or touches the x-axis", "turns"], "C",
           "the zeroes of p(x) are the x-coordinates of the points where the graph cuts or touches the x-axis."),
})

# ── Class 10 Mathematics Basic ───────────────────────────────────────────────
p = ROOT / "cbse-class-10-maths-basic-mock-tests.html"
t = p.read_text(encoding="utf-8")
t2 = t.replace("(ii) Mode: 65 appears 2×, 70 appears 2×, 72 appears 2× → three modes: 65, 70, 72 [bimodal analysis — or 'no single mode']",
               "(ii) Mode: 65, 70 and 72 each occur twice and no score occurs more often, so the data has three modes — 65, 70 and 72 (no single mode)")
t2 = t2.replace("(ii) Mode: 65 appears 2×, 70 appears 2×, 72 appears 2× → three modes: 65, 70, 72 [bimodal analysis — or &#x27;no single mode&#x27;]",
                "(ii) Mode: 65, 70 and 72 each occur twice and no score occurs more often, so the data has three modes — 65, 70 and 72 (no single mode)")
if t2 == t:
    raise SystemExit("maths basic mode text not found")
p.write_text(t2, encoding="utf-8")

# ── Class 10 Social Science ──────────────────────────────────────────────────
PRINT_Q = "Explain any three ways in which the print revolution changed the lives of people in Europe."
PRINT_A = ("1. A new reading public: books became cheaper and more plentiful, so far more people could buy them; for those who could not read, books were read aloud in villages and taverns.\n"
           "2. Ideas spread and could be debated: printed tracts carried new ideas widely and quickly — Martin Luther's Ninety-Five Theses (1517) were printed in thousands and helped begin the Protestant Reformation.\n"
           "3. Fear and control: authorities and the Church feared that printing spread rebellious and irreligious ideas; the Roman Church began an Index of Prohibited Books (1558).\n"
           "4. Literacy rose: by the end of the 18th century literacy reached 60–80% in parts of Europe, and reading mania created demand for almanacs, ballads and newspapers.")
SS = "cbse-class-10-social-science-mock-tests.html"
pool_item(SS, "Explain three reasons why novel became a popular literary form", '{q:"' + PRINT_Q + '",ans:"' + js(PRINT_A) + '"}')
p = ROOT / SS
t = p.read_text(encoding="utf-8")
t = t.replace("nuclear power (sometimes classified separately)", "and firewood")
t = t.replace("Non-conventional sources: renewable, environmentally friendly, infinite. Examples: solar energy (solar panels), wind energy (wind farms), tidal energy, geothermal, biogas.",
              "Non-conventional sources: mostly renewable and less polluting. Examples: solar energy, wind energy, tidal energy, geothermal energy, biogas and nuclear (atomic) energy — NCERT lists nuclear energy as non-conventional.")
t = t.replace("with chapter-wise ques. Every paper", "with chapter-wise questions. Every paper")
p.write_text(t, encoding="utf-8")
edit_samples(SS, {9: sa(9, PRINT_Q, PRINT_A)})

# ── Class 10 Science (about text) ────────────────────────────────────────────
replace("cbse-class-10-science-mock-tests.html", [("and more chapter-wise prac. Every paper", "and more, chapter-wise practice. Every paper")])

# ── Class 12 Informatics Practices ───────────────────────────────────────────
IP = "cbse-class-12-informatics-practices-practice-papers.html"
HP = ("Hacking: gaining unauthorised access to a computer, network or account, for example by exploiting weak passwords or software flaws. Stay safe: use strong, different passwords, enable two-factor authentication and keep software updated.\n"
      "Phishing: tricking a person into revealing sensitive information (passwords, card details, OTPs) through fake emails, messages or websites that look genuine. Stay safe: never click unknown links or share OTPs; check the sender and the website address.")
replace(IP, [("SELECT INSTR('Informatics', 'ma');  -- Output: 5", "SELECT INSTR('Informatics', 'ma');  -- Output: 6")])
pool_item(IP, "Intellectual property rights include",
          '{q:"Intellectual property rights include:",opts:["A. Copyrights only","B. Trademarks only","C. Patents only","D. Copyrights, patents and trademarks"],ans:"D. Copyrights, patents and trademarks",exp:"Intellectual property is protected through copyrights (creative works), patents (inventions) and trademarks (brand names and logos)."}')
pool_item(IP, "Distinguish between Active and Passive threats",
          '{q:"Differentiate between hacking and phishing. Suggest one way to stay safe from each.",ans:"' + js(HP) + '"}')
edit_samples(IP, {
    3: mcq(3, "Intellectual property rights include:", ["Copyrights only", "Trademarks only", "Patents only", "Copyrights, patents and trademarks"], "D",
           "intellectual property is protected through copyrights (creative works), patents (inventions) and trademarks (brand names and logos)."),
    9: sa(9, "Differentiate between hacking and phishing. Suggest one way to stay safe from each.", HP),
})

# ── Class 12 Physical Education ──────────────────────────────────────────────
PE = "cbse-class-12-physical-education-practice-papers.html"
LEAGUE = ("League (round robin) tournament: every team plays every other team; in a single league the number of matches is N(N − 1)/2. Points are usually 2 for a win, 1 for a draw and 0 for a loss, and the team with the most points wins.\n"
          "Methods of drawing fixtures: (i) Cyclic method — one team is kept fixed and the others rotate clockwise each round; with an odd number of teams a bye is added. (ii) Staircase method — fixtures are written in a staircase pattern, team 1 against all others, then team 2 against the rest, and so on; no byes are needed. (A tabular method can also be used.)")
DIAB = ("Yoga helps manage diabetes by improving blood flow to the abdominal organs, supporting the working of the pancreas, reducing stress and helping weight control.\n"
        "(i) Ardha Matsyendrasana (half spinal twist): sit with legs stretched, bend the right leg and place the foot beside the left knee, twist the trunk to the right holding the right ankle with the left hand; hold and repeat on the other side. It massages the abdominal organs, including the pancreas.\n"
        "(ii) Paschimottanasana (seated forward bend): sit with legs stretched together, inhale and raise the arms, exhale and bend forward to hold the toes, keeping the knees straight. It stretches the back and compresses the abdomen, toning the abdominal organs.\n"
        "Other asanas listed for diabetes: Bhujangasana, Pavanmuktasana and Kapalabhati.")
pool_item(PE, "Which asana is recommended for managing diabetes",
          '{q:"Which asana is recommended for managing diabetes?",opts:["A. Ardha Matsyendrasana","B. Shavasana","C. Tadasana","D. Makarasana"],ans:"A. Ardha Matsyendrasana",exp:"Ardha Matsyendrasana is in the CBSE list of asanas for diabetes (with Paschimottanasana, Bhujangasana, Pavanmuktasana and others); the twist massages the abdominal organs, including the pancreas."}')
pool_item(PE, "Explain league tournament with any two methods", '{q:"Explain league tournament with any two methods of its organisation.",ans:"' + js(LEAGUE) + '"}')
pool_item(PE, "Explain the benefits of yoga asanas for diabetes", '{q:"Explain the benefits of yoga asanas for diabetes. Name and describe any two asanas.",ans:"' + js(DIAB) + '"}')
edit_samples(PE, {2: sa(2, "Explain league tournament with any two methods of its organisation.", LEAGUE),
                  4: sa(4, "Explain the benefits of yoga asanas for diabetes. Name and describe any two asanas.", DIAB)})

# ── Class 10 Computer Applications (2026–27: networking, HTML, cyber ethics only) ──
edit_samples("cbse-class-10-computer-applications-mock-tests.html", {
    1: mcq(1, "Which device forwards data packets between different networks, such as a home network and the internet?", ["Hub", "Repeater", "Router", "Modem"], "C",
           "a router reads the destination address of each packet and forwards it to the right network."),
    4: mcq(4, "Which protocol is used to transfer web pages from a web server to a browser?", ["FTP", "HTTP", "SMTP", "POP3"], "B",
           "HTTP (HyperText Transfer Protocol) carries web pages; FTP transfers files, SMTP sends email and POP3 receives email."),
    5: mcq(5, "Which attribute of the <img> tag gives text to show if the image cannot be displayed?", ["src", "alt", "title", "href"], "B",
           "alt gives alternative text, read by screen readers and shown when the image does not load; src gives the image file."),
    6: mcq(6, "Which of the following is an example of plagiarism?", ["Quoting a source with credit", "Copying someone's work and presenting it as your own", "Sharing your own photo", "Using open-source software as its licence allows"], "B",
           "plagiarism is using another person's words, ideas or work without giving them credit."),
    7: mcq(7, "Which attribute makes a table cell span across two columns?", ['rowspan="2"', 'colspan="2"', 'span="2"', 'cols="2"'], "B",
           "colspan merges cells across columns; rowspan merges cells down rows."),
    10: sa(10, 'Write HTML code to display an ordered list of three subjects numbered with capital letters (A, B, C), followed by an image named school.jpg with the alternative text "Our school".',
           '<ol type="A">\n  <li>Science</li>\n  <li>Mathematics</li>\n  <li>English</li>\n</ol>\n<img src="school.jpg" alt="Our school">\n\ntype="A" numbers the list A, B, C; src names the image file and alt gives the alternative text.'),
    11: sa(11, "What is netiquette? Give any three rules of netiquette a student should follow online.",
           "Netiquette is good manners and responsible behaviour while communicating on the internet.\n(i) Be polite and respectful; do not use offensive language or bully anyone.\n(ii) Do not share other people's personal information or photos without permission.\n(iii) Do not type in all capital letters (it reads as shouting) and do not spam groups with forwards.\n(iv) Respect copyright: give credit when you use someone else's work."),
    12: sa(12, "Case Study — Cyber Safety\nRiya receives an email saying she has won a prize and must click a link and enter her bank details within an hour.\n(i) What kind of cyber crime is this? [1m]\n(ii) Give two signs that the email is fake. [1m]\n(iii) What should Riya do? [1m]\n(iv) Name one other cyber crime and explain it in one line. [1m]",
           '(i) Phishing — a fake message designed to steal personal or bank information.\n(ii) Any two: a prize she never entered for; urgency ("within an hour"); asking for bank details; an unknown sender or a suspicious link address.\n(iii) Not click the link or reply; delete the email or report it as spam/phishing, and tell a parent or teacher.\n(iv) Any one, e.g. cyber bullying — harassing or insulting someone online; or hacking — gaining unauthorised access to someone\'s computer or account.'),
})

# ── Class 12 Bengali ─────────────────────────────────────────────────────────
edit_samples("cbse-class-12-bengali-practice-papers.html", {
    2: mcq(2, "'তার সঙ্গে' রচনাটি কোন ধরনের?", ["একটি উপন্যাস", "একটি প্রবন্ধ", "একটি কবিতা", "একটি নাটক"], "C",
           "'তার সঙ্গে' পাঠ্যসূচির আন্তর্জাতিক কবিতা অংশের একটি কবিতা।"),
    4: mcq(4, "'ডাকঘর' নাটকের মূল বিষয় কোনটি?", ["নগর জীবনের সংকট", "রাজনৈতিক আন্দোলন", "ঘরে বন্দি অসুস্থ শিশু অমলের বাইরের জগৎ ও মুক্তির জন্য আকুলতা", "ঐতিহাসিক ঘটনাপ্রবাহ"], "C",
           "কবিরাজের নির্দেশে ঘরে বন্দি অমল জানালা দিয়ে বাইরের মানুষ ও জগতের সঙ্গে যোগ খোঁজে; তার মুক্তির আকাঙ্ক্ষাই নাটকের কেন্দ্র।"),
    8: mcq(8, "'ডাকঘর' নাটকে অমল কে?", ["গ্রামের ডাক্তারের ছেলে", "মাধব দত্তের স্ত্রীর গ্রাম-সম্পর্কের অনাথ ভাইপো", "শহর থেকে আসা ছাত্র", "জমিদারের কর্মচারী"], "B"),
    9: sa(9, "'আদরিণী' গল্পে জয়রামবাবুর সামাজিক পরিচয় কী ছিল?", "জয়রাম মুখোপাধ্যায় ছিলেন গ্রামের পরিচিত মোক্তার এবং হাতি 'আদরিণী'র মালিক। মোক্তার হিসেবে গ্রামে তাঁর যথেষ্ট সম্মান ও প্রতিপত্তি ছিল।"),
    12: sa(12, "'বড় হলে আমি রাজার ডাকহরকরা হব।' — বক্তা কখন এই ইচ্ছে প্রকাশ করেছিল?",
           "রবীন্দ্রনাথ ঠাকুরের 'ডাকঘর' নাটকে কথাটি অমলের। প্রহরীর কাছে অমল শোনে যে সামনের বড় বাড়িতে রাজার নতুন ডাকঘর বসেছে, সেখানে রাজার কাছ থেকে চিঠি আসে, একদিন অমলের নামেও চিঠি আসতে পারে। ডাকহরকরারা রাজার চিঠি নিয়ে ঘরে ঘরে, দেশে দেশে ঘোরে — একথা শুনেই অমল বড় হয়ে রাজার ডাকহরকরা হওয়ার ইচ্ছে প্রকাশ করে।"),
}, drop=(1, 3, 5, 6, 7, 10, 11))

print("all fixes applied")
