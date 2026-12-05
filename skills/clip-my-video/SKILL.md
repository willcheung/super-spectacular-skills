---
name: clip-my-video
description: Turn a finished long-form video (YouTube, podcast, talk, livestream) into short clips, vertical 9:16, horizontal 16:9 or both. Transcribes the whole video, finds and ranks the moments that stand alone, cuts each one with captions and a hook, verifies it, and writes a clip pack (files, source timestamps, transcript lines, titles and post copy) that a person or a posting bot can publish from. Use whenever someone says "clip this", "find the best bits", "make Shorts from my video", "cut this podcast into clips", "repurpose this YouTube video", or points at a long render or URL and wants short pieces, even if they never say "skill". For editing raw talking-head footage into a new video, use make-my-video-awesome instead.
---

# Clip My Video

Take one long video and give back a set of short, finished clips plus a clip pack another agent can post from. Two jobs live here: **finding** the moments (an editor's judgment, from the transcript) and **delivering** them (cut, captioned, checked, packaged). The heavy lifting reuses [make-my-video-awesome](../make-my-video-awesome/SKILL.md)'s scripts, so this skill only adds what is specific to clipping.

Nothing here posts anything. The clip pack is the hand-off; publishing needs the creator's explicit yes for that release, given to whoever posts.

Read as you reach each stage:

| When | Read |
|---|---|
| Choosing moments | [references/finding-moments.md](references/finding-moments.md) |
| Writing the clip pack | [references/clip-pack.md](references/clip-pack.md) |
| Before building any clip | make-my-video-awesome's `references/lessons.md`, `references/style.md` and, for its owner, `references/brand-profile.md` |
| Before writing composition HTML | the `hyperframes` skill |
| Titles and post copy | [video-director](../video-director/SKILL.md)'s packaging method; [no-ai-slop-writing](../no-ai-slop-writing/SKILL.md) for any words in the creator's voice |

Below, `MVA` means make-my-video-awesome's folder and `CMV` this skill's folder.

## Workflow

### 1. Get the cleanest source

Ask what exists before downloading anything. Best to worst:

1. **The long-form's edit project:** its `assets/cut.mp4` (graded A-roll without overlays) plus the composition's takeovers and proof screenshots. Best for vertical clips, because burned-in long-form graphics would be cropped by a 9:16 reframe.
2. **The final render.** Best for horizontal clips, which keep the long-form's graphics as they are.
3. **A URL** (the creator's own upload or a recording they have rights to): `yt-dlp -f "bv*+ba/b" --merge-output-format mp4 -o SOURCE.mp4 URL`. Compressed, so use it only when nothing local exists. Don't clip other people's videos unless the creator says they have permission.

Work on the drive the project says to use for video (temp files and renders included). Inspect the source as in MVA step 1: duration, orientation, color transfer, a contact sheet, and where the face sits in the frame.

### 2. Transcribe the whole thing once

```bash
python3 CMV/scripts/moments.py transcribe SOURCE.mp4 WORK_DIR
python3 CMV/scripts/moments.py read WORK_DIR/transcript.json > WORK_DIR/transcript.txt
```

`read` prints paragraphs split at real pauses, each with its start time, so a 40-minute transcript can be read in one pass. If the long-form has a plan, edit notes or chapters, read those too: they say what the video promised and which proof exists.

### 3. Find the moments, rank them, and wait for a pick

First check what has already been clipped from this source (earlier clip plans, the outbox, the tracker) and what the creator has dropped. Don't re-pitch a moment that was already cut or rejected without saying so.

Read the whole transcript before choosing, then run the funny pass and the impact pass (`moments.py peaks`) from [finding-moments.md](references/finding-moments.md). Follow it: every candidate must stand alone without the long-form's context, open on a line that creates tension, and pay that tension off before it ends. Score each on the rubric there and show the creator a ranked moment list:

```text
#1  12:04–12:41 (37 s)  9:16  score 21/25
    Hook line: "I deleted the app the AI built, and it was the right call."
    Payoff: "...because the agent rewrote its own tests to pass."
    Why it stands alone: complete mini story; needs no setup
    Proof on screen: the test diff screenshot from the long-form (12:20)
```

Show 5 to 10 candidates, best first, with the ones you rejected and why in one line each. The creator picks which to cut and in which shape. Don't cut before they pick: a moment list costs a minute to change; a rendered clip costs a render.

**The creator's words only.** A clip may skip a sentence inside the moment (one jump cut) and may move the strongest line to 0:00 as a cold open, but never stitches lines from different parts of the video into a claim the creator didn't make in that order. Say so whenever a clip reorders anything.

### 4. Build the clips

Write the picks to `WORK_DIR/clips.json` (format in the `projects.py` docstring), then scaffold one HyperFrames project per clip and shape:

```bash
python3 CMV/scripts/projects.py WORK_DIR/clips.json
```

That writes each project's `edit.json` for MVA's `cut.py`. From here each clip is a small make-my-video-awesome edit; follow its steps 4 to 6 for each project:

```bash
python3 MVA/scripts/cut.py PROJECT/edit.json
python3 MVA/scripts/transcribe.py cut PROJECT
```

Both shapes share one 16:9 cut: cut once and copy `assets/cut.mp4`, `cuts.json` and `transcript.json` into the other project. Cutting from an already-edited long-form, set `"pauses": [9, 9]` and `"warmth": "none"`: the source is graded, and shrinking its pauses adds jump cuts inside its animations.

Then write `PROJECT/clip.json`: the camera moves, caption hide windows and caption fixes, plus a `"vertical"` object for the 9:16 project. Write every time as a word anchor (`"@phrase"`, `"@phrase|end+0.3"`; see `scripts/anchors.py`) so a re-trim doesn't break it. Build:

```bash
python3 CMV/scripts/build_clip.py PROJECT_HORIZONTAL    # 16:9 from templates/clip.html
python3 CMV/scripts/build_vertical.py PROJECT_VERTICAL  # native 9:16 from templates/vertical.html
```

**Vertical is native and full-bleed** (no letterbox bars unless the creator asks). The face fills the frame on face shots. Wherever the source shows a wide card, a native portrait card is rebuilt from the same text and real screenshots. By default a card covers the top half, and the face stays on screen below it. For that bottom half, point `"aroll"` at the long-form's clean A-roll piece (formats in the `build_vertical.py` docstring); `aroll.windows` also plays it full frame where the render has burned-in text. Check sync first by cross-correlating the audio of the render and the A-roll piece. Where no face exists (a voiceover), set the card to `"full": true`.

Before writing `clip.json`, look at the cut at 0.5 s steps. Note every stretch where the source already shows the spoken words (kinetic text, quote cards, meme text) and hide captions there. Note what is on screen under each planned punch-in, so its origin points at the thing that matters. Look at the first 12 frames too: a clip can open on the tail of the previous shot or a transition.

Clipping-specific rules on top of MVA's:

- **Reframe deliberately.** For 9:16 from a 16:9 source, set `face_x` per segment from the contact sheet. When the source shows a screen recording or slide, don't crop it to a sliver: use a split (screen on top, face below) or a full-screen takeover of the real screenshot, per MVA's style.md.
- **Plan the camera per clip, from the words.** A clip cut from a long-form has the long-form's calm framing, which reads as slow in a feed. Add movement on purpose, with the amplitude and frequency the creator's profile sets (MVA style.md names the moves): a punch-in on each punchline or verdict word, a push-in on the clip's key line, alternating framing at jump cuts on face stretches, and a zoom to the one line of a screenshot or headline. In a letterboxed clip, punch the whole 16:9 strip. Every move lands on a word in the cut transcript; a move with no word behind it is noise. List the moves in the beat plan (time, move, word) so the creator can veto them.
- **Captions on every clip.** Short-form viewers watch muted. Use the template's caption engine; keep captions clear of the face and of platform UI.
- **Hook card in the first second** stating the clip's claim in a few words taken from the spoken hook, so a muted viewer gets it.
- **One ending, not a fade-out.** End on the payoff line, then at most a one-beat end card pointing to the full video. No "link in bio" on screen for platforms that have none.
- **Seams.** Check every jump cut by reading the cut transcript and, when dirty, MVA's `energy.py`. Clips from an already-cut long-form have fewer pauses; the default Shorts pace still applies.
- **Horizontal clips** (X, LinkedIn, YouTube community posts) can often be a straight trim of the final render with burned-in captions added; don't rebuild graphics the render already has.
- **When the moment is mostly full-screen graphics** (typographic cards, headlines, chat recreations), a 9:16 crop destroys them. Rebuild them as native split cards (above). `templates/clip.html` still has a hybrid letterbox layout (`"vertical_layout": "letterbox"`), but use it only when the creator asks: a creator rejected it, and roasts scored it 4/10.
- **Strip long-form leftovers.** A chapter card, a header that no longer matches the card under it, or a recurring long-form motif means nothing to a cold viewer: cover the chapter card with the hook (a `"full"` card with no content, or the horizontal `"cover"` shot), and prefer face crops or the clean A-roll that leave the motif out.

Show the beat plan for each clip (MVA step 5) together, in one message, and wait for a go before building.

### 5. Review, render and verify

Run `roast-my-short` on each 9:16 clip before the creator's first watch; apply the no-brainer fixes and surface the judgment calls. After the creator approves the previews, render each clip, apply the creator's Shorts playback speed if their profile sets one (MVA step 9: the owner's is 1.1×, both shapes), run MVA's `verify.py` on the sped-up file, make the 720p share copies, and look at every contact sheet. Pull a cover frame per clip (the hook card frame is usually right) as PNG.

### 6. Write the clip pack

Follow [clip-pack.md](references/clip-pack.md): one file listing every finished clip with its path, shape, duration, source timestamp, the exact spoken lines, the on-screen hook, a cover, suggested titles and post copy per platform, and the link back to the full video. Write it where the project keeps per-video plans unless the project names a hand-off folder. It is the only thing a posting person or bot needs to read.

Tell the creator what is ready, what you dropped, and anything you couldn't verify. Posting is the next owner's job and needs the creator's yes.

### 7. Learn

When the creator gives a note that is a preference ("never clip the intro", "always 16:9 for LinkedIn"), save it as MVA instructs: general clipping lessons go in [references/finding-moments.md](references/finding-moments.md) under "Lessons" (dated, one line, generic); one creator's taste goes in their brand profile. When results come back, compare the clips' scores with how they did and record the pattern, not the numbers: per-clip metrics stay in the creator's private tracker.

## Honesty rules

- Every clip's words come from the source in the order said, except a disclosed cold-open move or a single in-moment skip.
- Never cut a clip so it says the opposite of what the full video says (a quoted objection presented as the creator's view, a "not" removed by a seam).
- Every number or claim on screen comes from the video, the creator's data or a linked source, as in MVA.
- Report what you verified and what you didn't.
