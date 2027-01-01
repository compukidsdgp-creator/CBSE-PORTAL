#!/usr/bin/env python3
"""YouTube title, description (with chapter timestamps from the real render timeline) and tags for a long video.

    python3 longvid/meta.py <spec id>      → longvid/build/<id>/youtube.json and youtube.txt (copy-paste ready)

Spec "seo" block: {"keyword", "title", "lead": [2–3 sentences], "related": [phrases], "links": [[label, url]],
"hashtags": [3], "tags": [...]}; every scene may carry "label" for its chapter timestamp.
Rules (checked): title ≤ 100 chars and starts with the keyword; the description's first line contains the keyword;
no exam year (20xx) in the title, first description line, hashtags or thumbnail stamp, so videos stay evergreen;
YouTube chapters need 0:00 first, ≥ 3 chapters, each ≥ 10 s; tags ≤ 500 characters in total.
"""
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

HERE = Path(__file__).resolve().parent


def ts(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}" if s < 3600 else f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


PAUSE = re.compile(r"रोकिए|रुकिए|सोचिए|रुककर")
STAT = re.compile(r"\d+\s*%|प्रतिशत|परसेंट")


def script_rules(spec):
    """The long-video format every script follows (owner's review, 22 Dec 2026). See longvid/GUIDE.md."""
    import clips as C
    p, sc = [], spec["scenes"]
    lines = [(s["id"], C.line(x, spec.get("voice", "rohit"))) for s in sc for x in s["say"]]
    if not sc or sc[0]["id"] != "hook":
        p.append("first scene must be the hook (before the sting)")
    elif sum(len(C.line(x, "")[1]) for x in sc[0]["say"]) > 260:
        p.append("hook too long — keep it to about 12–15 seconds")
    if any(STAT.search(t) for _, (_, t) in lines):
        p.append("a line quotes a percentage — only use figures with a source")
    if not any(v == "me" for sid, (v, _) in lines if sid in ("intro", "hook")):
        p.append("the greeting should be in the owner's own voice ({\"me\": …} in the intro)")
    if sum(1 for _, (_, t) in lines if PAUSE.search(t)) < 2:
        p.append("add 2–3 pause-and-try / think cues")
    mid = [i for i, (_, (_, t)) in enumerate(lines) if "सीबीएसई मॉक" in t]
    if not any(0.25 < i / len(lines) < 0.75 for i in mid):
        p.append("add a mid-video call to action (cbsemock.org.in) around the middle")
    outro = " ".join(C.line(x, "")[1] for s in sc if s["id"] == "outro" for x in s["say"])
    if "स्कोर" not in outro or "कमेंट" not in outro:
        p.append("outro must ask for the viewer's score in the comments")
    if not sc or sc[-1].get("hold", 0) < 12 or sc[-1]["say"]:
        p.append("last scene must be a silent end card of 12–20 s (hold) for YouTube end-screen elements")
    return p


PROMISE = re.compile(r"one ?shot|full chapter|complete chapter|marathon|all questions|full syllabus", re.I)


def measured_searches(sid):
    """Real student searches measured for this video's chapter (seo/youtube/topics.json, via its plan slot / pool)."""
    try:
        import order as O
        P = O.jload(O.PLAN, {"slots": [], "pool": []})
        x = next((s for s in P["slots"] + P.get("pool", []) if s.get("spec") == sid and s.get("topic")), None)
        if not x:
            return None
        T = O.jload(O.TOPICS, {"topics": {}})["topics"].values()
        k = O.key(x["cls"], x["topic"])
        t = next((t for t in T if t.get("kind") == "chapter" and k in (O.key(t["class"], t["title"]),
                                                                       O.key(t["class"], re.split(r"[:(]", t["title"])[0]))), None)
        return [q.lower() for q in (t or {}).get("suggestions", [])] or None
    except Exception:
        return None


def seo_rules(sid, spec):
    """SEO standard (owner, 29 Dec 2026 — GUIDE.md "YouTube algorithm and SEO standard")."""
    seo, p = spec["seo"], []
    kw = seo["keyword"].lower()
    if len(kw) > 75:
        p.append("keyword longer than 75 characters — it must fit in the title's visible part on a phone")
    if PROMISE.search(seo["title"]) or PROMISE.search(kw):
        p.append("title promises a one-shot / full chapter — this video is a recap + 8–10 questions + 3 mistakes; viewers who "
                 "expect more leave early, and early exits hurt ranking")
    tags = [t.lower() for t in seo.get("tags", [])]
    if len(tags) < 8:
        p.append(f"only {len(tags)} tags — use 8–15 real searches")
    if not any(kw in t or t in kw for t in tags):
        p.append("the keyword itself is not among the tags")
    if len(" ".join(seo["lead"]).split()) < 45:
        p.append("description opening too thin — 2–3 sentences (≥ 45 words) that use the keyword and its variants")
    ms = measured_searches(sid)
    if ms is not None:
        words = lambda q: set(re.findall(r"[a-z0-9]+", q)) - {"cbse", "board", "ncert", "hindi", "and", "the", "of"}
        if not any(words(kw) <= words(q) for q in ms):
            p.append("keyword is not a measured student search for this chapter (seo/youtube/topics.json suggestions)")
    return p


def build(sid):
    spec = json.loads((HERE / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
    tl = json.loads((HERE / "build" / sid / "timeline.json").read_text())
    seo = spec["seo"]
    labels = {sc["id"]: sc.get("label") for sc in spec["scenes"]}
    st = tl.get("sting") or {"at": 1e9, "dur": 0}
    shift = lambda x: x + st["dur"] if x >= st["at"] else x
    chapters = [(0 if i == 0 else shift(s["start"]), labels[s["id"]]) for i, s in enumerate(tl["scenes"]) if labels.get(s["id"])]
    probs = []
    if not seo["title"].lower().startswith(seo["keyword"].lower()):
        probs.append("title must start with the keyword")
    if len(seo["title"]) > 100:
        probs.append(f"title too long ({len(seo['title'])})")
    # packaging rule (owner, 2 Jan 2027, from seo/youtube/compare/real10): 12 of the top 15 titles carry an emoji
    if "🔥" not in seo["title"] and "Mistakes" in seo["title"]:
        probs.append("title needs the series marker: '<keyword> 🔥 Most Expected + 3 Mistakes | CBSE Board'")
    if seo["keyword"].lower() not in seo["lead"][0].lower():
        probs.append("first description line must contain the keyword")
    year = re.compile(r"\b20\d\d\b")
    for where, text in (("title", seo["title"]), ("first description line", seo["lead"][0]),
                        ("hashtags", " ".join(seo["hashtags"])), ("thumbnail stamp", spec.get("thumb", {}).get("stamp", ""))):
        if year.search(text):
            probs.append(f"{where} names a year; keep it evergreen (say 'CBSE Board')")
    if len(chapters) < 3 or chapters[0][0] != 0 or any(b[0] - a[0] < 10 for a, b in zip(chapters, chapters[1:])):
        probs.append("chapters: 0:00 first, at least 3, each ≥ 10 s")
    probs += script_rules(spec)
    for sh in spec.get("shorts", []):                   # GUIDE.md "Shorts cut from each video"
        w = f"short '{sh.get('kind')}'"
        if not all(sh.get(k) for k in ("kind", "scene", "screen", "say", "title")):
            probs.append(f"{w}: needs kind, scene, screen, say and title")
            continue
        if sh["scene"] not in {x["id"] for x in spec["scenes"]}:
            probs.append(f"{w}: scene {sh['scene']} does not exist")
        if any(year.search(t) for t in (sh["title"], sh["screen"], " ".join(map(str, sh["say"])))):
            probs.append(f"{w}: names a year")
        if len(sh["title"]) > 100 or "#shorts" not in sh["title"].lower():
            probs.append(f"{w}: title ≤ 100 characters and ending with #shorts")
        if not 8 <= len(sh["screen"]) <= 40:
            probs.append(f"{w}: on-screen hook should be 3–7 words (≤ 40 characters)")
        if len([x for x in " ".join(t if isinstance(t, str) else next(iter(t.values())) for t in sh["say"]).split()
                if re.search(r"\w", x)]) > 14:
            probs.append(f"{w}: spoken hook too long (≤ 14 words, ~5 s)")
    if sum(len(t) for t in seo["tags"]) > 480:
        probs.append("tags over 480 characters")
    probs += seo_rules(sid, spec)
    desc = "\n".join(seo["lead"]) + "\n\n"
    desc += "⏱ Chapters\n" + "\n".join(f"{ts(t)} {lab}" for t, lab in chapters) + "\n\n"
    desc += "\n".join(f"{lab}: {url}" for lab, url in seo["links"]) + "\n\n"
    if seo.get("related"):
        desc += "Also useful if you searched for: " + ", ".join(seo["related"]) + ".\n\n"
    desc += " ".join(seo["hashtags"])
    out = {"title": seo["title"], "description": desc, "tags": seo["tags"], "chapters": [[ts(t), l] for t, l in chapters],
           "thumbnail": f"longvid/build/{sid}/thumb.jpg", "problems": probs}
    d = HERE / "build" / sid
    (d / "youtube.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "youtube.txt").write_text(f"TITLE\n{out['title']}\n\nDESCRIPTION\n{desc}\n\nTAGS\n{', '.join(seo['tags'])}\n", encoding="utf-8")
    print("\n".join(probs) if probs else "OK", "→", d / "youtube.txt")
    return out


if __name__ == "__main__":
    build(sys.argv[1])
