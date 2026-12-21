---
name: awesome-animated-shorts
description: Plan, script, build, or revise a code-animated explainer Short in HyperFrames or Remotion. Use for narrated diagram or character explainers, from topic and hook through voiceover, visual beats and preview. Includes the After Hours brand mapping for its owner.
---

# Awesome Animated Shorts

The formula behind the code-animated explainer lane (the Claude Code + renderer shorts pulling millions of views), distilled from a teardown of 11 accounts and ~75 videos (Dec 2026; evidence in [references/formula-evidence.md](references/formula-evidence.md)).

**The ranking that governs everything: topic > storyline > animation.** Same creator, same system, 30 reels: 110K to 13.5M views, and every breakout was an everyday object, not a cleverer animation. Animation quality is the entry ticket (adopting the format multiplied one creator's median ~23x); inside the format it stops differentiating. Spend your effort in that order.

## 1. Topic gate (run first, kill freely)

A topic passes only if most of these hold:

- **Proximity test:** the viewer held it, used it, feared breaking it, or pays for it today. Everyday objects and daily actions beat abstract systems by 10-100x in this lane.
- **Wrongness:** there is an obvious answer that is wrong, or a naive way to do it that visibly fails.
- **Payoff in one sentence:** a concrete, checkable result (a number, a working thing, a booked meeting), not "understanding."
- **Real artifact available:** a screenshot, log, or result from the creator's own systems can appear as proof. Concepts get diagrams; claims get evidence. Nothing on screen as fact without a source.

If the topic is abstract (a protocol, an architecture), anchor it to a physical or daily proxy in the first frame: the email, the phone, the meeting that got booked.

## 2. Pick the hook (ranked by observed performance)

1. **Naive-fix premise:** build/do the dumb version, watch it fail, then fix it. Strongest pattern in the lane.
2. **Wrong-obvious-answer paradox:** "you'd think X; it's actually Y," resolved by descending into the mechanism.
3. **"Actually" correction:** a myth-bust of a belief the viewer holds.
4. **Versus / superlative claim:** A vs B, fastest, cheapest, with a visible score.
5. **Level 1 = the viewer's own worst behavior, verbatim:** the bad version must be instantly recognizable as *them*.

Avoid: bare genuine questions ("how does X work?" with no tension) and pure shock hooks; both repeatedly flopped even on strong channels. Frame 1 shows the premise visually, not a title card: the dumb version, the two figures, the countdown already running.

## 3. Pick the story arc (five proven shapes; F is optional)

| Arc | Shape | Best for |
|---|---|---|
| A. But...So... ladder | Every fix causes the next problem; parts are named only *after* they work; close: "Congratulations, you built a ___." | Systems, pipelines, anything assembled |
| B. Paradox resolution | One continuous, cut-free descent into the mechanism until the paradox dissolves | Single mechanisms, "why is it like this" |
| C. Journey with a ticking scale | A countdown, a size ladder, or an assembly order pulls the viewer forward | Processes with real numbers/timestamps |
| D. Level 1 to 5 replay | The same scene replays, upgraded each level; an on-screen checklist grows | Skill/behavior topics, before-after |
| E. Contrast machine | Two figures (manual vs automated, old vs new), a visible meter, a twist in the last 2 seconds | Comparisons, "stop doing X by hand" |
| F. Moment → Consequence → Turn → Takeaway | Start in a recognizable everyday moment (not a topic label); attach a concrete cost (time, money, safety, privacy); reveal the turn or mechanism under the hood; close with one concrete thing to do or watch for | Everyday or non-technical explainers; turning a dry topic into a relatable story |

A–E are the proven shapes. **F is an optional reference**, not a required rule. Use it when a familiar moment plus a real cost will carry the story. For a news explainer with no neat hack, the takeaway is what to watch for.

Every arc installs a **forward-pulling device in frame 1** (counter, countdown, checklist, meter, headline card) and **withholds the payoff to the final seconds**. If nothing on screen is visibly unfinished, viewers leave.

## 4. Animation rules (the reusable mechanics)

- **Change something every 1-3 seconds**, and land the change on the spoken word it illustrates. Elements are named after they appear working, never before.
- **Dark background, one accent color.** The void focuses attention; the accent marks the important thing, and the "winner" or completed state takes the accent. Do not decorate with a second accent.
- **Numbers appear on screen at the moment they are spoken.** Exact figures (1.25 ms, 40 seconds, 3 tries), never rounded mush.
- **Captions word-by-word**, with at most one keyword boxed or highlighted per line. The video must work muted.
- **No cuts inside an explanation.** Move the camera (pan, descend, zoom) instead; cuts are for scene changes only.
- **Bookend:** open and close on the same scene or frame so the loop seam is invisible and replays feel continuous.
- **Payoff is seen before it is named.** Show the working result, then say what it is.
- Keep one large scene or diagram per beat, readable at phone size.

Brand application: for the repo owner's channel, apply these mechanics in the **After Hours** look (navy night-workbench pixel world) per [references/after-hours-animation-style.md](references/after-hours-animation-style.md). For another creator, substitute their palette, character, and HUD style; keep the mechanics identical. Never copy another channel's character or signature look (the red-shirt host, the white stick figures): those are their fingerprints, and shared look packs are why bought template systems underperform.

## 5. Script and length

- One concept per video. If the script needs "also," cut it or split it.
- Target 45-65 seconds (the repo owner's rule). Below ~35 the ladder arcs can't breathe; the lane's long winners (2-3 minutes) belong to established channels, not cold accounts.
- Write the script in the creator's own words and voice (run it through [no-ai-slop-writing](../no-ai-slop-writing/SKILL.md)); never invent lines for the creator.
- Every factual claim, number, and diagram needs a source the creator can check; AI-drawn diagrams are confidently wrong, so the creator's accuracy pass is a required step, not a courtesy.

### Voiceover

- Voice only the script the creator approved, word for word. A cloned voice must be the creator's own, used with their permission; tick each platform's AI/altered-content label.
- Synthesize in long chunks of a few whole sentences (about 300 characters, under ~20 s each), not one sentence at a time. Single-sentence takes lose the speaker's rhythm and sounded wrong to the owner; much longer chunks drift. Keep each chunk's file so a flub is redone alone.
- Trim each chunk's leading and trailing silence, join with short pauses (0.2-0.35 s), and level loudness.
- Transcribe the read and diff it word by word against the script. Check each mismatch by ear: it can be a real flub or the transcriber mishearing.
- The creator hears the full read before any animation is built.
- If the creator has a Shorts speed in their profile, apply it to the approved voice before timing the build. Render at the composition's existing timing. For this repo's owner, use the latest dated playback setting in [his brand profile](../make-my-video-awesome/references/brand-profile.md#owner-preferences-from-notes-on-past-edits).
- Watch memory on small machines: some local TTS models grow memory with every token on the GPU path; if a run gets killed, try the CPU.

## 6. Engagement hygiene (don't farm, don't be fooled)

- Judge a reference video by its **comment:like ratio**. Organic discussion in this lane runs ~0.1-2%. A ratio above ~10% means a keyword funnel ("comment X and I'll DM you"): those comments are automation traffic, not engagement, and the views are not proof the content worked.
- If a payload exists (a diagram, a post, a template), deliver it outside the explainer or in a clearly separate promo post. Never let a keyword CTA sit inside the explainer itself.
- Prefer topics that earn **shares and saves** (the mechanism lane runs zero CTAs and wins on both). Design one extractable, save-worthy artifact per video: the final diagram, the checklist, the number.
- Tribal or debatable framings earn real comments without a funnel; manufactured outrage does not survive contact with a thoughtful audience.

## 7. Rebuild recipe (steal a format, change the topic)

1. Pick a proven video and name its arc (A–E, or optional F) and its forward-pulling device.
2. Map your topic onto the same beats, one for one. Keep the device, change the world.
3. Write the hook from the ranked list; if your topic can't support patterns 1-3, pick a different topic, not a weaker hook.
4. Voice it (see Voiceover), then build with the house pipeline (HyperFrames per the project instructions), word-timed to the approved, sped voice track.
5. Run the delivery checks: muted watch, phone size, first frame / busiest frame / final frame, seek to arbitrary timestamps, text accuracy and contrast.
6. Review with [roast-my-short](../roast-my-short/SKILL.md) before publishing. For a HyperFrames preview with the final narration starting at time zero, pass the project directory and `--narration` with the exact audio used in the timeline. For a finished preview MP4 already permitted by the project, pass the MP4, especially for Remotion or when narration is offset, trimmed, or split on the timeline. Use the project's preview and final-render approvals and log the review in the creator's approved location.

Worked mappings (the creator's own systems as topics): an "agentic graph" explainer runs arc B/C (paradox hook: many agents, one at a time, because the graph says so; ms-scale journey); an "AI analyst works overnight" piece runs arc A (each fix causes the next problem until the morning brief exists; bookend on the desk, lamp off to lamp on); a "watch my agent book a meeting, Level 1 to 5" piece runs arc D with a growing checklist HUD and the real calendar invite as the payoff frame.

## What not to do

- Don't buy a template/look pack to skip the build; the look is shared with every other buyer and reads as generic.
- Don't lead with the abstract system; lead with the object in the viewer's hand.
- Don't add music or sound effects unless the creator asks.
- Don't publish engagement numbers from keyword-funnel videos as benchmarks, your own or anyone else's.
