"""PYQ reel series: render, keep full-quality masters in Google Drive (no video copies in the repo), queue for posting.

  python3 pyq_series.py status
  python3 pyq_series.py render-missing [--only PYQ-001,FLASH-001]   # render every spec × language not yet in Drive
  python3 pyq_series.py fetch PYQ-001 en                          # download the Drive master (MD5-checked) → prints path

Ledger pyq/ledger.json: {"PYQ-001/en": {"drive": "<path in CBSEMock Reels>", "md5": …, "bytes": …, "seconds": …,
"poster": "pyq/posters/PYQ-001_en.jpg", "rendered": date, "youtube": id?, "posted": {...}}}
Drive folders: "12 JEE & NEET PYQ - English/<Explainers|Flash>/<Subject>/<file>.mp4" and "13 JEE & NEET PYQ - Hindi/…".
"""
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPECS = ROOT / "pyq" / "specs"
LEDGER = ROOT / "pyq" / "ledger.json"
POSTERS = ROOT / "pyq" / "posters"
IST = timezone(timedelta(hours=5, minutes=30))
LANGS = ("en", "hi")


def ledger():
    return json.loads(LEDGER.read_text()) if LEDGER.exists() else {}


def save(L):
    LEDGER.write_text(json.dumps(L, indent=1, ensure_ascii=False) + "\n")


def specs():
    return {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted(SPECS.glob("*.json"))}


def drive_path(spec, lang, fname):
    top = "12 JEE & NEET PYQ - English" if lang == "en" else "13 JEE & NEET PYQ - Hindi"
    kind = "Explainers" if spec["kind"] == "explainer" else "Flash"
    subj = spec.get("subject") or (spec.get("exam") + " mixed")
    return f"{top}/{kind}/{subj}/{fname}"


def caption(spec, lang):
    L = spec["lang"][lang]
    if spec["kind"] == "explainer":
        title = f"{spec['badge'].title()} PYQ — {spec.get('chapter', '')} | 10-sec trick".replace("Jee", "JEE").replace("Neet", "NEET")
    else:
        title = f"5 {spec['exam']} PYQs — {spec.get('title_en', 'Flash')}"
    return f"TITLE: {title}\n\n{L.get('caption', '')}".strip() + "\n"


def _rclone():
    import media_backup as MB
    if not MB.drive_login():
        raise SystemExit("no Google Drive login (DRIVE_REFRESH_TOKEN) — cannot store the master")
    return MB, MB.rclone_conf()


def upload(local, rel, cap_text):
    MB, conf = _rclone()
    dst = f"{MB.REMOTE}/{rel}"
    for attempt in range(3):
        r = subprocess.run(["rclone", "--config", str(conf), "copyto", str(local), dst])
        if r.returncode == 0:
            break
    else:
        raise RuntimeError(f"Drive upload failed: {rel}")
    t = Path(tempfile.mkdtemp()) / Path(rel).with_suffix(".txt").name
    t.write_text(cap_text, encoding="utf-8")
    subprocess.run(["rclone", "--config", str(conf), "copyto", str(t), f"{MB.REMOTE}/{Path(rel).with_suffix('.txt')}"])
    out = subprocess.run(["rclone", "--config", str(conf), "md5sum", dst], capture_output=True, text=True).stdout.split()
    if not out or out[0] != MB.md5(local):
        raise RuntimeError(f"Drive copy of {rel} failed the MD5 check")
    return out[0]


def fetch(pid, lang):
    """Full-quality master from Drive → local temp path (MD5-checked). Never post anything else."""
    e = ledger().get(f"{pid}/{lang}")
    if not e:
        raise SystemExit(f"{pid}/{lang} is not rendered yet")
    MB, conf = _rclone()
    dst = Path(tempfile.mkdtemp(prefix="pyq_")) / Path(e["drive"]).name
    for attempt in range(3):
        subprocess.run(["rclone", "--config", str(conf), "copyto", f"{MB.REMOTE}/{e['drive']}", str(dst)])
        if dst.exists() and MB.md5(dst) == e["md5"]:
            return dst
    raise RuntimeError(f"could not fetch the Drive master of {pid}/{lang}")


def poster(mp4, at, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at:.2f}", "-i", str(mp4), "-frames:v", "1",
                    "-vf", "scale=540:-2", "-q:v", "4", str(out)], check=True)


def render_missing(only=None, outdir="/tmp/pyq_out"):
    import pyq_reel
    L, S = ledger(), specs()
    Path(outdir).mkdir(parents=True, exist_ok=True)
    made = []
    for pid, spec in S.items():
        if only and pid not in only:
            continue
        for lang in LANGS:
            key = f"{pid}/{lang}"
            if key in L or lang not in spec["lang"]:
                continue
            fname = f"{pid}_{lang}.mp4"
            local = Path(outdir) / fname
            info = pyq_reel.build(pid, lang, str(local))
            tl = info["timeline"]
            at = tl["reveal"][0] + 0.8 if "reveal" in tl else tl["a1"][0] + 0.8
            pst = POSTERS / f"{pid}_{lang}.jpg"
            poster(local, at, pst)
            rel = drive_path(spec, lang, fname)
            h = upload(local, rel, caption(spec, lang))
            L[key] = {"drive": rel, "md5": h, "bytes": local.stat().st_size, "seconds": info["total"],
                      "poster": str(pst.relative_to(ROOT)), "rendered": datetime.now(IST).date().isoformat()}
            save(L)
            made.append(str(local))
            print("NEW", local, flush=True)
    return made


def status():
    L, S = ledger(), specs()
    for pid in S:
        print(pid, " ".join(f"{l}:{'✓' if f'{pid}/{l}' in L else '–'}" for l in LANGS))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["status"]:
        status()
    elif a[:1] == ["render-missing"]:
        only = a[a.index("--only") + 1].split(",") if "--only" in a else None
        render_missing(only)
    elif a[:1] == ["fetch"] and len(a) == 3:
        print(fetch(a[1], a[2]))
    else:
        print(__doc__)
