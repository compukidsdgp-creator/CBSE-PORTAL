"""Double-check gate for rebuilt virtual labs (owner, 15 Dec 2026: "nothing releases with error").

A lab draft is published only after a SECOND, independent run has verified exactly that version of the file.
    python3 lab_verify.py next                 → the next draft waiting for its double-check (JSON), or {"action":"none"}
    python3 lab_verify.py claim <lab id>       → mark it as being checked (other checker runs skip it for 2 hours)
    python3 lab_verify.py pass  <lab id> "<what you checked>"
    python3 lab_verify.py fail  <lab id> "<every problem, specific enough to fix>"   → goes back to a builder run
    python3 lab_verify.py status
Live labs listed in labs_content/recheck.json (published before they were double-checked) are checked the same way,
on the live file: pass → recorded as verified; fail → the live page goes back to its previous (old-design) version,
the failed rebuild becomes a draft with the checker's list of problems, and a builder revises it.
State: labs_content/verified.json  {lab id: {"sha": <sha1 of the draft file>, "at": …, "note": …}}.
A draft that is edited after its check has a different sha and must be checked again.
"""
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import lab_registry as LR

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "labs_content"
VER, VCLAIMS, RECHECK = SRC / "verified.json", SRC / "verify_claims.json", SRC / "recheck.json"
DRAFT_BAR = ('<div class="lab-draft" style="background:#fff4d6;color:#6b4e00;padding:8px 14px;font:600 14px Inter,sans-serif;'
             'text-align:center">Draft preview — waiting for approval in the admin panel</div>')


def _load(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save(p, d):
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path):
    return hashlib.sha1((ROOT / path).read_bytes()).hexdigest()


def is_verified(lab):
    """True when this exact draft file has passed the double-check."""
    v = _load(VER).get(lab["id"])
    return bool(v and lab.get("draft") and (ROOT / lab["draft"]).exists() and v.get("sha") == sha(lab["draft"]))


def recheck_list():
    r = _load(RECHECK)
    return r if isinstance(r, list) else []


def waiting():
    return [x for x in LR.labs() if x["state"] == "draft" and x.get("draft") and not is_verified(x)]


def next_job():
    busy = {k for k, t in _load(VCLAIMS).items() if time.time() - t < 2 * 3600}
    for x in waiting():
        if x["id"] not in busy:
            return {"action": "verify", "id": x["id"], "subject": x.get("subject"), "title": x.get("title"),
                    "draft": x["draft"], "old_lab": x.get("file"), "check": f"python3 lab_check.py {x['draft']}",
                    "waiting": len(waiting()) + len(recheck_list())}
    for lid in recheck_list():
        if lid in busy:
            continue
        x = find(lid)
        if x["state"] != "live":
            continue
        return {"action": "verify-live", "id": lid, "subject": x.get("subject"), "title": x.get("title"),
                "draft": x["file"], "check": f"python3 lab_check.py --live {x['file']}",
                "note": "This lab is ALREADY LIVE but was published before any double-check. Check the live file exactly as "
                        "you would a draft. On fail, lab_verify takes it off the site (the old version returns) until fixed.",
                "waiting": len(waiting()) + len(recheck_list())}
    return {"action": "none", "waiting": len(waiting()) + len(recheck_list())}


def _legacy_text(rel):
    """The newest committed version of a lab page that is NOT on the new standard (the version before the rebuild)."""
    import subprocess
    hs = subprocess.run(["git", "log", "--format=%H", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for h in hs:
        r = subprocess.run(["git", "show", f"{h}:{rel}"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() and LR.STANDARD_META not in r.stdout and not LR.is_redirect(r.stdout):
            return r.stdout
    return None


def _take_offline(lab, note, now):
    """Failed re-check of a live lab: put the old version back and turn the rebuild into a draft to revise."""
    live = ROOT / lab["file"]
    old = _legacy_text(lab["file"])
    if old is None:
        sys.exit("no earlier version found in git — leave it live and report it to the owner")
    s = live.read_text(encoding="utf-8")
    s = s.replace("../../", "../../../")
    s = re.sub(r"(<head[^>]*>)", r'\1\n<meta name="robots" content="noindex, nofollow">', s, count=1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + DRAFT_BAR, s, count=1)
    d = live.parent / "_drafts" / live.name
    d.parent.mkdir(exist_ok=True)
    d.write_text(s, encoding="utf-8")
    live.write_text(old, encoding="utf-8")
    ap = LR.approvals()
    ap[lab["id"]] = {"status": "changes", "at": now, "by": "double-check", "note": note}
    _save(SRC / "approvals.json", ap)


def find(lab_id):
    for x in LR.labs():
        if x["id"] == lab_id:
            return x
    sys.exit(f"unknown lab id: {lab_id}")


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "status"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if cmd == "next":
        print(json.dumps(next_job(), indent=1, ensure_ascii=False))
    elif cmd == "claim" and len(a) == 2:
        c = {k: t for k, t in _load(VCLAIMS).items() if time.time() - t < 24 * 3600}
        c[a[1]] = int(time.time()); _save(VCLAIMS, c); print("claimed for checking:", a[1])
    elif cmd == "pass" and len(a) >= 3 and len(a[2].strip()) >= 40:
        lab = find(a[1])
        if lab["id"] in recheck_list() and lab["state"] == "live":
            v = _load(VER); v[lab["id"]] = {"sha": sha(lab["file"]), "at": now, "note": a[2].strip()[:600], "live": True}; _save(VER, v)
            _save(RECHECK, [x for x in recheck_list() if x != lab["id"]])
            print("verified (live):", lab["id"]); return
        if not lab.get("draft"):
            sys.exit("that lab has no draft")
        v = _load(VER); v[lab["id"]] = {"sha": sha(lab["draft"]), "at": now, "note": a[2].strip()[:600]}; _save(VER, v)
        print("verified:", lab["id"])
    elif cmd == "fail" and len(a) >= 3 and len(a[2].strip()) >= 20:
        lab = find(a[1])
        if lab["id"] in recheck_list() and lab["state"] == "live":
            _take_offline(lab, a[2].strip(), now)
            _save(RECHECK, [x for x in recheck_list() if x != lab["id"]])
            c = _load(SRC / "claims.json"); c.pop(lab["id"], None); _save(SRC / "claims.json", c)
            print("taken off the site and sent back for changes:", lab["id"]); return
        ap = LR.approvals()
        ap[lab["id"]] = {"status": "changes", "at": now, "by": "double-check", "note": a[2].strip()}
        _save(SRC / "approvals.json", ap)
        v = _load(VER); v.pop(lab["id"], None); _save(VER, v)
        c = _load(SRC / "claims.json"); c.pop(lab["id"], None); _save(SRC / "claims.json", c)   # let a builder take it at once
        print("sent back for changes:", lab["id"])
    elif cmd == "status":
        w = waiting()
        print(f"{len(w)} draft(s) waiting for the double-check; {len(recheck_list())} live lab(s) to re-check; {len(_load(VER))} verified so far")
        for x in w:
            print("  ", x["id"])
        for x in recheck_list():
            print("   (live)", x)
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
