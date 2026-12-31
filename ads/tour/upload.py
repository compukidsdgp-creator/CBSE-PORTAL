#!/usr/bin/env python3
"""Upload the two portal tour videos to the CBSEMock YouTube channel (owner approved, 31 Dec 2026).

    python3 ads/tour/upload.py [--dry-run]

Each goes up PRIVATE and turns public by itself at its publish time; the poster becomes the thumbnail.
Uploaded ids are kept in ads/tour/youtube.json, so a second run never uploads twice."""
import json, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "longvid"))
import youtube_upload as Y

IST = timezone(timedelta(hours=5, minutes=30))
LOG = ROOT / "ads/tour/youtube.json"
SECTIONS_EN = ["Chapter notes, Class 9 to 12", "10-minute chapter tests with instant scores", "Board-pattern papers, plus new pre-board papers every Mon, Wed and Fri",
               "Virtual Labs: practicals on screen", "Formula Board: 3D formula cards and formula reels", "WHY reels for boards, JEE and NEET",
               "JEE & NEET Test Centre with a real exam screen", "PYQs solved in 60 seconds", "Weekly Booster every Monday", "Quest Zone: monthly challenges",
               "Board Plan and Mistake Bank", "FuturePath: free career guide", "Blog and CBSE news"]
SECTIONS_HI = ["क्लास 9–12 के चैप्टर नोट्स", "10 मिनट के चैप्टर टेस्ट, तुरंत स्कोर", "बोर्ड पैटर्न के पेपर, हर सोम-बुध-शुक्र नए प्री-बोर्ड पेपर",
               "वर्चुअल लैब्स: प्रैक्टिकल स्क्रीन पर", "फ़ॉर्मूला बोर्ड: 3D फ़ॉर्मूला कार्ड्स और रील्स", "बोर्ड, JEE और NEET के लिए WHY रील्स",
               "JEE & NEET टेस्ट सेंटर, असली एग्ज़ाम जैसी स्क्रीन", "60 सेकंड में PYQ", "हर सोमवार वीकली बूस्टर", "क्वेस्ट ज़ोन: हर महीने चैलेंज",
               "बोर्ड प्लान और मिस्टेक बैंक", "FuturePath: मुफ़्त करियर गाइड", "ब्लॉग और CBSE न्यूज़"]
VIDEOS = [
 {"lang": "en", "at": datetime(2027, 1, 1, 11, 17, tzinfo=IST),
  "title": "CBSEMock Portal Tour: every free study zone in 2 minutes | Class 9–12, JEE & NEET",
  "desc": "A 2-minute tour of CBSEMock, the free CBSE study portal. No login, no fees.\n\nWhat's inside:\n" + "\n".join("• " + s for s in SECTIONS_EN) +
          "\n\nStart here: https://cbsemock.org.in/?ref=yt-tour\nWatch the tour on the site: https://cbsemock.org.in/tour/\n\n#CBSE #Class10 #Class12 #JEE #NEET #CBSEMock",
  "tags": ["CBSEMock", "CBSE portal", "free CBSE study", "CBSE mock papers", "virtual labs", "CBSE notes", "JEE NEET test", "career guidance"]},
 {"lang": "hi", "at": datetime(2027, 1, 1, 19, 17, tzinfo=IST),
  "title": "CBSEMock पोर्टल टूर: 2 मिनट में पूरा मुफ़्त स्टडी पोर्टल | Class 9–12, JEE & NEET",
  "desc": "CBSEMock का 2 मिनट का टूर — मुफ़्त CBSE स्टडी पोर्टल। न लॉगिन, न फ़ीस।\n\nइसमें क्या है:\n" + "\n".join("• " + s for s in SECTIONS_HI) +
          "\n\nयहाँ से शुरू करें: https://cbsemock.org.in/?ref=yt-tour-hi\nसाइट पर टूर देखें: https://cbsemock.org.in/tour/?lang=hi\n\n#CBSE #Class10 #Class12 #JEE #NEET #CBSEMock",
  "tags": ["CBSEMock", "CBSE portal Hindi", "CBSE हिंदी", "free CBSE study", "CBSE mock papers", "virtual labs", "JEE NEET Hindi"]},
]


def main():
    dry = "--dry-run" in sys.argv
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    tok = None if dry else Y.access_token()
    from upload import set_thumbnail
    for v in VIDEOS:
        if v["lang"] in log:
            print(v["lang"], "already uploaded:", log[v["lang"]]["url"]); continue
        mp4, jpg = ROOT / f"tour/tour-{v['lang']}.mp4", ROOT / f"tour/tour-{v['lang']}.jpg"
        print(v["lang"], v["title"], v["at"].isoformat(), mp4.stat().st_size // 1_000_000, "MB")
        if dry:
            continue
        res = Y.upload(tok, mp4, v["title"], v["desc"], v["at"].astimezone(timezone.utc), v["tags"])
        vid = res["id"]
        th = set_thumbnail(tok, vid, jpg)
        log[v["lang"]] = {"id": vid, "url": f"https://youtu.be/{vid}", "publish_at": v["at"].isoformat(), "thumbnail": th,
                          "uploaded_at": datetime.now(IST).isoformat(timespec="seconds")}
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        Y.owner(f"🎬 Portal tour ({'English' if v['lang'] == 'en' else 'Hindi'}) uploaded: https://youtu.be/{vid}\nGoes public {v['at']:%d %b, %I:%M %p} IST · thumbnail {th}")


if __name__ == "__main__":
    main()
