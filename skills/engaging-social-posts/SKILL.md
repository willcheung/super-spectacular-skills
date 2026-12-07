---
name: engaging-social-posts
description: Draft, edit, score, or batch standalone posts for Threads, X, and Substack Notes. Adapt a build, essay, or video into platform-native copy with useful receipts, and run a test-then-repost loop when requested. Uses no-ai-slop-writing for the writer's voice.
---

# Engaging social posts

Write short posts people finish and want to reply to or share. Optimize for conversation and specific receipts, not engagement bait.

## When to use

Use this skill to draft or edit Threads or X posts, prepare a weekly test batch, score drafts before approval, or rewrite a Threads winner for X (and related Shorts or newsletter-note ideas).

Do not use it to film or edit video, to auto-publish, or to grind replies under other people's posts.

## Load existing skills first

Use the relevant sibling guidance when available:

| Skill | When |
|---|---|
| `no-ai-slop-writing` | Always, before drafting or editing. Read its conversational guide. Use the bundled writer voice profile only when the writer is that profile's owner or asks to "write as me." Keep one idea per post. Do not invent personal details, results, or opinions to strengthen a hook. At most one genuine question; never a rhetorical or self-answered one. |
| `script-my-video` or `awesome-animated-shorts` | Use the appropriate video specialist when a winning post becomes a talking-head or animated Short. |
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

## Write in the writer's real voice

Copy that sounds polished but generic fails even when the takeaway is useful. Before drafting, get the writer's actual voice from their own recent posts on the platform, not from their blog or a generic creator template.

1. If the writer has no current voice profile, pull 100 or more of their recent original posts and replies (skip reposts) and write one. Note their openers, line rhythm, signature phrases, humor, emoji and punctuation habits, how they hedge, and the words they never use. Quote 10 to 15 real posts with links. Rebuild it every few months or when the writer says the copy stopped sounding like them.
2. Where the platform voice and a blog voice profile or `no-ai-slop-writing` disagree on rhythm or phrasing, the writer's real platform phrasing wins. Still use `no-ai-slop-writing` to strip generic marketing language.
3. Draft, then reread each post and ask: would they type this on their phone? Cut anything that reads like a landing page.

### Current writer: Will Cheung (built 2026-11-29 from 122 X posts, Sep 15 to Nov 27, 2026; the writer approved it)

Full profile: `references/x-voice-profile.md` next to this skill. If it is missing, rebuild it from @willcheung (X user id 10168152) using the steps above.

- **Shape:** a punchy opener, then 2 to 4 short beats separated by blank lines. Dash bullets for takeaways. No "1/" threads and no "thread 🧵".
- **Openers:** start mid-action, mid-reaction, or on a receipt. Examples: "We're living in science fiction!", "Just tried what @AlexFinn suggested.", "I've been using Hermes super early...", "Nobody solved this problem yet?". No wind-up.
- **Phrases that are his** (use next to a receipt, sparingly): super (super reliable, super powerful), killer feature, working prototype, ferocious prompting, set and forget, daily driver, hands down, My take, I wouldn't be able to..., I had a ton of fun building it, yup, bc, tbh.
- **Receipts before lessons:** specific times and multipliers like "3.5 hours", "14+ hours", "prototype in a day", "10x faster without 10x return". Never invent a number. Leave dollar amounts off Threads unless they're public list prices or he approved them.
- **Opinions:** a direct judgment first, then a light hedge ("I think", "yet", "so far"). Say what broke, then what he uses instead. Use everyday comparisons like "android vs iOS". Credit people by @handle.
- **Humor:** self-deprecating or a light roast of a product, never a person. One joke at most. An occasional 😂 🤯 😭 🤔 at the end of a beat.
- **Punctuation:** periods, commas and a hyphen ("My take -"). Few em dashes, rare caps, exclamation points only for real excitement. Small casual looseness is fine, but don't add fake typos.
- **Never:** let's dive in, here's the thing, unlock your potential, leverage, game-changer, hot take or unpopular opinion, "agree?", comment-if bait, excited to announce, not-X-but-Y slogans, rhetorical questions he answers himself, leading with dad or kids, PagerDuty internals.

## Platform differences

**Threads** ranks a mix of followed and recommended posts by predicted interest and engagement. Official signals include predicted likes, time spent, profile and post taps, and replies, plus engagement on reply chains. Replies matter, but they are not the only or always-highest-weighted signal, and the platform has said it is working against engagement bait. Posts with a relevant topic tag generally receive more views than posts without one (Meta has not published the size of that lift). Conversations (a post plus replies) can appear in the For You feed, so a real discussion under the post can travel. Character limit: 500. In Buffer's 2026 format data, median engagement rate was video 5.55%, images 4.55%, text 2.79%, links 2.34%. Median engagement has been higher on Threads than on X in Buffer's 2024 and 2025 datasets, but the gap and the baselines moved year to year, so use those figures as context, not a target.

**X** ranks For You by a weighted sum of *predicted* action probabilities, not raw engagement counts. Do not treat weight ratios as "one reply equals N likes." In `xai-org/x-algorithm` (`home-mixer/params/param.rs`, last synced 2026-11-24), default positive weights include reply 5.0 (plus 15.0 when the viewer and author follow each other), quote 5.0, share via DM 5.0, share 2.118, share via copy-link 20.0, follow-author 4.0, repost 1.0, like 0.708, click 0.274, open-link 0.2, photo-expand 0.05, dwell 0.05, click-dwell-time 0.385, and continuous dwell-time 0.0075. Negative weights include not-dwelled -0.02, not-interested -53.07, block -31.2, mute -58.8, and report -234.0. Bookmarks have no published ranking weight; they may still be a useful "people wanted to keep this" quality signal when choosing winners. The published code has no explicit "link penalty" term; open-link is a small positive weight. Link *posts* still show the lowest median engagement in Buffer's data (2.25% on X, 2.34% on Threads), which may reflect behavior the model learned rather than a hand-written penalty. After scoring, later posts from the same author in a viewer's feed are decayed (author diversity). Posts older than 48 hours are filtered out of For You. 2026 updates also emphasize predicting time spent and retrieving posts people read through, so write posts a stranger will finish. Default post length is 280 characters unless the account has a longer-post entitlement. Buffer's 2026 format data: text 3.56%, images 3.40%, video 2.96%, links 2.25%.

**Timing is secondary.** Buffer's 2026 studies (local time) found midweek weekday mornings strongest: Threads peaked Thursday 9 a.m., then Wednesday 12 p.m. and 9 a.m., with 6–11 a.m. a reliable window; X peaked Tuesday 9 a.m., then Wednesday 10 a.m. and 9 a.m., with 9–11 a.m. reliable. Evenings and Saturdays were weaker. Buffer also found a no-post penalty and said quality and consistency beat exact clock time. Space posts by several hours so one account does not compete with itself.

## Make it useful, not generic

Every post must leave the reader with something they can use or check. Opinion-only and "here's my take" posts fail this bar.

- **Give one usable thing:** a prompt they can copy, a workflow step, a setting, a before/after, a time or cost comparison from the source, a "what I'd do instead", or a 3-item checklist.
- **Show the receipt visually, but mix it up.** Most feed posts get a real asset when one helps. Leave about a quarter to a third of a batch text-only, so the batch has a mix and media can be tested against plain text. A text-only post still needs a usable takeaway. Assets:
  - A screenshot of the exact passage, diagram, code or prompt from the creator's own post, cropped to the relevant section.
  - A screenshot of a news outlet article or an official announcement for news-hook posts, with the outlet credited in the text.
  - A 10–45 second clip, or a still frame, from the creator's own videos, found through the transcript.
  - Never use other creators' video, and never use stock filler.
- **Check every asset for safety before review.** Blur or crop sensitive numbers, P&L, emails, keys and employer details.
- **Give each channel its own job.** The goal is distribution, brand and community, and services come only later and quietly. Rewrite for each channel's role and audience instead of cross-posting the same text.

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

Score each draft 1–5 on the following. Do not publish or schedule on this rubric alone; present the scores with the drafts and wait for approval. Hold or rewrite any draft that scores 1 on Truth, Safety, or Bait, or 2 or less on Hook, Finish, or Useful.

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
| Useful | Reader gets a usable prompt, step, comparison, or checklist (with a real visual where it helps) | Opinion only, generic lesson |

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
2. A Shorts angle if the receipt can be shown on screen. Route to `script-my-video` for a talking-head shoot or `awesome-animated-shorts` for a narrated animation.
3. A Substack Note idea, still in the writer's voice. Notes are a format test bed too: rotate between a link card to the writer's own post, a screenshot (own post, news article, or other source), and a short clip from the writer's long-form videos or Shorts. A Note takes a link card or media, not both. Tag each Note with its format so the weekly review can compare them.

Reply substantively to real comments on the creator's own posts. Buffer found posts that received creator replies were associated with higher engagement (as much as +42% on Threads and +8% on X); that is not proof of causation. Answering people who showed up is allowed. A reply-grind on other people's posts is not.

## Scheduling with Buffer (when it's the scheduler)

- Schedule only approved posts, at custom times. Never use share now or next-slot modes.
- The Buffer API takes media only as public HTTPS URLs. It has no local upload, and Drive share links fail. To attach local screenshots or clips, save the posts as drafts through the API (text, topic tag, no time), then attach the media and set the time in Buffer's web composer. That way nothing goes out without its visual.
- In the composer, open the dropdown on "Next Available", choose "Set Date and Time", and then click Schedule Post. Otherwise Buffer drops the post into the next queue slot and ignores the time you picked.
- Buffer auto-links file-like words such as `CLAUDE.md` into `https://CLAUDE.md`, and that counts toward the character limit. Keep a margin of about 15 characters under 500 on Threads, or write the word in a way that won't link.
- A Substack Note takes a link card or media, not both.
- The free plan caps scheduled posts (the composer shows how many are left). Size each batch to fit.
- Verify with a post list afterwards (status, due time, asset count), and log each scheduled post wherever actions are recorded.

## Continuous refinement

This skill learns from results. After each measurement window:

1. Compare winners and losers by hypothesis tag, asset type (screenshot, clip, news, none), usefulness type (prompt, workflow, before/after, checklist) and channel.
2. Write at most 3 new learnings, each in the form `YYYY-MM-DD: [what was tested] → [what happened, with the numbers] → [rule change]`. Only record a learning when there are at least 2 data points, or when one result is very clear, and label one-offs as tentative.
3. Add them to **Learnings log** below. Then promote a learning that held for 3 or more weeks into the checklist or rubric above, and delete a learning that later results contradict.
4. Keep the log under about 25 lines. Merge or retire old entries.
5. Note any qualitative feedback from the writer as a learning too. Example: "felt generic", which leads to the usefulness bar above.

## Learnings log

- 2026-11-29: First Buffer run: posts dropped into the next slot unless "Set Date and Time" was picked, and an auto-linked CLAUDE.md pushed a 498-character post over 500. Both are now in the Buffer section.
- 2026-11-29: Writer: not every post needs media, so mix text-only posts in with media posts and compare them in the weekly review. Writer-stated; no metrics yet.
- 2026-11-29: Writer asked to vary Substack Note formats (link card, screenshot, own-video or Shorts clip) instead of always linking the blog post. Test each format and compare in the weekly review. Writer-stated; no metrics yet.
- 2026-11-29: Writer said the in-his-voice rewrite "is much better" than polished copy → always draft from the writer's real X voice profile (section above). Writer-stated; no metrics yet.
- 2026-11-29: First batch feedback from the writer: opinion-led posts felt generic → every post now needs one usable takeaway, with a real visual on most posts (own-post screenshot, news screenshot, or own-video clip). Writer-stated rule; no metrics yet.
- 2026-12-07: Threads asset type, one 8-post week → own-post screenshot posts drew about 10x the views of own-video 16:9 clips, and every screenshot post got a reply while the clips got no interactions; link-card Substack Notes got low reach and no subscribers → lead Threads batches with cropped own-post screenshots, cap clips at 1–2 per batch (vertical 9:16 only) until a clip clears the account's median views, and test screenshot Notes next. Tentative (one week; per-post numbers in the writer's results log).
- 2026-12-07: Usefulness type → the copy-this-prompt post (exact prompt as a screenshot) was the only winner, while a verdict-plus-news post got the most reach with below-median engagement → when a post could lead with either a verdict or a copyable artifact, lead with the artifact. Tentative.
- 2026-12-07: X → originals with no receipt got almost no reach and no bookmarks, while short replies with a direct judgment on a debated topic reached far more people → make X originals from adapted Threads winners with their screenshot, and turn a judgment that travels in replies into an original with a receipt rather than replying more. Tentative; consistent with the earlier finding that off-topic posts don't grow the account.

## Sources to re-check when this ages

- X For You code and weights: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) and `home-mixer/params/param.rs`
- Threads ranking signals: [Meta transparency, Threads Feed](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/) (updated 2025-03-07)
- Topic tags: [Meta, 2025-03-20](https://about.fb.com/news/2025/03/new-threads-features-more-personalized-experience-you-control/)
- Engagement bait: Mosseri via [The Verge, 2024-10-07](https://www.theverge.com/2024/10/7/24264382/threads-engagement-bait-problem-mosseri-meta)
- Format, timing, and reply-association data: [Buffer format study](https://buffer.com/resources/data-best-content-format-social-media/), [Buffer 2026 engagement report](https://buffer.com/resources/state-of-social-media-engagement-2026/), [Threads timing](https://buffer.com/resources/the-best-time-to-post-on-threads/), [X timing](https://buffer.com/resources/best-time-to-post-on-twitter-x/)

Weights, baselines, and format winners change. Prefer the live code and the latest official posts over the numbers cached in this skill.
