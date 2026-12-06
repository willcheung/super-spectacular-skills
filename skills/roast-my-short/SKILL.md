---
name: roast-my-short
description: Independent review of a standalone Short (TikTok, Reels or YouTube Shorts), its render, or its pre-filming hook. Builds a frame/transcript packet for a fresh reviewer, identifies likely swipe points and exact cuts, and retains speculative scores and predictions for calibration. Use for roast my short, review this Short, would people swipe, or a Shorts hook check. Long-form and mixed-format reviews belong to video-director; review their standalone Shorts separately.
---

# Roast My Short

A second pair of eyes that has never seen the edit being made. The editor knows why every beat is there, so they forgive it; a viewer doesn't. This skill builds a review packet from files only, gives it to a fresh reviewer with no edit context, and gets back a blunt prediction of where people swipe.

Three modes, picked from the input:

**Format check first:** all three modes below are for a standalone Short. Route long-form and mixed-format plans to [video-director's long-form check](../video-director/SKILL.md#long-form-check); review their Shorts separately. Never score a long-form opening against Shorts 2-second/5-second benchmarks. Predicted percentages and scores are speculative editorial estimates, not validated forecasts or publishing gates; keep their existing history for calibration.

| Input | Mode | What the reviewer gets |
|---|---|---|
| HyperFrames project dir (has `index.html`) | **edit** | a frame every 1.5 s of the dressed composition + the cut's word-timed transcript |
| `.mp4` / `.mov` | **render** | a frame every 1.5 s extracted with FFmpeg + a fresh word-timed transcript |
| `.md` script or shoot sheet | **hook check** (before filming) | the script itself |

## 1. Build the packet

```bash
python3 scripts/prepare.py INPUT [--tracker PRIVATE_TRACKER.md] [--label v3]
```

It prints the packet folder and the path of `PROMPT.md`, the exact message for the reviewer. What it does:

- **edit:** HyperFrames snapshots and a word-timed transcript. For talking-head edits, it reads the existing cut transcript and checks that it is current. Re-run the editor's `transcribe.py cut DIR` after changing the cut.
- **animated edit:** Run `python3 scripts/prepare.py PROJECT_DIR --narration PATH_TO_FINAL_AUDIO` when the exact timeline narration starts at time zero and plays continuously at its original file timing. The packet uses a fresh transcript of that audio and accepts small frames from flat animation. Open the contact sheet and confirm the animation loaded and the audio timing matches the frames. If the timeline offsets, trims or mixes the narration, use the permitted preview MP4 in render mode.
- **render:** FFmpeg frames at the same interval plus contact sheets into `<name>-review/`, and a Parakeet/Whisper transcript via `npx hyperframes transcribe`.
- **hook check:** no frames; the prompt points at the script.

**Benchmarks are the creator's, never hardcoded.** With `--tracker`, the script copies only the tracker's `## Results log` section (minus the predictions table) into the prompt, so the reviewer sees the creator's real 2 s / 5 s / full-watch numbers without the rest of the tracker, whose idea and edit notes would leak the editor's intent. Without a tracker, the reviewer says it has no benchmark and predicts against general short-form norms. Find the tracker in the creator's own instructions (a project `AGENTS.md`/`CLAUDE.md`) or ask; never guess a path.

The prompt also points the reviewer at make-my-video-awesome's `references/lessons.md` and `references/brand-profile.md` (so it doesn't recommend something the creator has already ruled out, like music; the brand profile is the repo owner's, so for anyone else pass `--profile THEIR_PROFILE.md` or `--profile none`), at [references/reviewer-brief.md](references/reviewer-brief.md) (role and the fixed deliverable), and at [references/calibration.md](references/calibration.md) (its own past prediction errors).

## 2. Run the reviewer in a fresh subagent

Independence is the point. The reviewer must not share the session that made the edit.

- **Claude Code:** `Agent` tool, `general-purpose`, prompt = the contents of `PROMPT.md` verbatim, or just "Your full instructions are in PROMPT_PATH. Read it first and follow it exactly." Don't add a word about what the edit is going for, what changed since last version, or what you're worried about. If you want a second opinion on a specific worry, leave it out anyway; a good reviewer finds it, and if it doesn't, viewers might not either.
- **Other hosts, including Codex:** use an available fresh subagent with the same file-only packet. If none is available, use a fresh authorized session; if that cannot run, report that independent review was not performed. The editing session's own opinion is not an independent review.
- Don't resume or message an earlier reviewer for a new version. Each version gets a new reviewer, so it isn't anchored on its last score.

Save the reviewer's report verbatim to `PROJECT/reviews/YYYY-MM-DD-<label>.md` (render mode: next to the packet). Not inside `snapshots/review/`: the next snapshot run clears that folder.

## 3. Log the prediction

The report ends with a `PREDICTION:` line. Log it in the creator's private tracker:

```bash
python3 scripts/predictions.py log TRACKER --video "My hook title" --version v3 --report PROJECT/reviews/YYYY-MM-DD-v3.md
```

This adds a row to a `### Roast predictions` table inside the tracker's Results log (creating it the first time). Per-video numbers live there and nowhere else: never in this public skill. Hook checks log too (version `script`), so the pre-filming call can be scored later.

## 4. Act on it

Sort the report's changes into two piles:

- **No-brainers: just fix them.** Text colliding with captions, the face, or platform UI; empty, half-loaded, or unreadable cards; a stray fragment at a seam; a frame that's black or frozen. Re-snapshot the spot to confirm.
- **Judgment calls: take them to the creator** with your own recommendation (agree, disagree, or partly). Reorders, cutting the creator's lines, dropping a gag, changing length, a different hook. The creator decides.

**Creator notes override the reviewer.** If the creator already asked for something the reviewer pushes against (they wanted the article excerpt full-size; the reviewer wants it smaller), keep the creator's version and say so in one line. The reviewer never saw those notes, by design.

Don't chase the score. A re-review after fixes is worth it when the hook or the order changed, not for polish.

## 5. Calibrate after publishing

When the video's real 24 h stats are pulled (kept-at-2 s and 5 s from TikTok Studio or similar):

```bash
python3 scripts/predictions.py actual TRACKER --video "My hook" --actual 61/44
python3 scripts/predictions.py pending TRACKER   # rows still waiting for stats
```

`actual` fills the latest pre-publish row for that video and prints the miss in points. Then reread that review and ask why it missed: what did the reviewer overrate or underrate? Append one dated line to [references/calibration.md](references/calibration.md): the pattern, the direction, and a size band (within 5 pts / 5–15 / over 15). Generic only: no title, no view counts, no actual percentages, because this file is public and per-video stats stay private. A miss within 5 points on both numbers still gets a line ("on target for an opens-on-the-claim hook") so the reviewer learns what it's good at, not only what it's bad at.

## Scripts

| Script | Does |
|---|---|
| `scripts/prepare.py` | builds the review packet and `PROMPT.md` for any of the three modes |
| `scripts/predictions.py` | `log` / `actual` / `pending` against the predictions table in the creator's tracker |

Requires: Python 3 (standard library), FFmpeg, Node (`npx hyperframes`), and the make-my-video-awesome skill installed alongside (for `transcribe.py` and the lessons files).
