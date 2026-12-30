#!/usr/bin/env python3
"""Career Guide (FuturePath) campaign — recipient list (promote/careers/recipients.json) and message checks. Shown in Admin → Promote → 🧭 Career Guide.

  python3 careers_promo.py status     how many recipients, by template and type; next id
  python3 careers_promo.py check      every rule (same record shape and rules as launch_recipients.py, tpl from campaign.json,
                                      'hook' required, no address already on the launch, lab or weekly outreach lists)

A recipient: {"id": "c001", "org": "...", "type": "school|coaching|free-coaching|library|teacher-association|ngo|counsellor",
 "city": "...", "state": "...", "contact": "...", "contact_name": "", "salutation": "Sir|Madam|Sir / Madam",
 "source": "https://… page where the address is published", "why": "one line for the owner",
 "hook": "one sentence to them (≤40 words, no link)", "tpl": "cg-school|cg-counsellor|cg-coaching|cg-ngo", "added": "YYYY-MM-DD"}
"""
import json, re, sys
from pathlib import Path
import launch_recipients as LR

ROOT = Path(__file__).resolve().parent
F = ROOT / "promote" / "careers" / "recipients.json"
C = ROOT / "promote" / "careers" / "campaign.json"

def _setup():
    LR.F = F
    LR.TPL = {e["id"] for e in json.loads(C.read_text(encoding="utf-8"))["emails"]}
    LR.TYPES = set(LR.TYPES) | {"ngo", "counsellor", "teacher-blog"}

def used_elsewhere():
    used = set()
    for f in ["promote/launch/recipients.json", "promote/labs/recipients.json"]:
        p = ROOT / f
        if p.exists():
            for r in json.loads(p.read_text(encoding="utf-8")).get("recipients", []): used.add(r["contact"].strip().lower())
    for f in (ROOT / "promote/outreach").glob("*.json"):
        for a in json.loads(f.read_text(encoding="utf-8")).get("items", []): used.add(a.get("contact", "").split(" ")[0].strip().lower())
    return used

def check():
    _setup()
    probs = [x for x in LR.check() if "id must be unique" not in x]
    R = LR.load(); ids = [r.get("id") for r in R]
    probs += [f"{i}: id used twice" for i in set(ids) if ids.count(i) > 1]
    used = used_elsewhere()
    for r in R:
        w = r.get("id", "?")
        if not re.fullmatch(r"c\d{3}", r.get("id", "")): probs.append(f"{w}: id must look like c001")
        if not str(r.get("hook", "")).strip(): probs.append(f"{w}: 'hook' is required")
        if r.get("contact", "").strip().lower() in used: probs.append(f"{w}: {r['contact']} already gets another CBSEMock email — leave it out")
    camp = json.loads(C.read_text(encoding="utf-8"))
    for m in camp["messages"]:
        links = re.findall(r"https?://\S+", m["text"])
        if len(links) != 1 or "cbsemock.org.in" not in links[0]: probs.append(f"message {m['id']}: exactly one cbsemock.org.in link")
    for e in camp["emails"]:
        if len(re.findall(r"https?://\S+", e["text"])) != 1: probs.append(f"email {e['id']}: exactly one link")
    for a in camp.get("assets", []):
        for f in a["files"]:
            if not (ROOT / f).exists(): probs.append(f"asset {a['id']}: missing file {f}")
    print("\n".join(probs) if probs else "OK")
    return not probs

def status():
    _setup(); R = LR.load()
    from collections import Counter
    print(f"{len(R)} recipients · by template {dict(Counter(r.get('tpl') for r in R))} · by type {dict(Counter(r.get('type') for r in R))}")
    n = max([int(r["id"][1:]) for r in R if re.fullmatch(r"c\d{3}", r.get("id", ""))] or [0]) + 1
    print(f"next id: c{n:03d}")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    sys.exit(0 if (check() if cmd == "check" else status() or True) else 1)
