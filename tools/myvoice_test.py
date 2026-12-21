"""Owner's own-voice test with AI4Bharat IndicF5 (MIT). GitHub only. Reads decrypted reference clips from ref/,
writes out/<ref>__<line>.wav. The workflow encrypts everything before it is committed (the repo is public)."""
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from transformers import AutoModel

ROOT = Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "longvid" / "myvoice" / "test.json").read_text(encoding="utf-8"))
model = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, low_cpu_mem_usage=False)
out = ROOT / "out"
out.mkdir(exist_ok=True)
for r in cfg["use_refs"]:
    for name, text in cfg["lines"].items():
        a = model(text, ref_audio_path=str(ROOT / "ref" / f"{r}.wav"), ref_text=cfg["refs"][r])
        a = np.asarray(a)
        if a.dtype == np.int16:
            a = a.astype(np.float32) / 32768.0
        sf.write(out / f"{r}__{name}.wav", a.astype(np.float32), 24000)
        print("[ok]", r, name, round(len(a) / 24000, 1), "s", flush=True)
