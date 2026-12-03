#!/usr/bin/env python3
"""
pinterest_feeds.py — RSS feeds that Pinterest auto-publishes as Pins (Pinterest business account → Settings →
Bulk create Pins → Auto-publish → one feed per board). No API keys: Pinterest reads the feeds daily and makes up
to 200 Pins a day, each linking back to the portal (traffic + backlinks).

Feeds (published at https://cbsemock.org.in/pinterest/<name>.xml):
  formula.xml      Formula Board cards                → board "CBSE Formula Sheets"       → /formula-board/#<card>
  why.xml          CBSE WHY? reels (concept pins)     → board "CBSE Concepts — WHY?"       → explainer / gallery
  jee-neet.xml     JEE & NEET WHY? reels              → board "JEE & NEET Concepts"        → explainer page
  mock-papers.xml  Free Mon/Wed/Fri mock paper covers → board "Free CBSE Mock Papers"      → /free-mock-papers/

Reel pins are 1000×1500 (Pinterest's 2:3) made from a frame of the reel with its question as a headline.
    python3 pinterest_feeds.py
"""
import email.utils
import html
import importlib
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "pinterest"
SITE = "https://cbsemock.org.in"
IST = timezone(timedelta(hours=5, minutes=30))
UTM = "utm_source=pinterest&utm_medium=social&utm_campaign=pins"
FONT = ROOT / "assets" / "fonts"
MAX_ITEMS = 150


def font(size, bold=True):
    for name in (["Inter-Bold.otf", "Inter-Bold.ttf"] if bold else ["Inter-Regular.otf", "Inter-Regular.ttf"]) + \
                ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]:
        for d in (FONT, Path("/usr/share/fonts/truetype/dejavu")):
            if (d / name).exists():
                return ImageFont.truetype(str(d / name), size)
    return ImageFont.load_default()


def first_date(path):
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%aI", "-1", "--", str(path)], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
        if out:
            return datetime.fromisoformat(out)
    except Exception:
        pass
    return datetime.fromtimestamp(Path(path).stat().st_mtime, IST) if Path(path).exists() else datetime.now(IST)


def link(url):
    return url + ("&" if "?" in url else "?") + UTM if "#" not in url else \
        url.split("#")[0] + ("&" if "?" in url else "?") + UTM + "#" + url.split("#", 1)[1]


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def reel_pin(video, title, badge, accent, dest):
    """1000×1500 pin: blurred backdrop, headline, a frame of the reel, brand footer."""
    if dest.exists():
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".frame.jpg")
    try:                                    # 240 px placeholder (reel plays from YouTube) → use the Drive original
        import media_lite as ML
        r = next((x for x in ML.lite_rows().values() if x.get("lite_md5") and Path(ROOT / x["repo_path"]) == Path(video)), None)
        if r and int(r.get("width") or 720) < 720:
            video = ML.original(video)
    except Exception as e:
        print(f"[pins] skipped {Path(video).name}: needs the full-quality original ({e})")
        return False
    try:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(video)], capture_output=True, text=True, timeout=60).stdout.strip() or 30)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * 0.55:.2f}", "-i", str(video), "-frames:v", "1",
                        str(tmp)], check=True, timeout=120)
        fr = Image.open(tmp).convert("RGB")
    except Exception as e:
        print(f"[pins] frame failed for {video.name}: {e}")
        return False
    W, H = 1000, 1500
    bg = fr.resize((W, int(W * fr.height / fr.width))).crop((0, 0, W, H)) if fr.height / fr.width >= H / W else \
        fr.resize((int(H * fr.width / fr.height), H))
    bg = bg.crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(28))
    img = Image.new("RGB", (W, H), (7, 15, 36))
    img.paste(bg, (0, 0))
    ov = Image.new("RGBA", (W, H), (7, 15, 36, 170))
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)
    # badge
    bf = font(34)
    bw = d.textlength(badge, font=bf) + 48
    d.rounded_rectangle((60, 60, 60 + bw, 120), radius=30, fill=accent)
    d.text((84, 68), badge, font=bf, fill=(7, 15, 36))
    # headline
    hf = font(66)
    lines = wrap(d, title, hf, W - 120)[:4]
    y = 150
    for ln in lines:
        d.text((60, y), ln, font=hf, fill=(255, 255, 255))
        y += 80
    # frame card
    fw = 560
    fh = int(fw * fr.height / fr.width)
    room = H - 150 - y - 40
    if fh > room:
        fh = room
        fw = int(fh * fr.width / fr.height)
    card = fr.resize((fw, fh))
    x0, y0 = (W - fw) // 2, y + 30
    shadow = Image.new("RGBA", (fw + 40, fh + 40), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((20, 20, fw + 20, fh + 20), radius=28, fill=(0, 0, 0, 160))
    img.paste(shadow.filter(ImageFilter.GaussianBlur(14)), (x0 - 20, y0 - 8), shadow.filter(ImageFilter.GaussianBlur(14)))
    mask = Image.new("L", (fw, fh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, fw, fh), radius=28, fill=255)
    img.paste(card, (x0, y0), mask)
    # play button
    cx, cy = W // 2, y0 + fh // 2
    d.ellipse((cx - 56, cy - 56, cx + 56, cy + 56), fill=(7, 15, 36), outline=(255, 255, 255), width=5)
    d.polygon([(cx - 18, cy - 30), (cx - 18, cy + 30), (cx + 34, cy)], fill=(255, 255, 255))
    # footer
    d.rectangle((0, H - 110, W, H), fill=(7, 15, 36))
    d.text((60, H - 86), "Watch the 1-minute answer", font=font(34), fill=accent)
    ff = font(34)
    t = "cbsemock.org.in"
    d.text((W - 60 - d.textlength(t, font=ff), H - 86), t, font=ff, fill=(255, 255, 255))
    img.save(dest, "JPEG", quality=86, optimize=True, progressive=True)
    tmp.unlink(missing_ok=True)
    return True


def caption_lines(caption, n=4):
    out = []
    for ln in caption.strip().splitlines()[1:]:
        ln = ln.strip()
        if not ln or ln.startswith(("#", "🌐", "📲", "💾")) or "http" in ln:
            continue
        out.append(re.sub(r"\s+", " ", ln))
        if len(out) >= n:
            break
    return " ".join(out)


# ---------------------------------------------------------------- feeds
def formula_items():
    s = (ROOT / "formula-board" / "index.html").read_text(encoding="utf-8")
    items = []
    for m in re.finditer(r'\{"subject":"([^"]+)","topic":"([^"]+)","cls":"([^"]*)".*?"id":"([^"]+)"', s):
        subj, topic, cls, cid = m.groups()
        img = ROOT / "formula-board" / "img" / f"{cid}.jpg"
        if not img.exists():
            continue
        subj_t = {"ai": "AI", "cs": "Computer Science"}.get(subj.lower(), subj.title())
        title = f"{topic} — Class {cls} {subj_t} Formula Sheet" if cls else f"{topic} — {subj_t} Formula Sheet"
        items.append({"guid": f"formula-{cid}", "title": title, "url": f"{SITE}/formula-board/#{cid}",
                      "img": f"{SITE}/formula-board/img/{cid}.jpg", "img_path": img,
                      "desc": f"{topic}: every formula on one card for CBSE Class {cls or '10 & 12'} {subj_t} board exam "
                              f"revision. Save it for last-minute revision. Free notes, mock papers and reels at cbsemock.org.in",
                      "date": first_date(img)})
    return items


def why_items():
    import topic_links as T
    items = []
    for d in ("queue", "posted"):
        for f in sorted((ROOT / "formula-posts" / "why" / d).glob("*_why_*.mp4")):
            name = f.stem.split("_why_", 1)[1]
            try:
                mod = importlib.import_module(f"why_reels.{name}")
            except Exception:
                continue
            if getattr(mod, "EXAM", None):
                continue
            if d == "queue":
                continue                                        # only reels already posted
            q = mod.CAPTION.strip().splitlines()[0].split("WHY? —", 1)[-1].strip()
            links = T.why_links(f.name) or []
            learn = next((l[1] for l in links if l[2] == "learn"), None)
            url = f"{SITE}/{learn.lstrip('./')}" if learn else f"{SITE}/why-reels/#{f.stem.split('_why_')[0]}-{name}"
            dest = OUT / "img" / "why" / f"{name}.jpg"
            tags = getattr(mod, "TAGS", "")
            if not reel_pin(f, q, "CBSE WHY?", (255, 210, 63), dest):
                continue
            items.append({"guid": f"why-{name}", "title": q, "url": url, "img": f"{SITE}/pinterest/img/why/{name}.jpg",
                          "img_path": dest, "desc": f"{caption_lines(mod.CAPTION)} {tags} · CBSE board exam concept in "
                                                    f"under a minute — watch free at cbsemock.org.in",
                          "date": first_date(f)})
    return items


def jee_items():
    import competitive as C
    lib = {e["id"]: e for e in C.library()["ideas"]}
    items = []
    for name, (exam, cid) in C.modules().items():
        v = C.video(name)
        if not v or v.parent.name != "posted":
            continue
        mod = importlib.import_module(f"why_reels.{name}")
        e = lib.get(cid, {})
        if not e.get("slug"):
            continue
        q = e.get("title") or mod.TITLE
        dest = OUT / "img" / "jee-neet" / f"{name}.jpg"
        subj = mod.TAGS.split("·")[0].strip()
        if not reel_pin(v, q, f"{subj} WHY?", (77, 163, 255) if exam == "JEE" else (61, 220, 151), dest):
            continue
        items.append({"guid": f"jee-neet-{name}", "title": q, "url": f"{SITE}/jee-neet-why/{e['slug']}/",
                      "img": f"{SITE}/pinterest/img/jee-neet/{name}.jpg", "img_path": dest,
                      "desc": f"{caption_lines(mod.CAPTION)} {mod.TAGS} — {exam} concept explained in 1 minute, "
                              f"English & Hindi, with a step-by-step explanation. Free at cbsemock.org.in",
                      "date": first_date(v)})
    return items


def mock_items():
    items = []
    names = {"maths10": "Class 10 Maths", "science10": "Class 10 Science", "physics12": "Class 12 Physics",
             "chemistry12": "Class 12 Chemistry", "maths12": "Class 12 Maths", "biology12": "Class 12 Biology"}
    for c in sorted((ROOT / "pyq-papers").glob("cover_*.jpg")):
        m = re.match(r"cover_([a-z]+\d+)_(\d{4}-\d{2}-\d{2})\.jpg$", c.name)
        if not m:
            continue
        subj = names.get(m.group(1), m.group(1))
        day = datetime.strptime(m.group(2), "%Y-%m-%d")
        items.append({"guid": f"mock-{m.group(1)}-{m.group(2)}", "title": f"Free {subj} Mock Paper — {day:%d %b %Y} (CBSE 2027)",
                      "url": f"{SITE}/free-mock-papers/", "img": f"{SITE}/pyq-papers/{c.name}", "img_path": c,
                      "desc": f"Free CBSE {subj} board-pattern mock paper with the 2026–27 blueprint — download the PDF free. "
                              f"New papers every Monday, Wednesday and Friday at cbsemock.org.in",
                      "date": day.replace(hour=15, tzinfo=IST)})
    return items


def rss(name, title, desc, items):
    items = sorted(items, key=lambda i: i["date"], reverse=True)[:MAX_ITEMS]
    E = html.escape
    parts = [f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" '
             f'xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n<title>{E(title)}</title>\n<link>{SITE}/</link>\n'
             f'<description>{E(desc)}</description>\n<language>en-in</language>\n'
             f'<atom:link href="{SITE}/pinterest/{name}.xml" rel="self" type="application/rss+xml"/>\n'
             f'<lastBuildDate>{email.utils.format_datetime(datetime.now(timezone.utc))}</lastBuildDate>\n']
    for it in items:
        size = Path(it["img_path"]).stat().st_size if Path(it["img_path"]).exists() else 0
        parts.append(
            f"<item>\n<title>{E(it['title'][:100])}</title>\n<link>{E(link(it['url']))}</link>\n"
            f"<description>{E(it['desc'][:480])}</description>\n<guid isPermaLink=\"false\">{E(it['guid'])}</guid>\n"
            f"<pubDate>{email.utils.format_datetime(it['date'].astimezone(timezone.utc))}</pubDate>\n"
            f"<enclosure url=\"{E(it['img'])}\" length=\"{size}\" type=\"image/jpeg\"/>\n"
            f"<media:content url=\"{E(it['img'])}\" medium=\"image\" type=\"image/jpeg\"/>\n</item>\n")
    parts.append("</channel>\n</rss>\n")
    f = OUT / f"{name}.xml"
    new = "".join(parts)
    old = f.read_text(encoding="utf-8") if f.exists() else ""
    if re.sub(r"<lastBuildDate>.*?</lastBuildDate>", "", old) != re.sub(r"<lastBuildDate>.*?</lastBuildDate>", "", new):
        f.write_text(new, encoding="utf-8")
    print(f"[pins] {name}.xml: {len(items)} pin(s)")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rss("formula", "CBSE Formula Sheets — CBSEMock", "One-card formula sheets for CBSE Class 10 and 12 board exams.",
        formula_items())
    rss("why", "CBSE Concepts — WHY? reels — CBSEMock", "The 'why' behind CBSE Class 10 & 12 concepts in under a minute.",
        why_items())
    rss("jee-neet", "JEE & NEET Concepts — WHY? — CBSEMock", "JEE Main & NEET Physics, Chemistry, Maths, Biology concepts "
        "explained in a minute.", jee_items())
    rss("mock-papers", "Free CBSE Mock Papers — CBSEMock", "Free CBSE board-pattern mock papers every Mon/Wed/Fri.",
        mock_items())
    (OUT / "index.html").write_text(
        "<!doctype html><meta charset=utf-8><title>CBSEMock Pinterest feeds</title><meta name=robots content=noindex>"
        "<ul>" + "".join(f'<li><a href="{n}.xml">{n}.xml</a></li>' for n in ("formula", "why", "jee-neet", "mock-papers"))
        + "</ul>", encoding="utf-8")


if __name__ == "__main__":
    main()
