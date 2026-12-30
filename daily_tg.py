#!/usr/bin/env python3
"""Today's Challenge on the Telegram channel (owner, 30 Dec 2026): every morning one quiz poll — the same question the
home page shows that day (engage.js: daily/challenge.json + daily/q/<n>.json). Students tap an answer, Telegram shows
right / wrong and the explanation, which ends with a link to that chapter's 10-minute test.

    python3 daily_tg.py            post today's question (once a day; daily/posted.json keeps the dates)
    python3 daily_tg.py --dry-run  show what would be posted

Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (the public channel — the same one the launch posts go to).
"""
import html
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
SITE = "https://cbsemock.org.in"
LEDGER = ROOT / "daily" / "posted.json"


def today_item():
    c = json.loads((ROOT / "daily" / "challenge.json").read_text(encoding="utf-8"))
    today = datetime.now(IST).date()
    i = (today - datetime.fromisoformat(c["start"]).date()).days % c["count"]     # same formula as engage.js
    return today.isoformat(), i, json.loads((ROOT / "daily" / "q" / f"{i}.json").read_text(encoding="utf-8"))


def explanation(q):
    """≤ 200 visible characters (Telegram's limit): the explanation, cut at a sentence if needed, then the link."""
    link = "Practise this chapter →"
    room = 200 - len(link) - 1
    e = q["e"].strip()
    if len(e) > room:
        cut = e[:room]
        e = cut[:cut.rfind(". ") + 1] if ". " in cut else cut[:room - 1].rsplit(" ", 1)[0] + "…"
    return f'{html.escape(e)}\n<a href="{SITE}{q["p"]}?ref=tgdaily">{link}</a>'


def main():
    dry = "--dry-run" in sys.argv
    day, i, q = today_item()
    posted = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    if day in posted and not dry:
        print(f"[daily] {day}: already posted"); return
    question = f"🔥 Today's Challenge · {q['k']} · {q['c']}\n\n{q['q']}"
    if len(question) > 300:
        question = f"🔥 Today's Challenge\n\n{q['q']}"[:300]
    body = {"chat_id": os.environ.get("TELEGRAM_CHAT_ID"), "question": question,
            "options": [re.sub(r"\s+", " ", o)[:100] for o in q["o"]], "type": "quiz",
            "correct_option_id": q["a"], "is_anonymous": True, "explanation": explanation(q),
            "explanation_parse_mode": "HTML"}
    if dry:
        print(json.dumps({k: v for k, v in body.items() if k != "chat_id"}, ensure_ascii=False, indent=1)); return
    tok = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not (tok and body["chat_id"]):
        sys.exit("[daily] Telegram secrets missing")
    req = urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendPoll",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=60).read())
    if not r.get("ok"):
        sys.exit(f"[daily] Telegram refused: {r}")
    posted[day] = {"n": i, "message_id": r["result"]["message_id"]}
    LEDGER.write_text(json.dumps(posted, indent=1))
    print(f"[daily] {day}: posted question #{i} ({q['c']})")


if __name__ == "__main__":
    main()
