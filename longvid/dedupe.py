#!/usr/bin/env python3
"""Keep long-video Shorts from repeating any reel we already made or planned (owner, 24 Dec 2026).

    python3 longvid/dedupe.py <spec id> [...]     check that spec's "shorts" block
    python3 longvid/dedupe.py --all               every spec with a "shorts" block

The corpus is every reel we have or plan: Mistake Bank reels + page, WHY / JEE-NEET WHY scripts and pages, Formula
reels, campaign reels and their plan, PYQ specs and the verified PYQ master bank (questions still to be made), and
every title in youtube/plan.json. Each Short is compared by what it teaches: the narration of its clip plus its
hook and title. Score = share of the Short's distinctive words (weighted by rarity across the corpus) that one
reel also has. A Short scoring ≥ 0.35 against any reel is a REPEAT: pick another question (question Shorts), or
drop that Short (mistakes Shorts) — the long video itself is not affected. 0.25–0.35 is shown as "close" to judge.
Exits 1 when any Short repeats, so upload.py never sends a repeat to the Shorts pool.
"""
import html as H
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPEAT, CLOSE = 0.35, 0.25
STOP = set("""a an the and or of to in on for is are was were be by with as at from that this these those it its into than then
so if not no yes do does did can will we you your our they their he she his her i me my what which who how why when where
there here also just only about more most very one two three four five first second third class cbse board chapter
important questions question marks mark ncert video full shorts mistakes mistake common answer solve find step
hai hain ka ki ke ko se me mein par aur ya bhi to toh yeh ye woh wo kya kaise kyun jab tab ek do teen
है हैं का की के को से में पर और या भी तो ये यह वो वह क्या कैसे क्यों जब तब एक दो तीन पहले फिर अब नहीं
सवाल जवाब गलती गलतियाँ गलतियां नंबर अंक अंकों देखिए सोचिए कीजिए रुकिए ध्यान बोर्ड चैप्टर हम आप आपके आपको अपने इस
इसमें उस होता होती होते होगा हो रहा रही रहे दिया दी दे लिए लिया बात""".split())


def toks(text):
    text = re.sub(r"<[^>]+>", " ", H.unescape(text)).lower()
    words = re.findall(r"[a-z][a-z0-9]+|[\u0900-\u0963\u0966-\u097f]+|\d+(?:\.\d+)?", text)   # । and ॥ are not words
    return [w for w in words if w not in STOP and len(w) > 1]


def chunks(text, size=90):
    w = text.split()
    for i in range(0, len(w), size // 2):
        yield " ".join(w[i:i + size])


def corpus():
    docs = []
    add = lambda name, text: docs.append((name, Counter(toks(text)))) if text.strip() else None
    for d in ("mistake_reels", "campaign_reels", "why_reels"):
        for f in sorted((ROOT / d).glob("*.py")):
            add(f"{d}/{f.name}", " ".join(re.findall(r"[\"']([^\"'\n]{12,})[\"']", f.read_text(encoding="utf-8", errors="ignore"))))
    for f in [ROOT / "mistake-bank" / "index.html", ROOT / "formula-reels" / "index.html", ROOT / "why-reels" / "index.html",
              *sorted((ROOT / "jee-neet-why").glob("*.html")), *sorted((ROOT / "jee-neet-why-hindi").glob("*.html"))]:
        if f.exists():
            body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", f.read_text(encoding="utf-8", errors="ignore"), flags=re.S)
            for i, c in enumerate(chunks(re.sub(r"<[^>]+>", " ", body))):
                add(f"{f.relative_to(ROOT)}#{i}", c)
    try:
        for r in json.loads((ROOT / "campaign_reels" / "plan.json").read_text(encoding="utf-8"))["reels"]:
            add(f"campaign plan #{r.get('n')}", " ".join(str(r.get(k, "")) for k in ("topic", "hook", "brief")))
    except Exception:
        pass
    for f in sorted((ROOT / "pyq_src" / "specs").glob("*.json")):
        add(f"pyq_src/specs/{f.name}", f.read_text(encoding="utf-8"))
    bank = sorted((ROOT / "pyq_src").glob("Verified_PYQs_Master_Bank*.xlsx"))
    if bank:
        try:
            from openpyxl import load_workbook
            wb = load_workbook(bank[-1], read_only=True)
            for ws in wb.worksheets:
                for n, row in enumerate(ws.iter_rows(values_only=True)):
                    add(f"PYQ bank {ws.title} row {n + 1}", " ".join(str(c) for c in row if c))
        except Exception as e:
            print("[dedupe] PYQ bank not read:", e)
    try:
        for e in json.loads((ROOT / "youtube" / "plan.json").read_text(encoding="utf-8"))["plan"]:
            if e.get("series") != "Long Video Shorts":
                add(f"YouTube plan {e['date']} {e['series']}: {e['title']}", e["title"] + " " + e.get("group", ""))
    except Exception:
        pass
    return docs


def short_text(spec, sh):
    sys.path.insert(0, str(HERE))
    import clips as C
    sc = next(s for s in spec["scenes"] if s["id"] == sh["scene"])
    lines = [C.line(x, "rohit")[1] for x in sc["say"][sh.get("from", 0):]]
    return " ".join(lines + [sc.get("label", ""), sh["title"], sh["screen"]] + [str(x) for x in sh["say"]])


def check(ids, docs=None):
    docs = docs or corpus()
    df = Counter(t for _, c in docs for t in c)
    idf = lambda t: math.log((len(docs) + 1) / (df.get(t, 0) + 1)) + 1
    bad = []
    for sid in ids:
        spec = json.loads((HERE / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
        for sh in spec.get("shorts", []):
            mine = set(toks(short_text(spec, sh)))
            total = sum(idf(t) for t in mine) or 1
            scored = sorted(((sum(idf(t) for t in mine & set(c)) / total, n, sorted(mine & set(c), key=idf, reverse=True)[:8])
                             for n, c in docs), reverse=True)[:3]
            top = scored[0]
            tag = "REPEAT" if top[0] >= REPEAT else "close" if top[0] >= CLOSE else "new"
            print(f"{tag:6} {sid}/{sh['kind']:8} {top[0]:.2f}  ← {top[1]}  shared: {', '.join(top[2])}")
            for s, n, w in scored[1:]:
                if s >= CLOSE:
                    print(f"{'':6} {'':{len(sid) + 10}} {s:.2f}  ← {n}  shared: {', '.join(w)}")
            sh["dedupe"] = {"score": round(top[0], 2), "nearest": top[1], "verdict": tag}
            if tag == "REPEAT":
                bad.append(f"{sid}/{sh['kind']}")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    ids = [f.stem for f in sorted((HERE / "specs").glob("*.json")) if json.loads(f.read_text(encoding="utf-8")).get("shorts")] \
        if a == ["--all"] else a
    bad = check(ids)
    print(f"{len(bad)} repeat(s)" + (": " + ", ".join(bad) if bad else ""))
    sys.exit(1 if bad else 0)
