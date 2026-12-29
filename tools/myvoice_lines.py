"""Owner's own voice (AI4Bharat IndicF5) for the {"me": …} lines of a long-video spec. GitHub only.

    python3 tools/myvoice_lines.py <spec id>                  → out/<spec>/<clip key>.wav for every "me" line with no clip yet
    python3 tools/myvoice_lines.py <spec id> --force          → also re-make the closing ("outro") own-voice lines
    (<spec id> may be several ids separated by spaces or commas, or "all")
    python3 tools/myvoice_lines.py <spec id> --test ref2,ref4 → out/test/<spec>/<ref>-<n>.wav samples of the closing
                                                               lines (nothing in the repo changes)

Owner, 29 Dec 2026: the tip + "all the best" at the end did not sound right. A long line made in one go comes out
with odd pauses mid-sentence and a rushed ending, so every line is now made one phrase at a time (split at । ! ? :
and at commas in long sentences), each phrase trimmed of its silence, then joined with natural pauses (0.22 s after
a comma, 0.42 s after a sentence) and levelled to the Rohit narration's loudness.

The reference recordings are decrypted by the workflow and never saved; only the finished narration lines (which are
published in the video anyway) are kept."""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "longvid"))
import clips as C

SR = 24000
REF = "ref2"                                       # owner's pick, 21 Dec 2026 ("set 2 sounds better")
MAX_CHARS = 70                                     # a phrase longer than this is split at its commas


def phrases(text):
    """[(phrase, pause after it in seconds)] — one sentence or comma phrase per generation."""
    out = []
    for sent in re.findall(r"[^।!?:]+[।!?:]?", text.strip()):
        sent = sent.strip()
        if not sent:
            continue
        parts = [sent]
        if len(sent) > MAX_CHARS and "," in sent:
            parts = [p.strip() + ("," if i < sent.count(",") else "") for i, p in enumerate(sent.split(","))]
            parts = [p for p in parts if p.strip(", ")]
        for i, p in enumerate(parts):
            out.append((p, 0.22 if i < len(parts) - 1 else 0.42))
    merged = []                                    # a 2–3 word phrase alone comes out unstable: join it to the next
    for p, gap in out:
        if merged and len(merged[-1][0]) < 18:
            merged[-1] = (merged[-1][0] + " " + p, gap)
        else:
            merged.append((p, gap))
    if merged:
        merged[-1] = (merged[-1][0], 0.0)
    return merged


def trim(a, thr=0.012, pad=0.05):
    """Cut leading / trailing silence; shorten any silence inside the phrase to at most 0.3 s."""
    win = int(0.02 * SR)
    if len(a) < win * 3:
        return a
    env = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, mode="same"))
    loud = np.where(env > thr)[0]
    if not len(loud):
        return a
    a = a[max(0, loud[0] - int(pad * SR)):min(len(a), loud[-1] + int(pad * SR))]
    env = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, mode="same"))
    quiet, keep, run = env <= thr, np.ones(len(a), bool), 0
    for i, q in enumerate(quiet):
        run = run + 1 if q else 0
        if run > int(0.3 * SR):
            keep[i] = False
    return a[keep]


def level(a, target_rms=0.088):
    """Same loudness as the Rohit narration (about −21 LUFS), no clipping."""
    rms = float(np.sqrt(np.mean(a ** 2))) or 1.0
    a = a * (target_rms / rms)
    peak = float(np.max(np.abs(a))) or 1.0
    return a * (0.89 / peak) if peak > 0.89 else a


def synth(model, text, ref, ref_text):
    pieces = []
    for p, gap in phrases(text):
        a = np.asarray(model(p, ref_audio_path=str(ROOT / "ref" / f"{ref}.wav"), ref_text=ref_text))
        if a.dtype == np.int16:
            a = a.astype(np.float32) / 32768.0
        pieces += [trim(a.astype(np.float32)), np.zeros(int(gap * SR), np.float32)]
    out = np.concatenate(pieces) if pieces else np.zeros(1, np.float32)
    fade = int(0.03 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    return level(out)


def main():
    a = sys.argv[1:]
    cfg = json.loads((ROOT / "longvid" / "myvoice" / "test.json").read_text(encoding="utf-8"))
    sids = [p.stem for p in sorted((ROOT / "longvid" / "specs").glob("*.json"))] if a[0] == "all" else a[0].replace(",", " ").split()
    from transformers import AutoModel
    model = None
    for sid in sids:
        spec = json.loads((ROOT / "longvid" / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
        if spec.get("channel") == "tech":
            continue
        me = [(sc, k, t) for sc, _, v, t, k in C.items(spec) if v == "me"]
        if "--test" in a:
            refs = a[a.index("--test") + 1].split(",")
            lines = list(dict.fromkeys([t for sc, k, t in me if sc == "outro"] + ["मेहनत करते रहिए, ऑल द बेस्ट!"]))
            model = model or AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, low_cpu_mem_usage=False)
            out = ROOT / "out" / "test" / sid
            out.mkdir(parents=True, exist_ok=True)
            for ref in refs:
                for n, t in enumerate(lines, 1):
                    w = synth(model, t, ref, cfg["refs"][ref])
                    sf.write(out / f"{ref}-{n}.wav", w, SR)
                    print("[test]", sid, ref, n, round(len(w) / SR, 1), "s", flush=True)
            continue
        have = {f.stem for f in (ROOT / "longvid" / "voice" / sid).glob("*.*")}
        # --force re-makes the closing lines only (owner, 29 Dec 2026: the greeting already sounds right)
        todo = list(dict.fromkeys((k, t) for sc, k, t in me if k not in have or ("--force" in a and sc == "outro")))
        print(f"[myvoice] {sid}: {len(todo)} line(s)", flush=True)
        if not todo:
            continue
        model = model or AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, low_cpu_mem_usage=False)
        out = ROOT / "out" / sid
        out.mkdir(parents=True, exist_ok=True)
        for k, text in todo:
            w = synth(model, text, REF, cfg["refs"][REF])
            sf.write(out / f"{k}.wav", w, SR)
            print("[ok]", sid, k, round(len(w) / SR, 1), "s", flush=True)
        if any(sc == "outro" for sc, _, _ in me):           # closing line made phrase by phrase (owner, 29 Dec 2026)
            mark = ROOT / "longvid" / "voice" / sid / "ending-v2.txt"
            mark.parent.mkdir(parents=True, exist_ok=True)
            mark.write_text("closing own-voice line made phrase by phrase, recording set 2\n", encoding="utf-8")


if __name__ == "__main__":
    main()
