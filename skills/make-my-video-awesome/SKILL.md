---
name: make-my-video-awesome
description: Edit raw talking-head takes into a Short or long-form video, or revise an existing talking-head edit. Handles take selection, cutting, iPhone HDR color, captions, screenshots, overlays, preview and verified render. Use clip-my-video for excerpts from finished long-form video.
---

# Make My Video Awesome

Turn raw talking-head clips into an edited video, the way a human editor would: find the story, cut the takes, then dress it. The user directs; you edit. They record and give notes; everything else is yours.

The pipeline has two layers, and keeping them separate is what makes revisions cheap:

1. **The cut** (`scripts/cut.py`, FFmpeg): which takes, in what order, with dead air removed and color fixed. Output: `assets/cut.mp4` + `cuts.json`.
2. **The dress** (HyperFrames composition): zooms, captions, cards, takeovers, timed to a transcript *of the cut*. Output: the rendered MP4.

After a re-cut, re-sync (`scripts/sync_data.py`). Moving every overlay by one offset only works when the timing shift is uniform. Recheck changed lines and the next unchanged transition against the new cut.

Read these as you reach each stage, not all up front:

| When | Read |
|---|---|
| Before planning the edit | [references/style.md](references/style.md) — the visual and pacing rules |
| Deciding Short vs long-form | [references/formats.md](references/formats.md) |
| Footage is iPhone HDR, or color looks washed out/off | [references/color.md](references/color.md) |
| Before writing any brand element (handle, colors, end card) | [references/brand-profile.md](references/brand-profile.md) — only for its owner; ask other users for theirs |
| Every time, before building | [references/lessons.md](references/lessons.md) — general lessons from past edits; obey them. The owner's personal preferences live in brand-profile.md. |

Before writing composition HTML, load the `hyperframes` skill and follow its composition contract. This skill decides *what* goes on screen; HyperFrames decides *how* a composition must be built.

Read the existing project plan and viewer payoff before choosing takes. Current creator preferences and format-specific guidance take priority over historical defaults; retain the dated lessons and their exceptions. For topic selection, upload packaging or post-release analysis, use [video-director](../video-director/SKILL.md). This skill owns the actual edit and verification.

## Workflow

### 1. Inspect the footage

For each clip: duration, orientation (a `rotation=-90` side-data tag means a landscape-coded file is really portrait), and `color_transfer` (`arib-std-b67` = iPhone HDR/HLG). Look at a few frames per clip (`python3 scripts/verify.py --source --out WORK_DIR CLIP` writes a contact sheet into WORK_DIR, never into the footage folder) so you know who is on camera and where their face sits. Check free disk space (`df -h ~`): a render needs several GB of temp space, and HDR renders far more.

### 2. Transcribe each clip separately

Use Parakeet, not Whisper. Check with `npx hyperframes models list`; if Parakeet isn't installed, install it once (about 640 MB):

```bash
npx hyperframes models install parakeet
python3 scripts/transcribe.py clips RAW_DIR WORK_DIR/t
```

`transcribe.py` picks Parakeet automatically once it's installed. Whisper smears word times across pauses (one word can span several seconds of silence), which makes takes hard to cut cleanly. Both still mishear words now and then ("should yours" as "show"), so read the cut's transcript before the captions go out.

`hyperframes transcribe` writes `transcript.json` into whatever directory it runs in, so batch-transcribing into one folder silently keeps only the last clip. The script gives each clip its own folder and prints word timings.

### 3. Find the story and write the edit plan

Read every transcript before choosing anything. Raw talking-head footage has retakes, false starts, asides, and the same line said three ways. Pick:

- **Hook first.** The most tension-creating line goes at 0:00, even if it was recorded in the middle. The hook earns the next 3 seconds; the thesis earns the rest.
- **One take per beat.** When a line was recorded twice, keep the cleaner, more energetic one.
- **Cut asides that don't serve the arc** (a coffee run, a detail only the speaker cares about). Mention what you dropped so the user can veto.
- **Keep the speaker's words.** You choose and order; you never paraphrase or invent lines.
- **Obey spoken edit cues.** Creators who record one long take often direct the edit out loud: "cut that out", "let me do that again", "that one's good", "take two". Search the transcripts for them first. Cut the cue itself, drop what it rejects, prefer what it approves.
- **One edit, several lengths.** The edit plan is plain text, so a shorter cutdown (a 15–20 s version that keeps the hook, the one best beat and the payoff) or a landscape version is just another segment list. Offer one when a platform or an ad test would use it.

Scaffold the project first, into a new folder (`init` refuses a folder that already has files):

```bash
npx hyperframes init PROJECT_DIR --non-interactive
```

Then write `PROJECT_DIR/edit.json` (format in the `cut.py` docstring): `[label, clip, start, end]` per segment, in viewing order, plus `raw_dir` and, for the creator's own videos, `handle`. Everything after this reads and writes inside `PROJECT_DIR`.

### 4. Cut, then verify the cut by ear

```bash
python3 scripts/cut.py PROJECT_DIR/edit.json
python3 scripts/transcribe.py cut PROJECT_DIR
```

Read the cut's transcript start to finish. Look for stray fragments at segment seams ("and, but if…", a half "during"). Transcript word times can still drift (Whisper by 0.4–0.6 s or more; Parakeet less), so when a seam is dirty, find real silence with `python3 scripts/energy.py CLIP FROM TO` and move the boundary into it. Trust the energy bars over the transcript. Re-cut until the transcript reads clean.

Then remove mic taps in the pauses: `python3 scripts/declick.py fix PROJECT_DIR`. Run it again after every re-cut (cut.py rewrites `cut.mp4`; delete `cut.preclick.mp4` first). It only touches isolated ticks in silence, never speech.

After trimming a filler word ("so", "and", "uh") at a seam, transcribe just that stretch of the new cut (a few seconds, `npx hyperframes transcribe`) and read it. Quiet fillers are often missing from the clip transcript, and the edit's own label text maps source words, so it can show a word as cut when the audio still has it, or the reverse.

### 5. Plan the beats, then build the dress

Before designing graphics, list the moments where **real material** would beat a generated graphic (the creator's screenshots, screen recordings, dashboards, chat threads, posts they're reacting to, their blog post's images) and ask for them, or pull them from sources the creator points you to. Real footage of the thing reads as genuine; recreated UI reads as AI-generated, and short-form audiences notice. Generate a graphic only when nothing real exists or the point is conceptual (a thesis line, a counter, a meme beat). See style.md, "Real material first".

Also scan the transcript for claims about companies, people, or public numbers ("Meta laid off 600 people", "it's 100× cheaper"). For each one, find the original source, capture the page, and show it with the backing sentence highlighted (style.md, "Articles and news"). If you can't find a source, or the source says less than the line does, tell the creator before building; don't put it on screen as fact.

Plan overlays from the cut transcript's word times: each overlay lands on the word that motivates it (a "3 HOURS" timer starts on "three hours"; a stamp slams on "terrible"). See style.md for which beat gets which treatment and the layouts (camera, punch, card, split, takeover, meme).

For narrated walkthroughs, add source filename, source time range, version and visible action to each proof beat. Scan all relevant recordings, including later additions. If the speaker reads a request or names a result, find that exact screen. Start just before the action and stay through its consequence. When no source matches, use the speaker or flag the missing evidence. Keep comparison footage clearly identified.

**Show the beat plan and wait for a go.** One line per beat, in order: time, layout, what's on screen, and the words spoken there. For example:

```text
0:00–2.6   card      hook card "3 HOURS" over the face            "I gave the AI a three-hour job."
2.6–5.5    split     the agent's "done" message on top, me below  "It said it was done."
5.5–7.9    takeover  my bug report, scrolling, captions on        "Here's everything it broke."
```

Under it, list the real material you still need from the creator and the source link for each claim. A note here costs a line of text; the same note after the build costs a rebuild. Build once they say go (a reordered or dropped beat is a go with changes).

Then copy [templates/short-example.html](templates/short-example.html) to `PROJECT_DIR/index.html`: a complete, working Short (camera engine, caption engine, card/stamp/counter/takeover/meme components) with `__WORDS__`/`__CUTS__`/`__HANDLE__` placeholders. Its overlays are the worked example's content; they reference `assets/usage.png`, which isn't bundled, so swap in this video's proof or delete that section. Replace its overlay content with this video's beats; keep the engines. Then:

```bash
python3 scripts/sync_data.py PROJECT_DIR
```

### 6. Check, snapshot, preview

Run `npm run check` (fix every error; resolve contrast warnings), snapshot the moment each overlay lands (`npx hyperframes snapshot --at t1,t2,…`) and actually look at the contact sheet. Run the "In the frames" half of the final check (end of step 9) on those snapshots and fix what fails, so the creator's notes go to taste, not mistakes. Then open the Studio preview (`npx hyperframes preview --background`) for the user.

### 7. Independent roast

For Shorts, run the `roast-my-short` skill on `PROJECT_DIR` before the creator's first watch (or right after it, if they're already watching). It hands a fresh subagent only files (a frame every 1.5 s and the cut's word-timed transcript), so the reviewer judges the video instead of defending it. Don't brief it on what the edit is going for; that's the point.

- **Apply the no-brainer fixes yourself:** collisions (captions over cards, text over the face or platform UI), empty or unreadable cards, stray fragments, frozen or black frames.
- **Surface the judgment calls to the creator** (reorders, cutting their lines, dropping a gag, a different hook), each with your own recommendation.
- **Creator notes override the reviewer.** It never saw them. If the creator asked for a full-size article excerpt and the reviewer wants it smaller, keep it full-size and say so in one line.

### 8. Take notes, revise, learn

The user reviews and gives notes, often with timestamps. Apply them. For any note that reflects a *preference* rather than a one-off fix ("I don't use sound", "captions too big", "my handle is…"), add it to the skill (dated, one line, with a general why; per-video stats stay in the creator's private tracker, not this public skill): general lessons go in `references/lessons.md`; one creator's taste goes in their profile (the owner's is `references/brand-profile.md`). This feedback loop is the point of the skill: the same note should never be needed twice.

For timestamped revisions, locate the original words or action before ripple edits move the clock. Track what changes and what stays. A request for a cleaner background can still require a link, heading or previous list items. Give those overlays their own start and end cues. Scrub just before, during and after the replacement, then play through the next transition at normal speed.

### 9. Render and verify

```bash
mkdir -p "$PROJECT_DRIVE/tmp" && export TMPDIR="$PROJECT_DRIVE/tmp/" && df -h "$PROJECT_DRIVE"
npm run render -- --output renders/NAME.mp4
python3 scripts/verify.py renders/NAME.mp4
```

Long-form for YouTube: after the 1080p render passes verify, render again natively at 4K (`npm run render -- --resolution landscape-4k --output renders/NAME-4k.mp4`) and verify that file too. Upload the 4K file; keep the 1080p file as the master and the source of the share copy.

The renderer caches frames in the system temp folder (roughly 9 GB for 10 minutes of 1080p), so point `TMPDIR` at the drive that holds the project and check its free space first; a full system disk fails the render partway through.

Render only after the user approves the preview. Then check the verify output: bt709 tags (an HDR tag means players will wash it out), zero frozen spans on camera (still spans on boards, cards and full-screen screenshots are expected), sensible luma levels. Look at the contact sheet before saying it's done.

**Playback speed (Shorts).** If the creator's profile sets a speed for Shorts, apply it to the approved render before verifying. Speed up the whole render rather than the cut, so the captions, cards and moves stay in sync. `atempo` keeps the voice's pitch. Keep the 1× render next to it. Set `S` to the applicable profile value before running this example:

```bash
ffmpeg -i renders/NAME.mp4 -filter_complex "[0:v]setpts=PTS/$S[v];[0:a]atempo=$S[a]" -map "[v]" -map "[a]" -r 30 -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart renders/NAME-${S}x.mp4
```

An animated Short with a synthesized voiceover can take the speed in the voice instead: speed the voice file before timing the build, so nothing needs speeding afterwards. Don't apply it twice.

Long-form stays at 1×. Source timestamps in any hand-off are 1× times.

**Caption file for upload (long-form):** transcribe the final render, then group cues by sentence: keep a short sentence tail with its sentence, split long cues at commas, and keep each cue to two readable lines. Fix names and jargon against a list taken from the plan and on-screen text, and check every doubtful word against the audio.

Make a 720p copy for phones, chat and email (a few MB instead of tens) in `renders/share/`. For long-form, use `scale=-2:720`.

```bash
mkdir -p renders/share && ffmpeg -i renders/NAME.mp4 -vf scale=720:-2 -c:v libx264 -crf 26 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart renders/share/NAME.mp4
```

**Final check before handing over.** Answer each yes or no from the render's contact sheet and snapshots; fix any no first, and tell the creator about anything you couldn't check. Most of these are rules from style.md and lessons.md, gathered in one place because a miss on any of them costs views.

In the frames:
- The first 3 seconds make the claim with the sound off (hook card, captions, face or the strongest visual).
- Captions stay clear of the mouth and chin on every framing, and of cards and platform UI.
- No subtitled clip plays under our captions.
- Proof is readable for long enough to understand; motion or highlighting guides attention only where useful.
- Every line of on-screen text is whole and readable at phone size.

In the edit:
- The hook's promise is paid off with something concrete before the end.
- Every number and claim on screen comes from the footage, the creator's data, or a linked source.
- Logos come from official files.
- The creator approved the beat plan and every note since has been applied.
- Review the transcript for stray fragments. Listen across revised speech cuts and the last sentence in the exported file. If a word sounds clipped, compare the raw take and restore the missing consonant or breath. A transcript can supply a complete word from incomplete audio.
- Check requested fixes in the delivery file at their revised times. Verify persistent elements across scene changes and their exit. Match freeze warnings to planned holds and check any moving inset separately. Report full-file scans and sampled listening or viewing separately.

## Things that went wrong before (and why the scripts exist)

- **Washed-out color.** iPhone HDR footage labelled HDR got tone-mapped twice; then a hand grade overshot. `cut.py` now converts HLG with a LUT fitted to HyperFrames' own preview and labels output SDR. Details in color.md.
- **Stray words at seams.** Trusting Whisper's timestamps. Use `energy.py`.
- **Mic taps.** Broadband and high-pass click detectors flagged hundreds of consonants per chapter, and `adeclick` changed nothing. `declick.py` only takes ticks that sit alone in a pause.
- **Disk full mid-project.** The user freed space by deleting files, including a raw clip and `cut.mp4`. Before telling someone to free space, name what is safe to delete; if raw clips vanish, ask where the originals live (camera roll, external drive) instead of guessing.
- **Studio edits the HTML.** The preview stamps `data-hf-id` attributes onto elements. Any regex edit must tolerate extra attributes, and should assert it matched.
- **Face-tracked props drift.** People move their heads a lot while talking. Without face tracking, put meme gags on the full frame (top/bottom text, vignette, punch-in), not on the face.

## Honesty rules

- Prefer the real screenshot or recording over a recreation. If you must rebuild something for legibility, say so to the creator and keep the real one as the first choice.
- Don't fabricate posts, tweets, or quotes and present them as real. Illustrative reactions are fine only when obviously generic, and say so to the user. Prefer real screenshots the user provides or you capture.
- Numbers on screen must come from the footage or the user's data. If you derive one (like "~9× a normal day" measured from a chart's bar heights), say how.
- Report what you verified and what you didn't. If a render had warnings, mention them.
