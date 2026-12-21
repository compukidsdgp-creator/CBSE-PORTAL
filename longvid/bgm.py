#!/usr/bin/env python3
"""Original calm background music for CBSEMock long videos (generated, so fully owned — no Content ID risk).
A soft electric-piano-like pad on a slow I–vi–IV–V progression in C (the same key as the intro chord), gentle
arpeggio, warm low end. Exactly 4 bars × 4 chords that loop seamlessly → longvid/assets/bgm_loop.wav (+ .mp3)."""
import numpy as np
import soundfile as sf
from pathlib import Path

SR = 44100
BPM = 72
BEAT = 60 / BPM
BAR = 4 * BEAT
CHORDS = [  # C, Am, F, G (voicings around middle C) + bass
    ([60, 64, 67, 72], 48), ([57, 60, 64, 69], 45), ([53, 57, 60, 65], 41), ([55, 59, 62, 67], 43)]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def tone(f, dur, amp, attack=0.02, decay=2.5, bright=0.25):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(t / attack, 1) * np.exp(-t / decay)
    w = np.sin(2 * np.pi * f * t) + bright * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.6) + 0.08 * np.sin(6 * np.pi * f * t) * np.exp(-t / 0.3)
    return amp * env * w


def pad(f, dur, amp):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(t / 1.2, 1) * np.minimum((dur - t) / 1.2, 1)
    det = sum(np.sin(2 * np.pi * f * (1 + d) * t) for d in (-0.003, 0, 0.003)) / 3
    return amp * env * det


def build(loops=4):
    total = BAR * len(CHORDS) * loops
    out = np.zeros(int((total + 4) * SR), np.float32)
    rng = np.random.default_rng(3)
    for L in range(loops):
        for ci, (notes, bass) in enumerate(CHORDS):
            t0 = (L * len(CHORDS) + ci) * BAR
            i0 = int(t0 * SR)
            for n in notes[:3]:
                p = pad(hz(n), BAR + 1.0, 0.05)
                out[i0:i0 + len(p)] += p
            b = tone(hz(bass), BAR, 0.16, attack=0.05, decay=3.0, bright=0.1)
            out[i0:i0 + len(b)] += b
            arp = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[2], notes[3]]
            for k, n in enumerate(arp):
                ti = max(0, int((t0 + k * BEAT / 2 + rng.uniform(-0.008, 0.008)) * SR))
                x = tone(hz(n + 12), 2.5, 0.05 * (0.85 + 0.3 * rng.random()), decay=1.4)
                out[ti:ti + len(x)] += x
    # simple room: a few decaying echoes
    wet = np.zeros_like(out)
    for d, g in [(0.083, .35), (0.127, .28), (0.211, .22), (0.317, .16), (0.453, .1)]:
        k = int(d * SR)
        wet[k:] += g * out[:-k]
    out = out + 0.5 * wet
    # soft low-pass for warmth
    k = np.exp(-np.linspace(-2.5, 2.5, 21) ** 2)
    out = np.convolve(out, k / k.sum(), mode="same")
    n = int(total * SR)
    tail = out[n:n + int(3 * SR)]
    out = out[:n].copy()
    out[:len(tail)] += tail                      # fold the tail onto the start → seamless loop
    return (out / np.abs(out).max() * 0.8).astype(np.float32)


if __name__ == "__main__":
    a = build()
    p = Path(__file__).resolve().parent / "assets" / "bgm_loop.wav"
    sf.write(p, a, SR)
    print(p, round(len(a) / SR, 1), "s")
