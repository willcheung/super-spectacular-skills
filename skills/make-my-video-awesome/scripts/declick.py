#!/usr/bin/env python3
"""Remove mic taps and clicks that sit in pauses, without touching speech.

A tick here is a short (2-8 ms) broadband burst at least 16 dB above the room tone, inside a real
pause (room tone under -50 dBFS), with no speech within ~70 ms on either side. Clicks that land on
top of words are left alone: every broadband or high-pass detector tried also flagged consonants
and sibilants, and FFmpeg's adeclick changed nothing audible on real taps.

  python3 scripts/declick.py scan PROJECT_DIR          list the ticks in assets/cut.mp4
  python3 scripts/declick.py fix  PROJECT_DIR          duck each to the room tone, remux assets/cut.mp4
                                                        (keeps the original as assets/cut.preclick.mp4)

Run it after every cut.py, which rewrites cut.mp4 (delete cut.preclick.mp4 first, or it remuxes the
old picture). A rescan should report 0; spot-check a few ticks with a spectrogram before trusting a
new recording setup: a real tap is a thin full-height line in silence.
"""
import shutil, subprocess, sys, wave
from pathlib import Path
import numpy as np

SR = 48000
W = int(SR * 0.002)


def read(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32).reshape(-1, 2) / 32768


def ticks(x):
    m = x.mean(1); n = len(m) // W
    db = 20 * np.log10(np.sqrt((m[:n * W].reshape(n, W) ** 2).mean(1) + 1e-12))
    out = []
    for i in range(40, n - 40):
        if db[i] < -48 or db[i] != db[i - 2:i + 3].max():
            continue
        left, right = db[i - 40:i - 4], db[i + 5:i + 40]
        floor = np.median(np.r_[left, right])
        if floor > -50 or left.max() > floor + 10 or right.max() > floor + 10:
            continue
        if db[i] - floor >= 16 and np.sum(db[i - 4:i + 5] > floor + 12) <= 4:
            out.append((i * W / SR, float(db[i] - floor), float(floor)))
    return out


def fix(project):
    a = Path(project) / "assets"; src, keep = a / "cut.mp4", a / "cut.preclick.mp4"
    x = read(src); found = ticks(x); g = np.ones(len(x), np.float32); r = int(0.003 * SR)
    for t, rise, _ in found:
        s, e = int((t - 0.008) * SR), int((t + 0.014) * SR); att = 10 ** (-rise / 20)
        g[s:e] = np.minimum(g[s:e], att)
        g[s - r:s] = np.minimum(g[s - r:s], np.linspace(1, att, r)); g[e:e + r] = np.minimum(g[e:e + r], np.linspace(att, 1, r))
    wav = a / "declicked.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x * g[:, None], -1, 1) * 32767).astype(np.int16).tobytes())
    if not keep.exists():
        shutil.copy(src, keep)
    tmp = a / "cut.tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(keep), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(src); wav.unlink()
    return found


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("scan", "fix"):
        sys.exit(__doc__)
    mode, project = sys.argv[1:]
    found = fix(project) if mode == "fix" else ticks(read(Path(project) / "assets" / "cut.mp4"))
    print(f"{len(found)} ticks{' removed' if mode == 'fix' else ''}")
    for t, rise, floor in found:
        print(f"  {t:8.3f}s  +{rise:.1f} dB over {floor:.1f} dBFS")
