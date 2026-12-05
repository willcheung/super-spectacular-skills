# The clip pack

One Markdown file per long-form video, named `<source-id-or-slug>-clips.md`. It is the hand-off: a person, a scheduling tool or a posting bot should be able to publish every clip from this file alone, without reading the conversation. Write it after the renders are verified, and update it when a clip changes.

## Rules

- **Absolute file paths** for every file. The reader may run elsewhere.
- **Exact spoken lines**, copied from the cut's transcript, so post copy and on-screen text can be checked against them.
- **Source timestamp** (start–end in the long-form) and the long-form's public link on every clip.
- **Status per clip:** `draft` (not yet approved) or `approved (YYYY-MM-DD)`. Only approved clips get posted. Approval comes from the creator, never from this file.
- **Post copy is a draft** in the creator's voice; the poster may tighten it but must not add claims the clip doesn't make.
- Nothing private: no account metrics, no employer details, no unblurred personal data.

## Template

```markdown
# Clips from <long-form title>

**Source:** <public URL> (<duration>)
**Made:** YYYY-MM-DD · **Clips:** N · **Do not post until the creator approves each clip.**

| # | Status | Shape | Length | Source time | Hook (on screen) |
|---|---|---|---|---|---|
| 1 | draft | 9:16 | 37 s | 12:04–12:41 | "I DELETED IT" |

---

## Clip 1: <short nickname>

- **Status:** draft
- **File 9:16:** /abs/path/renders/clip-1-vertical.mp4 (1080×1920, H.264 + AAC, captions burned in)
- **File 16:9:** /abs/path/renders/clip-1-horizontal.mp4 (or "none")
- **Cover:** /abs/path/renders/clip-1-cover.png
- **Share copy (720p):** /abs/path/renders/share/clip-1-vertical.mp4
- **Source:** <URL>&t=<seconds>s, 12:04–12:41
- **Spoken lines (exact):**
  > I deleted the app the AI built, and it was the right call. ...
- **Edits disclosed:** cold open moved from 12:30 to 0:00 / one skip at 12:15 (or "none")
- **Claims and sources:** "<claim>" → <link> (or "none")

**Titles (pick one):**
1. ...
2. ...

**Post copy:**
- **YouTube Shorts:** title, description with the full-video link, 2 to 3 hashtags, pinned comment
- **TikTok / Instagram Reels:** caption, "full video on YouTube" where links don't work, 2 to 3 hashtags
- **X / Threads:** body without a link, then a reply with the full-video link
- **LinkedIn:** short body, link in the first comment

**Best first platform:** <one line on why>
```

## Outbox and manifest (for posting bots)

When the project has an outbox (a folder where finished clips wait for whoever posts), copy only the verified final files there, one folder per source video, named `<ID>-c<NN>-<slug>-<shape>.<ext>`. Next to them write:

- `clip-pack.md` (above), for people.
- `manifest.json`, for bots: per clip `id`, `slug`, `status` (`draft` or `approved`), `approved_on`, `files` by shape (relative paths), `duration_s`, `source_range`, `hook`, `captions` (`burned-in` or `srt`), `best_first_platform`.
- The poster keeps its own log (`posted.md`: date, clip, platform, link) in the same folder. One writer per file: the agent never edits the poster's log, and the poster never edits the manifest.

Change a clip's status to `approved` only after the creator approves that clip, and update both files together.

## Handing off

When the project has a separate distribution owner (a person or a bot that writes launch packs and posts), the clip pack is their input: tell the creator it is ready and where it is, and let the owner write and schedule from it. When the creator asks the agent to post directly, confirm each clip, platform and caption with them first, and post only what they approve.
