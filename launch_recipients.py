#!/usr/bin/env python3
"""Recipient list for the Test Centre launch emails (promote/launch/recipients.json), shown in Admin → Launch.

  python3 launch_recipients.py status      how many, by template and type
  python3 launch_recipients.py check       every rule below; prints OK or the problems

A recipient: {"id": "r012", "org": "...", "type": "school|coaching|free-coaching|library|teacher-association",
 "city": "...", "state": "...", "contact": "office@school.edu.in", "contact_name": "", "salutation": "Sir|Madam|Sir / Madam",
 "source": "https://… the page where this address is published", "why": "one line: why this place suits a JEE/NEET tool",
 "tpl": "r-email-school|r-email-teacher|r-email-free", "added": "2026-12-10",
 "hook": "one sentence to them, from what their own site shows (goes in the email after the greeting)",
 "whatsapp": "+91XXXXXXXXXX (optional)", "instagram": "handle (optional)", "facebook": "https://www.facebook.com/… (optional)",
 "dm_source": "official page where those are published (required with any of them)"}
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F = ROOT / "promote" / "launch" / "recipients.json"
TPL = {"r-email-school", "r-email-teacher", "r-email-free"}
TYPES = {"school", "coaching", "free-coaching", "library", "teacher-association"}
FREE_MAIL = re.compile(r"@(gmail|yahoo|outlook|hotmail|rediffmail|live|icloud|proton|protonmail)\.", re.I)


def load():
    try:
        return json.loads(F.read_text(encoding="utf-8")).get("recipients", [])
    except Exception:
        return []


def check():
    R, probs, seen_id, seen_mail, seen_org = load(), [], set(), set(), set()
    for r in R:
        w = r.get("id", "?")
        if not re.fullmatch(r"r\d{3}", r.get("id", "")) or r["id"] in seen_id:
            probs.append(f"{w}: id must be unique, like r012")
        seen_id.add(r.get("id"))
        for k in ("org", "city", "contact", "source", "why"):
            if not str(r.get(k, "")).strip():
                probs.append(f"{w}: '{k}' is empty")
        c = r.get("contact", "").strip().lower()
        if not re.fullmatch(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", c):
            probs.append(f"{w}: contact must be one email address")
        if c in seen_mail:
            probs.append(f"{w}: {c} is already in the list")
        seen_mail.add(c)
        o = re.sub(r"[^a-z0-9]+", " ", r.get("org", "").lower()).strip()
        if o in seen_org:
            probs.append(f"{w}: this organisation is already in the list")
        seen_org.add(o)
        if not r.get("source", "").startswith("http"):
            probs.append(f"{w}: source must be the web page where the address is published")
        if r.get("tpl") not in TPL:
            probs.append(f"{w}: tpl must be one of {sorted(TPL)}")
        if r.get("type") not in TYPES:
            probs.append(f"{w}: type must be one of {sorted(TYPES)}")
        h = str(r.get("hook", "")).strip()
        if r.get("added", "") >= "2026-12-18" and not r.get("hook_skip") and not h:
            probs.append(f"{w}: 'hook' is empty — one personal sentence addressed to them")
        if h and (len(h.split()) > 40 or re.search(r"https?://|www\.|cbsemock", h, re.I)):
            probs.append(f"{w}: hook must be one sentence (≤40 words) with no link and no mention of CBSEMock")
        if r.get("salutation") not in ("Sir", "Madam", "Sir / Madam"):
            probs.append(f"{w}: salutation must be Sir, Madam or 'Sir / Madam'")
        # optional direct-message channels — ONLY when the institution publishes them itself (its own site or its
        # official profile linked from that site); the page goes in dm_source
        wa = str(r.get("whatsapp", "")).strip()
        if wa and not re.fullmatch(r"\+91[6-9]\d{9}", wa):
            probs.append(f"{w}: whatsapp must be an Indian mobile number written +91XXXXXXXXXX")
        ig = str(r.get("instagram", "")).strip()
        if ig and not re.fullmatch(r"[A-Za-z0-9._]{2,30}", ig):
            probs.append(f"{w}: instagram must be the handle only, without @ or a link")
        fb = str(r.get("facebook", "")).strip()
        if fb and not re.fullmatch(r"https://(www\.|m\.)?facebook\.com/[^\s?]+", fb):
            probs.append(f"{w}: facebook must be the official page URL (https://www.facebook.com/…)")
        if (wa or ig or fb) and not str(r.get("dm_source", "")).startswith("http"):
            probs.append(f"{w}: dm_source must be the official page where the WhatsApp number / Instagram / Facebook link is published")
        if FREE_MAIL.search(c) and not r.get("free_mail_ok"):
            probs.append(f"{w}: {c} is a personal-style mailbox — only allowed when the institution itself publishes it as its official "
                         f"address on its own site; then add \"free_mail_ok\": true")
    return probs


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "check":
        p = check()
        print("\n".join(p) if p else "OK")
        sys.exit(1 if p else 0)
    R = load()
    from collections import Counter
    print(len(R), "recipients", dict(Counter(r.get("tpl") for r in R)), dict(Counter(r.get("type") for r in R)))
    print("next id:", f"r{len(R) + 1:03d}")
