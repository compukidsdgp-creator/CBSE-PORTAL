"""Voice clips for the Test Centre launch ad with AI4Bharat Indic Parler-TTS (Indian-accent English + Hindi).
Runs on GitHub Actions (HF_TOKEN). Writes <folder>/voice/<lang>/<beat>.opus (folder: first argument, default ads/test-centre) for every clip that is missing."""
import json, subprocess, sys
from pathlib import Path
import soundfile as sf
import torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
ROOT = Path(__file__).resolve().parent.parent
AD = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "ads/test-centre")
S = json.loads((AD / "script.json").read_text(encoding="utf-8"))
STYLE = {"rohit": "Rohit speaks with a clear, confident, energetic and expressive tone at a moderately fast pace, like an enthusiastic "
                  "presenter in an advertisement. The recording is very clear and close-sounding with no background noise.",
         "thoma": "Thoma speaks English with a natural Indian accent in a clear, confident, energetic and expressive tone at a moderately fast "
                  "pace, like an enthusiastic presenter in an advertisement. The recording is very clear and close-sounding with no background noise.",
         "mary": "Mary speaks English with a natural Indian accent in a clear, warm, energetic and expressive tone at a moderately fast "
                 "pace, like an enthusiastic presenter in an advertisement. The recording is very clear and close-sounding with no background noise."}
todo = []
for lang, voice in S["voices"].items():
    for b in S["beats"]:
        out = AD / "voice" / lang / f"{b['k']}.opus"
        if not out.exists():
            todo.append((out, b[lang], STYLE[voice]))
print(len(todo), "clip(s) to make")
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
        wav = out.with_suffix(".wav")
        sf.write(wav, a.cpu().numpy().squeeze(), model.config.sampling_rate)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-c:a", "libopus", "-b:a", "64k", str(out)], check=True)
        wav.unlink()
        print("[ok]", out, flush=True)
