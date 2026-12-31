"""Weekly Quora answer kit for the owner to post by hand (shown in the admin panel's Quora tab).

One file per week: quora/answers/<monday>.json
{
  "week": "2026-12-07",
  "answers": [
    {
      "id": "q1",
      "subject": "Physics · Class 12",          # short label shown in admin
      "questions": ["How do I score 95+ in CBSE Class 12 Physics?", "..."],   # 1-3 phrasings to search on Quora
      "search": "score 95 CBSE class 12 physics", # Quora search box text
      "topic_page": "formula-board/",   # optional, for the writer only: the portal page the content draws on (never in the answer)
      "image": "formula-board/img/03b-physics-ray-optics-class12.jpg",      # optional: card to add mid-answer
      "answer": "markdown-lite: paragraphs, **bold**, '- ' bullets, '1. ' steps"
    }
  ]
}
Posted state (ticked in admin): quora/posted.json {"<week>/<id>": "<date>"}.

  python3 quora_kit.py next            # which week to write + every earlier question / link (avoid repeats) + pages to link
  python3 quora_kit.py check <file>    # validate a week file before committing
"""
import difflib
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIR = ROOT / "quora" / "answers"
IST = timezone(timedelta(hours=5, minutes=30))
SITE = "https://cbsemock.org.in/"


def monday(d):
    return d - timedelta(days=d.weekday())


def weeks():
    return sorted(DIR.glob("*.json"))


def local_path(url):
    """Site URL → file in the repo (None if not a portal URL)."""
    if not url.startswith(SITE):
        return None
    p = url[len(SITE):].split("#")[0].split("?")[0]
    if p == "" or p.endswith("/"):
        p += "index.html"
    return ROOT / p


def words(md):
    return len(re.findall(r"[A-Za-z0-9ऀ-ॿ]+", md))


def next_cmd():
    today = datetime.now(IST).date()
    target = monday(today) + timedelta(days=7)
    have = {f.stem for f in weeks()}
    if monday(today).isoformat() not in have:
        target = monday(today)
    print(f"write: quora/answers/{target.isoformat()}.json" if target.isoformat() not in have
          else f"action: none ({target.isoformat()} already written)")
    print("\n## Questions and links already used (do not repeat):")
    for f in weeks():
        for a in json.loads(f.read_text())["answers"]:
            print(f"- [{f.stem}] {a['questions'][0]}  →  {a['link']}")
    print("\n## Portal pages you can link (one per answer):")
    for sect, glob in (("JEE/NEET explainers", "jee-neet-why/*/index.html"), ("Free mock papers", "free-mock-papers/index.html"),
                       ("Mock Zone subject pages", "cbse-class-*-mock-papers.html"), ("Chapter notes", "notes/class-*/*/*.html"),
                       ("Galleries", "*/index.html")):
        files = sorted(ROOT.glob(glob))
        if sect == "Galleries":
            files = [f for f in files if f.parent.name in ("formula-board", "why-reels", "formula-reels", "jee-neet-why", "jee-neet-why-hindi", "go")]
        print(f"### {sect}")
        for f in files:
            rel = f.relative_to(ROOT).as_posix()
            print("  " + SITE + (rel[:-10] if rel.endswith("index.html") else rel))
    print("### Formula cards (use as `image`; link formula-board/#<name>)")
    print("  " + " ".join(p.stem for p in sorted((ROOT / "formula-board" / "img").glob("*.jpg"))))


def check(path):
    p = Path(path)
    d = json.loads(p.read_text())
    errs = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.get("week", "")) or date.fromisoformat(d["week"]).weekday() != 0:
        errs.append("week must be a Monday (YYYY-MM-DD)")
    if p.stem != d.get("week"):
        errs.append("file name must be <week>.json")
    A = d.get("answers", [])
    if not 3 <= len(A) <= 5:
        errs.append("3-5 answers per week")
    seen_q = {a["questions"][0].lower() for f in weeks() if f.resolve() != p.resolve()
              for a in json.loads(f.read_text())["answers"]}
    ids = set()
    for a in A:
        tag = a.get("id", "?")
        for k in ("id", "subject", "questions", "search", "answer"):
            if not a.get(k):
                errs.append(f"{tag}: missing {k}")
        if tag in ids:
            errs.append(f"{tag}: duplicate id")
        ids.add(tag)
        if not a.get("questions") or not a.get("answer"):
            continue
        if a["questions"][0].lower() in seen_q:
            errs.append(f"{tag}: question already answered in an earlier week")
        if a.get("image"):
            errs.append(f"{tag}: no images — our cards carry the site name, which counts as promotion")
        if a.get("image") and not (ROOT / a["image"]).exists():
            errs.append(f"{tag}: image not found: {a['image']}")
        md = a["answer"]
        n = words(md)
        if not 180 <= n <= 480:
            errs.append(f"{tag}: {n} words (keep 180-480)")
        # Link-free rule (31 Dec 2026, after the CBSE-MOCK Quora account was banned for "driving traffic to an external site"):
        # no links, no site name, no disclosure footer, no repeated sign-off. The answer is the whole value.
        if re.search(r"https?://|www\.|\b[\w-]+\.(?:org|com|in|net|nic)\b", md, re.I):
            errs.append(f"{tag}: no links or web addresses of any kind (Quora treats them as traffic-driving)")
        if re.search(r"cbse\s?mock", md, re.I):
            errs.append(f"{tag}: do not name CBSEMock or any website — no promotion at all")
        if re.search(r"\b(link in (my )?bio|check (my|our) (profile|site|website|channel)|visit (my|our)|DM me|subscribe)\b", md, re.I):
            errs.append(f"{tag}: no calls to visit a profile, site or channel")
        last = [l for l in md.strip().splitlines() if l.strip()][-1]
        for f in weeks():
            if f.resolve() == p.resolve():
                continue
            for b in json.loads(f.read_text())["answers"]:
                bl = [l for l in b["answer"].strip().splitlines() if l.strip()][-1]
                if "Disclosure" not in bl and difflib.SequenceMatcher(None, last.lower(), bl.lower()).ratio() > 0.6:
                    errs.append(f"{tag}: closing line is too like {f.stem}/{b['id']} — every answer ends in its own words"); break
        if re.search(r"<[a-z/][^>]*>|^#+ ", md, re.M):
            errs.append(f"{tag}: markdown-lite only (no HTML, no # headings) — use **bold**, '- ', '1. '")
    print("\n".join(errs) if errs else f"OK — {len(A)} answers, week {d.get('week')}")
    return not errs


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "next":
        next_cmd()
    elif len(sys.argv) == 3 and sys.argv[1] == "check":
        sys.exit(0 if check(sys.argv[2]) else 1)
    else:
        print(__doc__)
