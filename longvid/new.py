#!/usr/bin/env python3
"""Start a new long video: claim its posting slot and scaffold the spec and template.

    python3 longvid/new.py next            → prints the next board-sprint slot that has a topic but no video yet
    python3 longvid/new.py <spec id> <slot n>      (or p<k> for a ready-pool topic, printed by "next" once the sprint is full)

Claiming = writing the spec id into longvid/plan.json for that slot and pushing at once, so two builds running at
the same time never take the same slot. The template starts as a copy of coord12's styles (the series look) with
empty hook / intro / outro / endcard scenes; the spec starts with the fixed parts of the format already in place
(owner's greeting, how-to-use line, score + like + WhatsApp ending, end card). The owner's greeting clip is copied,
since its text never changes. Read longvid/RUNBOOK.md for the rest."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import clips as C

GREETING = "नमस्ते दोस्तों! सीबीएसई मॉक में आपका स्वागत है।"
HOWTO = "हर सवाल पर रुककर पहले खुद हल करने की कोशिश कीजिए, फिर तरीका देखिए। चलिए, शुरू करते हैं।"
SCORE = "तो दस में से आपके कितने सही हुए? अपना स्कोर कमेंट में लिखिए — शून्य से दस तक।"   # format v2: 8–10 questions; match N
LIKE = "अगर ये सवाल आपके काम आए, तो वीडियो लाइक कीजिए, और रोज़ नए सवालों के लिए हमारा व्हाट्सऐप चैनल फ़ॉलो कीजिए।"


def git(*a):
    subprocess.run(["git", "-C", str(ROOT), *a], check=True)


def plan():
    return json.loads((HERE / "plan.json").read_text(encoding="utf-8"))


def main():
    if sys.argv[1] == "fixes":                    # videos the owner sent back with "Needs changes" in the admin
        out = []
        for f in sorted((HERE / "specs").glob("*.json")):
            ch = json.loads(f.read_text(encoding="utf-8")).get("changes") or {}
            if ch.get("done") is False:
                out.append({"spec": f.stem, "asked": ch.get("at"), "note": ch.get("note")})
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return
    if sys.argv[1] == "next":
        for s in plan()["slots"]:
            if s["phase"] == "Board sprint" and s["topic"] and not s["spec"]:
                print(s["n"], s["date"], s["topic"], f"Class {s['cls']} {s['subject']}")
                return
        for s in plan().get("pool", []):          # every sprint slot taken: ready-pool videos (CS / AI board topics)
            if not s["spec"]:
                print(f"p{s['k']}", "pool", s["topic"], f"Class {s['cls']} {s['subject']}")
                return
        print("none")
        return
    sid, n = sys.argv[1], sys.argv[2]
    git("pull", "-q", "--rebase")
    p = plan()
    if n.startswith("p"):                         # a ready-pool video: built now, given a posting slot later
        slot = next(s for s in p["pool"] if s["k"] == int(n[1:]))
        slot.setdefault("date", "pool")
    else:
        slot = next(s for s in p["slots"] if s["n"] == int(n))
    if slot["spec"] and slot["spec"] != sid:
        sys.exit(f"slot {n} is already taken by {slot['spec']}")
    slot["spec"] = sid
    (HERE / "plan.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    spec = {"id": sid, "title": "", "voice": "rohit",
            "scenes": [
                {"id": "hook", "label": "", "say": []},
                {"id": "intro", "say": [{"me": GREETING}, HOWTO]},
                {"id": "recap", "label": "Quick recap", "say": []},
                {"id": "outro", "label": "Your score + today's tip", "say": [SCORE, LIKE, {"me": "आज का टिप: …"}]},
                {"id": "endcard", "say": [], "hold": 16}],
            "thumb": {"style": "bold", "class": slot["cls"], "subject": slot["subject"], "theme": (slot["subject"] or "").lower(),
                      "pill": f"Class {slot['cls']} {slot['subject']}", "title": [], "num": "10", "punch": "ज़रूरी सवाल",
                      "num_label": ["HIGH-YIELD", "QUESTIONS"], "badge": "3 Common Mistakes", "stamp": "CBSE BOARD",
                      "visual": "", "hook": ""},
            "seo": {}}
    sp = HERE / "specs" / f"{sid}.json"
    if not sp.exists():
        sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    tp = HERE / "templates" / f"{sid}.html"
    if not tp.exists():
        src = (HERE / "templates" / "coord12.html").read_text(encoding="utf-8")
        head = src[:src.index("<!-- HOOK")]
        tail = src[src.index("<!-- END CARD"):]
        tp.write_text(head + "<!-- HOOK -->\n<!-- INTRO -->\n<!-- QUESTIONS -->\n<!-- MISTAKES -->\n<!-- OUTRO -->\n" + tail, encoding="utf-8")
    vd = HERE / "voice" / sid
    vd.mkdir(parents=True, exist_ok=True)
    k = C.key("me", GREETING)
    shutil.copy(HERE / "voice" / "coord12" / f"{k}.opus", vd / f"{k}.opus")
    git("add", "longvid/plan.json", f"longvid/specs/{sid}.json", f"longvid/templates/{sid}.html", f"longvid/voice/{sid}")
    git("commit", "-q", "-m", f"longvid: start {sid} (slot {n}, {slot['date']}) [skip ci]")
    git("push", "-q")
    print(f"claimed slot {n} ({slot['date']}) for {sid}: {slot['topic']}")


if __name__ == "__main__":
    main()
