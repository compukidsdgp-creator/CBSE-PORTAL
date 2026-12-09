#!/usr/bin/env python3
"""Builds test-centre/papers/jee-main-demo.json — the PROTOTYPE paper for the JEE/NEET Test Centre.

Section A items are verified PYQs taken unchanged from the owner's bank; Section B numerical items are
CBSEMock originals (answers computed below). Text is turned into light HTML (superscripts / subscripts).
"""
import json
import math
import re
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "pyq_src" / "Verified_PYQs_Master_Bank-v3.xlsx"
OUT = ROOT / "test-centre" / "papers" / "jee-main-demo.json"

PICK = {"Physics": [61, 62, 63, 64, 65, 66, 67, 68],
        "Chemistry": [69, 70, 71, 72, 74, 75, 76, 78],
        "Mathematics": [95, 96, 97, 98, 99, 100, 101, 102]}

HAND = {  # exact strings → HTML (chemistry notation the general rules cannot know)
    "[Fe(NH3)6]Br2": "[Fe(NH<sub>3</sub>)<sub>6</sub>]Br<sub>2</sub>", "[Fe(en)3]Cl3": "[Fe(en)<sub>3</sub>]Cl<sub>3</sub>",
    "K4[Fe(CN)6]": "K<sub>4</sub>[Fe(CN)<sub>6</sub>]", "K3[Fe(SCN)6]": "K<sub>3</sub>[Fe(SCN)<sub>6</sub>]",
    "t2g3 eg2": "t<sub>2g</sub><sup>3</sup> e<sub>g</sub><sup>2</sup>", "6s2": "6s<sup>2</sup>", "5d1": "5d<sup>1</sup>",
    "pCO2": "p<sub>CO₂</sub>", "pCO": "p<sub>CO</sub>", "CO2": "CO<sub>2</sub>", "SCN−": "SCN<sup>−</sup>",
    "He+": "He<sup>+</sup>", "Kp": "K<sub>p</sub>", "Δo": "Δ<sub>o</sub>", "1/(4πε0)": "1/(4πε<sub>0</sub>)",
    "= d5 ": "= d<sup>5</sup> ", "every d5 ": "every d<sup>5</sup> ", "T = S1": "T = S<sub>1</sub>", "gREm/6": "g·R<sub>E</sub>·m/6",
}
IONS = re.compile(r"\b(Eu|Gd|Tb|Sm|Fe|Al|Ln)([23])\+")


def fmt(s):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    for k in sorted(HAND, key=len, reverse=True):
        s = s.replace(k.replace("<", "&lt;").replace(">", "&gt;") if "<" in k else k, HAND[k])
    s = IONS.sub(r"\1<sup>\2+</sup>", s)
    s = re.sub(r"\^\(([^()]*(?:\([^()]*\)[^()]*)*)\)", r"<sup>\1</sup>", s)      # 2^(n(n−1)/2)
    s = re.sub(r"\^([−-]?\d+)", lambda m: "<sup>" + m.group(1).replace("-", "−") + "</sup>", s)   # 10^-4, 4f^7
    s = re.sub(r"(?<![A-Za-z])([akLt])([0-7])(?![0-9])", r"\1<sub>\2</sub>", s)  # k1, a0, L2, t1
    s = re.sub(r"\bRE\b", "R<sub>E</sub>", s)
    return s


def bank():
    rows = list(openpyxl.load_workbook(BANK, read_only=True)["All Verified PYQs"].iter_rows(values_only=True))
    keys = rows[3]
    return {int(r[0][4:]): dict(zip(keys, r)) for r in rows[4:] if r and r[0]}


# ── Section B: CBSEMock originals. Every answer is computed here, never typed by hand. ─────────────
def numericals():
    n = {}
    n["Physics"] = [
        dict(q="A ball is projected with a speed of 20 m/s at an angle of 30° above the horizontal. Taking g = 10 m/s², the maximum height reached by the ball (in m) is ______.",
             ans=(20 ** 2) * math.sin(math.radians(30)) ** 2 / (2 * 10),
             sol="H = u² sin²θ / 2g = (400 × ¼) / 20 = 5 m. Trap: using sin θ instead of sin²θ gives 10."),
        dict(q="An electric bulb is rated 100 W, 220 V. The resistance of its filament when it glows at its rated power (in Ω) is ______.",
             ans=220 ** 2 / 100,
             sol="P = V²/R → R = V²/P = 48400/100 = 484 Ω. Trap: R = V/P or P/V mixes up the formula."),
    ]
    n["Chemistry"] = [
        dict(q="The volume of 0.1 M NaOH solution required to completely neutralise 25 mL of 0.2 M H2SO4 solution (in mL) is ______.",
             ans=25 * 0.2 * 2 / 0.1,
             sol="H₂SO₄ is dibasic: moles of H⁺ = 25 × 0.2 × 2 = 10 mmol → V = 10 / 0.1 = 100 mL. Trap: ignoring the factor 2 gives 50 mL."),
        dict(q="In acidic medium, the number of moles of Fe2+ ions oxidised completely by 2 moles of KMnO4 is ______.",
             ans=2 * 5,
             sol="MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O, and Fe²⁺ → Fe³⁺ + e⁻. One mole of KMnO₄ takes 5 electrons, so 2 mol oxidise 10 mol of Fe²⁺."),
    ]
    n["Mathematics"] = [
        dict(q="The number of different arrangements of all the letters of the word LETTER is ______.",
             ans=math.factorial(6) / (math.factorial(2) * math.factorial(2)),
             sol="6 letters with E twice and T twice: 6!/(2!·2!) = 720/4 = 180. Trap: dividing by only one 2! gives 360."),
        dict(q="The value of the definite integral of (3x² + 2x) with respect to x from x = 0 to x = 3 is ______.",
             ans=(3 ** 3 + 3 ** 2) - 0,
             sol="∫(3x² + 2x)dx = x³ + x²; at 3 → 27 + 9 = 36, at 0 → 0. Value = 36."),
    ]
    for items in n.values():
        for it in items:
            assert abs(it["ans"] - round(it["ans"])) < 1e-9, it
            it["ans"] = int(round(it["ans"]))
    return n


def main():
    B, N = bank(), numericals()
    chem_fix = {"H2SO4": "H<sub>2</sub>SO<sub>4</sub>", "Fe2+": "Fe<sup>2+</sup>", "KMnO4": "KMnO<sub>4</sub>"}
    sections = []
    for subj in ("Physics", "Chemistry", "Mathematics"):
        a = []
        for n in PICK[subj]:
            d = B[n]
            assert d["Subject"] == subj and "JEE Main" in d["Exam, Year & Shift"], n
            a.append({"id": d["Q_ID"], "type": "mcq", "q": fmt(d["Exact Question Text"]),
                      "options": [fmt(d["Option " + x]) for x in "ABCD"], "answer": "ABCD".index(d["Verified Answer"].strip()),
                      "solution": fmt(d["30-Sec Shortcut & Trap"]), "source": d["Exam, Year & Shift"]})
        sections.append({"id": subj[:3].lower() + "-a", "subject": subj, "name": f"{subj} Section A", "type": "mcq", "questions": a})
        b = []
        for i, it in enumerate(N[subj], 1):
            q = fmt(it["q"])
            for k, v in chem_fix.items():
                q = q.replace(k, v)
            b.append({"id": f"{subj[:3].upper()}-N{i}", "type": "num", "q": q, "answer": it["ans"],
                      "solution": it["sol"], "source": "CBSEMock practice question"})
        sections.append({"id": subj[:3].lower() + "-b", "subject": subj, "name": f"{subj} Section B", "type": "num", "questions": b})
    nq = sum(len(s["questions"]) for s in sections)
    paper = {"id": "jee-main-demo", "exam": "JEE Main", "title": "JEE Main — Demo Practice Test",
             "note": "Prototype: 30 questions (a full JEE Main paper has 75). Section A questions are verified past-year questions.",
             "duration_min": round(180 * nq / 75), "full_marks_real": 300,
             "marking": {"mcq": {"correct": 4, "wrong": -1}, "num": {"correct": 4, "wrong": -1}},
             "sections": sections}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(paper, ensure_ascii=False, indent=1))
    print("wrote", OUT.relative_to(ROOT), nq, "questions,", paper["duration_min"], "min")


if __name__ == "__main__":
    sys.exit(main())
