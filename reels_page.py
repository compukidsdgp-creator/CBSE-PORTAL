#!/usr/bin/env python3
"""
reels_page.py — builds the two 3D reel showcase pages:

    /formula-reels/   voiced Formula Flash reels  (formula-posts/videos/queue + posted)
    /why-reels/       WHY? series reels           (formula-posts/why/queue + posted)

The videos are NOT copied (the repo is already large): each page points at the file
where it currently lives. Small poster images are made once per reel in <page>/thumb/.
Run it again whenever reels move between queue/ and posted/ — the posting workflows do.

    python3 reels_page.py
"""
import importlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def poster(src: Path, dest: Path, at=0.42):
    if dest.exists():
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(src)], capture_output=True, text=True, timeout=60).stdout.strip() or 20)
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * at:.2f}", "-i", str(src), "-frames:v", "1",
                            "-vf", "scale=360:-2", "-q:v", "5", str(dest)], capture_output=True, timeout=120)
        return r.returncode == 0 and dest.exists()
    except Exception as e:                    # no ffmpeg / broken file: page still works, just no poster
        print(f"[WARN] poster for {src.name}: {e}")
        return False


def find(folder_queue: Path, folder_posted: Path, pattern="*.mp4"):
    out = {}
    for d in (folder_posted, folder_queue):            # queue wins if a name exists in both
        if d.is_dir():
            for f in sorted(d.glob(pattern)):
                out[f.name] = f
    return out


# ── where each reel sends people (chapter quiz / explainer / mock papers) ──
from topic_links import why_links, formula_links, SITE as _SITE


def page_links(L):
    """-> [[label, href relative to a gallery page, kind]] for the player and the static list."""
    out = []
    if L.get("notes"):
        out.append(["📒 Chapter notes", L["notes"][1], "notes"])
    if L.get("learn"):
        out.append(["📘 Read the explainer", L["learn"][1], "learn"])
    for t, u in L.get("chapters", [])[:1]:
        out.append(["📝 Practise: " + t.replace(" quiz", ""), u, "quiz"])
    if L.get("portal"):
        out.append(["📄 " + L["portal"][0], L["portal"][1], "paper"])
    return [[a, b.replace(_SITE + "/", "../"), k] for a, b, k in out]


# ── Formula Flash reels ──────────────────────────────────────────────────────
def formula_items():
    from formula_topics_master import TOPICS
    from generate_formula_reel_v3 import split_rows, queue_name, class_label
    files = find(ROOT / "formula-posts/videos/queue", ROOT / "formula-posts/videos/posted")
    items = []
    for tid, d in TOPICS.items():
        n = len(split_rows(d["rows"]))
        for p in range(1, n + 1):
            name = queue_name(tid, p, n)
            if name not in files:
                continue
            subj = {"Mathematics": "Maths", "CS": "CS"}.get(d["subject"], d["subject"])
            title = f"{d['title_line1']} {d['title_line2']}".replace("— ", "").replace("Electro- chemistry", "Electrochemistry")
            title = re.sub(r"\s+", " ", title).strip()
            cls = class_label(d.get("chapter_tag", "")).replace("Class ", "")
            items.append({"id": Path(name).stem, "title": title + (f" · Part {p}" if n > 1 else ""),
                          "cat": subj, "cls": cls if cls in ("10", "12") else "",
                          "src": str(files[name].relative_to(ROOT)),
                          "links": page_links(formula_links(d["subject"], f"{tid.replace('_', ' ')} {title}", cls))})
    import hashlib                      # fixed shuffle so subjects are mixed in the stack
    items.sort(key=lambda d: hashlib.md5(d["id"].encode()).hexdigest())
    return items


# ── WHY? reels ───────────────────────────────────────────────────────────────
WHY_CAT = [("AI", "AI"), ("Computer Science", "CS"), ("Maths", "Maths"), ("Physics", "Science"), ("Science", "Science")]


def why_items():
    files = find(ROOT / "formula-posts/why/queue", ROOT / "formula-posts/why/posted")
    items = []
    for name, f in files.items():
        m = re.match(r"(\d+)_why_(.+)\.mp4$", name)
        if not m:
            continue
        slug = m.group(2)
        title, cat, cls = slug.replace("_", " ").capitalize(), "Science", ""
        try:
            parts, mod = slug.split("_"), None
            for k in range(len(parts), 0, -1):          # 01_why_circle_area_pi_r_squared -> why_reels.circle_area
                try:
                    mod = importlib.import_module("why_reels." + "_".join(parts[:k]))
                    break
                except ModuleNotFoundError:
                    continue
            if mod is None:
                raise ModuleNotFoundError(slug)
            first = mod.CAPTION.strip().splitlines()[0]
            title = first.split("WHY? —", 1)[-1].strip() or title
            tags = getattr(mod, "TAGS", "")
            cat = next((v for k, v in WHY_CAT if k in tags), cat)
            cls = "10" if "Class 10" in tags else ("12" if "Class 12" in tags else "")
        except Exception as e:
            print(f"[WARN] {slug}: {e}")
        items.append({"id": f"{m.group(1)}-{slug}", "n": int(m.group(1)), "title": title, "cat": cat, "cls": cls,
                      "src": str(f.relative_to(ROOT)), "links": page_links(why_links(name))})
    items.sort(key=lambda d: d["n"])
    return items


def comp_links(mod, hindi=False):
    """Gallery links for a JEE/NEET reel: its explainer page first, then notes / mock papers for the subject."""
    import comp_explainer as CE
    lib = {e["id"]: e for e in json.loads((ROOT / "competitive" / "library.json").read_text(encoding="utf-8"))["ideas"]}
    e = lib.get(getattr(mod, "COMP_ID", 0), {})
    slug = e.get("slug") or CE.slugify(e.get("title") or mod.TITLE)
    subj = getattr(mod, "TAGS", "").split("·")[0].strip()
    _, notes, mock = CE.SUBJ.get(subj, ("", "", ""))
    base = "../jee-neet-why/" if hindi else ""
    out = [["🎯 पूरा समझें (explainer)" if hindi else "🎯 Full explanation", f"{base}{slug}/" + ("#hi" if hindi else ""), "learn"]]
    if notes:
        out.append(["📒 Class 12 notes", "../" + notes, "notes"])
    if mock:
        out.append(["📝 Mock papers", "../" + mock, "paper"])
    return out


def comp_items():
    """JEE / NEET WHY? series (competitive.py) — only once the owner approved the pilot."""
    import competitive as C
    if not C.enabled():
        return []
    files = find(C.QUEUE, C.POSTED)
    items = []
    for name, f in files.items():
        m = re.match(r"(\d+)_why_(.+)\.mp4$", name)
        if not m:
            continue
        slug = m.group(2)
        try:
            mod = importlib.import_module("why_reels." + slug)
        except ModuleNotFoundError:
            continue
        if getattr(mod, "EXAM", None) not in ("JEE", "NEET"):
            continue
        title = mod.CAPTION.strip().splitlines()[0].split("WHY? —", 1)[-1].strip()
        cat = getattr(mod, "TAGS", "").split("·")[0].strip() or mod.EXAM
        items.append({"id": f"{m.group(1)}-{slug}", "n": int(m.group(1)), "title": title, "cat": cat, "cls": "",
                      "src": str(f.relative_to(ROOT)), "links": comp_links(mod)})
    items.sort(key=lambda d: d["n"])
    return items


def comp_hindi_items():
    """Hindi versions of the JEE / NEET WHY? reels (formula-posts/competitive/hindi)."""
    import competitive as C
    if not C.enabled() or not C.HI_DIR.exists():
        return []
    items = []
    for f in sorted(list(C.HI_DIR.glob("*_why_*_hi.mp4")) + list((C.HI_DIR / "posted").glob("*_why_*_hi.mp4"))):
        m = re.match(r"(\d+)_why_(.+)_hi\.mp4$", f.name)
        if not m:
            continue
        try:
            mod = importlib.import_module("why_reels." + m.group(2))
        except ModuleNotFoundError:
            continue
        cat = getattr(mod, "TAGS", "").split("·")[0].strip() or mod.EXAM
        items.append({"id": f"{m.group(1)}-{m.group(2)}-hi", "n": int(m.group(1)), "title": mod.HINDI["title"], "cat": cat,
                      "cls": "", "src": str(f.relative_to(ROOT)), "links": comp_links(mod, hindi=True)})
    items.sort(key=lambda d: d["n"])
    return items


PAGES = {
    "formula-reels": {
        "items": formula_items, "title": "Formula Reels", "accent": "#2ad4ff",
        "h1": 'Formula <span>Reels</span>',
        "lead": "__COUNT__ voiced formula reels for Class 10 &amp; 12. Swipe the stack, tap a reel to play.",
        "meta": "Watch __COUNT__ free voiced CBSE formula reels for Class 10 and 12 — Physics, Chemistry, Maths, Biology and CS — on a 3D reel wall.",
        "cats": ["Physics", "Chemistry", "Maths", "Biology", "CS"],
    },
    "why-reels": {
        "items": why_items, "title": "WHY? Reels", "accent": "#ffd23f",
        "h1": 'WHY? <span>Reels</span>',
        "lead": "__COUNT__ animated answers to the \"why\" behind Maths, Science, AI and Computer Science. New every Sunday &amp; Wednesday.",
        "meta": "Watch __COUNT__ free animated WHY? reels — why formulas work in Maths, Science, AI and Computer Science for CBSE Class 10 and 12.",
        "cats": ["Maths", "Science", "AI", "CS"],
    },
    "jee-neet-why": {
        "items": comp_items, "title": "JEE & NEET WHY? Reels", "accent": "#4da3ff",
        "h1": 'JEE &amp; NEET <span>WHY?</span> Reels',
        "lead": "__COUNT__ premium animated answers to the \"why\" behind JEE Main and NEET Physics, Chemistry, Maths and Biology. "
                '<a href="../jee-neet-why-hindi/" style="color:#ffd23f;font-weight:700;white-space:nowrap">हिंदी में देखें →</a>',
        "meta": "Watch __COUNT__ free JEE Main and NEET WHY? reels — Physics, Chemistry, Maths and Biology concepts explained in under a minute.",
        "cats": ["JEE Physics", "JEE Chemistry", "JEE Maths", "NEET Biology"],
    },
    "jee-neet-why-hindi": {
        "items": comp_hindi_items, "title": "JEE & NEET WHY? हिंदी में", "accent": "#ff9f43",
        "h1": 'JEE &amp; NEET <span>WHY?</span><br>हिंदी में',
        "lead": "__COUNT__ प्रीमियम एनिमेटेड रील — JEE Main और NEET के भौतिकी, रसायन, गणित और जीवविज्ञान के “क्यों” का जवाब, हिंदी में। "
                '<a href="../jee-neet-why/" style="color:#ffd23f;font-weight:700;white-space:nowrap">English →</a>',
        "meta": "JEE Main और NEET WHY? रील हिंदी में — __COUNT__ फ्री एनिमेटेड वीडियो: भौतिकी, रसायन, गणित और जीवविज्ञान के कॉन्सेप्ट एक मिनट से कम में।",
        "cats": ["JEE Physics", "JEE Chemistry", "JEE Maths", "NEET Biology"],
    },
}


def build(slug, cfg):
    out = ROOT / slug
    items = cfg["items"]()
    keep = set()
    for it in items:
        th = out / "thumb" / f"{it['id']}.jpg"
        it["thumb"] = f"thumb/{it['id']}.jpg" if poster(ROOT / it["src"], th) else ""
        try:                               # public on YouTube → the player shows the YouTube Short (same frame)
            import media_lite as ML
            yt = ML.youtube_public(it["src"])
            if yt:
                it["yt"] = yt
        except Exception:
            pass
        it["src"] = "../" + it["src"]
        keep.add(th.name)
    for f in (out / "thumb").glob("*.jpg") if (out / "thumb").is_dir() else []:
        if f.name not in keep:
            f.unlink()
    cats = [cc for cc in cfg["cats"] if any(i["cat"] == cc for i in items)]
    html = (TEMPLATE.replace("__TITLE__", cfg["title"]).replace("__H1__", cfg["h1"])
            .replace("__LEAD__", cfg["lead"]).replace("__META__", cfg["meta"]).replace("__ACCENT__", cfg["accent"])
            .replace("__SLUG__", slug).replace("__DATA__", json.dumps(items, ensure_ascii=False, separators=(",", ":")))
            .replace("__CATS__", json.dumps(cats)).replace("__COUNT__", str(len(items)))
            .replace("__INDEX__", static_index(items, cfg)))
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    try:                                    # keep the floating share buttons (share_tags adds them idempotently)
        import share_tags
        share_tags.add(out / "index.html")
    except Exception as e:
        print(f"[warn] share buttons: {e}")
    print(f"[reels] /{slug}/  {len(items)} reels")


def static_index(items, cfg):
    """Plain-HTML list of every reel title, so the page's content is readable without JavaScript."""
    import html as _h
    intro = ("Short voiced reels that walk through the formulas of one chapter at a time, with an animated diagram for each formula."
             if "Formula" in cfg["title"] else
             "Short animated reels that explain the reason behind a formula, rule or idea, one concept per reel, in under a minute.")
    groups = {}
    for it in items:
        groups.setdefault(it.get("cat") or "Other", []).append(it)
    parts = [f'<section class="idx" aria-label="All reels"><h2>All {_h.escape(cfg["title"])}</h2><p>{_h.escape(intro)}</p>']
    for cat, its in groups.items():
        parts.append(f"<h3>{_h.escape(cat)}</h3><ul>")
        seen = set()
        for it in its:
            t = it.get("title") or ""
            if t and t not in seen:
                seen.add(t)
                cls = f" — Class {it['cls']}" if str(it.get("cls")) in ("10", "11", "12") else ""
                lk = " · ".join(f'<a href="{_h.escape(h)}">{_h.escape(l.split(" ", 1)[1])}</a>' for l, h, _ in it.get("links", []))
                parts.append(f"<li>{_h.escape(t)}{cls}" + (f" <span class=\"il\">— {lk}</span>" if lk else "") + "</li>")
        parts.append("</ul>")
    parts.append("</section>")
    return "".join(parts)


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ — Free CBSE Video Reels in 3D | CBSEMock</title>
<meta name="description" content="__META__">
<link rel="canonical" href="https://cbsemock.org.in/__SLUG__/">
<meta property="og:title" content="__TITLE__ | CBSEMock">
<meta property="og:description" content="__META__">
<meta property="og:url" content="https://cbsemock.org.in/__SLUG__/">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0a1730">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2810600896966939" crossorigin="anonymous"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-G9HPDB24Y7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-G9HPDB24Y7');</script>
<style>
:root{--ink:#0a1730;--ink2:#0f2347;--acc:__ACCENT__;--gold:#e8cc6a;--text:#eef2fb;--muted:#9fb0cf;--line:rgba(255,255,255,.14);
  --Physics:#5cb8ff;--Chemistry:#ff8f8f;--Maths:#ffd43b;--Biology:#6fdc8c;--CS:#63e6e2;--AI:#c6a2ff;--Science:#5cb8ff}
*{box-sizing:border-box}
body{margin:0;background:var(--ink);color:var(--text);font-family:'Inter',system-ui,Arial,sans-serif;line-height:1.5;overflow-x:hidden}
a{color:inherit}button{font:inherit;color:inherit}
.top{padding:14px 16px;position:relative;z-index:5}
.top-in{max-width:1100px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px}
.brand{font-weight:700;font-size:1.05rem;text-decoration:none;color:#fff}.brand b{color:var(--gold)}
.back{font-size:.82rem;text-decoration:none;border:1px solid rgba(255,255,255,.3);border-radius:20px;padding:5px 14px;color:#fff;white-space:nowrap}
.back:hover{background:var(--gold);color:var(--ink2);border-color:var(--gold)}
.sky{position:relative;background:radial-gradient(1200px 520px at 50% -8%,#28509a 0%,rgba(40,80,154,0) 62%),linear-gradient(180deg,#0f2347 0%,#0a1730 78%);overflow:hidden}
.sky:before{content:"";position:absolute;inset:auto -20% 0 -20%;height:46%;pointer-events:none;
  background-image:linear-gradient(rgba(232,204,106,.2) 1px,transparent 1px),linear-gradient(90deg,rgba(232,204,106,.2) 1px,transparent 1px);
  background-size:56px 56px;transform:perspective(520px) rotateX(64deg);transform-origin:50% 100%;
  -webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 55%);mask-image:linear-gradient(180deg,transparent 0%,#000 55%)}
.hero{text-align:center;padding:6px 16px 0;position:relative;z-index:2}
.hero h1{font-family:'Crimson Pro',Georgia,serif;font-size:clamp(2rem,6.4vw,3.3rem);margin:0;line-height:1.05}
.hero h1 span{color:var(--acc)}
.hero p{margin:8px auto 0;max-width:580px;color:var(--muted);font-size:.95rem}
.chips{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:16px auto 0;max-width:760px}
.chips button{border:1px solid var(--line);background:rgba(255,255,255,.06);border-radius:20px;padding:6px 14px;font-size:.82rem;font-weight:600;cursor:pointer}
.chips button:hover{border-color:var(--acc)}
.chips button.on{background:var(--acc);border-color:var(--acc);color:var(--ink2)}
.stage{--cw:min(52vw,260px);--dx:34px;--dy:36px;--dz:120px;position:relative;z-index:2;height:calc(var(--cw)*1.78 + 150px);
  perspective:1300px;perspective-origin:50% 36%;touch-action:pan-y;user-select:none;-webkit-user-select:none;cursor:grab;outline:none}
.deck{position:absolute;left:50%;top:120px;width:0;height:0;transform-style:preserve-3d;
  transform:translateX(calc(var(--dx)*-1.3)) rotateX(var(--rx,6deg)) rotateY(var(--ry,-15deg));transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.fc{position:absolute;left:calc(var(--cw)/-2);top:0;width:var(--cw);aspect-ratio:9/16;border-radius:16px;overflow:hidden;background:#101f3f;
  border:1px solid rgba(255,255,255,.22);box-shadow:0 26px 46px rgba(0,0,0,.5);will-change:transform,opacity;
  transition:transform .62s cubic-bezier(.2,.75,.2,1),opacity .5s ease,filter .5s ease}
.fc img{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
.fc:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(120deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,0) 32%)}
.fc .pl{position:absolute;left:50%;top:50%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(10,23,48,.72);
  border:2px solid rgba(255,255,255,.85);display:grid;place-items:center;opacity:0;transition:opacity .3s}
.fc .pl:before{content:"";border-left:20px solid #fff;border-top:12px solid transparent;border-bottom:12px solid transparent;margin-left:5px}
.fc.front{cursor:pointer}.fc.front .pl{opacity:1}
.nav{position:absolute;top:calc(120px + var(--cw)*.89);z-index:6;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.3);
  background:rgba(10,23,48,.72);font-size:22px;line-height:1;cursor:pointer;display:grid;place-items:center;transform:translateY(-50%)}
.nav:hover{background:var(--acc);color:var(--ink2);border-color:var(--acc)}
.nav.p{left:max(10px,calc(50% - 400px))}.nav.n{right:max(10px,calc(50% - 400px))}
.cap{position:relative;z-index:3;text-align:center;padding:0 16px 30px;margin-top:-6px}
.cap .pill{display:inline-block;font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;border-radius:20px;padding:3px 12px;color:var(--ink2);background:var(--c,var(--acc))}
.cap h2{font-family:'Crimson Pro',Georgia,serif;font-size:clamp(1.2rem,4.2vw,1.6rem);margin:8px auto 2px;line-height:1.2;max-width:640px}
.cap small{color:var(--muted);font-size:.84rem}
.empty{text-align:center;color:var(--muted);padding:60px 16px}
main{max-width:1100px;margin:0 auto;padding:30px 16px 46px}
.wall-head{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.wall-head h2{font-family:'Crimson Pro',Georgia,serif;font-size:1.6rem;margin:0}
.wall-head small{color:var(--muted);font-size:.85rem}
.wall{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px;perspective:1100px}
.tile{position:relative;display:block;padding:0;border:0;background:none;cursor:pointer;text-align:left;
  opacity:0;transform:rotateY(-62deg) translateZ(-90px) translateY(26px);transform-origin:0 50%;
  transition:transform .7s cubic-bezier(.2,.75,.2,1),opacity .55s ease;transition-delay:var(--d,0ms)}
.tile.in{opacity:1;transform:rotateX(var(--tx,0deg)) rotateY(var(--ty,0deg))}
.tile.tilt{transition:transform .12s linear}
.tile .ph{position:relative;display:block;aspect-ratio:9/16;border-radius:12px;overflow:hidden;background:#101f3f;border:1px solid var(--line);
  box-shadow:0 7px 0 rgba(0,0,0,.28),0 16px 26px rgba(0,0,0,.36)}
.tile:hover .ph,.tile:focus-visible .ph{border-color:var(--c,var(--acc))}
.tile img{width:100%;height:100%;object-fit:cover;display:block}
.tile .ph:after{content:"▶";position:absolute;right:8px;bottom:8px;width:28px;height:28px;border-radius:50%;background:rgba(10,23,48,.75);
  display:grid;place-items:center;font-size:12px;color:#fff}
.tile b{display:block;font-size:.8rem;font-weight:600;margin-top:9px;line-height:1.3}
.tile span{display:block;font-size:.75rem;color:var(--c,var(--acc));font-weight:700;letter-spacing:.04em;text-transform:uppercase;margin-top:1px}
.follow{margin-top:36px;border:1px solid var(--line);border-radius:16px;padding:18px;text-align:center;background:rgba(255,255,255,.04)}
.follow p{margin:0 0 12px;color:var(--muted);font-size:.9rem}
.follow a{display:inline-block;text-decoration:none;font-weight:700;font-size:.85rem;border-radius:22px;padding:8px 18px;margin:4px;color:#fff}
footer{text-align:center;color:var(--muted);font-size:.8rem;padding:0 16px 34px}footer a{color:var(--gold)}
.lb{position:fixed;inset:0;z-index:100000;background:rgba(4,10,24,.95);display:none;flex-direction:column;align-items:center;justify-content:center;padding:54px 12px 14px}
.lb.on{display:flex}
.lb .vw{flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center}
.lb video,.lb iframe{max-width:100%;max-height:100%;aspect-ratio:9/16;border-radius:14px;background:#000;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.lb iframe{height:100%;width:auto;border:0}
.lb .x{position:absolute;top:10px;right:12px;width:40px;height:40px;border-radius:50%;border:0;background:rgba(255,255,255,.14);font-size:24px;line-height:1;cursor:pointer}
.lb .t{position:absolute;top:14px;left:16px;right:64px;font-weight:600;font-size:.92rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lb .acts{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;padding-top:12px}
.lb .acts a,.lb .acts button{border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);border-radius:22px;padding:8px 16px;font-size:.84rem;font-weight:600;cursor:pointer;text-decoration:none}
.lb .acts .go{background:var(--acc);border-color:var(--acc);color:var(--ink2)}
.lb .lnk{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;padding-top:10px;max-width:560px}
.lb .lnk:empty{display:none}
.lb .lnk a{display:inline-flex;align-items:center;gap:6px;padding:8px 15px;border-radius:22px;font-size:.82rem;font-weight:700;color:#fff;text-decoration:none;box-shadow:0 4px 12px rgba(0,0,0,.35);transition:transform .18s,box-shadow .18s,filter .18s}
.lb .lnk a:hover{transform:translateY(-3px);filter:brightness(1.12);box-shadow:0 8px 20px rgba(0,0,0,.45),0 0 0 2px #e8cc6a}
.lb .lnk a.learn{background:linear-gradient(135deg,#c99a06,#7a5c00)}
.lb .lnk a.notes{background:linear-gradient(135deg,#e8452c,#7a1a0c);animation:lnkPulse 1.8s infinite}
@keyframes lnkPulse{0%{box-shadow:0 0 0 0 rgba(232,69,44,.6)}70%{box-shadow:0 0 0 10px rgba(232,69,44,0)}100%{box-shadow:0 0 0 0 rgba(232,69,44,0)}}
.lb .lnk a.quiz{background:linear-gradient(135deg,#2b9a80,#12483e)}
.lb .lnk a.paper{background:linear-gradient(135deg,#3b6fb8,#0e2344)}
.idx .il{font-size:1em;opacity:.85}
.idx li{margin:4px 0}.idx li a{display:inline-block;padding:4px 0}
footer a{display:inline-block;padding:6px 4px}
.idx .il a{color:var(--acc)}
@media(max-width:600px){.stage{--dx:18px;--dy:26px;--dz:100px}.nav{width:40px;height:40px;font-size:19px;top:auto;bottom:4px;transform:none}.nav.p{left:22%}.nav.n{right:22%}
  .wall{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
@media(prefers-reduced-motion:reduce){.fc,.deck,.tile{transition:none}.tile{opacity:1;transform:none}}
.idx{max-width:960px;margin:28px auto 0;padding:0 16px;color:#b9c4dd;font-size:14px;line-height:1.6}.idx h2{font-size:16px;color:#fff;margin:0 0 6px}.idx p{margin:0 0 12px}.idx h3{font-size:13px;color:#fff;margin:14px 0 4px;text-transform:uppercase;letter-spacing:.06em}.idx ul{margin:0;padding-left:18px;columns:2;column-gap:28px}@media(max-width:600px){.idx ul{columns:1}}
</style>
</head>
<body>
<div class="sky">
  <header class="top"><div class="top-in">
    <a class="brand" href="../index.html">CBSE<b>Mock</b></a>
    <a class="back" href="../index.html">← Back to portal</a>
  </div></header>
  <div class="hero">
    <h1>__H1__</h1>
    <p>__LEAD__</p>
    <div class="chips" id="chips" role="group" aria-label="Filter reels"></div>
  </div>
  <div class="stage" id="stage" tabindex="0" aria-roledescription="carousel" aria-label="Reels">
    <div class="deck" id="deck"></div>
    <button class="nav p" id="prev" type="button" aria-label="Previous reel">‹</button>
    <button class="nav n" id="next" type="button" aria-label="Next reel">›</button>
  </div>
  <div class="cap" id="cap" aria-live="polite"></div>
</div>
<main>
  <div class="wall-head"><h2>All reels</h2><small id="count"></small></div>
  <div class="wall" id="wall"></div>
  <div class="follow">
    <p>New reels every week. Follow us to get them as they arrive.</p>
    <a href="https://www.youtube.com/@CBSEMOCK?sub_confirmation=1" target="_blank" rel="noopener" style="background:#FF0000">YouTube</a>
    <a href="https://www.instagram.com/cbsemock/" target="_blank" rel="noopener" style="background:linear-gradient(45deg,#f09433,#dc2743 50%,#bc1888)">Instagram</a>
    <a href="https://t.me/cbsemockportal" target="_blank" rel="noopener" style="background:#229ED9">Telegram</a>
    <a href="https://www.pinterest.com/cbsemock_official/" target="_blank" rel="noopener" style="background:#E60023">Pinterest</a>
    <a href="https://www.facebook.com/profile.php?id=61596243964780" target="_blank" rel="noopener" style="background:#1877f2">Facebook</a>
  </div>
</main>
__INDEX__
<footer>© CBSEMock · <a href="../index.html">cbsemock.org.in</a> · <a href="../about.html">About</a> · <a href="../learn/">Learn</a> · <a href="../formula-board/">Formula Board</a> · <a href="../free-mock-papers/">Free mock papers</a></footer>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Reel player">
  <div class="t" id="lbT"></div>
  <button class="x" id="lbX" type="button" aria-label="Close">&times;</button>
  <div class="vw"><video id="lbV" controls playsinline preload="metadata"></video></div>
  <div class="acts">
    <button type="button" id="lbP">‹ Prev</button>
    <button type="button" id="lbS" class="go">Share</button>
    <button type="button" id="lbN">Next ›</button>
  </div>
  <div class="lnk" id="lbL"></div>
</div>
<script>
(function () {
  var ALL = __DATA__, CATS = __CATS__, SLUG = "__SLUG__";
  var $ = function (id) { return document.getElementById(id); };
  var stage = $('stage'), deck = $('deck'), cap = $('cap'), wall = $('wall');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fCat = '', fCls = '', list = ALL.slice(), cur = 0, els = {}, auto = null, touched = false, BEHIND = 5;
  function col(d) { return 'var(--' + d.cat + ',var(--acc))'; }
  function sub(d) { return d.cat + (d.cls ? ' · Class ' + d.cls : ''); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function chip(t, on, fn) { var b = document.createElement('button'); b.type = 'button'; b.textContent = t; if (on) b.className = 'on'; b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.addEventListener('click', fn); return b; }
  function drawChips() {
    var c = $('chips'); c.innerHTML = '';
    c.appendChild(chip('All', !fCat && !fCls, function () { fCat = ''; fCls = ''; apply(); }));
    ['10', '12'].forEach(function (k) { if (ALL.some(function (d) { return d.cls === k; })) c.appendChild(chip('Class ' + k, fCls === k, function () { fCls = fCls === k ? '' : k; apply(); })); });
    CATS.forEach(function (k) { c.appendChild(chip(k === 'CS' ? 'Computer Science' : k, fCat === k, function () { fCat = fCat === k ? '' : k; apply(); })); });
  }
  function apply() { touched = true; stop(); list = ALL.filter(function (d) { return (!fCat || d.cat === fCat) && (!fCls || d.cls === fCls); }); cur = 0; drawChips(); clearDeck(); layout(); drawWall(); }
  function clearDeck() { Object.keys(els).forEach(function (k) { deck.removeChild(els[k]); }); els = {}; }
  function place(el, pos) {
    var t, o = 1, z = 50 - pos;
    if (pos < 0) { t = 'translate3d(-130%,60px,220px) rotateZ(-16deg) rotateY(28deg)'; o = 0; z = 60; }
    else { t = 'translate3d(calc(var(--dx)*' + pos + '),calc(var(--dy)*-' + pos + '),calc(var(--dz)*-' + pos + '))'; o = pos > BEHIND ? 0 : (pos === 0 ? 1 : Math.max(.28, 1 - pos * .15)); }
    el.style.transform = t; el.style.opacity = o; el.style.zIndex = z;
    el.style.filter = pos > 0 ? 'brightness(' + Math.max(.55, 1 - pos * .09) + ')' : 'none';
    el.classList.toggle('front', pos === 0); el.setAttribute('aria-hidden', pos === 0 ? 'false' : 'true');
  }
  function layout() {
    var n = list.length; stage.style.display = n ? '' : 'none';
    if (!n) { cap.innerHTML = '<div class="empty">No reels for this choice yet. Try another filter.</div>'; return; }
    var want = {};
    for (var p = -1; p <= BEHIND + 1; p++) { if (n === 1 && p !== 0) continue; var i = cur + p; if (i < 0 || i >= n) { if (n <= BEHIND + 2) continue; i = (i % n + n) % n; } if (want[i] === undefined) want[i] = p; }
    Object.keys(els).forEach(function (k) { if (want[k] === undefined) { deck.removeChild(els[k]); delete els[k]; } });
    Object.keys(want).forEach(function (k) {
      var pos = want[k], el = els[k];
      if (!el) { var d = list[k]; el = document.createElement('div'); el.className = 'fc';
        el.innerHTML = (d.thumb ? '<img alt="' + esc(d.title) + '" src="' + d.thumb + '" decoding="async" draggable="false">' : '') + '<span class="pl"></span>';
        place(el, pos < 0 ? -1 : BEHIND + 1); deck.appendChild(el); els[k] = el; void el.offsetWidth; }
      place(el, pos);
    });
    var d0 = list[cur]; cap.style.setProperty('--c', col(d0));
    cap.innerHTML = '<span class="pill">' + esc(d0.cat === 'CS' ? 'Computer Science' : d0.cat) + '</span><h2>' + esc(d0.title) + '</h2><small>' + (d0.cls ? 'Class ' + d0.cls + ' · ' : '') + (cur + 1) + ' of ' + n + ' · tap to play</small>';
  }
  function go(s) { var n = list.length; if (n < 2) return; cur = ((cur + s) % n + n) % n; layout(); }
  function stop() { if (auto) { clearInterval(auto); auto = null; } }
  function user() { touched = true; stop(); }
  $('next').addEventListener('click', function (e) { e.stopPropagation(); user(); go(1); });
  $('prev').addEventListener('click', function (e) { e.stopPropagation(); user(); go(-1); });
  stage.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { user(); go(1); } else if (e.key === 'ArrowLeft') { user(); go(-1); } else if (e.key === 'Enter' && list.length) { user(); openV(cur); } });
  var down = null;
  stage.addEventListener('pointerdown', function (e) { if (e.target.closest('.nav')) return; down = { x: e.clientX, y: e.clientY, front: !!e.target.closest('.fc.front') }; });
  window.addEventListener('pointerup', function (e) { if (!down) return; var dx = e.clientX - down.x, dy = e.clientY - down.y, d = down; down = null;
    if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy)) { user(); go(dx < 0 ? 1 : -1); } else if (Math.abs(dx) < 8 && Math.abs(dy) < 8 && d.front) { user(); openV(cur); } });
  window.addEventListener('pointercancel', function () { down = null; });
  if (!reduce && window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches) {
    stage.addEventListener('pointermove', function (e) { var r = stage.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      deck.style.setProperty('--ry', (-15 + x * 18).toFixed(1) + 'deg'); deck.style.setProperty('--rx', (6 - y * 10).toFixed(1) + 'deg'); });
    stage.addEventListener('pointerleave', function () { deck.style.removeProperty('--ry'); deck.style.removeProperty('--rx'); });
  }
  var io = 'IntersectionObserver' in window && !reduce ? new IntersectionObserver(function (en) { var k = 0;
    en.forEach(function (x) { if (x.isIntersecting) { x.target.style.setProperty('--d', (k++ * 70) + 'ms'); x.target.classList.add('in'); io.unobserve(x.target); } }); }, { rootMargin: '0px 0px -6% 0px' }) : null;
  var fine = window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce;
  function drawWall() {
    wall.innerHTML = ''; $('count').textContent = list.length + (list.length === 1 ? ' reel' : ' reels');
    list.forEach(function (d, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'tile'; b.style.setProperty('--c', col(d));
      b.innerHTML = '<span class="ph">' + (d.thumb ? '<img loading="lazy" decoding="async" alt="' + esc(d.title) + '" src="' + d.thumb + '" width="360" height="640">' : '') + '</span><b>' + esc(d.title) + '</b><span>' + esc(sub(d)) + '</span>';
      b.addEventListener('click', function () { user(); openV(i); });
      if (fine) { b.addEventListener('pointermove', function (e) { var r = b.getBoundingClientRect(); b.classList.add('tilt'); b.style.setProperty('--d', '0ms');
          b.style.setProperty('--ty', (((e.clientX - r.left) / r.width - .5) * 22).toFixed(1) + 'deg'); b.style.setProperty('--tx', ((.5 - (e.clientY - r.top) / r.height) * 16).toFixed(1) + 'deg'); });
        b.addEventListener('pointerleave', function () { b.classList.remove('tilt'); b.style.setProperty('--ty', '0deg'); b.style.setProperty('--tx', '0deg'); }); }
      wall.appendChild(b); if (io) io.observe(b); else b.classList.add('in');
    });
  }
  var lb = $('lb'), vid = $('lbV'), big = -1, lastFocus = null;
  var yf = null;
  function ytOff() { if (yf) { yf.remove(); yf = null; } vid.style.display = ''; }
  function showV(i) { var n = list.length; big = ((i % n) + n) % n; var d = list[big];
    $('lbT').textContent = d.title + ' · ' + sub(d);
    if (d.yt) {                                     // public on YouTube: same frame, YouTube player
      vid.pause(); vid.removeAttribute('src'); vid.load(); vid.style.display = 'none';
      if (!yf) { yf = document.createElement('iframe'); yf.allow = 'autoplay; encrypted-media; picture-in-picture'; yf.allowFullscreen = true; vid.parentNode.appendChild(yf); }
      yf.style.background = "#000 url('" + (d.thumb || '') + "') center/cover no-repeat";
      yf.title = d.title; yf.src = 'https://www.youtube-nocookie.com/embed/' + d.yt + '?autoplay=1&playsinline=1&rel=0&modestbranding=1';
    } else { ytOff(); vid.poster = d.thumb || ''; vid.src = d.src; }
    $('lbL').innerHTML = (d.links || []).map(function (l) { return '<a class="' + l[2] + '" href="' + l[1] + '">' + esc(l[0]) + '</a>'; }).join('');
    if (!d.yt) { var p = vid.play(); if (p && p.catch) p.catch(function () {}); }
    try { history.replaceState(null, '', '#' + d.id); } catch (e) {}
    if (window.gtag) { try { gtag('event', 'reel_play', { page: SLUG, reel: d.id }); } catch (e) {} } }
  function openV(i) { if (!list.length) return; lastFocus = document.activeElement; lb.classList.add('on'); document.body.style.overflow = 'hidden'; showV(i); $('lbX').focus(); }
  function closeV() { ytOff(); vid.pause(); vid.removeAttribute('src'); vid.load(); lb.classList.remove('on'); document.body.style.overflow = '';
    try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    if (big >= 0 && big !== cur) { cur = big; layout(); } if (lastFocus && lastFocus.focus) lastFocus.focus(); }
  vid.addEventListener('ended', function () { showV(big + 1); });
  $('lbX').addEventListener('click', closeV);
  $('lbP').addEventListener('click', function () { showV(big - 1); });
  $('lbN').addEventListener('click', function () { showV(big + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('vw')) closeV(); });
  document.addEventListener('keydown', function (e) { if (!lb.classList.contains('on')) return; if (e.key === 'Escape') closeV(); else if (e.key === 'ArrowRight') showV(big + 1); else if (e.key === 'ArrowLeft') showV(big - 1); });
  $('lbS').addEventListener('click', function () { var d = list[big], url = 'https://cbsemock.org.in/' + SLUG + '/#' + d.id, text = d.title + ' — free CBSE reel on CBSEMock';
    if (navigator.share) navigator.share({ title: 'CBSEMock', text: text, url: url }).catch(function () {}); else window.open('https://wa.me/?text=' + encodeURIComponent(text + ' ' + url), '_blank', 'noopener'); });
  drawChips(); layout(); drawWall();
  var h = decodeURIComponent(location.hash.slice(1));
  if (h) { for (var i = 0; i < list.length; i++) if (list[i].id === h) { cur = i; layout(); touched = true; openV(i); break; } }
  if (!reduce && !touched && list.length > 1) auto = setInterval(function () { if (document.hidden || lb.classList.contains('on')) return; var r = stage.getBoundingClientRect(); if (r.bottom > 80 && r.top < innerHeight) go(1); }, 3400);
})();
</script>
</body>
</html>
"""


def main():
    for slug, cfg in PAGES.items():
        if slug.startswith("jee-neet-why") and not cfg["items"]():
            continue                     # page appears only after the JEE/NEET pilot is approved
        build(slug, cfg)


if __name__ == "__main__":
    main()
    import favicon_tags                       # favicon links on the pages just written
    for _g in "why-reels/*.html formula-reels/*.html jee-neet-why/*.html jee-neet-why-hindi/*.html".split():
        for _f in sorted(favicon_tags.ROOT.glob(_g)):
            favicon_tags.add(_f)
