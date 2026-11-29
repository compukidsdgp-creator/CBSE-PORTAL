#!/usr/bin/env python3
"""
Build competitive/library.json from the owner's sheet (competitive/source_library.xlsx).

Only JEE and NEET are active. CA / MBA / B.Tech / general study tips are kept as "parked" for the future second
channel. Each JEE/NEET idea gets a status:
  todo       to be made
  existing   an existing why_reels module already answers it (goes into the playlist, no new video)
  duplicate  same question as another row
  dropped    chapter/topic not in the current NTA JEE Main / NEET UG syllabus
Title fixes are recorded in "fix".

Run once (re-running keeps the "done" fields already set by the writer).
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "competitive" / "source_library.xlsx"
OUT = ROOT / "competitive" / "library.json"

# S.No → reason. JEE Main 2026 reduced syllabus (NTA, unchanged since 2024) and NEET UG 2026 (NMC, same as 2024–25).
DROPPED = {
    186: "transistors removed from JEE Main (Electronic Devices: junction transistor deleted)",
    187: "Communication Systems chapter removed from JEE Main",
    209: "Surface Chemistry chapter removed from JEE Main",
    210: "Solid State (States of Matter) removed from JEE Main",
    212: "soaps / hard water = Chemistry in Everyday Life, removed from JEE Main",
    222: "Polymers chapter removed from JEE Main",
    226: "Chemistry in Everyday Life removed from JEE Main",
    250: "properties of determinants removed from JEE Main",
    251: "JEE Main binomial theorem is for positive integral index only",
    254: "Mathematical Induction removed from JEE Main",
    268: "Transport in Plants not in NEET UG syllabus since 2024",
    269: "Mineral Nutrition not in NEET UG syllabus since 2024",
    274: "Digestion and Absorption not in NEET UG syllabus since 2024",
    310: "Environmental Issues not in NEET UG syllabus since 2024",
    311: "Environmental Issues not in NEET UG syllabus since 2024",
}
DUPLICATE = {
    276: "same question as #275 (residual volume)",
    293: "same question as #292 (semi-conservative replication)",
    267: "covered together with #266 (mitosis vs meiosis)",
}
EXISTING = {
    169: "lenz_minus", 242: "integral_area", 266: "mitosis_meiosis", 272: "atp_count",
    277: "double_circ", 160: "car_lightning",
}
FIX = {  # S.No → corrected title (and why)
    207: ("Why does a catalyst speed up a reaction without getting used up?",
          "sheet said a catalyst never appears in the rate law — false, it often does"),
    218: (None, "chapter is Alcohols & Phenols, not Aldehydes/Ketones"),
    271: ("Why is 'dark reaction' a misleading name for the Calvin cycle?",
          "NCERT: the Calvin cycle is light-independent, not dark-only"),
    270: ("Why does photosynthesis need a light reaction AND a Calvin cycle?", "NCERT terminology"),
    182: ("Why is binding energy per nucleon highest near iron?", "peak is at Fe/Ni (A≈56–62), not exactly iron"),
}
CHAPTER_FIX = {218: "Alcohols & Phenols"}


def main():
    old = {}
    if OUT.exists():
        for e in json.loads(OUT.read_text(encoding="utf-8"))["ideas"]:
            old[e["id"]] = e
    d = pd.read_excel(SRC, sheet_name=0)
    ideas = []
    for _, r in d.iterrows():
        sid = int(r["S.No"])
        cat = str(r["Main Category"]).strip()
        exam = "JEE" if cat == "JEE" else "NEET" if cat == "NEET" else None
        title = str(r["WHY Title (Ready Hook)"]).strip()
        e = {"id": sid, "exam": exam or cat, "subject": str(r["Sub Category"]).strip(),
             "chapter": CHAPTER_FIX.get(sid, str(r["Subject / Topic"]).strip()),
             "title": title, "hook_style": str(r["Retention Hook Style"]).strip(),
             "visual": str(r["Visual Payoff Idea"]).strip(),
             "concept_3d": str(r["Premium 3D Visual / Animation Concept"]).strip(),
             "reach": str(r["Expected Reach"]).strip()}
        if not exam:
            e["status"] = "parked"
            e["note"] = "second channel (later)"
        elif sid in DROPPED:
            e["status"], e["note"] = "dropped", DROPPED[sid]
        elif sid in DUPLICATE:
            e["status"], e["note"] = "duplicate", DUPLICATE[sid]
        elif sid in EXISTING:
            e["status"], e["module"] = "existing", EXISTING[sid]
        else:
            e["status"] = "todo"
        if sid in FIX:
            new, why = FIX[sid]
            if new:
                e["sheet_title"], e["title"] = title, new
            e["fix"] = why
        if sid in old and old[sid].get("module") and e["status"] == "todo":
            e["status"], e["module"] = "done", old[sid]["module"]
        ideas.append(e)

    # Production order: rotate JEE Physics → NEET Biology → JEE Chemistry → JEE Maths, sheet order inside each.
    lanes = [("JEE", "Physics"), ("NEET", "Biology"), ("JEE", "Chemistry"), ("JEE", "Mathematics")]
    pools = {k: [e for e in ideas if (e["exam"], e["subject"]) == k and e["status"] in ("todo", "done")] for k in lanes}
    order, i = [], 0
    while any(pools.values()):
        k = lanes[i % len(lanes)]
        if pools[k]:
            order.append(pools[k].pop(0)["id"])
        i += 1
    for n, sid in enumerate(order, 1):
        next(e for e in ideas if e["id"] == sid)["order"] = n

    OUT.write_text(json.dumps({
        "_help": "JEE/NEET WHY? library (owner's sheet, 29 Nov 2026). The writer makes the lowest 'order' with status "
                 "todo; a made idea becomes status done + module. Only JEE/NEET appear on the portal; parked rows are "
                 "for the future second channel.",
        "ideas": ideas}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    from collections import Counter
    print(Counter((e["exam"], e["status"]) for e in ideas))


if __name__ == "__main__":
    main()
