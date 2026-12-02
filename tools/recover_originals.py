#!/usr/bin/env python3
"""
recover_originals.py — put full-quality originals back in Google Drive where a light copy overwrote them
(bug before 2 Dec 2026: media_backup uploaded light copies over the originals at the same Drive path).

For every light copy in archive/lite.csv whose Drive file (per archive/backup_manifest.csv) no longer has the original
MD5, the original is taken from:
  1. git history (an earlier commit of the same path with the original MD5), else
  2. Google Drive's own revision history of that file (kept ~30 days), matched by md5Checksum.
It is uploaded back to the same Drive path, verified by MD5, and the manifest row is corrected.

Needs RCLONE_DRIVE_TOKEN and a full git history (fetch-depth: 0).
    python3 tools/recover_originals.py [--dry-run]
"""
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import media_backup as MB  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))


def md5b(b):
    return hashlib.md5(b).hexdigest()


def from_git(path, want):
    shas = subprocess.run(["git", "log", "--all", "--format=%H", "--", path], cwd=ROOT, capture_output=True,
                          text=True).stdout.split()
    for s in shas:
        b = subprocess.run(["git", "show", f"{s}:{path}"], cwd=ROOT, capture_output=True).stdout
        if b and md5b(b) == want:
            return b
    return None


def access_token(conf):
    subprocess.run(["rclone", "--config", str(conf), "lsjson", "--max-depth", "1", MB.REMOTE], capture_output=True)
    for line in conf.read_text().splitlines():
        if line.startswith("token = "):
            return json.loads(line[len("token = "):])["access_token"]
    raise SystemExit("no token in rclone config")


def api(token, url):
    import time
    import urllib.error
    for attempt in range(6):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="ignore")[:400]
            if e.code in (403, 429, 500, 503) and ("rate" in body.lower() or e.code != 403) and attempt < 5:
                time.sleep(4 * 2 ** attempt); continue
            raise RuntimeError(f"HTTP {e.code}: {body}")


def from_drive_revisions(conf, token, drive_path, want):
    ls = subprocess.run(["rclone", "--config", str(conf), "lsjson", f"{MB.REMOTE}/{drive_path}"], capture_output=True,
                        text=True)
    items = json.loads(ls.stdout or "[]")
    if not items:
        return None, "file not found in Drive"
    fid = items[0]["ID"]
    revs = json.loads(api(token, f"https://www.googleapis.com/drive/v3/files/{fid}/revisions?"
                                 + urllib.parse.urlencode({"fields": "revisions(id,md5Checksum,modifiedTime,size)",
                                                           "pageSize": 200})))["revisions"]
    for rv in revs:
        if rv.get("md5Checksum") == want:
            b = api(token, f"https://www.googleapis.com/drive/v3/files/{fid}/revisions/{rv['id']}?alt=media")
            if md5b(b) == want:
                return b, f"Drive revision {rv['modifiedTime']}"
    return None, f"no revision with the original MD5 ({len(revs)} revision(s) kept)"


def main(dry=False):
    man = MB.manifest()
    with open(ROOT / "archive" / "lite.csv", encoding="utf-8") as fh:
        lite = {r["repo_path"]: r for r in csv.DictReader(fh)}
    todo = [(k, r) for k, r in lite.items()
            if r["lite_bytes"] != r["original_bytes"] and k in man and man[k]["md5"] != r["original_md5"]]
    print(f"[recover] {len(todo)} Drive file(s) hold a light copy instead of the original")
    conf = MB.rclone_conf()
    token = access_token(conf)
    stage = Path(tempfile.mkdtemp(prefix="recover_"))
    report, ok, lost = [], 0, []
    for k, r in todo:
        drive = man[k]["drive_path"]
        want = r["original_md5"]
        b, src = from_git(k, want), "git history"
        if b is None:
            try:
                b, src = from_drive_revisions(conf, token, drive, want)
            except Exception as e:
                b, src = None, f"Drive API error: {e}"
        if b is None:
            print(f"[recover] ✗ {drive} — {src}")
            lost.append(drive); report.append({"drive_path": drive, "repo_path": k, "result": "NOT RECOVERED", "why": src})
            continue
        f = stage / drive
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b)
        print(f"[recover] ✓ {drive} ({len(b) / 1e6:.1f} MB from {src})")
        report.append({"drive_path": drive, "repo_path": k, "result": "recovered", "why": src})
    if not dry and any(x["result"] == "recovered" for x in report):
        subprocess.run(["rclone", "--config", str(conf), "copy", str(stage), MB.REMOTE, "--transfers", "4"], check=True)
        ls = subprocess.run(["rclone", "--config", str(conf), "lsjson", "-R", "--hash", "--files-only", MB.REMOTE],
                            capture_output=True, text=True)
        remote = {e["Path"]: (e.get("Hashes") or {}).get("md5") for e in json.loads(ls.stdout or "[]")}
        for x in report:
            if x["result"] != "recovered":
                continue
            k = x["repo_path"]
            if remote.get(x["drive_path"]) == lite[k]["original_md5"]:
                man[k].update({"md5": lite[k]["original_md5"], "bytes": lite[k]["original_bytes"],
                               "backed_up_at": datetime.now(IST).isoformat(timespec="seconds"),
                               "source": man[k].get("source", "") + " (original restored)"})
                ok += 1
            else:
                x["result"] = "uploaded but MD5 check failed"
        MB.save_manifest(man)
    out = ROOT / "archive" / "recovery_2026-12.json"
    out.write_text(json.dumps({"at": datetime.now(IST).isoformat(timespec="seconds"), "restored": ok,
                               "not_recovered": lost, "files": report}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    print(f"[recover] restored and verified: {ok} · not recovered: {len(lost)}")


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
