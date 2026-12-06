# Clip My Video

An [Agent Skill](https://agentskills.io) that turns one finished long-form video (a YouTube video, podcast, talk or livestream) into ranked, captioned clips and a clip pack you or a posting bot can publish from.

- transcribes the whole video once and ranks standalone moments, with source timestamps
- cuts the ones you pick into 9:16 or 16:9 clips with word-by-word captions, reusing [make-my-video-awesome](../make-my-video-awesome/)'s cut and caption engine
- runs [roast-my-short](../roast-my-short/) on each vertical clip before you watch it
- writes a clip pack: covers, titles and post copy in your voice

Nothing is posted. The clip pack is the hand-off.

## Requirements

- FFmpeg + ffprobe
- Python 3
- Node.js and the HyperFrames agent skills (`npx skills add heygen-com/hyperframes`)
- The make-my-video-awesome skill installed next to this one
- Optional: `yt-dlp`, only for your own uploads or recordings you have rights to

## Use it

```text
Use clip-my-video on ~/videos/my-talk/final.mp4. Show me the ranked moments, then cut my picks as vertical Shorts.
```

## Files

| Path | What it is |
|---|---|
| `SKILL.md` | The workflow the agent follows |
| `references/finding-moments.md` | How moments are found and ranked |
| `references/clip-pack.md` | What goes in the clip pack |
| `scripts/moments.py` | Transcribe the source and read the transcript |
| `scripts/build_clip.py`, `scripts/build_vertical.py` | Build horizontal and vertical clip projects |
| `templates/` | Clip composition templates |
