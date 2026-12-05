#!/usr/bin/env python3
"""Write a clip project's index.html from templates/clip.html.

Usage: python3 build_clip.py PROJECT_DIR

Reads PROJECT_DIR/edit.json ("layout": "letterbox" for a 16:9 cut in a 9:16 frame,
else the cut's own shape), PROJECT_DIR/transcript.json (the cut's words) and
PROJECT_DIR/clip.json. Every time is seconds or a word anchor (anchors.py: "@phrase",
"@phrase|end", "@phrase+0.5", "end"), so a re-trimmed cut keeps its moves on their words:
{
  "hook": "I still have to babysit AI",      # letterbox title; the creator's own words
  "chip": "Me vs. AI",                      # small label above the title / in the banner
  "banner": "I still have to babysit AI",   # horizontal only; omit for no banner
  "banner_end": 2.8,                         # banner leaves here
  "camera": [[0.96, 1.05, "50% 50%", 0.35], [14.72, 1.12, "30% 57%", 0.16], [16.6, 1.0, "50% 50%", 0.5]],
                                            # [time, scale, origin, seconds]; each on a word
  "hide": [[14.6, 16.4]],                   # no captions where the source already shows the words
  "key": ["babysit", "absolutely", "right"],# caption words in the accent colour
  "meme": 14.72,                            # optional upside-down face on a sarcastic line
  "fixes": {"5": "AI", "6": "though,"},     # transcript word index -> corrected caption text
  "titles": [[0, "Can an AI agent do this?"], [18.95, "Build for the agents"]],
                                            # optional letterbox headers by section (default: hook)
  "shots": [[0, "cover"], [1.43, "face", 0.52], [7.07, "card"]]
                                            # per source shot (ffmpeg scene detection): letterbox shows
                                            # cards as a 16:9 strip and faces in a tall frame; "cover"
                                            # hides the source behind the hook in both layouts
}
"""
import json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anchors import Anchors

SKILL = Path(__file__).resolve().parent.parent
proj = Path(sys.argv[1]).resolve()
edit = json.loads((proj / "edit.json").read_text())
clip = json.loads((proj / "clip.json").read_text())
w = json.loads((proj / "transcript.json").read_text())
w = w if isinstance(w, list) else w["words"]

fixes = {int(k): v for k, v in clip.get("fixes", {}).items()}
for i, x in enumerate(w):
    if i in fixes:
        print(f"fix word {i}: {x['text']!r} -> {fixes[i]!r}")
words = [[fixes.get(i, x["text"]).strip(), round(x["start"], 2), round(x["end"], 2)]
         for i, x in enumerate(w) if fixes.get(i, x["text"]).strip()]

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            str(proj / "assets" / "cut.mp4")], capture_output=True, text=True).stdout.strip())
A = Anchors([dict(x, text=fixes.get(i, x["text"])) for i, x in enumerate(w)], dur)
first = lambda rows: [[A.t(r[0]), *r[1:]] for r in rows]
clip["camera"] = first(clip.get("camera", []))
clip["hide"] = [[A.t(a), A.t(b)] for a, b in clip.get("hide", [])]
clip["shots"] = first(clip.get("shots", []))
if clip.get("titles"):
    clip["titles"] = first(clip["titles"])
if clip.get("meme") is not None:
    clip["meme"] = A.t(clip["meme"])
if "banner_end" in clip:
    clip["banner_end"] = A.t(clip["banner_end"])
letterbox = edit.get("layout") == "letterbox"
W, H = (1080, 1920) if letterbox else (edit.get("width", 1920), edit.get("height", 1080))
banner = clip.get("banner") if not letterbox else None

titles = clip.get("titles") or [[0, clip.get("hook", "")]]
titles_html = "\n        ".join(
    f'<div id="t{i}" class="headline"{"" if i == 0 else " style=\"opacity:0\""}>{t}</div>' for i, (_, t) in enumerate(titles))
html = (SKILL / "templates" / "clip.html").read_text()
rep = {
    "__W__": str(W), "__H__": str(H), "__D__": f"{dur:.2f}",
    "__LAYOUT__": "letterbox" if letterbox else "horizontal",
    "__TITLE__": clip.get("hook", proj.name),
    "__HOOK__": clip.get("hook", ""), "__CHIP__": clip.get("chip", ""), "__BANNER__": banner or "",
    "__HIDE_LB__": "" if letterbox else 'style="display:none"',
    "__HIDE_BANNER__": "" if banner else 'style="display:none"',
    "__WORDS__": json.dumps(words), "__CAMERA__": json.dumps(clip.get("camera", [])),
    "__HIDE__": json.dumps(clip.get("hide", [])), "__KEY__": json.dumps(clip.get("key", ["__none__"])),
    "__TITLES__": titles_html, "__TITLES_DATA__": json.dumps(titles),
    "__SHOTS__": json.dumps(clip.get("shots", [])),
    "__MEME__": json.dumps([clip["meme"]] if clip.get("meme") is not None else None),
    "__BANNER_JS__": (
        f'tl.to("#banner", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {clip.get("banner_end", 2.8) - 0.2:.2f});'
        if banner else "// no banner"),
}
for k, v in rep.items():
    html = html.replace(k, v)
(proj / "index.html").write_text(html)
print(f"{proj.name}: {'letterbox 1080x1920' if letterbox else f'{W}x{H}'}, {dur:.2f}s, {len(words)} words, "
      f"{len(clip.get('camera', []))} camera moves")
