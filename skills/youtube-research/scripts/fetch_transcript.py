#!/usr/bin/env python3
"""
Fetch a YouTube video transcript and output it as structured JSON.

Usage:
    python fetch_transcript.py <url_or_video_id> [--timestamps] [--text-only] [--paragraphs 30] [--language en]

Output (JSON):
    {
        "video_id": "...", "title": "...", "channel": "...",
        "language": "en", "is_generated": false, "note": null,
        "segment_count": 61, "duration": "3:31",
        "full_text": "complete transcript as plain text",
        "timestamped_text": "0:00 first line\n0:05 second line\n...",   (with --timestamps)
        "segments": [{"text": "...", "start": 0.0, "duration": 2.5}, ...],
        "blocks": [{"text": "...", "start": 0.0, "duration": 31.2}, ...]   (with --paragraphs)
    }

--text-only --timestamps prints a header line (title | channel | id | duration | captions)
then one "m:ss text" line per segment, or per block with --paragraphs.

Errors go to stderr as JSON ({"video_id", "error_type", "error"}) with exit code 1.
If none of --language is available, it falls back to the default track and says so on stderr.

Install dependency:  python -m pip install "youtube-transcript-api>=1,<2"
"""

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request


def extract_video_id(url_or_id: str) -> str:
    """Extract the 11-character video ID from various YouTube URL formats."""
    url_or_id = url_or_id.strip()
    patterns = [
        r'(?:v=|youtu\.be/|shorts/|embed/|live/)([a-zA-Z0-9_-]{11})',
        r'^([a-zA-Z0-9_-]{11})$',
    ]
    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)
    return url_or_id


def format_timestamp(seconds: float) -> str:
    """Convert seconds to HH:MM:SS or MM:SS format."""
    total = int(seconds)
    h, remainder = divmod(total, 3600)
    m, s = divmod(remainder, 60)
    if h > 0:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def fetch_video_info(video_id: str) -> dict:
    """Title and channel from YouTube's public oEmbed endpoint. Never fatal: None on failure."""
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(
        f"https://www.youtube.com/watch?v={video_id}", safe="")
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.load(r)
        return {"title": d.get("title"), "channel": d.get("author_name")}
    except Exception:
        return {"title": None, "channel": None}


def merge_blocks(segments: list, seconds: float) -> list:
    """Join caption fragments into readable blocks of about `seconds`, keeping each block's start.

    A block closes once it reaches `seconds` and a segment ends a sentence (. ? !),
    or unconditionally at twice that length (auto-captions often lack punctuation).
    """
    blocks, cur = [], None
    for seg in segments:
        if cur is None:
            cur = {"text": seg["text"], "start": seg["start"], "end": seg["start"] + seg["duration"]}
        else:
            cur["text"] += " " + seg["text"]
            cur["end"] = seg["start"] + seg["duration"]
        length = cur["end"] - cur["start"]
        if (length >= seconds and seg["text"].rstrip().endswith((".", "?", "!"))) or length >= 2 * seconds:
            blocks.append(cur)
            cur = None
    if cur:
        blocks.append(cur)
    return [{"text": b["text"], "start": b["start"], "duration": round(b["end"] - b["start"], 2)} for b in blocks]


def fetch_transcript(video_id: str, languages: list = None):
    """Fetch transcript segments from YouTube.

    Returns a list of dicts with 'text', 'start', and 'duration' keys.
    Compatible with youtube-transcript-api v1.x.
    """
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        print("Error: youtube-transcript-api not installed. Run: python -m pip install \"youtube-transcript-api>=1,<2\"",
              file=sys.stderr)
        sys.exit(1)

    api = YouTubeTranscriptApi()
    note = None
    if languages:
        try:
            result = api.fetch(video_id, languages=languages)
        except Exception as e:
            if type(e).__name__ != "NoTranscriptFound":
                raise
            # Requested languages unavailable: retry without the preference,
            # taking the video's first track (manual captions before auto-generated).
            tracks = sorted(api.list(video_id), key=lambda t: t.is_generated)
            result = tracks[0].fetch()
            note = (f"None of {languages} available; fell back to "
                    f"'{result.language_code}' ({result.language}).")
    else:
        languages = ["en"]
        try:
            result = api.fetch(video_id)
        except Exception as e:
            if type(e).__name__ != "NoTranscriptFound":
                raise
            tracks = sorted(api.list(video_id), key=lambda t: t.is_generated)
            result = tracks[0].fetch()
            note = (f"No English track; used '{result.language_code}' ({result.language}).")

    # v1.x returns FetchedTranscriptSnippet objects; normalize to dicts.
    # Collapse line breaks inside a segment so every printed line keeps its timestamp.
    segments = [
        {"text": " ".join(seg.text.split()), "start": seg.start, "duration": seg.duration}
        for seg in result
    ]
    meta = {
        "language": result.language_code,
        "is_generated": result.is_generated,
        "note": note,
    }
    return segments, meta


def main():
    parser = argparse.ArgumentParser(description="Fetch YouTube transcript as JSON")
    parser.add_argument("url", help="YouTube URL or video ID")
    parser.add_argument("--language", "-l", default=None,
                        help="Comma-separated language codes (e.g. en,tr). Default: auto")
    parser.add_argument("--timestamps", "-t", action="store_true",
                        help="Include timestamped text in output")
    parser.add_argument("--text-only", action="store_true",
                        help="Output plain text instead of JSON")
    parser.add_argument("--paragraphs", "-p", type=float, default=0, metavar="SECONDS",
                        help="Join caption fragments into ~SECONDS-long blocks (30 reads well; 0 = raw segments)")
    args = parser.parse_args()

    video_id = extract_video_id(args.url)
    languages = [l.strip() for l in args.language.split(",")] if args.language else None

    try:
        segments, meta = fetch_transcript(video_id, languages)
    except Exception as e:
        # Report the library's actual error; never invent a transcript.
        print(json.dumps({"video_id": video_id, "error_type": type(e).__name__,
                          "error": str(e).strip()}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)

    segments = [seg for seg in segments if seg["text"]]
    if not segments:
        print(json.dumps({"video_id": video_id, "error_type": "EmptyTranscript",
                          "error": "Transcript fetched but contains no text."}), file=sys.stderr)
        sys.exit(1)
    if meta["note"]:
        print(f"Note: {meta['note']}", file=sys.stderr)

    info = fetch_video_info(video_id)
    duration = format_timestamp(segments[-1]["start"] + segments[-1]["duration"])
    full_text = " ".join(seg["text"] for seg in segments)
    lines = merge_blocks(segments, args.paragraphs) if args.paragraphs > 0 else segments
    timestamped = "\n".join(
        f"{format_timestamp(seg['start'])} {seg['text']}" for seg in lines
    )

    if args.text_only:
        if args.timestamps:
            captions = "auto-captions" if meta["is_generated"] else "captions"
            print(f"# {info['title'] or '(title unavailable)'} | {info['channel'] or '?'} | "
                  f"{video_id} | {duration} | {captions} ({meta['language']})")
            print(timestamped)
        else:
            print(full_text)
        return

    result = {
        "video_id": video_id,
        "title": info["title"],
        "channel": info["channel"],
        "language": meta["language"],
        "is_generated": meta["is_generated"],
        "note": meta["note"],
        "segment_count": len(segments),
        "duration": duration,
        "full_text": full_text,
    }
    if args.timestamps:
        result["timestamped_text"] = timestamped
    result["segments"] = segments
    if args.paragraphs > 0:
        result["blocks"] = lines

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
