# YouTube Research

**Read public YouTube videos as evidence, not vibes.**

An agent skill for pulling a video's timestamped transcript, public stats and top comments, and the frames at the moments that matter, then reporting where the video fails or drags with timestamps. Built for creator research: competitor openings, outlier videos and "why did this work".

## What you get

- `SKILL.md`: the workflow your agent follows.
- `scripts/fetch_transcript.py`: transcript fetcher for watch, youtu.be, Shorts, embed and live URLs or bare IDs. JSON or plain text with a title/channel header, optional timestamps, ~30-second readable blocks (`-p 30`), honest errors.

## Setup

```sh
python3 -m venv ~/.venvs/youtube-transcript
~/.venvs/youtube-transcript/bin/pip install "youtube-transcript-api>=1,<2"
```

Optional: `yt-dlp` (kept current), `deno` and `ffmpeg` for stats, comments, thumbnails and frames.

## Try it

```sh
~/.venvs/youtube-transcript/bin/python skills/youtube-research/scripts/fetch_transcript.py "https://youtu.be/VIDEO_ID" --text-only --timestamps -p 30
```

Works with any agent that loads Agent Skills (Claude Code, Codex, Hermes and others): link or copy this folder into its skills directory.

## Limits

Only public videos with captions. YouTube may rate-limit caption requests after a few videos; the skill falls back to a browser's "Show transcript" panel. Auto-generated captions can misspell names and numbers.

## License

[MIT](../../LICENSE)
