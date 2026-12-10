#!/usr/bin/env python3
"""JEE / NEET Test Centre — paper production line.

A paper is written in PARTS (≤ 25 questions each) by "writer" runs, then every part is solved again,
blind, by a separate "verifier" run. Only when every part of a paper is verified is the paper assembled
into test-centre/papers/<id>.json (what the simulator reads) and listed in papers/index.json with its
release date. Nothing unverified can reach students.

  python3 tc_papers.py status
  python3 tc_papers.py next write | next verify
  python3 tc_papers.py claim <paper>/<part>
  python3 tc_papers.py check <paper>/<part>            structure, counts, duplicates
  python3 tc_papers.py blind <paper>/<part>            questions WITHOUT answers (for the verifier)
  python3 tc_papers.py verify <paper>/<part> <answers.json>   compare the verifier's own answers
  python3 tc_papers.py hold <paper>/<part> <question-id> "<reason>"
  python3 tc_papers.py assemble                        build every fully verified paper + index.json
"""
import difflib
import html
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "test-centre" / "src"
OUT = ROOT / "test-centre" / "papers"
CLAIMS = SRC / "claims.json"
CLAIM_HOURS = 6

EXAMS = {
    "jee-main": {
        "exam": "JEE Main", "title": "JEE Main Full Mock Test {n}", "duration_min": 180, "full_marks_real": 300,
        "marking": {"mcq": {"correct": 4, "wrong": -1}, "num": {"correct": 4, "wrong": -1}},
        # part id → (subject, MCQs, numericals)
        "parts": {"phy": ("Physics", 20, 5), "chem": ("Chemistry", 20, 5), "math": ("Mathematics", 20, 5)},
        "sections": [("Physics Section A", "Physics", "mcq", ["phy"]), ("Physics Section B", "Physics", "num", ["phy"]),
                     ("Chemistry Section A", "Chemistry", "mcq", ["chem"]), ("Chemistry Section B", "Chemistry", "num", ["chem"]),
                     ("Mathematics Section A", "Mathematics", "mcq", ["math"]), ("Mathematics Section B", "Mathematics", "num", ["math"])],
    },
    "neet": {
        "exam": "NEET (UG)", "title": "NEET Full Mock Test {n}", "duration_min": 180, "full_marks_real": 720,
        "marking": {"mcq": {"correct": 4, "wrong": -1}},
        "parts": {"phy-1": ("Physics", 23, 0), "phy-2": ("Physics", 22, 0), "chem-1": ("Chemistry", 23, 0), "chem-2": ("Chemistry", 22, 0),
                  "bio-1": ("Biology", 23, 0), "bio-2": ("Biology", 22, 0), "bio-3": ("Biology", 23, 0), "bio-4": ("Biology", 22, 0)},
        "sections": [("Physics", "Physics", "mcq", ["phy-1", "phy-2"]), ("Chemistry", "Chemistry", "mcq", ["chem-1", "chem-2"]),
                     ("Biology", "Biology", "mcq", ["bio-1", "bio-2", "bio-3", "bio-4"])],
    },
}

# Public release dates (Wednesdays / Sundays). JEE Main: twice a week up to the January session, then weekly for
# the April session. NEET: weekly from January, twice a week in March. Papers are WRITTEN in release order.
RELEASE = {
    "jee-main-01": "2026-12-14", "jee-main-02": "2026-12-14", "jee-main-03": "2026-12-16", "jee-main-04": "2026-12-20",
    "jee-main-05": "2026-12-23", "jee-main-06": "2026-12-27", "jee-main-07": "2026-12-30", "jee-main-08": "2027-01-03",
    "jee-main-09": "2027-01-06", "jee-main-10": "2027-01-10", "jee-main-11": "2027-01-13", "jee-main-12": "2027-01-17",
    "jee-main-13": "2027-02-03", "jee-main-14": "2027-02-17", "jee-main-15": "2027-03-03", "jee-main-16": "2027-03-10",
    "jee-main-17": "2027-03-17", "jee-main-18": "2027-03-24",
    "neet-01": "2027-01-03", "neet-02": "2027-01-10", "neet-03": "2027-01-17", "neet-04": "2027-01-24", "neet-05": "2027-01-31",
    "neet-06": "2027-02-07", "neet-07": "2027-02-14", "neet-08": "2027-02-21", "neet-09": "2027-02-28", "neet-10": "2027-03-03",
    "neet-11": "2027-03-07", "neet-12": "2027-03-10", "neet-13": "2027-03-14", "neet-14": "2027-03-17", "neet-15": "2027-03-21",
    "neet-16": "2027-03-24"}
ORDER = sorted(RELEASE, key=lambda k: (RELEASE[k], k))

ALLOWED_TAGS = {"sub", "sup", "b", "i", "br", "u"}


def exam_of(paper):
    return EXAMS[paper.rsplit("-", 1)[0]]


def part_path(paper, part):
    return SRC / paper / f"{part}.json"


def load(paper, part):
    p = part_path(paper, part)
    return json.loads(p.read_text()) if p.exists() else None


def save(paper, part, d):
    p = part_path(paper, part)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


def claims():
    try:
        c = json.loads(CLAIMS.read_text())
    except Exception:
        c = {}
    now = time.time()
    return {k: v for k, v in c.items() if now - v < CLAIM_HOURS * 3600}


def state(paper, part):
    d = load(paper, part)
    if d is None:
        return "todo"
    if any(q.get("hold") for q in d["questions"]):
        return "fix"
    return d.get("status", "written")


def next_job(kind):
    c = claims()
    for paper in ORDER:
        for part in exam_of(paper)["parts"]:
            key, st = f"{paper}/{part}", state(paper, part)
            if f"{kind}:{key}" in c:          # a writer's claim must never block the verifier (and vice versa)
                continue
            if kind == "write" and st in ("fix", "todo"):
                subj, m, n = exam_of(paper)["parts"][part]
                job = {"action": "fix" if st == "fix" else "write", "job": key, "exam": exam_of(paper)["exam"], "subject": subj,
                       "mcq": m, "num": n, "file": str(part_path(paper, part).relative_to(ROOT))}
                if st == "fix":
                    job["holds"] = [{"id": q["id"], "reason": q["hold"]} for q in load(paper, part)["questions"] if q.get("hold")]
                return job
            if kind == "verify" and st == "written":
                return {"action": "verify", "job": key, "exam": exam_of(paper)["exam"], "subject": exam_of(paper)["parts"][part][0],
                        "file": str(part_path(paper, part).relative_to(ROOT))}
    return {"action": "none"}


def norm(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).lower()
    return re.sub(r"[^a-z0-9α-ω]+", " ", t).strip()


def all_questions(skip=None):
    for f in sorted(SRC.glob("*/*.json")):
        key = f"{f.parent.name}/{f.stem}"
        if key == skip:
            continue
        for q in json.loads(f.read_text()).get("questions", []):
            yield key, q


def check(paper, part):
    ex, d, probs = exam_of(paper), load(paper, part), []
    if d is None:
        return [f"{part_path(paper, part)} does not exist"]
    subj, m, n = ex["parts"][part]
    qs = d.get("questions", [])
    if d.get("subject") != subj:
        probs.append(f"subject must be {subj!r}")
    got_m, got_n = sum(q.get("type") == "mcq" for q in qs), sum(q.get("type") == "num" for q in qs)
    if (got_m, got_n) != (m, n):
        probs.append(f"needs {m} mcq + {n} num, has {got_m} + {got_n}")
    ids, letters = set(), []
    for i, q in enumerate(qs, 1):
        w = f"Q{i} ({q.get('id')})"
        if not re.fullmatch(rf"{re.escape(paper)}-{re.escape(part)}-\d\d", q.get("id", "")) or q["id"] in ids:
            probs.append(f"{w}: id must be unique and look like {paper}-{part}-01")
        ids.add(q.get("id"))
        for fld in ("q", "solution", "topic"):
            if not str(q.get(fld, "")).strip():
                probs.append(f"{w}: '{fld}' is empty")
        if q.get("difficulty") not in ("easy", "medium", "hard"):
            probs.append(f"{w}: difficulty must be easy / medium / hard")
        if len(norm(q.get("solution", ""))) < 40:
            probs.append(f"{w}: the solution is too short to teach anything")
        texts = [q.get("q", ""), q.get("solution", "")] + list(q.get("options", []))
        for t in texts:
            for tag in re.findall(r"</?([a-zA-Z0-9]+)", t):
                if tag.lower() not in ALLOWED_TAGS:
                    probs.append(f"{w}: tag <{tag}> is not allowed (use sub, sup, b, i, br)")
            if re.search(r"\$|\\\(|\\frac|\^\{|_\{", t):
                probs.append(f"{w}: LaTeX is not rendered — write maths with Unicode and <sub>/<sup>")
        if q.get("type") == "mcq":
            o = q.get("options", [])
            if len(o) != 4 or len({norm(x) for x in o}) != 4:
                probs.append(f"{w}: needs exactly 4 different options")
            if q.get("answer") not in (0, 1, 2, 3):
                probs.append(f"{w}: answer must be the option index 0–3")
            else:
                letters.append(q["answer"])
        elif q.get("type") == "num":
            a = q.get("answer")
            if not isinstance(a, int) or isinstance(a, bool) or not (-99999 <= a <= 99999):
                probs.append(f"{w}: a numerical answer must be an integer (state the rounding in the question if needed)")
        else:
            probs.append(f"{w}: type must be mcq or num")
    if len(letters) >= 12:
        for k in range(4):
            share = letters.count(k) / len(letters)
            if share < 0.15 or share > 0.36:
                probs.append(f"answer position {k + 1} is used for {share:.0%} of MCQs — spread correct options evenly (each 15–36%)")
    others = [(k, norm(q["q"])) for k, q in all_questions(skip=f"{paper}/{part}")]
    mine = [norm(q.get("q", "")) for q in qs]
    for i, a in enumerate(mine):
        for j in range(i):
            if difflib.SequenceMatcher(None, a, mine[j]).ratio() > 0.82:
                probs.append(f"Q{i + 1} is nearly the same as Q{j + 1}")
        for k, b in others:
            if abs(len(a) - len(b)) < 0.3 * max(len(a), 1) and difflib.SequenceMatcher(None, a, b).quick_ratio() > 0.82 \
                    and difflib.SequenceMatcher(None, a, b).ratio() > 0.82:
                probs.append(f"Q{i + 1} is nearly the same as a question in {k}")
    return probs


def assemble():
    OUT.mkdir(parents=True, exist_ok=True)
    index, built = [], []
    for paper in ORDER:
        ex = exam_of(paper)
        if any(state(paper, p) != "verified" for p in ex["parts"]):
            continue
        parts = {p: load(paper, p) for p in ex["parts"]}
        sections, total = [], 0
        for name, subj, typ, plist in ex["sections"]:
            qs = []
            for p in plist:
                for q in parts[p]["questions"]:
                    if q["type"] == typ:
                        item = {"id": q["id"], "type": typ, "q": q["q"], "answer": q["answer"], "solution": q["solution"],
                                "source": f"CBSEMock original · {q['topic']}"}
                        if typ == "mcq":
                            item["options"] = q["options"]
                        qs.append(item)
            total += len(qs)
            sections.append({"id": re.sub(r"[^a-z]+", "-", name.lower()).strip("-"), "subject": subj, "name": name, "type": typ, "questions": qs})
        n = int(paper.rsplit("-", 1)[1])
        doc = {"id": paper, "exam": ex["exam"], "title": ex["title"].format(n=n), "note": "Full-length practice paper. Every question was solved twice, independently, before release.",
               "duration_min": ex["duration_min"], "full_marks_real": ex["full_marks_real"], "marking": ex["marking"], "sections": sections}
        (OUT / f"{paper}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        index.append({"id": paper, "exam": ex["exam"], "title": doc["title"], "questions": total,
                      "marks": sum(ex["marking"][s["type"]]["correct"] * len(s["questions"]) for s in sections),
                      "duration_min": ex["duration_min"], "release": RELEASE.get(paper, "2099-01-01")})
        built.append(paper)
    # the public calendar: every planned paper with its date, so the hub can show "Coming next"
    plan = [{"id": k, "exam": exam_of(k)["exam"], "title": exam_of(k)["title"].format(n=int(k.rsplit("-", 1)[1])), "release": RELEASE[k]} for k in ORDER]
    (OUT / "index.json").write_text(json.dumps({"papers": index, "plan": plan}, ensure_ascii=False, indent=1) + "\n")
    return built


def main(a):
    cmd = a[0] if a else "status"
    if cmd == "status":
        for paper in ORDER:
            ex = exam_of(paper)
            print(f"{paper:13} release {RELEASE.get(paper, '-')}  " + "  ".join(f"{p}:{state(paper, p)}" for p in ex["parts"]))
        return 0
    if cmd == "next":
        print(json.dumps(next_job(a[1]), indent=1))
        return 0
    paper, _, part = (a[1] if len(a) > 1 else "/").partition("/")
    if cmd == "claim":
        c = claims()
        kind = "verify" if state(paper, part) == "written" else "write"
        c[f"{kind}:{a[1]}"] = int(time.time())
        SRC.mkdir(parents=True, exist_ok=True)
        CLAIMS.write_text(json.dumps(c, indent=1) + "\n")
        print("claimed", a[1])
        return 0
    if cmd == "check":
        probs = check(paper, part)
        print("\n".join(probs) if probs else "OK")
        return 1 if probs else 0
    if cmd == "blind":
        d = load(paper, part)
        print(json.dumps([{k: q[k] for k in ("id", "type", "q", "options") if k in q} for q in d["questions"]], ensure_ascii=False, indent=1))
        return 0
    if cmd == "verify":
        d, mine = load(paper, part), json.loads(Path(a[2]).read_text())
        bad = []
        for q in d["questions"]:
            if q["id"] not in mine:
                bad.append(f"{q['id']}: you gave no answer")
            elif mine[q["id"]] != q["answer"]:
                bad.append(f"{q['id']}: writer says {q['answer']!r}, you say {mine[q['id']]!r}")
        if bad or any(q.get("hold") for q in d["questions"]) or check(paper, part):
            print("\n".join(bad or ["holds or check problems remain"]))
            return 1
        d["status"], d["verified_on"] = "verified", time.strftime("%Y-%m-%d")
        save(paper, part, d)
        print("VERIFIED", a[1])
        return 0
    if cmd == "hold":
        d = load(paper, part)
        for q in d["questions"]:
            if q["id"] == a[2]:
                q["hold"] = a[3]
        d["status"] = "written"
        save(paper, part, d)
        print("held", a[2])
        return 0
    if cmd == "assemble":
        print("assembled:", ", ".join(assemble()) or "nothing yet")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
