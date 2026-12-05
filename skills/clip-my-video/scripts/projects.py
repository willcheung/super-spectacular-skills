#!/usr/bin/env python3
"""Scaffold one HyperFrames project per clip and shape, each with an edit.json for
make-my-video-awesome's cut.py.

Usage: python3 projects.py clips.json [--dry-run]

clips.json (paths relative to the file; # comments are illustration only):
{
  "source": "../long/assets/cut.mp4",     # the long-form file to clip from
  "out_root": "../clips",                 # one project folder per clip+shape is made here
  "handle": "@yourhandle",                # optional, for the end card
  "warmth": "none",                       # source is usually graded already
  "voice": "none",
  "pauses": [9, 9],                       # optional; [9, 9] keeps an already-cut source's timing
                                          # (no extra jump cuts inside its animations)
  "clips": [
    {
      "id": "c1-deleted-app",             # short slug; folder = <id>-vertical / <id>-horizontal
      "shapes": ["vertical", "horizontal"],
      "vertical_layout": "native",        # "native" (default): full-bleed face crop, cards rebuilt for 9:16
                                          # (build_vertical.py); "letterbox": 16:9 strip in a 9:16 frame;
                                          # "crop": cut.py crops to 9:16 around face_x
      "face_x": 0.42,                     # optional: face centre (0-1) for the 9:16 crop
      "segments": [                       # [label, start, end] on the source, viewing order;
        ["hook", "12:30.2", "12:34.9"],   # times as seconds or mm:ss(.ss)
        ["body", "12:04.1", "12:29.8"]
      ]
    }
  ]
}

For each clip and shape: runs `npx hyperframes init` into a new folder (skipped if
the folder exists) and writes edit.json pointing cut.py at the source. Then follow
make-my-video-awesome step 4 onward inside each folder.
"""
import json, subprocess, sys
from pathlib import Path

SHAPES = {"vertical": (1080, 1920), "horizontal": (1920, 1080)}


def secs(v):
    out = 0.0
    for p in str(v).split(":"):
        out = out * 60 + float(p)
    return round(out, 2)


def main(path, dry):
    path = Path(path).resolve()
    cfg = json.loads(path.read_text())
    base = path.parent
    src = (base / cfg["source"]).resolve()
    if not src.exists():
        sys.exit(f"source not found: {src}")
    root = (base / cfg.get("out_root", "clips")).resolve()
    for c in cfg["clips"]:
        segs = [[lab, src.stem, secs(a), secs(b)] for lab, a, b in c["segments"]]
        for lab, _, a, b in segs:
            if b <= a:
                sys.exit(f"{c['id']}/{lab}: end {b} is not after start {a}")
        total = sum(b - a for _, _, a, b in segs)
        for shape in c.get("shapes", ["vertical"]):
            # "native" (default for 9:16 from a 16:9 source: full-bleed face crop + cards rebuilt for portrait)
            # and "letterbox" both keep a 16:9 cut; the composition does the framing. "crop" crops in cut.py.
            layout = c.get("vertical_layout", "native") if shape == "vertical" else None
            letterbox = layout in ("letterbox", "native")
            w, h = SHAPES["horizontal" if letterbox else shape]
            proj = root / f"{c['id']}-{shape}"
            edit = {
                "raw_dir": str(src.parent), "out_dir": "assets",
                "width": w, "height": h, "fps": cfg.get("fps", 30),
                "warmth": cfg.get("warmth", "none"), "voice": cfg.get("voice", "none"),
                "segments": segs,
            }
            if letterbox:
                edit["layout"] = layout        # read by the composition, ignored by cut.py
            for k in ("pauses", "exact_start", "exact_end"):
                if k in c or k in cfg:
                    edit[k] = c.get(k, cfg.get(k))
            if cfg.get("handle"):
                edit["handle"] = cfg["handle"]
            if shape == "vertical" and not letterbox and c.get("face_x") is not None:
                edit["face_x"] = {lab: c["face_x"] for lab, *_ in segs}
            print(f"{proj.name}: {w}x{h}{' (16:9 cut for a 1080x1920 composition)' if letterbox else ''}, {len(segs)} segment(s), ~{total:.1f}s before pause trimming")
            if dry:
                continue
            if not proj.exists():
                r = subprocess.run(["npx", "hyperframes", "init", str(proj), "--non-interactive"],
                                   capture_output=True, text=True)
                if r.returncode:
                    sys.exit(f"init failed for {proj}:\n{r.stderr[-1500:] or r.stdout[-1500:]}")
            (proj / "edit.json").write_text(json.dumps(edit, indent=2) + "\n")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--dry-run"]
    if len(a) != 1:
        sys.exit(__doc__)
    main(a[0], "--dry-run" in sys.argv)
