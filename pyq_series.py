"""PYQ reel series: render, keep full-quality masters in Google Drive (no video copies in the repo), queue for posting.

  python3 pyq_series.py status
  python3 pyq_series.py render-missing [--only PYQ-001,FLASH-001]   # render every spec × language not yet in Drive
  python3 pyq_series.py fetch PYQ-001 en                          # download the Drive master (MD5-checked) → prints path
  python3 pyq_series.py due <slot>     # slot: explainer-en | explainer-hi | flash-en | flash-hi → exit 0 if a post is due
  python3 pyq_series.py post <slot> [--dry-run]                    # FB + IG from the Drive master; ledger records it
  python3 pyq_series.py next            # for the writer: next bank PYQs to script + flash recap candidates
  python3 pyq_series.py check <spec.json>                         # validate a spec before committing

Posting (owner approved 8 Dec 2026): one explainer a day (EN 6:31 PM, HI 8:31 PM IST), Flash recap reels Wed + Sun
(EN 11:31 AM, HI 4:31 PM IST). Each flash reel recaps 5 explainer PYQs already posted. YouTube: youtube_upload.py lanes.

Ledger pyq_src/ledger.json: {"PYQ-001/en": {"drive": "<path in CBSEMock Reels>", "md5": …, "bytes": …, "seconds": …,
"poster": "pyq/img/posters/PYQ-001_en.jpg", "rendered": date, "youtube": id?, "posted": {...}}}
Drive folders: "12 JEE & NEET PYQ - English/<Explainers|Flash>/<Subject>/<file>.mp4" and "13 JEE & NEET PYQ - Hindi/…".
"""
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPECS = ROOT / "pyq_src" / "specs"
LEDGER = ROOT / "pyq_src" / "ledger.json"
POSTERS = ROOT / "pyq" / "img" / "posters"
IST = timezone(timedelta(hours=5, minutes=30))
LANGS = ("en", "hi")
ENABLED = ROOT / "pyq_src" / "ENABLED"
BANK = ROOT / "pyq_src" / "Verified_PYQs_Master_Bank-v3.xlsx"
FLASH_DAYS = (2, 6)          # Wed, Sun
SLOT_AT = {"explainer-en": (18, 47), "explainer-hi": (20, 43), "flash-en": (11, 43), "flash-hi": (16, 43)}
# cron-job.org calls each slot on time (workflow_dispatch); a GitHub schedule run counts only from 20 min before the
# slot until midnight IST, because GitHub often fires hours late and a post at 2 AM would also start a new "day".
SITE = "https://cbsemock.org.in/pyq/"


def ledger():
    return json.loads(LEDGER.read_text()) if LEDGER.exists() else {}


def save(L):
    LEDGER.write_text(json.dumps(L, indent=1, ensure_ascii=False) + "\n")


def specs():
    return {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted(SPECS.glob("*.json"))}


def drive_path(spec, lang, fname):
    top = "12 JEE & NEET PYQ - English" if lang == "en" else "13 JEE & NEET PYQ - Hindi"
    kind = "Explainers" if spec["kind"] == "explainer" else "Flash"
    subj = spec.get("subject") or (spec.get("exam") + " mixed")
    return f"{top}/{kind}/{subj}/{fname}"


def caption(spec, lang):
    L = spec["lang"][lang]
    if spec["kind"] == "explainer":
        title = f"{spec['badge'].title()} PYQ — {spec.get('chapter', '')} | 10-sec trick".replace("Jee", "JEE").replace("Neet", "NEET")
    else:
        title = f"5 {spec['exam']} PYQs — {spec.get('title_en', 'Flash')}"
    return f"TITLE: {title}\n\n{L.get('caption', '')}".strip() + "\n"


def _rclone():
    import media_backup as MB
    if not MB.drive_login():
        raise SystemExit("no Google Drive login (DRIVE_REFRESH_TOKEN) — cannot store the master")
    return MB, MB.rclone_conf()


def upload(local, rel, cap_text):
    MB, conf = _rclone()
    dst = f"{MB.REMOTE}/{rel}"
    for attempt in range(3):
        r = subprocess.run(["rclone", "--config", str(conf), "copyto", str(local), dst])
        if r.returncode == 0:
            break
    else:
        raise RuntimeError(f"Drive upload failed: {rel}")
    t = Path(tempfile.mkdtemp()) / Path(rel).with_suffix(".txt").name
    t.write_text(cap_text, encoding="utf-8")
    subprocess.run(["rclone", "--config", str(conf), "copyto", str(t), f"{MB.REMOTE}/{Path(rel).with_suffix('.txt')}"])
    out = subprocess.run(["rclone", "--config", str(conf), "md5sum", dst], capture_output=True, text=True).stdout.split()
    if not out or out[0] != MB.md5(local):
        raise RuntimeError(f"Drive copy of {rel} failed the MD5 check")
    return out[0]


def fetch(pid, lang):
    """Full-quality master from Drive → local temp path (MD5-checked). Never post anything else."""
    e = ledger().get(f"{pid}/{lang}")
    if not e:
        raise SystemExit(f"{pid}/{lang} is not rendered yet")
    MB, conf = _rclone()
    dst = Path(tempfile.mkdtemp(prefix="pyq_")) / Path(e["drive"]).name
    for attempt in range(3):
        subprocess.run(["rclone", "--config", str(conf), "copyto", f"{MB.REMOTE}/{e['drive']}", str(dst)])
        if dst.exists() and MB.md5(dst) == e["md5"]:
            return dst
    raise RuntimeError(f"could not fetch the Drive master of {pid}/{lang}")


def poster(mp4, at, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at:.2f}", "-i", str(mp4), "-frames:v", "1",
                    "-vf", "scale=540:-2", "-q:v", "4", str(out)], check=True)


def render_missing(only=None, outdir="/tmp/pyq_out"):
    import pyq_reel
    L, S = ledger(), specs()
    Path(outdir).mkdir(parents=True, exist_ok=True)
    made = []
    for pid, spec in S.items():
        if only and pid not in only:
            continue
        for lang in LANGS:
            key = f"{pid}/{lang}"
            if key in L or lang not in spec["lang"]:
                continue
            fname = f"{pid}_{lang}.mp4"
            local = Path(outdir) / fname
            info = pyq_reel.build(pid, lang, str(local))
            tl = info["timeline"]
            at = tl["reveal"][0] + 0.8 if "reveal" in tl else tl["a1"][0] + 0.8
            pst = POSTERS / f"{pid}_{lang}.jpg"
            poster(local, at, pst)
            rel = drive_path(spec, lang, fname)
            h = upload(local, rel, caption(spec, lang))
            L[key] = {"drive": rel, "md5": h, "bytes": local.stat().st_size, "seconds": info["total"],
                      "poster": str(pst.relative_to(ROOT)), "rendered": datetime.now(IST).date().isoformat()}
            save(L)
            made.append(str(local))
            print("NEW", local, flush=True)
    return made


def youtube_entries():
    """Plan rows for youtube_upload.extend(): every rendered PYQ master (title from the spec caption)."""
    S, out = specs(), []
    for key, v in sorted(ledger().items(), key=lambda kv: (kv[1].get("rendered", ""), kv[0])):
        pid, lang = key.split("/")
        if pid not in S:
            continue
        spec = S[pid]; L = spec["lang"][lang]
        flash = spec["kind"] == "flash"
        series = ("PYQ Flash" if flash else "PYQ") + (" Hindi" if lang == "hi" else "")
        t = L.get("yt_title") or caption(spec, lang).splitlines()[0].replace("TITLE: ", "")
        t = t if "#Shorts" in t else t + " #Shorts"
        out.append({"series": series, "group": f"{spec.get('exam', 'JEE')} {spec.get('subject', '')}".strip(),
                    "title": t if len(t) <= 100 else t[:97] + "…", "drive_path": v["drive"]})
    return out


def drive_captions():
    S, out = specs(), {}
    for key, v in ledger().items():
        pid, lang = key.split("/")
        if pid in S:
            out[v["drive"]] = S[pid]["lang"][lang].get("caption", "")
    return out


def slug(pid):
    """URL slug of a PYQ page: pyq-001-units-dimensions (stable once published)."""
    import re as _re
    sp = specs().get(pid, {})
    words = _re.sub(r"[^a-z0-9]+", "-", (sp.get("chapter") or sp.get("title_en") or "").lower()).strip("-")
    return f"{pid.lower()}-{words}"[:70].strip("-") if words else pid.lower()


def _today():
    return datetime.now(IST).date().isoformat()


def _queue(kind, lang):
    """Rendered reels of this kind/language not yet posted to FB/IG, in render order."""
    L, S = ledger(), specs()
    rows = [(v.get("rendered", ""), k) for k, v in L.items()
            if k.endswith("/" + lang) and k.split("/")[0] in S and S[k.split("/")[0]]["kind"] == kind and not v.get("fbig")]
    return [k for _, k in sorted(rows)]


def due(slot):
    kind, lang = slot.split("-")
    kind = "explainer" if kind == "explainer" else "flash"
    if not ENABLED.exists():
        print("[pyq] not enabled"); return False
    now = datetime.now(IST)
    h, m = SLOT_AT[slot]
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and not (h * 60 + m - 20 <= now.hour * 60 + now.minute):
        print(f"[pyq] {slot}: GitHub ran this {now:%H:%M} IST — before the slot or after midnight, skipped"); return False
    if kind == "flash" and now.weekday() not in FLASH_DAYS:
        print("[pyq] not a flash day"); return False
    L = ledger()
    if any(v.get("fbig") == _today() for k, v in L.items() if k.endswith("/" + lang) and specs().get(k.split("/")[0], {}).get("kind") == kind):
        print(f"[pyq] {slot} already posted today"); return False
    if not _queue(kind, lang):
        print(f"::warning::[pyq] nothing rendered to post for {slot}"); return False
    return True


def post(slot, dry=False):
    import post_formula_reel as PF
    import social_links as SL
    kind, lang = slot.split("-")
    kind = "explainer" if kind == "explainer" else "flash"
    q = _queue(kind, lang)
    if not q:
        print(f"::warning::[pyq] queue empty for {slot}"); return False
    key = q[0]; pid = key.split("/")[0]
    spec = specs()[pid]
    cap = spec["lang"][lang].get("caption", "").strip()
    PF.LOG_CSV = ROOT / "pyq_src" / "post_log.csv"
    video = fetch(pid, lang) if not dry else Path("/dev/null")
    print(f"[pyq] {slot}: {key} ({len(q)} in queue)\n{cap[:200]}\n")
    fb = PF._upload_video_fb(video, cap, dry_run=dry)
    if fb:
        page = SITE + (slug(pid) + "/" if kind == "explainer" else "")
        msg = (f"📘 Full solution + more PYQs → {page}\n🌐 Free notes & mock papers → https://cbsemock.org.in" if lang == "en" else
               f"📘 पूरा हल और और भी PYQ → {page}\n🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in")
        SL.post_fb_comment(fb, msg, PF.FB_TOKEN, dry_run=dry)
    ig = PF._upload_reel_instagram(video, SL.ig_caption(cap), dry_run=dry)
    if not dry and (fb or ig):
        L = ledger(); L[key]["fbig"] = _today(); L[key]["fb"] = fb; L[key]["ig"] = ig; save(L)
    PF.log_reel(f"{pid}_{lang}.mp4", fb, ig, dry)
    print(f"FB: {fb or 'FAILED'} | IG: {ig or 'FAILED'}")
    return bool(fb and ig)


# ── for the daily writer ──────────────────────────────────────────────────────
def bank():
    import openpyxl
    wb = openpyxl.load_workbook(BANK, read_only=True)
    out = []
    for r in wb["All Verified PYQs"].iter_rows(min_row=5, values_only=True):
        if r[0]:
            out.append(dict(zip(["id", "subject", "exam", "year", "question", "A", "B", "C", "D", "answer", "shortcut", "priority", "format", "source"], r)))
    return out


def next_cmd():
    S, L = specs(), ledger()
    done = {s.get("src") or pid for pid, s in S.items() if s["kind"] == "explainer"}
    today = datetime.now(IST).date()
    neet_on = today >= datetime(2027, 2, 1, tzinfo=IST).date()        # JEE first (JEE Main Session 1 late Jan); NEET from February
    def rank(q):
        jee = "JEE" in q["exam"]
        return (0 if q["priority"] == "High" else 1, 0 if (jee or neet_on) else 1, -int(q["year"] or 0), q["id"])
    todo = sorted([q for q in bank() if q["id"] not in done], key=rank)
    ahead = sum(1 for pid, s in S.items() if s["kind"] == "explainer" and not L.get(f"{pid}/en", {}).get("fbig"))
    print(f"explainer specs not yet posted (buffer): {ahead} — keep at least 4")
    print("## next bank PYQs to script (explainers):")
    for q in todo[:6]:
        print(f"- {q['id']} [{q['subject']}, {q['exam']}, {q['priority']}] {str(q['question'])[:110]}")
    fl = [pid for pid, s in S.items() if s["kind"] == "flash" and not L.get(f"{pid}/en", {}).get("fbig")]
    used = {it["src"] for s in S.values() if s["kind"] == "flash" for it in s.get("items", [])}
    cand = [(pid, s) for pid, s in S.items() if s["kind"] == "explainer" and L.get(f"{pid}/en", {}).get("fbig") and pid not in used]
    print(f"\nflash specs waiting: {len(fl)} — keep 2 ready (Wed + Sun)")
    print("## posted explainers not yet recapped in a flash reel (pick 5 of one exam):")
    for pid, s in cand:
        print(f"- {pid} [{s.get('exam')} {s.get('subject')}] {s['badge']}")
    nums = [int(p.split("-")[1]) for p in S if p.startswith("FLASH-")]
    print(f"\nnext flash id: FLASH-{(max(nums) if nums else 0) + 1:03d}")
    print("heroes available: triangle, planet, atom, dna, wave, surface, crystal")


def check(path):
    import re as _re
    p = Path(path); s = json.loads(p.read_text(encoding="utf-8")); errs = []
    if p.stem != s.get("id"):
        errs.append("file name must equal id")
    if s.get("hero") not in ("triangle", "planet", "atom", "dna", "wave", "surface", "crystal"):
        errs.append("hero must be one of the library heroes")
    for lang in LANGS:
        L = s.get("lang", {}).get(lang)
        if not L:
            errs.append(f"missing lang {lang}"); continue
        keys = [b["k"] for b in L["beats"]]
        if s["kind"] == "explainer":
            n = len(L.get("steps", []))
            want = ["hook", "question", "options", "reveal"] + [f"step{i + 1}" for i in range(n)] + (["trap"] if L.get("trap_note") else []) + ["cta"]
            if keys != want:
                errs.append(f"{lang}: beats must be {want}")
            if len(L.get("options", [])) != 4:
                errs.append(f"{lang}: 4 options")
            if not 1 <= n <= 3:
                errs.append(f"{lang}: 1-3 steps")
            if s.get("answer") not in (0, 1, 2, 3) or s.get("trap") not in (0, 1, 2, 3) or s.get("trap") == s.get("answer"):
                errs.append("answer/trap must be different option indexes 0-3")
        else:
            want = ["hook"] + [x for i in range(len(s.get("items", []))) for x in (f"q{i + 1}", f"a{i + 1}")] + ["cta"]
            if keys != want:
                errs.append(f"{lang}: beats must be {want}")
            if len(L.get("items", [])) != len(s.get("items", [])) or len(s.get("items", [])) != 5:
                errs.append(f"{lang}: exactly 5 items")
        words = sum(len(b["say"].split()) for b in L["beats"])
        hi_lim = 150 if lang == "hi" else 130       # Hindi words are shorter
        if s["kind"] == "explainer" and not 60 <= words <= hi_lim:
            errs.append(f"{lang}: narration {words} words (keep 60-{hi_lim}, ~40-50 s)")
        if lang == "hi":
            for b in L["beats"]:
                if _re.search(r"[0-9A-Za-z]", b["say"]):
                    errs.append(f"hi beat {b['k']}: no digits or Latin letters in say (write them as spoken in Devanagari)")
        if not L.get("caption") or "cbsemock.org.in" not in L.get("caption", ""):
            errs.append(f"{lang}: caption with cbsemock.org.in needed")
    print("\n".join(errs) if errs else "OK")
    return not errs


def status():
    L, S = ledger(), specs()
    for pid in S:
        print(pid, " ".join(f"{l}:{'✓' if f'{pid}/{l}' in L else '–'}" for l in LANGS))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["status"]:
        status()
    elif a[:1] == ["render-missing"]:
        only = a[a.index("--only") + 1].split(",") if "--only" in a else None
        render_missing(only)
    elif a[:1] == ["fetch"] and len(a) == 3:
        print(fetch(a[1], a[2]))
    elif a[:1] == ["due"] and len(a) == 2:
        sys.exit(0 if due(a[1]) else 1)
    elif a[:1] == ["post"] and len(a) >= 2:
        sys.exit(0 if post(a[1], "--dry-run" in a) else 1)
    elif a[:1] == ["next"]:
        next_cmd()
    elif a[:1] == ["check"] and len(a) == 2:
        sys.exit(0 if check(a[1]) else 1)
    else:
        print(__doc__)
