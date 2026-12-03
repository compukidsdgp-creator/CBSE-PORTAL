#!/usr/bin/env python3
"""
competitive.py — the JEE / NEET WHY? series (premium 2.5D look, see premium.py).

Library:  competitive/library.json  (owner's sheet, cleaned: JEE + NEET active; CA / MBA / B.Tech parked for the
          future second channel — they never reach this channel or the portal)
Modules:  why_reels/<jee_|neet_><name>.py with EXAM = "JEE" | "NEET" and COMP_ID = <library id>
Videos:   formula-posts/competitive/queue/<order:03d>_why_<module>.mp4 (+ .txt caption) → posted/ after posting

Posting (Facebook + Instagram): Mon / Tue / Thu / Sat, the WHY? slot (CBSE WHY? owns Sun / Wed / Fri).
YouTube: a daily 9 PM lane (youtube_upload.py), playlists JEE & NEET Physics / Chemistry, JEE Maths, NEET Biology.
Portal:  /jee-neet-why/ (reels_page.py) — JEE and NEET only.
Nothing posts and nothing appears on YouTube or the portal until the owner approves the pilot:
formula-posts/competitive/ENABLED must exist.

    python3 competitive.py next              the library idea the daily writer should make next (JSON)
    python3 competitive.py render-missing    render every EXAM module without a video (prints new files)
    python3 competitive.py render-hindi      render the Hindi version of every module with a HINDI block and its voice
                                             (voice: tools/parler_voice.py in the "WHY? Hindi" workflow)
    python3 competitive.py due               exit 0 if a JEE/NEET reel should post in today's slot
    python3 competitive.py post [--dry-run]
    python3 competitive.py due-hi | post-hi [--dry-run]   the Hindi version (Mon/Tue/Thu/Sat 7 PM, comp-post-hi.yml)
    python3 competitive.py status
"""
import importlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIB = ROOT / "competitive" / "library.json"
BASE = ROOT / "formula-posts" / "competitive"
QUEUE, POSTED, ENABLED = BASE / "queue", BASE / "posted", BASE / "ENABLED"
HI_DIR = BASE / "hindi"             # parallel Hindi versions (portal tab /jee-neet-why-hindi/)
LOG = BASE / "comp_log.csv"
IST = timezone(timedelta(hours=5, minutes=30))
DAYS = {0, 1, 3, 5}                 # Mon, Tue, Thu, Sat (Monday = 0)
PILOT = ["jee_weightless", "jee_water_angle", "neet_dna_semicons"]


def enabled():
    return ENABLED.exists()


def library():
    return json.loads(LIB.read_text(encoding="utf-8"))


def save_library(d):
    LIB.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def modules():
    """{module_name: (exam, comp_id)} for every why_reels module in the series."""
    out = {}
    for f in sorted((ROOT / "why_reels").glob("[a-z]*.py")):
        s = f.read_text(encoding="utf-8")
        e = re.search(r'^EXAM\s*=\s*"(JEE|NEET)"', s, re.M)
        i = re.search(r"^COMP_ID\s*=\s*(\d+)", s, re.M)
        if e:
            out[f.stem] = (e.group(1), int(i.group(1)) if i else 0)
    return out


def video(name):
    for d in (QUEUE, POSTED):
        for f in d.glob(f"*_why_{name}.mp4") if d.exists() else []:
            return f
    return None


def order_of(cid, lib=None):
    lib = lib or library()
    e = next((x for x in lib["ideas"] if x["id"] == cid), None)
    return e.get("order", 900) if e else 900


def sync_library():
    """Mark library ideas as done when a module claims them."""
    lib = library()
    mods = {cid: n for n, (_, cid) in modules().items() if cid}
    ch = False
    for e in lib["ideas"]:
        if e["id"] in mods and e.get("module") != mods[e["id"]] and e["status"] in ("todo", "done"):
            e["status"], e["module"] = "done", mods[e["id"]]
            ch = True
    if ch:
        save_library(lib)
    return lib


def next_job():
    lib = sync_library()
    todo = sorted((e for e in lib["ideas"] if e["status"] == "todo" and e.get("order")), key=lambda e: e["order"])
    return {"action": "write", **todo[0]} if todo else {"action": "none"}


def render_missing():
    QUEUE.mkdir(parents=True, exist_ok=True)
    lib = sync_library()
    new = []
    pilot_first = sorted(modules().items(), key=lambda kv: (kv[0] not in PILOT, order_of(kv[1][1], lib)))
    for name, (exam, cid) in pilot_first:
        if video(name):
            continue
        n = PILOT.index(name) + 1 if name in PILOT else order_of(cid, lib) + 3
        out = QUEUE / f"{n:03d}_why_{name}.mp4"
        print(f"[comp] rendering {exam} {name} → {out.name} …", flush=True)
        r = subprocess.run([sys.executable, str(ROOT / "why_kit.py"), "--reel", name, "--out", str(out)])
        if r.returncode:
            print(f"[comp] {name}: render failed"); continue
        mod = importlib.import_module(f"why_reels.{name}")
        out.with_suffix(".txt").write_text(mod.CAPTION.strip() + "\n", encoding="utf-8")
        new.append(str(out.relative_to(ROOT)))
    print("\n".join(new) if new else "[comp] nothing to render")
    return new


def hindi_video(name):
    for d in (HI_DIR, HI_DIR / "posted"):
        for f in d.glob(f"*_why_{name}_hi.mp4") if d.exists() else []:
            return f
    return None


def render_hindi():
    HI_DIR.mkdir(parents=True, exist_ok=True)
    new = []
    for name in modules():
        f = ROOT / "why_reels" / f"{name}.py"
        if not re.search(r"^HINDI\s*=", f.read_text(encoding="utf-8"), re.M) or hindi_video(name):
            continue
        if not any((ROOT / "formula-posts" / "why" / "voice_hi" / name / f"end{x}").exists() for x in (".wav", ".opus")):
            print(f"[comp-hi] {name}: Hindi voice missing — skipped"); continue
        en = video(name)
        if en:
            num = en.name.split("_", 1)[0]
        else:                                   # same number the English render will get
            cid = modules()[name][1]
            num = f"{PILOT.index(name) + 1 if name in PILOT else order_of(cid) + 3:03d}"
        out = HI_DIR / f"{num}_why_{name}_hi.mp4"
        print(f"[comp-hi] rendering {name} → {out.name} …", flush=True)
        r = subprocess.run([sys.executable, str(ROOT / "why_kit.py"), "--reel", name, "--lang", "hi", "--out", str(out)])
        if r.returncode or not out.exists():
            print(f"[comp-hi] {name}: render failed"); continue
        mod = importlib.import_module(f"why_reels.{name}")
        out.with_suffix(".txt").write_text(mod.HINDI["caption"].strip() + "\n", encoding="utf-8")
        new.append(str(out.relative_to(ROOT)))
    print("\n".join(new) if new else "[comp-hi] nothing to render")
    return new


HI_POSTED = HI_DIR / "posted"


def due_hi():
    """Hindi version: same days (Mon/Tue/Thu/Sat), its own 7 PM slot."""
    if not enabled():
        print("[comp-hi] not enabled"); return False
    if datetime.now(IST).weekday() not in DAYS:
        print("[comp-hi] not a JEE/NEET day"); return False
    if not any(HI_DIR.glob("*_hi.mp4")):
        print("[comp-hi] Hindi queue empty"); return False
    return True


def post_hi(dry=False):
    import post_formula_reel as PF
    import social_links as SL
    PF.LOG_CSV = BASE / "comp_hi_log.csv"
    q = sorted(HI_DIR.glob("*_hi.mp4"))
    if not q:
        print("::warning::JEE/NEET Hindi queue is empty"); return False
    reel = q[0]
    txt = reel.with_suffix(".txt")
    caption = txt.read_text(encoding="utf-8").strip()
    print(f"[comp-hi] {reel.name} ({len(q)} in queue)\n{caption[:200]}\n")
    fb = PF._upload_video_fb(reel, caption, dry_run=dry)
    if fb:
        title = caption.splitlines()[0].split("—", 1)[-1].strip()
        link = ("📺 और JEE & NEET WHY? रील हिंदी में → https://cbsemock.org.in/jee-neet-why-hindi/\n"
                "🌐 फ्री नोट्स और मॉक पेपर → https://cbsemock.org.in")
        SL.post_fb_comment(fb, f"{title}\n\n{link}", PF.FB_TOKEN, dry_run=dry)
    ig = PF._upload_reel_instagram(reel, SL.ig_caption(caption), dry_run=dry)
    if not dry and (fb or ig):
        HI_POSTED.mkdir(parents=True, exist_ok=True)
        shutil.move(str(reel), str(HI_POSTED / reel.name))
        if txt.exists():
            shutil.move(str(txt), str(HI_POSTED / txt.name))
    PF.log_reel(reel.name, fb, ig, dry)
    print(f"FB: {fb or 'FAILED'} | IG: {ig or 'FAILED'}")
    return bool(fb and ig)


def due():
    if not enabled():
        print("[comp] not enabled yet (pilot awaiting approval)"); return False
    if datetime.now(IST).weekday() not in DAYS:
        print("[comp] not a JEE/NEET day"); return False
    if not any(QUEUE.glob("*.mp4")):
        print("[comp] queue empty"); return False
    return True


def post(dry=False):
    import post_formula_reel as PF
    import social_links as SL
    PF.LOG_CSV = LOG
    POSTED.mkdir(parents=True, exist_ok=True)
    q = sorted(QUEUE.glob("*.mp4"))
    if not q:
        print("::warning::JEE/NEET WHY? queue is empty"); return False
    reel = q[0]
    txt = reel.with_suffix(".txt")
    caption = txt.read_text(encoding="utf-8").strip()
    print(f"[comp] {reel.name} ({len(q)} in queue)\n{caption[:200]}\n")
    fb = PF._upload_video_fb(reel, caption, dry_run=dry)
    if fb:
        title = caption.splitlines()[0].split("WHY? —", 1)[-1].strip()
        link = ("📺 More JEE & NEET WHY? reels → https://cbsemock.org.in/jee-neet-why/\n"
                "🌐 Free notes & mock papers → https://cbsemock.org.in")
        SL.post_fb_comment(fb, f"{title}\n\n{link}", PF.FB_TOKEN, dry_run=dry)
    ig = PF._upload_reel_instagram(reel, SL.ig_caption(caption), dry_run=dry)
    if not dry and (fb or ig):
        shutil.move(str(reel), str(POSTED / reel.name))
        if txt.exists():
            shutil.move(str(txt), str(POSTED / txt.name))
    PF.log_reel(reel.name, fb, ig, dry)
    print(f"FB: {fb or 'FAILED'} | IG: {ig or 'FAILED'}")
    return bool(fb and ig)


def status():
    lib = sync_library()
    from collections import Counter
    c = Counter((e["exam"], e["status"]) for e in lib["ideas"] if e["exam"] in ("JEE", "NEET"))
    q = len(list(QUEUE.glob("*.mp4"))) if QUEUE.exists() else 0
    p = len(list(POSTED.glob("*.mp4"))) if POSTED.exists() else 0
    print(f"enabled: {enabled()} · modules: {len(modules())} · queue: {q} · posted: {p}")
    print("library:", dict(sorted(c.items())))
    nx = next_job()
    print("next:", f"#{nx['id']} [{nx['exam']} {nx['subject']}] {nx['title']}" if nx["action"] == "write" else "none")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "next":
        print(json.dumps(next_job(), ensure_ascii=False, indent=1))
    elif cmd == "render-missing":
        render_missing()
    elif cmd == "render-hindi":
        render_hindi()
    elif cmd == "due-hi":
        sys.exit(0 if due_hi() else 1)
    elif cmd == "post-hi":
        sys.exit(0 if post_hi("--dry-run" in sys.argv) else 1)
    elif cmd == "due":
        sys.exit(0 if due() else 1)
    elif cmd == "post":
        sys.exit(0 if post("--dry-run" in sys.argv) else 1)
    else:
        status()
