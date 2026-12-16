"""Publish approved lab drafts: virtual-labs/<subject>/_drafts/<file> → virtual-labs/<subject>/<file>.
Removes the noindex meta and the draft bar, then deletes the draft. Only drafts that pass lab_check --live are moved.

Sprint (owner's decision, 8 Dec 2026 – 7 Jan 2027): while today (IST) ≤ the date in labs_content/auto_publish_until,
every new draft (not one with requested changes) that passes all checks AND has been double-checked by a second run
(lab_verify.py) is approved automatically ("by": "auto-sprint")
and goes live; the owner spot-checks afterwards. From the next day on, drafts wait for the owner again.
    python3 labs_publish.py
"""
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import lab_check
import lab_registry as LR

ROOT = Path(__file__).resolve().parent


def auto_window():
    try:
        until = (ROOT / "labs_content" / "auto_publish_until").read_text().strip()
    except Exception:
        return False
    return datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat() <= until


def auto_approve():
    """In the sprint window, approve every plain draft (not 'changes') so it publishes if it passes lab_check."""
    if not auto_window():
        return []
    f = ROOT / "labs_content" / "approvals.json"
    appr = LR.approvals()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    import lab_verify                       # owner, 15 Dec 2026: nothing is released until a second run has verified it
    new = [lab["id"] for lab in LR.labs() if lab["state"] == "draft" and appr.get(lab["id"], {}).get("status") != "approved"
           and lab_verify.is_verified(lab)]
    held = [lab["id"] for lab in LR.labs() if lab["state"] == "draft" and not lab_verify.is_verified(lab)]
    if held:
        print("[labs] waiting for the double-check:", ", ".join(held))
    for i in new:
        appr[i] = {"status": "approved", "at": now, "by": "auto-sprint"}
    if new:
        f.write_text(json.dumps(appr, indent=1) + "\n", encoding="utf-8")
        print("[labs] auto-approved (sprint):", ", ".join(new))
    return new


def publish():
    auto_approve()
    appr = LR.approvals()
    done = []
    for lab in LR.labs():
        if not lab["draft"] or appr.get(lab["id"], {}).get("status") != "approved":
            continue
        import lab_verify                   # owner, 16 Dec 2026: no lab goes live without the double-check, whoever approved it
        if not lab_verify.is_verified(lab):
            print(f"[labs] {lab['id']}: approved, waiting for the double-check — held"); continue
        draft, target = ROOT / lab["draft"], ROOT / lab["file"]
        s = draft.read_text(encoding="utf-8")
        s = re.sub(r'\s*<meta name="robots" content="noindex[^"]*">', "", s, count=1)
        s = re.sub(r'\s*<div class="lab-draft"[^>]*>.*?</div>', "", s, count=1, flags=re.S)
        s = s.replace("../../../", "../../")              # drafts live one folder deeper than the published lab
        tmp = draft.with_suffix(".publish.html")
        tmp.write_text(s, encoding="utf-8")
        probs = lab_check.check(tmp, live=True)
        if probs:
            tmp.unlink()
            print(f"::warning::{lab['id']} approved but not published: " + "; ".join(probs))
            continue
        target.write_text(s, encoding="utf-8")
        tmp.unlink()
        draft.unlink()
        try:
            import favicon_tags
            favicon_tags.add(target)
        except Exception:
            pass
        done.append(lab["id"])
        print(f"[labs] published {lab['id']}")
    for d in (ROOT / "virtual-labs").glob("*/_drafts"):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    return done


if __name__ == "__main__":
    print(f"[labs] {len(publish())} lab(s) published")
