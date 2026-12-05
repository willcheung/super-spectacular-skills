#!/usr/bin/env python3
"""Write a native vertical clip (1080x1920, no letterbox) from templates/vertical.html.

Usage: python3 build_vertical.py PROJECT_DIR

Reads PROJECT_DIR/assets/cut.mp4 (a 16:9 cut), transcript.json (the cut's words) and the
"vertical" object in PROJECT_DIR/clip.json. Times are seconds or word anchors (see anchors.py:
"@phrase", "@phrase|end", "@phrase+0.5", "end").
{
  "hook": "My kids think I'm obsessed with AI",  # on screen from frame 0 until hook_end
  "hook_end": "@probably right|end",
  "face_x": 0.52,                                # face centre (0-1) in the 16:9 source: the crop
  "cards": [                                      # native portrait cards over wide source cards
    {"id": "q1", "start": 0, "end": "@for example", "html": "<div class='inner'>...</div>"}
  ],                                              # split by default (card on top, face below); "full": true covers the frame
  "meme_pos": [230, 960],                        # smiley's right and top, px
  "aroll": {"src": "/abs/long-form/assets/cut/c6.mp4", "media_start": 13.40,  # optional: the clean A-roll
            "subject_x": 0.55, "y": 625, "scale": 1.25,   # piece (in sync with the cut's t=0) under split cards;
            "windows": [{"start": "@can edit", "end": "@second thing", "y": -370, "scale": 2.2}]},  # + full-frame windows
  "reveals": [["#q1-now", "@can't do this now", "up"]],   # up | pop | drop | dim | hot
  "overlays": [{"id": "fun", "start": "@can edit", "end": "@editing tool|end+0.6",
                "top": "Fun fact:", "bottom": "An AI edited this video."}],
  "camera": [["@tomorrow", 1.08, "50% 35%", 0.16]],   # [time, scale, origin, seconds]
  "hide": [["@fun", "@second thing"]],          # no captions (a card or overlay already says it)
  "key": ["agent", "tomorrow"], "meme": "@absolutely",
  "fixes": {"58": "vibe"},                       # transcript word index -> caption text
  "assets": ["/abs/path/headline.png"]           # copied into assets/ for the cards
}
"""
import html as H, json, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anchors import Anchors

SKILL = Path(__file__).resolve().parent.parent
proj = Path(sys.argv[1]).resolve()
spec = json.loads((proj / "clip.json").read_text())["vertical"]
w = json.loads((proj / "transcript.json").read_text())
w = w if isinstance(w, list) else w["words"]
fixes = {int(k): v for k, v in spec.get("fixes", {}).items()}
for i, x in enumerate(w):
    if i in fixes:
        x["text"] = fixes[i]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            str(proj / "assets" / "cut.mp4")], capture_output=True, text=True).stdout.strip())
A = Anchors(w, dur)
words = [[x["text"].strip(), round(x["start"], 2), round(x["end"], 2)] for x in w if x["text"].strip()]

for src in spec.get("assets", []):
    shutil.copy2(src, proj / "assets" / Path(src).name)

cards, splits = [], []
for i, c in enumerate(spec.get("cards", [])):
    a, b = A.t(c.get("start", 0)), A.t(c.get("end", "end"))
    split = not c.get("full")
    if split:
        if splits and abs(splits[-1][1] - a) < 0.02:
            splits[-1][1] = b
        else:
            splits.append([a, b])
    cards.append(f'<section id="{c["id"]}" class="clip card{" split" if split else ""}" data-start="{a:.2f}" data-duration="{b - a:.2f}" '
                 f'data-track-index="{2 + i % 2}">{c["html"]}</section>')
ovl_html, ovl_t = [], []
for i, o in enumerate(spec.get("overlays", [])):
    a, b = A.t(o["start"]), A.t(o["end"])
    ovl_html.append(f'<div id="{o["id"]}" class="ovl"><div class="shade"></div><div class="top">{H.escape(o.get("top", ""))}</div>'
                    f'<div class="bottom">{H.escape(o.get("bottom", ""))}</div></div>')
    ovl_t.append([f'#{o["id"]}', a, b])

ar = spec.get("aroll")
aroll_html = ""
if ar:
    # windows: every split card (default geometry) plus any extra full-frame windows, e.g. to hide burned-in text
    wins = [dict(start=a, end=b, y=ar.get("y", 625), scale=ar.get("scale", 1.25)) for a, b in splits]
    wins += [dict(start=A.t(x["start"]), end=A.t(x["end"]), y=x["y"], scale=x["scale"]) for x in ar.get("windows", [])]
    if wins:
        # trim the A-roll to this clip (silent) so the project stays small
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f'{ar["media_start"]:.3f}', "-t", f"{dur:.3f}", "-i", ar["src"],
                        "-an", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p",
                        str(proj / "assets" / "aroll.mp4")], check=True)
    vids = []
    for i, x in enumerate(wins):
        h = 1920 * x["scale"]; wd = h * 16 / 9   # scale 1 = the 16:9 source covering 1920 high
        left = min(0, max(1080 - wd, 540 - ar.get("subject_x", 0.5) * wd))
        vids.append(f'<video id="ar{i}" class="clip" src="assets/aroll.mp4" muted playsinline data-start="{x["start"]:.2f}" '
                    f'data-duration="{x["end"] - x["start"]:.2f}" data-media-start="{x["start"]:.2f}" data-track-index="1" '
                    f'style="left:{left:.0f}px;top:{x["y"]:.0f}px;width:{wd:.0f}px;height:{h:.0f}px"></video>')
    aroll_html = '<div id="aroll">' + "".join(vids) + "</div>" if vids else ""
rep = {
    "__TITLE__": H.escape(spec.get("hook", proj.name)), "__HOOK__": H.escape(spec.get("hook", "")),
    "__D__": f"{dur:.2f}", "__FACE_X__": f'{spec.get("face_x", 0.5) * 100:.0f}',
    "__CARDS__": "\n        ".join(cards), "__OVERLAYS__": "\n        ".join(ovl_html),
    "__WORDS__": json.dumps(words),
    "__CAMERA__": json.dumps([[A.t(t), s, o, d] for t, s, o, d in spec.get("camera", [])]),
    "__HIDE__": json.dumps([[A.t(a), A.t(b)] for a, b in spec.get("hide", [])]),
    "__KEY__": json.dumps(spec.get("key", ["__none__"])),
    "__MEME__": json.dumps([A.t(spec["meme"])] if spec.get("meme") is not None else None),
    "__HOOK_END__": str(A.t(spec["hook_end"]) if spec.get("hook") and spec.get("hook_end") is not None else 0),
    "__REVEALS__": json.dumps([[s, A.t(t), k] for s, t, k in spec.get("reveals", [])]),
    "__OVERLAY_TIMES__": json.dumps(ovl_t),
    "__SPLITS__": json.dumps(splits),
    "__AROLL__": aroll_html,
    "__FACE_DROP__": "0" if aroll_html else "640",
    "__MEME_RIGHT__": str(spec.get("meme_pos", [230, 960])[0]),
    "__MEME_TOP__": str(spec.get("meme_pos", [230, 960])[1]),
}
out = (SKILL / "templates" / "vertical.html").read_text()
for k, v in rep.items():
    out = out.replace(k, v)
(proj / "index.html").write_text(out)
print(f"{proj.name}: native 1080x1920, {dur:.2f}s, {len(cards)} cards, {len(ovl_t)} overlays, "
      f"{len(spec.get('camera', []))} camera moves")
