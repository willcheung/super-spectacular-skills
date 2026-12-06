# Engaging Social Posts

An [Agent Skill](https://agentskills.io) that drafts, scores, and iterates useful posts for Threads, X, and Substack Notes in the writer's real voice. It aims for posts a stranger will finish and want to reply to or share: one idea, a first line with no wind-up, and a receipt from the writer's own build, test, or decision. Will Cheung's X voice profile is in `references/x-voice-profile.md`; for anyone else, rebuild a profile from their own recent posts.

You get drafts for approval, a 1–5 score on hook, receipt, finish, voice, truth, safety, bait, fit, and useful, and a test-then-repost loop. Try approved posts on Threads, measure after about 48 hours, then rewrite winners for X and draft a Substack Note. Mix the batch: most posts carry a real asset (a screenshot of the writer's own post, a credited news screenshot, or a short clip from the writer's own video), and about a quarter to a third stay text-only so media can be compared with plain text. Notes rotate among a link card, a screenshot, and a clip; a Note takes a link card or media, not both. When Buffer is the scheduler, the skill's scheduling notes cover custom times, attaching local media in the web composer, and the character margin for auto-linked words. This skill does not film or edit video, and it does not publish without approval.

## Pairs with

- [no-ai-slop-writing](../no-ai-slop-writing/) for voice, before drafting or editing
- [script-my-video](../script-my-video/) or [awesome-animated-shorts](../awesome-animated-shorts/) if a winning post becomes a video
- [roast-my-short](../roast-my-short/) only in hook-check mode when a winning post is being turned into a Short
- [video-director](../video-director/) only when packaging a Shorts or YouTube idea from a winning post
- [remember-my-research](../remember-my-research/) optionally, after a measurement window, to log what was tested
- [stock-thesis-to-ink](../stock-thesis-to-ink/) only when the source is investment research

## Use it

```text
Draft three Threads posts from this build note. Score each one and tag one hypothesis. Do not schedule anything.
```

```text
This Threads post won. Rewrite it for X: tighter first line, no topic tag, under 280 characters.
```

```text
Draft a weekly batch that mixes screenshots, short clips, and a few text-only posts. Include Substack Notes in three formats: a link card, a screenshot, and a clip.
```

```text
The batch is approved. Schedule it in Buffer at custom weekday morning times, and attach the local screenshots in the composer.
```

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | Standing rules, platform differences, mixed formats, hook checklist, scoring rubric, test-then-repost loop, and Buffer scheduling notes |
| `references/x-voice-profile.md` | Will Cheung's X voice profile: openers, rhythm, signature phrases, and verbatim posts |

No scripts or dependencies. See the [repository installation instructions](../../README.md#install).
