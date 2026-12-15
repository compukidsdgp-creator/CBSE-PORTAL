"""Double-check gate for rebuilt virtual labs (owner, 15 Dec 2026: "nothing releases with error").

A lab draft is published only after a SECOND, independent run has verified exactly that version of the file.
    python3 lab_verify.py next                 → the next draft waiting for its double-check (JSON), or {"action":"none"}
    python3 lab_verify.py claim <lab id>       → mark it as being checked (other checker runs skip it for 2 hours)
    python3 lab_verify.py pass  <lab id> "<what you checked>"
    python3 lab_verify.py fail  <lab id> "<every problem, specific enough to fix>"   → goes back to a builder run
    python3 lab_verify.py status
State: labs_content/verified.json  {lab id: {"sha": <sha1 of the draft file>, "at": …, "note": …}}.
A draft that is edited after its check has a different sha and must be checked again.
"""
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import lab_registry as LR

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "labs_content"
VER, VCLAIMS = SRC / "verified.json", SRC / "verify_claims.json"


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


def waiting():
    return [x for x in LR.labs() if x["state"] == "draft" and x.get("draft") and not is_verified(x)]


def next_job():
    busy = {k for k, t in _load(VCLAIMS).items() if time.time() - t < 2 * 3600}
    for x in waiting():
        if x["id"] not in busy:
            return {"action": "verify", "id": x["id"], "subject": x.get("subject"), "title": x.get("title"),
                    "draft": x["draft"], "old_lab": x.get("file"), "waiting": len(waiting())}
    return {"action": "none", "waiting": len(waiting())}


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
        if not lab.get("draft"):
            sys.exit("that lab has no draft")
        v = _load(VER); v[lab["id"]] = {"sha": sha(lab["draft"]), "at": now, "note": a[2].strip()[:600]}; _save(VER, v)
        print("verified:", lab["id"])
    elif cmd == "fail" and len(a) >= 3 and len(a[2].strip()) >= 20:
        lab = find(a[1])
        ap = LR.approvals()
        ap[lab["id"]] = {"status": "changes", "at": now, "by": "double-check", "note": a[2].strip()}
        _save(SRC / "approvals.json", ap)
        v = _load(VER); v.pop(lab["id"], None); _save(VER, v)
        c = _load(SRC / "claims.json"); c.pop(lab["id"], None); _save(SRC / "claims.json", c)   # let a builder take it at once
        print("sent back for changes:", lab["id"])
    elif cmd == "status":
        w = waiting()
        print(f"{len(w)} draft(s) waiting for the double-check; {len(_load(VER))} verified so far")
        for x in w:
            print("  ", x["id"])
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
