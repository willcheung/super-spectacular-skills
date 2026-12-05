#!/usr/bin/env python3
"""Transcribe one long video and print it as readable, timestamped paragraphs.

Usage:
  python3 moments.py transcribe SOURCE.mp4 WORK_DIR      # -> WORK_DIR/transcript.json
  python3 moments.py read TRANSCRIPT.json [--gap 0.8]     # paragraphs split at pauses >= gap
  python3 moments.py span TRANSCRIPT.json FROM TO         # word timings inside a span (mm:ss or s)
  python3 moments.py peaks SOURCE.mp4 TRANSCRIPT.json [N]  # N loudest stretches + what was said there

`read` is for choosing moments: each paragraph starts with [mm:ss] and long
pauses are marked, so a 40-minute video reads in one pass. `span` is for
trimming: it prints every word with its start-end time between FROM and TO.
Uses `npx hyperframes transcribe` (Parakeet when installed: tighter word times).
"""
import json, subprocess, sys
from pathlib import Path


def ts(s):
    s = float(s)
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}" if s >= 3600 else f"{int(s // 60)}:{s % 60:05.2f}"


def secs(v):
    parts = [float(p) for p in str(v).split(":")]
    out = 0.0
    for p in parts:
        out = out * 60 + p
    return out


def words(path):
    w = json.loads(Path(path).read_text())
    return w if isinstance(w, list) else w.get("words", [])


def transcribe(src, work):
    work.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["npx", "hyperframes", "transcribe", str(src), "-d", str(work)],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"transcribe failed:\n{r.stderr[-2000:] or r.stdout[-2000:]}")
    t = work / "transcript.json"
    if not t.exists():
        sys.exit(f"no transcript.json written in {work}")
    w = words(t)
    print(f"{t}: {len(w)} words, {ts(w[-1]['end']) if w else '0:00'} long")


def read(path, gap=0.8):
    w = words(path)
    paras, cur = [], []
    for i, x in enumerate(w):
        cur.append(x)
        nxt = w[i + 1]["start"] if i + 1 < len(w) else None
        pause = (nxt - x["end"]) if nxt is not None else 0
        ends_sentence = x["text"].strip().endswith((".", "?", "!"))
        # A tightly cut video has few long pauses, so also break at a sentence end
        # once the paragraph runs long (~20-30 s of speech).
        if nxt is None or pause >= gap or (ends_sentence and (len(cur) > 60 or (pause >= gap / 2 and len(cur) > 25))):
            paras.append((cur, pause))
            cur = []
    for p, pause in paras:
        text = " ".join(x["text"].strip() for x in p)
        mark = f"   ‖ {pause:.1f}s pause" if pause >= 2 * gap else ""
        print(f"[{ts(p[0]['start'])}–{ts(p[-1]['end'])}] {text}{mark}\n")


def span(path, a, b):
    a, b = secs(a), secs(b)
    for x in words(path):
        if a <= x["start"] <= b:
            print(f"{ts(x['start'])}-{ts(x['end'])}  {x['text'].strip()}")


def peaks(src, transcript, top=15, win=1.0):
    """Loudest stretches of speech relative to the video's own median: emphasis,
    laughs, raised voice. The transcript flattens these; the audio doesn't."""
    import array, statistics
    sr = 16000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", str(sr),
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = array.array("h", raw)
    n = int(sr * win)
    rms = []
    for i in range(0, len(a) - n, n):
        seg = a[i:i + n]
        rms.append((sum(x * x for x in seg[::4]) / (n / 4)) ** 0.5)
    med = statistics.median([r for r in rms if r > 0]) or 1
    w = words(transcript)
    ranked = sorted(range(len(rms)), key=lambda i: rms[i], reverse=True)
    picked = []
    for i in ranked:
        if any(abs(i - j) < 8 for j in picked):
            continue
        picked.append(i)
        if len(picked) == top:
            break
    for i in sorted(picked):
        t = i * win
        said = " ".join(x["text"].strip() for x in w if t - 2 <= x["start"] <= t + win + 2)
        print(f"[{ts(t)}] {rms[i] / med:4.1f}x median  {said}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "peaks":
        peaks(Path(args[1]), args[2], int(args[3]) if len(args) > 3 else 15)
        sys.exit()
    if len(args) >= 3 and args[0] == "transcribe":
        transcribe(Path(args[1]).resolve(), Path(args[2]).resolve())
    elif len(args) >= 2 and args[0] == "read":
        g = float(args[args.index("--gap") + 1]) if "--gap" in args else 0.8
        read(args[1], g)
    elif len(args) == 4 and args[0] == "span":
        span(args[1], args[2], args[3])
    else:
        sys.exit(__doc__)
