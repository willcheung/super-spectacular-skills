#!/usr/bin/env python3
"""Assemble chosen takes from raw talking-head clips into one tight cut.

Usage: python3 cut.py edit.json

edit.json (paths relative to the file; the # comments are for illustration only, JSON has none):
{
  "raw_dir": "../raw",                 # folder with the source clips
  "out_dir": "assets",                 # writes cut.mp4 here
  "width": 1080, "height": 1920,       # 1080x1920 for Shorts, 1920x1080 for long-form
  "fps": 30,
  "warmth": "light",                   # none | light | medium (taste grade on top)
  "voice": "none",                     # none | clean (phone mic in an echoey room: cut rumble, hiss, echo tails)
  "pauses": [0.30, 0.14],              # optional [max, keep]: pauses longer than max shrink to keep.
                                       # Shorts default; long-form sounds natural at [0.65, 0.40]
  "handle": "@yourhandle",             # optional; sync_data.py puts it on the end card
  "clip_grade": {"IMG_8005": "curves=master='0/0 0.25/0.31 0.5/0.6 0.75/0.83 1/1'"},
                                       # optional per-clip FFmpeg filter, after the color chain:
                                       # e.g. lift a reshoot filmed in dimmer light to match
  "exact_start": ["hook"],             # optional, by segment label: keep this in-point as written. For a line that runs
                                       # into a word you're cutting ("And I started…"), find the dip and skip snapping.
  "face_x": {"hook": 0.56},            # optional, by segment label: the face's horizontal centre in the
                                       # source (0-1). A landscape clip in a portrait cut crops around it;
                                       # without it the crop is centred on the frame
  "segments": [                        # [label, clip, start_s, end_s] on the source clip
    ["hook", "IMG_7825", 14.66, 25.70]
  ]
}

Per segment: boundaries snap to the quietest nearby audio frame, and pauses longer
than MAX_GAP shrink to KEEP_GAP (jump cuts; set per video with "pauses"). iPhone HDR
(HLG) clips are converted to SDR with the bundled LUT; SDR clips pass through. Output is labelled BT.709.
Writes <out_dir>/cut.mp4 and cuts.json (segment times + every cut point).
"""
import array, json, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
LUT = SKILL / "assets" / "iphone_hlg_to_sdr.cube"
SR, HOP = 16000, 160              # 10ms analysis frames
MAX_GAP, KEEP_GAP = 0.30, 0.14    # default: pauses longer than MAX_GAP shrink to KEEP_GAP (Shorts pace)
MIN_PIECE = 0.25                  # shorter pieces flash on screen; merge them into a neighbour
SNAP = 0.15                       # search window (s) for snapping boundaries
WARMTH = {
    "none": "",
    "light": "colorbalance=rm=0.03:bm=-0.04:rh=0.01:bh=-0.015,eq=saturation=1.15:contrast=1.05",
    "medium": "colorbalance=rm=0.05:gm=-0.01:bm=-0.06:rh=0.02:bh=-0.03,eq=saturation=1.22:contrast=1.06",
}
SDR_TAGS = "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"


def ff_escape(path):
    """Quote a path for an FFmpeg filter option value."""
    return str(path).replace("\\", "\\\\").replace("'", "\\'").replace(":", "\\:")


def find_clip(raw, name):
    p = raw / name
    if p.exists():
        return p
    for ext in (".MOV", ".mov", ".MP4", ".mp4", ".m4v"):
        if (raw / f"{name}{ext}").exists():
            return raw / f"{name}{ext}"
    sys.exit(f"clip not found: {name} in {raw}")


def is_hlg(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=color_transfer", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout
    # csv output can carry a trailing comma from side data (e.g. iPhone rotation)
    return out.strip().split(",")[0] == "arib-std-b67"


# Speech cleanup before loudness. "clean" is for a phone mic in an untreated room:
# rumble cut, FFT denoise, a soft gate that trims echo tails between words, a mud
# cut and presence lift, gentle compression, de-essing. It reduces echo; it can't
# remove it the way an ML dereverb model can.
VOICE = {
    "none": "",
    "clean": ("highpass=f=90,afftdn=nr=14:nf=-40:tn=1,"
              "agate=threshold=0.02:ratio=3:attack=5:release=120:range=0.25,"
              "equalizer=f=300:t=q:w=1.2:g=-4,equalizer=f=3200:t=q:w=1.5:g=3,"
              "equalizer=f=7000:t=q:w=2:g=-2,"
              "acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=4,deesser,"),
}


def color_chain(path, w, h, warmth, face_x=None):
    # Fill the frame and crop, so a landscape source in a portrait cut isn't stretched.
    crop = f"crop={w}:{h}" if face_x is None else f"crop={w}:{h}:'min(iw-ow,max(0,iw*{face_x}-ow/2))':(ih-oh)/2"
    if is_hlg(path):
        base = (f"scale={w}:{h}:force_original_aspect_ratio=increase:in_color_matrix=bt2020:in_range=tv:out_range=pc,"
                f"{crop},format=gbrp,"
                f"lut3d=file='{ff_escape(LUT)}':interp=tetrahedral,"
                f"scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p,{SDR_TAGS}")
    else:
        base = f"scale={w}:{h}:force_original_aspect_ratio=increase,{crop},format=yuv420p,{SDR_TAGS}"
    return base + (f",{WARMTH[warmth]}" if WARMTH[warmth] else "")


def rms_frames(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1",
                          "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = array.array("h", pcm)
    return [(sum(x * x for x in a[i:i + HOP]) / HOP) ** 0.5 for i in range(0, len(a) - HOP, HOP)]


def snap(rms, t):
    lo, hi = max(0, int((t - SNAP) * 100)), min(len(rms) - 3, int((t + SNAP) * 100))
    best = min(range(lo, hi + 1), key=lambda i: (sum(rms[i:i + 3]), abs(i - t * 100)))
    return (best + 1) / 100


def keep_ranges(rms, start, end, max_gap=MAX_GAP, keep_gap=KEEP_GAP):
    s, e = int(start * 100), int(end * 100)
    seg = sorted(rms[s:e])
    thresh = max(seg[int(len(seg) * 0.9)] * 0.12, 60)
    ranges, cur, quiet = [], s, None
    for i in range(s, e):
        if rms[i] < thresh:
            quiet = i if quiet is None else quiet
        else:
            if quiet is not None and (i - quiet) / 100 > max_gap:
                pad = keep_gap / 2
                ranges.append((cur / 100, quiet / 100 + pad))
                cur = int((i / 100 - pad) * 100)
            quiet = None
    ranges.append((cur / 100, end))
    # Flash-length pieces (< MIN_PIECE) read as glitches. At a segment's edges they're
    # almost always a click or breath: drop them. In the middle, join one to its
    # neighbour only when the gap between them is short, so no dead air comes back;
    # otherwise keep it (it may be a real one-syllable word).
    short = lambda r: r[1] - r[0] < MIN_PIECE
    while len(ranges) > 1 and short(ranges[0]):
        ranges.pop(0)
    while len(ranges) > 1 and short(ranges[-1]):
        ranges.pop()
    merged = []
    for a, b in ranges:
        if merged and (short((a, b)) or short(merged[-1])) and a - merged[-1][1] <= max_gap:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return merged


def main(cfg_path, audio_only=False):
    cfg_path = Path(cfg_path).resolve()
    cfg = json.loads(cfg_path.read_text())
    base = cfg_path.parent
    raw = (base / cfg["raw_dir"]).resolve()
    out = (base / cfg.get("out_dir", "assets")).resolve()
    w, h, fps = cfg.get("width", 1080), cfg.get("height", 1920), cfg.get("fps", 30)
    warmth = cfg.get("warmth", "light")
    voice = VOICE[cfg.get("voice", "none")]
    max_gap, keep_gap = cfg.get("pauses", [MAX_GAP, KEEP_GAP])
    out.mkdir(parents=True, exist_ok=True)

    cache, pieces, timeline, t = {}, [], [], 0.0
    for label, clip, start, end in cfg["segments"]:
        path = find_clip(raw, clip)
        rms = cache.setdefault(path, rms_frames(path))
        exact = cfg.get("exact_start", [])
        exact_end = cfg.get("exact_end", [])   # keep an out-point as written when the next word runs straight on
        start, end = (start if label in exact else snap(rms, start)), (end if label in exact_end else snap(rms, end))
        rs = keep_ranges(rms, start, end, max_gap, keep_gap)
        dur = sum(b - a for a, b in rs)
        timeline.append({"label": label, "clip": clip, "src": [start, end],
                         "start": round(t, 3), "end": round(t + dur, 3)})
        t += dur
        fx = cfg.get("face_x", {}).get(label)
        pieces += [(path, a, b, fx) for a, b in rs]

    clips = sorted({p for p, _, _, _ in pieces})
    idx = {p: i for i, p in enumerate(clips)}
    grade = cfg.get("clip_grade", {})
    chains = {(p, fx): color_chain(p, w, h, warmth, fx) + (f",{grade[p.stem]}" if p.stem in grade else "")
              for p, _, _, fx in pieces}
    # Hum notches and the low cut run on each source before trimming, so the filters are settled at every splice
    # (filtering after the concat made each notch ring for ~100 ms at the head of every cut).
    # "dehum": [90, 180] notches a steady room hum (HVAC, fridge) that otherwise plays alone at the head of every jump cut.
    notch = "".join(f"bandreject=f={hz}:width_type=h:w=8," for hz in cfg.get("dehum", [])) + "highpass=f=80,"
    f = []
    for n, (p, a, b, fx) in enumerate(pieces):
        i, d = idx[p], b - a
        f.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,{chains[p, fx]},fps={fps},setsar=1[v{n}]")
        f.append(f"[{i}:a]{notch}atrim={a}:{b},asetpts=PTS-STARTPTS,"
                 f"afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012[a{n}]")
    inputs = []
    for p in clips:
        inputs += ["-i", str(p)]
    # Loudness: one static gain to -14 LUFS, then a peak limiter. Single-pass loudnorm is an AGC: it lifted the
    # quiet room tone at the head of every jump cut by ~30 dB, which played as a low hum/buzz before each cut.
    afs = [x for x in f if x.startswith("[") and ":a]" in x.split("]")[0] + "]"]
    acat = "".join(f"[a{n}]" for n in range(len(pieces))) + f"concat=n={len(pieces)}:v=0:a=1[ac]"
    pre = f"[ac]{voice}anull"
    def lufs(chain):
        err = subprocess.run(["ffmpeg", "-v", "info", "-nostats", *inputs, "-filter_complex",
                              ";".join(afs + [acat, chain + ",ebur128=framelog=quiet[am]"]), "-map", "[am]", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        li = [l for l in err.splitlines() if l.strip().startswith("I:")]
        return float(li[-1].split()[1]) if li else -14.0
    lim = "alimiter=limit=0.84:level=false"
    # Level each source clip on its own first, so a pickup from another session (or a TV clip) doesn't jump in volume.
    if cfg.get("match_sources", True) and len(clips) > 1:
        for c in clips:
            ns = [n for n, (pp, _, _, _) in enumerate(pieces) if pp == c]
            if sum(pieces[n][2] - pieces[n][1] for n in ns) < 1.5:
                continue
            sub = [afs[n] for n in ns] + ["".join(f"[a{n}]" for n in ns) + f"concat=n={len(ns)}:v=0:a=1,ebur128=framelog=quiet[am]"]
            err = subprocess.run(["ffmpeg", "-v", "info", "-nostats", *inputs, "-filter_complex", ";".join(sub), "-map", "[am]", "-f", "null", "-"],
                                 capture_output=True, text=True).stderr
            li = [l for l in err.splitlines() if l.strip().startswith("I:")]
            if li and float(li[-1].split()[1]) > -60:
                g = max(-12.0, min(12.0, -14.0 - float(li[-1].split()[1])))
                for n in ns:
                    afs[n] = afs[n].replace(f"[a{n}]", f",volume={g:.2f}dB[a{n}]")
                    f[f.index(next(x for x in f if x.endswith(f"[a{n}]") or x.endswith(f"dB[a{n}]")))] = afs[n]
    gain = -14.0 - lufs(pre)
    gain += -14.0 - lufs(f"{pre},volume={gain:.2f}dB,{lim}")   # second pass makes up what the limiter shaved off
    achain = f"{pre},volume={gain:.2f}dB,{lim},aresample=48000[ao]"
    if audio_only:
        tmp, a_out = out / "cut.tmp.mp4", out / "cut.audio.m4a"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(afs + [acat, achain]),
                        "-map", "[ao]", "-c:a", "aac", "-b:a", "192k", str(a_out)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "cut.mp4"), "-i", str(a_out), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", str(tmp)], check=True)
        tmp.replace(out / "cut.mp4"); a_out.unlink()
    else:
        f.append("".join(f"[v{n}][a{n}]" for n in range(len(pieces))) +
                 f"concat=n={len(pieces)}:v=1:a=1[vc][ac]")
        f.append(achain)
        cmd = ["ffmpeg", "-v", "error", "-y", *inputs]
        cmd += ["-filter_complex", ";".join(f), "-map", "[vc]", "-map", "[ao]",
                "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-g", str(fps), "-color_primaries", "bt709", "-color_trc", "bt709",
                "-colorspace", "bt709", "-color_range", "tv",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out / "cut.mp4")]
        subprocess.run(cmd, check=True)
    print(f"audio: static gain {gain:+.1f} dB to -14 LUFS, 80 Hz high-pass" + (f", hum notches {cfg['dehum']}" if cfg.get("dehum") else "") + ", limiter")

    cut_points, acc = [], 0.0
    for _, a, b, _ in pieces:
        cut_points.append(round(acc, 3))
        acc += b - a
    (base / "cuts.json").write_text(json.dumps({"segments": timeline, "cuts": cut_points}, indent=2))
    hdr = [p.name for p in clips if is_hlg(p)]
    print(f"{len(pieces)} pieces, {t:.1f}s total" + (f"  (HLG->SDR: {', '.join(hdr)})" if hdr else ""))
    for s in timeline:
        print(f"  {s['start']:7.2f}-{s['end']:7.2f}  {s['label']}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--audio-only"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], audio_only="--audio-only" in sys.argv)  # --audio-only: rebuild the sound on an existing cut.mp4
