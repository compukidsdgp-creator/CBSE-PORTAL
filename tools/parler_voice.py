"""Make the Hindi narration clips for Mistake Bank reels with AI4Bharat Indic Parler-TTS (voice: Rohit).
Runs on GitHub Actions (needs the HF_TOKEN secret). Writes mistake_reels/voice/<reel-id>/<lang>/<beat>.wav, campaign_reels/voice/<id>/hi/b<i>.wav and formula-posts/why/voice_hi/<module>/<beat>.wav
    python3 tools/parler_voice.py            (every reel/beat whose clip is missing)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
import soundfile as sf
import torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
import generate_mistake_reel as G
ROOT = Path(__file__).resolve().parent.parent

STYLE = {"rohit": "Rohit speaks with a clear, confident and expressive tone at a moderately fast pace, like a teacher explaining "
                  "to students. The recording is very clear with no background noise."}
todo = []
for reel in G.load_specs():
    for lang, L in reel["lang"].items():
        if L.get("engine") != "parler":
            continue
        for key, text, _ in L["beats"]:
            out = G.VOICE_DIR / reel["id"] / lang / f"{key}.wav"
            if not out.exists() and not out.with_suffix(".opus").exists():
                todo.append((out, text, STYLE[L["voice"]]))
# 60-day campaign reels: Hindi block REEL["hi"] → campaign_reels/voice/<id>/hi/b<i>.wav
import generate_hack_reel as GH
for reel in GH.load_specs():
    for lang in GH.langs(reel):
        L = GH.view(reel, lang)
        if L.get("engine") != "parler":
            continue
        for i, b in enumerate(L["beats"]):
            out = GH.VOICE / reel["id"] / lang / f"b{i}.wav"
            if not out.exists() and not out.with_suffix(".opus").exists():
                todo.append((out, b["say"], STYLE[L["voice"]]))
# WHY? reels: Hindi block HINDI["beats"] → formula-posts/why/voice_hi/<module>/<beat>.wav
import importlib, os as _os, re as _re
for f in (sorted((ROOT / "why_reels").glob("[a-z]*.py")) if _os.environ.get("WHY_HINDI") else []):   # only in the WHY? Hindi workflow
    if not _re.search(r"^HINDI\s*=", f.read_text(encoding="utf-8"), _re.M):
        continue
    try:
        m = importlib.import_module(f"why_reels.{f.stem}")
    except Exception as e:      # e.g. matplotlib missing in the Mistake Bank workflow — the WHY? Hindi workflow covers these
        print(f"[skip] why_reels.{f.stem}: {e}"); continue
    for key, (say, _cap) in m.HINDI["beats"].items():
        out = ROOT / "formula-posts" / "why" / "voice_hi" / f.stem / f"{key}.wav"
        if not out.exists() and not out.with_suffix(".opus").exists():
            todo.append((out, say, STYLE["rohit"]))
# PYQ reels: pyq_src/specs/<id>.json lang.hi.beats → pyq_src/voice/<id>/hi/<beat>.wav (only in the PYQ workflow; not committed)
import json as _json
if _os.environ.get("PYQ_HINDI"):
    todo = []          # the PYQ workflow makes only PYQ clips
for f in (sorted((ROOT / "pyq_src" / "specs").glob("*.json")) if _os.environ.get("PYQ_HINDI") else []):
    _s = _json.loads(f.read_text(encoding="utf-8"))
    if _os.environ.get("PYQ_ONLY") and _s["id"] not in _os.environ["PYQ_ONLY"].split(","):
        continue
    for b in _s.get("lang", {}).get("hi", {}).get("beats", []):
        out = ROOT / "pyq_src" / "voice" / _s["id"] / "hi" / f"{b['k']}.wav"
        if not out.exists():
            todo.append((out, b["say"], STYLE["rohit"]))
print(f"{len(todo)} clip(s) to make")
if todo:
    mid = "ai4bharat/indic-parler-tts"
    model = ParlerTTSForConditionalGeneration.from_pretrained(mid)
    tok = AutoTokenizer.from_pretrained(mid)
    dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    for out, text, desc in todo:
        torch.manual_seed(7)
        d, p = dtok(desc, return_tensors="pt"), tok(text, return_tensors="pt")
        with torch.no_grad():
            a = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                               prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        out.parent.mkdir(parents=True, exist_ok=True)
        sf.write(out, a.cpu().numpy().squeeze(), model.config.sampling_rate)
        print("[ok]", out)
