# Finding the moments

A long video's best clip is rarely its best minute. It is the stretch that works for someone who never saw the rest: they arrive mid-scroll, muted, with no idea who is talking.

## What makes a moment clippable

Look for these while reading the transcript:

- **A contrarian or surprising claim** stated plainly ("I stopped reading the code").
- **A mini story** with a turn: setup, something goes wrong or surprises, a result.
- **A concrete result or number** the creator can back up (time saved, what broke, before and after).
- **A how-to in one breath:** one tip, one step, one example, done in under a minute.
- **A strong reaction:** laughter, frustration, a line said with visible energy. The energy bars and the contact sheet help here; the transcript alone flattens it.
- **A question viewers ask**, answered directly.

## Two passes on purpose: funny, then impactful

The hook-and-payoff rubric below finds clips that work; these two passes find clips people share. Run both before scoring, and list what each found.

- **Funny pass (read).** Self-deprecating lines ("my kids think I'm obsessed with AI, and they're probably right"), sarcasm ("the dark ages… we all had to write by hand. What a great time."), absurd specifics ("that was the only domain I could find"), and an AI behaving badly ("you're absolutely right"). A funny line is often the best *opening* of a clip that otherwise starts flat: check whether one sits just before a candidate and start there instead.
- **Impact pass (listen).** `moments.py peaks SOURCE TRANSCRIPT` lists the loudest stretches against the video's own median, with what was said: raised voice, emphasis and laughs that a transcript flattens. Look for stakes the viewer feels ("it's coming for their full-time jobs"), a hard turn ("killed it overnight"), a surprising number, a confession. A peak is a lead to read, not proof: loud can also be a music sting or a card's sound effect.
- Mark each candidate **funny**, **impact** or **useful** in the moment list, so the creator can ask for more of one kind.

Skip: intros and housekeeping, sponsor reads, anything that depends on "as I said earlier" or "this", a joke that needs its setup from minutes before, lists cut off mid-way, and any line that misrepresents the full video when cut short.

## Score each candidate (1 to 5 each, 25 total)

| | 1 | 5 |
|---|---|---|
| **Hook** | First line needs context or is throat-clearing | First line creates tension or curiosity by itself, muted, in 2 s |
| **Stands alone** | Needs the long-form's setup | A stranger understands every line |
| **Payoff** | Trails off or ends on setup | Ends on a clear answer, result or punchline |
| **Proof** | Pure opinion, nothing to show | Real screen, number or artifact on screen or in the long-form to borrow |
| **Fit** | Off the creator's lanes or audience | Squarely in what this channel is for |

Scores rank the list; they are not predictions of views. Below 15, drop it unless the creator wants it.

## Length and shape

- **Default 20 to 60 s.** Let a complete story run to 90 s; cut a single tip to 15 to 25 s.
- **9:16** for Shorts, Reels and TikTok. **16:9** for X, LinkedIn and anywhere the long-form's screen recordings must stay readable. Both shapes from one moment are fine; they are two segment lists, not two edits.
- A moment that is mostly screen recording is often better 16:9, or 9:16 with the screen as a takeover.

## Trimming a moment

- Start on the hook line's first word, not the breath or the "so" before it. If the best line comes 10 s in, move it to 0:00 as a cold open and say so.
- One in-moment skip is fine (a tangent, a repeated phrase). More than one, and it is a new edit that the creator should hear before it is built.
- End on the payoff's last word plus a beat of reaction, never mid-thought.
- Check what follows the moment in the long-form: if the next line qualifies or reverses the claim, either include it or drop the moment.

## A spread, not ten of the same

From one long video, pick moments that differ: one story, one tip, one hot take, one result. Ten versions of the thesis compete with each other and with the long-form.

## Lessons

Dated, one line each, generic. Per-clip results stay in the creator's private tracker.

- 2026-12-01: Skill created from two marketplace clipping bots' public descriptions (transcript first, a moment list before cutting, the source timestamp and transcript line on every clip, drafts only). Untested on a real clip run yet; record what the first run teaches.
- 2026-12-02: First real run (a 12-minute long-form, three clips in two shapes each). The whole-video transcript took about 35 s and the audio-peak pass about 8 s. The loudest peaks sat on the moments that also scored highest by reading, and they surfaced one strong stakes line that reading had ranked low.
- 2026-12-02 (superseded the same day, see below): A long-form with many full-screen cards (questions, headlines, chat recreations) is best clipped as letterbox for 9:16, not cropped. The cards keep their layout, and the punch-ins zoom inside the strip. Small text inside the strip is the weak spot on a phone, so the captions and punch-ins have to carry it.
- 2026-12-02: A funny line just before a candidate often makes the better opening. "My kids think I'm obsessed with AI, and they're probably right" turned a complaint opening into a joke in the first 3 seconds.
- 2026-12-02: Check every caption group for a meaning flip. Word-by-word groups of three can leave the end of a negated sentence alone on screen ("…doesn't mean that software is dead" showed "IS DEAD"). Hide captions there and let the source's card carry the line, or regroup; never ship a caption that says the opposite to a muted viewer.
- 2026-12-02: Platform safe areas measured by the check on a 1080x1920 letterbox: keep text from about y 300 to 1240, and keep captions between about x 120 and 880 (TikTok's right rail). Labels and chips above the title fall into the Reels/Shorts top bar, so drop them. The template encodes this.
- 2026-12-02: The hook title must be on screen at frame 0 (the thumbnail), not animated in. In horizontal clips, a top banner that holds for about 3 seconds does the same job without covering the source's own cards.
- 2026-12-02: Three independent roasts of plain-letterbox clips from a card-heavy long-form each scored 4/10, "don't post". They agreed: a tiny face, 20 to 35 s without a face, an empty bottom 40%, and long-form leftovers. The hybrid layout (tall face frame on face shots, a header per section, a cover over chapter cards) fixes the frame. It can't fix a moment that is mostly cards. When ranking, count the face time inside each candidate and prefer moments where the creator is on camera at least every 8 to 10 s.
- 2026-12-02: The reviewers' strongest edits were about the moment, not the frame. End on the punchline, not on the start of the next story. Open on the concrete receipt ("an AI edited this video") before the abstract question it answers. Cut generic lists. Decide these at the moment-list stage, before building, so the creator approves the shape of the clip once.
- 2026-12-02: The creator rejected letterbox outright ("no top and bottom" reads as a repost), and zooming in on the face was fine. The default 9:16 is now native and full-bleed: a face crop on face shots, and native portrait cards rebuilt from the long-form's real text and screenshots (`build_vertical.py`). A card covers only the top half (a split), and the face stays on screen below it. Captions move onto the card's bottom edge.
- 2026-12-02: Under a split card, use the long-form's clean A-roll, not the final render, which shows its own wide card at those moments. The A-roll is also the fix for burned-in long-form text on face shots: play it full frame for that window. Verify sync by cross-correlating the audio of the render and the A-roll piece; a peak near 1.0 at offset 0 is in sync. A low peak means a different take or a voiceover. Voiceover stretches have no face to show, so their cards stay full frame and the hand-off should say so.
- 2026-12-02: The A-roll is often framed wider than the render (the long-form's punch-ins live in the composition). Set each window's scale and top from the A-roll's own head position, keep the head below the card edge, and keep the mouth clear of the captions. Snapshot every window, because the first guess was too tight both times.
- 2026-12-02: Write clip times as word anchors (`"@phrase"`), not seconds. Trimming three clips after the first review moved every hand-written time in the horizontal specs; anchors survive a re-trim. The transcript splits some words ("over engineer") and keeps possessives ("kids'"), so an anchor that fails names the phrase to fix.
- 2026-12-02: Watch for a caption group that joins two sentences when the transcript has no punctuation at the break ("…think about is, are you building…" showed "ABOUT IS ARE"). Add the comma as a caption fix.
- 2026-12-04: The creator dropped a short, relatable joke clip (an AI's stock reply as the punchline) after the build. A punchline alone, built on a meme the audience already knows, with no lesson, turn or real proof, isn't worth a slot when every clip goes on every platform. At the moment-list stage, mark a pure-joke candidate as such and score it low on Payoff and Proof unless the joke carries a point.
