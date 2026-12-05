# Awesome Animated Shorts

An [Agent Skill](https://agentskills.io) for making code-animated explainer Shorts that hold attention, distilled from a Dec 2026 teardown of 11 accounts and ~75 videos in the Claude Code + renderer explainer lane.

The headline finding: **topic > storyline > animation**. The same creator with the same animation system spans 110K to 13.5M views depending on the topic; animation gets you into the format, then stops differentiating. The skill spends effort in that order:

- a **topic gate** (proximity, wrongness, one-sentence payoff, a real artifact as proof)
- **hooks ranked by observed performance** (naive-fix premise first; bare questions and shock hooks flop)
- **five proven story arcs** (But...So... ladder, paradox resolution, ticking-scale journey, Level 1 to 5 replay, contrast machine), each with a forward-pulling device installed in frame 1
- **animation mechanics** that transfer to any brand: a change every 1-3 s on the spoken word, dark background with one accent color, numbers on screen when spoken, word-by-word captions, no cuts inside an explanation, an invisible loop seam
- a **voiceover check**: synthesize in long chunks of a few sentences, diff a transcript against the approved script, apply the creator's playback speed before the build
- an **engagement-hygiene check**: comment:like ratios that expose keyword-funnel farming, so you neither copy it nor benchmark against it

For the repo owner's channel, the mechanics ship pre-mapped to the **After Hours** brand (navy `#131D27` night-workbench pixel world, chalk text, pale-blue accent, terminal HUDs, pixel versions of the creator and his agents) in `references/after-hours-animation-style.md`. Other creators substitute their own palette and cast; the mechanics stay the same.

## Use it

```text
Make an animated short about how my agent books a meeting. Use awesome-animated-shorts.
```

```text
Rebuild this explainer format with my topic: [link]. Keep the arc, change the world.
```

```text
Gate this topic for an animated short: [topic]. Which hook and arc, or kill it?
```

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow: topic gate, hooks, arcs, animation rules, engagement hygiene, rebuild recipe |
| `references/formula-evidence.md` | The teardown evidence behind the rules, including corrected viral claims |
| `references/after-hours-animation-style.md` | The mechanics mapped onto the channel's After Hours brand |

Pairs with [script-my-video](../script-my-video/) for shoot planning, [no-ai-slop-writing](../no-ai-slop-writing/) for voice, and [roast-my-short](../roast-my-short/) for an independent pre-publish review.
