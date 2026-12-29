#!/usr/bin/env python3
"""
media_lite.py — Google Drive holds every reel in full quality; the repository / website keeps a LIGHT copy.

  · videos: every reel whose Drive backup is VERIFIED (queued or posted) → 720 px wide light copy (~1–1.5 MB)
  · images: posted images → JPEG ≤ 1080 px
Same path and name, so every page, player and workflow keeps working. Posting never uses a light copy:
post_formula_reel's upload functions call original(), which downloads the full-quality file from Drive.

Safety: a file is only replaced when archive/backup_manifest.csv has it with the SAME MD5 as the file in the repo
(exactly this file was backed up and checked). archive/lite.csv records each light copy with its own MD5 (lite_md5),
so a light copy is recognised wherever it moves (queue → posted) and media_backup never sends one to Drive.

    python3 media_lite.py run [--dry-run]     make light copies of everything eligible
    python3 media_lite.py upgrade             re-make old 480 px light copies at 720 px from the Drive originals
    python3 media_lite.py original <path>     download the full-quality original to a temp file, print its path
    python3 media_lite.py restore <path>...   put full-quality originals back in the repo (rarely needed)
    python3 media_lite.py status
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
IST = timezone(timedelta(hours=5, minutes=30))
LITE = ROOT / "archive" / "lite.csv"
FIELDS = ["repo_path", "drive_path", "original_md5", "original_bytes", "lite_bytes", "at", "lite_md5", "width", "yt"]
WIDTH = 720


def lite_rows():
    if not LITE.exists():
        return {}
    with open(LITE, encoding="utf-8") as f:
        return {r["repo_path"]: r for r in csv.DictReader(f)}


def save(rows):
    LITE.parent.mkdir(parents=True, exist_ok=True)
    with open(LITE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def lite_md5s():
    """MD5s of every light copy in the repository (so backups never upload one, wherever it has moved)."""
    return {r["lite_md5"]: r for r in lite_rows().values() if r.get("lite_md5")}


def video_files():
    """Every reel video the backup manifest knows (queued or posted)."""
    import media_backup as MB
    return [rel for rel in MB.manifest() if rel.lower().endswith(".mp4") and (ROOT / rel).is_file()]


def posted_files():
    """Repository paths of media that has already been posted (the only files that may be made light)."""
    out = []
    for d, pat in (("formula-posts/videos/posted", "*.mp4"), ("formula-posts/why/posted", "*.mp4"),
                   ("formula-posts/why/hindi/posted", "*.mp4"), ("formula-posts/posted", "*.jpg"),
                   ("formula-posts/posted", "*.png")):
        out += [str(p.relative_to(ROOT)) for p in sorted((ROOT / d).glob(pat))]
    try:
        import trig_series as T
        st = T.state()
        out += [str(T.video(p).relative_to(ROOT)) for p in T.PARTS if str(p["part"]) in st and T.video(p).exists()]
    except Exception as e:
        print("[lite] trig series:", e)
    try:
        import generate_mistake_reel as GM
        posted = json.loads((ROOT / "mistake_reels/posted.json").read_text(encoding="utf-8"))
        for r in GM.load_specs():
            for lang in r["lang"]:
                if f"{r['number']:03d}-{r['id']}/{lang}" in posted:
                    out.append(str(GM.video_path(r, lang).relative_to(ROOT)))
    except Exception as e:
        print("[lite] mistake bank:", e)
    try:
        import generate_hack_reel as GH
        posted = json.loads((GH.BASE / "posted.json").read_text(encoding="utf-8"))
        for r in GH.load_specs():
            for lang in GH.langs(r):
                key = f"{r['n']:02d}-{r['id']}" + ("" if lang == "en" else f"/{lang}")
                if key in posted or (lang == "en" and r["id"] in posted):
                    out.append(str(GH.video_path(r, lang).relative_to(ROOT)))
    except Exception as e:
        print("[lite] campaign:", e)
    return [p for p in dict.fromkeys(out) if (ROOT / p).is_file()]


def make_lite(src, dst):
    if src.suffix.lower() == ".mp4":
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", f"scale='min({WIDTH},iw)':-2", "-c:v", "libx264",
               "-preset", "veryfast", "-crf", "27", "-profile:v", "main", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "80k", "-movflags", "+faststart", str(dst)]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "scale='min(1080,iw)':-2", "-q:v", "4", str(dst)]
    subprocess.run(cmd, check=True)


def moved_files(man, done):
    """Reel videos at a path neither the backup manifest nor lite.csv knows — usually a light copy that moved
    (queue → posted). run() re-keys them by MD5; anything else is skipped exactly as before."""
    out = []
    for d in REEL_DIRS:
        for f in sorted((ROOT / d).rglob("*.mp4")) if (ROOT / d).is_dir() else []:
            rel = f.relative_to(ROOT).as_posix()
            if rel not in man and rel not in done:
                out.append(rel)
    return out


def run(dry=False):
    import media_backup as MB
    man, done = MB.manifest(), lite_rows()
    known = lite_md5s()
    rows, saved, skipped = dict(done), 0, []
    images = [r for r in posted_files() if not r.lower().endswith(".mp4")]
    moved = set(moved_files(man, done))
    for rel in dict.fromkeys(video_files() + images + sorted(moved)):
        p = ROOT / rel
        h = MB.md5(p)
        if rel in done:
            r0 = done[rel]
            if not r0.get("lite_md5") or r0["lite_md5"] == h or r0["lite_bytes"] == r0["original_bytes"]:
                continue                            # still the same light copy (or a file we keep as is)
            rows.pop(rel, None)                     # a NEW original replaced the light copy → treat it as new
        if h in known:                              # a light copy that moved (queue → posted): just re-key it
            r = dict(known[h]); r["repo_path"] = rel
            rows.pop(known[h]["repo_path"], None); rows[rel] = r
            continue
        m = man.get(rel)
        if not m or m["md5"] != h:
            if rel not in moved:
                skipped.append(rel)
            continue                                # not (yet) backed up exactly as it is now          # not (yet) backed up exactly as it is now
        tmp = Path(tempfile.mkdtemp()) / p.name
        try:
            make_lite(p, tmp)
        except subprocess.CalledProcessError as e:
            print(f"[lite] ffmpeg failed for {rel}: {e}"); continue
        before, after = p.stat().st_size, tmp.stat().st_size
        if after >= before * 0.8:                   # not worth it (already small)
            rows[rel] = {"repo_path": rel, "drive_path": m["drive_path"], "original_md5": m["md5"],
                         "original_bytes": before, "lite_bytes": before, "at": "kept (already small)"}
            continue
        print(f"[lite] {rel}: {before / 1e6:.1f} MB → {after / 1e6:.2f} MB")
        if not dry:
            shutil.move(str(tmp), str(p))
            rows[rel] = {"repo_path": rel, "drive_path": m["drive_path"], "original_md5": m["md5"],
                         "original_bytes": before, "lite_bytes": after, "at": datetime.now(IST).isoformat(timespec="seconds"),
                         "lite_md5": MB.md5(p), "width": WIDTH if p.suffix.lower() == ".mp4" else 1080}
        saved += before - after
    if not dry:
        save(rows)
    print(f"[lite] saved {saved / 1e6:.0f} MB · {len(skipped)} file(s) waiting for a verified backup")
    return saved


_ORIG = {}


def _rclone():
    import media_backup as MB
    if not shutil.which("rclone"):
        subprocess.run("curl -fsSL https://rclone.org/install.sh | sudo bash >/dev/null", shell=True, check=False)
    return MB.rclone_conf()


def original(path):
    """Path of the full-quality version of a repo media file. The file itself if it is not a light copy; otherwise the
    original downloaded from Drive into a temp folder (MD5-checked). Raises RuntimeError if Drive can't supply it —
    callers must then NOT post (never post a light copy)."""
    import media_backup as MB
    p = Path(path).resolve()
    h = MB.md5(p)
    r = lite_md5s().get(h)
    if not r:
        try:
            rel = str(p.relative_to(ROOT))
        except ValueError:
            return p
        r = lite_rows().get(rel)
        if not r or r.get("lite_md5") and r["lite_md5"] != h or r["lite_bytes"] == r["original_bytes"]:
            return p                                # an original (or a file we never made light)
    if h in _ORIG and _ORIG[h].exists():
        return _ORIG[h]
    if not MB.drive_login():
        raise RuntimeError(f"{p.name} is a light copy and no Google Drive login is set — cannot fetch the original")
    conf = _rclone()
    dst = Path(tempfile.mkdtemp(prefix="orig_")) / p.name
    for attempt in range(3):
        res = subprocess.run(["rclone", "--config", str(conf), "copyto", f"{MB.REMOTE}/{r['drive_path']}", str(dst)])
        if res.returncode == 0 and dst.exists() and MB.md5(dst) == r["original_md5"]:
            print(f"[lite] full-quality original from Drive: {r['drive_path']} ({dst.stat().st_size / 1e6:.1f} MB)")
            _ORIG[h] = dst
            return dst
    raise RuntimeError(f"could not fetch the full-quality original of {p.name} from Drive ({r['drive_path']})")


def upgrade():
    """Re-make light copies narrower than WIDTH (the old 480 px ones) from their Drive originals."""
    import media_backup as MB
    rows = lite_rows()
    conf = _rclone()
    n = 0
    for rel, r in sorted(rows.items()):
        p = ROOT / rel
        if not rel.lower().endswith(".mp4") or not p.exists() or r["lite_bytes"] == r["original_bytes"]:
            continue
        if int(r.get("width") or 480) >= WIDTH or int(r.get("width") or 0) == MICRO:
            continue                                # already 720 px, or a 240 px YouTube placeholder (keep it small)
        tmp = Path(tempfile.mkdtemp())
        src = tmp / ("orig_" + p.name)
        res = subprocess.run(["rclone", "--config", str(conf), "copyto", f"{MB.REMOTE}/{r['drive_path']}", str(src)])
        if res.returncode or MB.md5(src) != r["original_md5"]:
            print(f"[lite] upgrade: Drive original missing/mismatch for {rel}"); continue
        out = tmp / p.name
        make_lite(src, out)
        shutil.move(str(out), str(p))
        r.update({"lite_bytes": p.stat().st_size, "lite_md5": MB.md5(p), "width": WIDTH,
                  "at": datetime.now(IST).isoformat(timespec="seconds")})
        shutil.rmtree(tmp, ignore_errors=True)
        n += 1
        print(f"[lite] {rel} → {WIDTH} px ({p.stat().st_size / 1e6:.2f} MB)")
    save(rows)
    print(f"[lite] upgraded {n} light copies to {WIDTH} px")


MICRO = 240          # px — placeholder kept in the repo once a reel plays from YouTube on the site
REEL_DIRS = ("formula-posts/videos", "formula-posts/why", "formula-posts/competitive", "mistake_reels/video",
             "campaign_reels/video")
GALLERY_DIRS = ("why-reels", "formula-reels", "jee-neet-why", "jee-neet-why-hindi")


def youtube_public(rel_or_drive):
    """YouTube id if this reel's Short is public now (by repo path or Drive path), else None."""
    import json as _json
    import media_backup as MB
    drive = rel_or_drive
    man = MB.manifest()
    if rel_or_drive in man:
        drive = man[rel_or_drive]["drive_path"]
    else:
        r = lite_rows().get(rel_or_drive)
        if r:
            drive = r["drive_path"]
    try:
        up = _json.loads((ROOT / "youtube" / "uploaded.json").read_text(encoding="utf-8"))
    except Exception:
        return None
    v = up.get(drive)
    if not v:
        return None
    try:
        low = set(_json.loads((ROOT / "youtube" / "low_quality.json").read_text(encoding="utf-8"))["ids"])
    except Exception:
        low = set()
    if v["id"] in low:
        return None                     # uploaded in low quality — the site keeps its own 720 px copy
    try:
        pub = datetime.fromisoformat(v.get("publish_at") or v.get("uploaded_at"))
    except (TypeError, ValueError):
        return None
    return v["id"] if pub <= datetime.now(IST) else None


def _embedded_elsewhere():
    """File names of reels embedded by pages other than the reel galleries (Board Plan, Learn, …) — these keep
    their 720 px light copy so those pages look exactly as before."""
    names = set()
    for f in ROOT.rglob("*.html"):
        parts = f.relative_to(ROOT).parts
        if parts[0] in GALLERY_DIRS or parts[0] in (".git", "node_modules", "_site"):
            continue
        try:
            for m in re.finditer(r"([\w.\-]+\.mp4)", f.read_text(encoding="utf-8", errors="ignore")):
                names.add(m.group(1))
        except OSError:
            pass
    return names


def micro():
    """Reels that are public on YouTube play from YouTube in the galleries, so their repo copy becomes a tiny 240 px
    placeholder (keeps every 'does this reel exist?' check working; the original stays in Drive)."""
    import media_backup as MB
    rows = lite_rows()
    keep = _embedded_elsewhere()
    n, saved = 0, 0
    for rel, r in sorted(rows.items()):
        p = ROOT / rel
        if not rel.lower().endswith(".mp4") or not p.exists() or r["lite_bytes"] == r["original_bytes"]:
            continue
        if int(r.get("width") or 0) <= MICRO or p.name in keep:
            continue
        if MB.md5(p) != r.get("lite_md5"):
            continue
        yt = youtube_public(r["drive_path"])
        if not yt:
            continue
        tmp = Path(tempfile.mkdtemp()) / p.name
        res = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-vf", f"scale={MICRO}:-2", "-c:v", "libx264",
                              "-preset", "veryfast", "-crf", "34", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "24k",
                              "-movflags", "+faststart", str(tmp)], capture_output=True)
        if res.returncode or not tmp.exists() or tmp.stat().st_size >= p.stat().st_size:
            continue
        before = p.stat().st_size
        shutil.move(str(tmp), str(p))
        r.update({"lite_bytes": p.stat().st_size, "lite_md5": MB.md5(p), "width": MICRO, "yt": yt,
                  "at": datetime.now(IST).isoformat(timespec="seconds")})
        n += 1
        saved += before - p.stat().st_size
    save(rows)
    print(f"[lite] {n} reel(s) now play from YouTube on the site; placeholders saved {saved / 1e6:.0f} MB")


def site_excludes():
    """Repo paths the website does not need (240 px placeholders of reels that play from YouTube)."""
    return [rel for rel, r in lite_rows().items() if int(r.get("width") or 0) == MICRO]


def verify(n=3):
    """Fetch the originals of a few light-copy videos (newest first) back from Drive and check their MD5 —
    proves posting can get full quality. Exit 1 if any fails."""
    rows = [r for r in lite_rows().values() if r["repo_path"].endswith(".mp4") and r["lite_bytes"] != r["original_bytes"]
            and (ROOT / r["repo_path"]).exists()]
    rows.sort(key=lambda r: r.get("at", ""), reverse=True)
    bad = 0
    for r in rows[:n]:
        try:
            f = original(ROOT / r["repo_path"])
            print(f"[verify] ✓ {r['repo_path']} → original {f.stat().st_size / 1e6:.1f} MB")
        except Exception as e:
            bad += 1
            print(f"::error::[verify] ✗ {r['repo_path']}: {e}")
    if bad:
        sys.exit(1)


def migrate():
    """Fill lite_md5 / width for rows written before those columns existed."""
    import media_backup as MB
    rows = lite_rows()
    for rel, r in rows.items():
        if not r.get("lite_md5") and (ROOT / rel).exists() and r["lite_bytes"] != r["original_bytes"]:
            if (ROOT / rel).stat().st_size == int(r["lite_bytes"]):
                r["lite_md5"] = MB.md5(ROOT / rel)
                r["width"] = r.get("width") or (480 if rel.lower().endswith(".mp4") else 1080)
    save(rows)


def restore(paths):
    """Download full-quality originals from Drive over their light copies."""
    import media_backup as MB
    rows = lite_rows()
    if not shutil.which("rclone"):
        subprocess.run("curl -fsSL https://rclone.org/install.sh | sudo bash", shell=True, check=False)
    conf = MB.rclone_conf()
    n = 0
    for rel in paths:
        rel = str(Path(rel).relative_to(ROOT)) if Path(rel).is_absolute() else rel
        r = rows.get(rel)
        if not r or r["lite_bytes"] == r["original_bytes"]:
            continue
        res = subprocess.run(["rclone", "--config", str(conf), "copyto", f"{MB.REMOTE}/{r['drive_path']}", str(ROOT / rel)])
        if res.returncode == 0 and MB.md5(ROOT / rel) == r["original_md5"]:
            rows.pop(rel); n += 1
        else:
            print(f"[lite] could not restore {rel} from Drive")
    save(rows)
    print(f"[lite] restored {n} original(s)")
    return n


def status():
    rows = lite_rows()
    real = [r for r in rows.values() if r["lite_bytes"] != r["original_bytes"]]
    saved = sum(int(r["original_bytes"]) - int(r["lite_bytes"]) for r in real)
    print(f"{len(real)} light copies in the repository · {saved / 1e6:.0f} MB saved · originals in Google Drive")


if __name__ == "__main__":
    a = sys.argv[1:] or ["status"]
    if a[0] == "run":
        migrate()
        run("--dry-run" in a)
    elif a[0] == "upgrade":
        migrate()
        upgrade()
    elif a[0] == "migrate":
        migrate()
    elif a[0] == "micro":
        micro()
    elif a[0] == "site-excludes":
        print("\n".join(site_excludes()))
    elif a[0] == "verify":
        verify(int(a[1]) if len(a) > 1 else 3)
    elif a[0] == "original":
        print(original(a[1]))
    elif a[0] == "restore":
        restore(a[1:])
    else:
        status()
