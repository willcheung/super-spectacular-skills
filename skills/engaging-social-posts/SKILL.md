---
name: engaging-social-posts
description: Draft, score, and iterate engaging text posts for Threads and X. Use when writing, editing, or batching Threads or X posts, planning a test-then-repost loop, or turning a build, essay, or video into short social copy. Not for filming or editing video, and not for publishing without approval.
---

# Engaging social posts

Write short posts people finish and want to reply to or share. Optimize for conversation and specific receipts, not engagement bait.

## When to use

Use this skill to draft or edit Threads or X posts, prepare a weekly test batch, score drafts before approval, or rewrite a Threads winner for X (and related Shorts or newsletter-note ideas).

Do not use it to film or edit video, to auto-publish, or to grind replies under other people's posts.

## Load existing skills first

Do not reinvent voice, hooks, or factual guardrails. Load or apply these when they exist (from https://github.com/willcheung/super-spectacular-skills under `skills/<name>/SKILL.md`; clone it if they are not installed):

| Skill | When |
|---|---|
| `no-ai-slop-writing` | Always, before drafting or editing. Read its conversational guide. Use the bundled writer voice profile only when the writer is that profile's owner or asks to "write as me." Keep one idea per post. Do not invent personal details, results, or opinions to strengthen a hook. At most one genuine question; never a rhetorical or self-answered one. |
| `script-my-video` | For hook craft only: start on the consequence, claim, or question; no greeting or wind-up; provocative but true; opinions can be sharp, facts stay exact; open a loop the post pays off. Write for a reader, not a camera. Do not produce a shoot sheet. If a winner later becomes a Short, switch to this skill for the plan. |
| `roast-my-short` | Only when a winning post is being turned into a Short, in hook-check mode. Not for scoring text posts. |
| `video-director` | Only when packaging a Shorts or YouTube idea that came from a winning post. |
| `remember-my-research` | Optional, after a measurement window, to log what was tested and what the numbers actually showed, with sources and dates. |
| `stock-thesis-to-ink` | Only if the source material is investment research being turned into a public post. Still apply the employer-safe and no-invented-metrics rules below. |

`make-my-video-awesome` and `when-can-i-retire` are out of scope.

## Standing rules

- Lead as a builder and product exec reporting what you built, tested, or decided. Do not lead as a lifestyle brand, a "dad" persona, or a generic guru.
- Use only the creator's own builds, tests, videos, and decisions. Outlier posts may inspire format, never content.
- Stay employer-safe. Blur or omit sensitive numbers, customer data, internal metrics, and anything that would be a problem at work.
- No engagement bait and no reply-grind workflows. Do not write "comment YES," "like if you agree," rage bait, or empty "how's everyone doing?" prompts. Do not instruct a campaign of replies under other accounts to farm distribution.
- Never auto-post. Return drafts for approval and schedule or publish only what was approved.
- Do not invent facts, results, or metrics. Flag any claim the source material does not support. Do not fabricate benchmark numbers to justify a line.

## Platform differences

**Threads** ranks a mix of followed and recommended posts by predicted interest and engagement. Official signals include predicted likes, time spent, profile and post taps, and replies, plus engagement on reply chains. Replies matter, but they are not the only or always-highest-weighted signal, and the platform has said it is working against engagement bait. Posts with a relevant topic tag generally receive more views than posts without one (Meta has not published the size of that lift). Conversations (a post plus replies) can appear in the For You feed, so a real discussion under the post can travel. Character limit: 500. In Buffer's 2026 format data, median engagement rate was video 5.55%, images 4.55%, text 2.79%, links 2.34%. Median engagement has been higher on Threads than on X in Buffer's 2024 and 2025 datasets, but the gap and the baselines moved year to year, so use those figures as context, not a target.

**X** ranks For You by a weighted sum of *predicted* action probabilities, not raw engagement counts. Do not treat weight ratios as "one reply equals N likes." In `xai-org/x-algorithm` (`home-mixer/params/param.rs`, last synced 2026-11-24), default positive weights include reply 5.0 (plus 15.0 when the viewer and author follow each other), quote 5.0, share via DM 5.0, share 2.118, share via copy-link 20.0, follow-author 4.0, repost 1.0, like 0.708, click 0.274, open-link 0.2, photo-expand 0.05, dwell 0.05, click-dwell-time 0.385, and continuous dwell-time 0.0075. Negative weights include not-dwelled -0.02, not-interested -53.07, block -31.2, mute -58.8, and report -234.0. Bookmarks have no published ranking weight; they may still be a useful "people wanted to keep this" quality signal when choosing winners. The published code has no explicit "link penalty" term; open-link is a small positive weight. Link *posts* still show the lowest median engagement in Buffer's data (2.25% on X, 2.34% on Threads), which may reflect behavior the model learned rather than a hand-written penalty. After scoring, later posts from the same author in a viewer's feed are decayed (author diversity). Posts older than 48 hours are filtered out of For You. 2026 updates also emphasize predicting time spent and retrieving posts people read through, so write posts a stranger will finish. Default post length is 280 characters unless the account has a longer-post entitlement. Buffer's 2026 format data: text 3.56%, images 3.40%, video 2.96%, links 2.25%.

**Timing is secondary.** Buffer's 2026 studies (local time) found midweek weekday mornings strongest: Threads peaked Thursday 9 a.m., then Wednesday 12 p.m. and 9 a.m., with 6–11 a.m. a reliable window; X peaked Tuesday 9 a.m., then Wednesday 10 a.m. and 9 a.m., with 9–11 a.m. reliable. Evenings and Saturdays were weaker. Buffer also found a no-post penalty and said quality and consistency beat exact clock time. Space posts by several hours so one account does not compete with itself.

## Hook and format checklist

Write the post, then check:

1. **First line is the hook.** A stranger understands it with no prior context. It starts on a consequence, claim, reversal, or specific result, not a wind-up, greeting, or newsletter recap.
2. **One idea, paid off.** The body earns the first line with one receipt (what was tried, what happened, what changed the writer's mind). Do not shrink a whole article into the post or force hook–lesson–question every time.
3. **Receipts are exact.** Times, dates, tool names, and outcomes match the source. No upgraded adjectives, rounded-up numbers, or implied first-person experience the writer did not supply.
4. **It sounds spoken.** Contractions, uneven sentence length, a concrete detail. Run the no-AI-slop check. If it reads like a brand performing humility, rewrite.
5. **Format fits the platform.** On Threads, attach a relevant image or short clip when you have one that is employer-safe (a screenshot of the build, not a sensitive dashboard). Add one honest topic tag when it fits; do not spam tags. On X, text-first is still slightly ahead of images; a tight first line matters more than decoration. Prefer a single post unless the idea truly needs a short thread.
6. **Links stay out of the body** when the goal is feed engagement. Put the canonical URL in a reply after publishing, or in the profile, unless the writer explicitly wants the post to send traffic. Never invent a click figure to justify a link.
7. **No bait CTA.** Do not ask people to perform an engagement. A genuine question is optional, and only one. Ending on a verdict is often stronger.
8. **Length.** Stay under the platform cap (500 on Threads; 280 on X unless longer posts are available). Cut until a busy person can finish it.

Anecdotal, consistent with the skills above: strong builder posts lead with a specific result or reversal from their own work, then the judgment. They do not open on a generic industry lesson.

## Pre-publish scoring rubric

Score each draft 1–5 on the following. Do not publish or schedule on this rubric alone; present the scores with the drafts and wait for approval. Hold or rewrite any draft that scores 1 on Truth, Safety, or Bait, or 2 or less on Hook or Finish.

| Dimension | 5 looks like | 1 looks like |
|---|---|---|
| Hook | First line makes a stranger stop and need the next line | Wind-up, jargon, or a recap only insiders will get |
| Receipt | One concrete, sourced result or decision | Vague lesson with no test, date, or artifact |
| Finish | A busy person will read to the last line | Repeats itself, buries the point, or trails off |
| Voice | Sounds like this writer on a good day | AI slop, corporate balance, or a copied format's voice |
| Truth | Every fact is in the source material | Invented or inflated numbers, quotes, or experience |
| Safety | Employer-safe; no sensitive figures | Internal, customer, or precise financial details in the clear |
| Bait | Invitation is real, or there is none | Engagement-bait, rage bait, or a reply-grind hook |
| Fit | Length, media, and tag (if any) fit the target platform | Over the cap, a link-only body, or a verbatim cross-post |

Add a one-line diagnosis and, if needed, a tighter first-line alternative. Do not "improve" a hook by inventing a sharper fact.

## Hypothesis tagging and the test-then-repost loop

Every test post gets one hypothesis tag before it is submitted for approval, in the form: `test: [variable] — [what this is being compared against]`. Change one variable when you can (hook shape, news hook vs. evergreen, image vs. text, topic tag vs. none, short vs. long). Do not change five things and then guess why it won.

**Test on Threads first.** After approval, schedule the approved posts only, spaced through the week in weekday morning and midday windows unless the writer's own data says otherwise.

**Measure after about 48 hours** (X drops posts older than 48 hours from For You, so this is also a clean cut for an X rewrite). For each post record, from the platform or scheduler, not from memory:

- Impressions or views
- Engagement rate: (likes + replies + reposts + quotes, and other interactions the platform includes) / impressions
- Replies and whether any conversation continued
- Reposts or quotes
- Bookmarks or saves, as a quality signal, not as a claimed ranking weight
- Follows attributed to the post, if available

A winner is a post that beats that account's own median engagement rate for the window, or that drew unusual saves, quotes, or substantive replies relative to its impressions. Do not call a post a winner from likes alone, and do not invent missing metrics.

**Repost winners, don't copy them.** For each winner, draft (for approval):

1. An X version with a tighter first line, platform-native wording, and no pasted Threads tag. If several winners are ready, space them; do not dump them in one hour.
2. A Shorts angle only if the receipt can be shown on camera; then hand off to `script-my-video`.
3. A Substack note or newsletter-pointer idea, with the link allowed there, still in the writer's voice.

Reply substantively to real comments on the creator's own posts. Buffer found posts that received creator replies were associated with higher engagement (as much as +42% on Threads and +8% on X); that is not proof of causation. Answering people who showed up is allowed. A reply-grind on other people's posts is not.

## Sources to re-check when this ages

- X For You code and weights: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) and `home-mixer/params/param.rs`
- Threads ranking signals: [Meta transparency, Threads Feed](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/) (updated 2025-03-07)
- Topic tags: [Meta, 2025-03-20](https://about.fb.com/news/2025/03/new-threads-features-more-personalized-experience-you-control/)
- Engagement bait: Mosseri via [The Verge, 2024-10-07](https://www.theverge.com/2024/10/7/24264382/threads-engagement-bait-problem-mosseri-meta)
- Format, timing, and reply-association data: [Buffer format study](https://buffer.com/resources/data-best-content-format-social-media/), [Buffer 2026 engagement report](https://buffer.com/resources/state-of-social-media-engagement-2026/), [Threads timing](https://buffer.com/resources/the-best-time-to-post-on-threads/), [X timing](https://buffer.com/resources/best-time-to-post-on-twitter-x/)

Weights, baselines, and format winners change. Prefer the live code and the latest official posts over the numbers cached in this skill.
