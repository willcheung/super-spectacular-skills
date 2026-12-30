# Super Spectacular Skills

A collection of portable [Agent Skills](https://agentskills.io) for writing, video editing, customer discovery, retirement planning, and compounding research. Each skill is a folder with a `SKILL.md` that any compatible agent (Claude Code, Codex, and others) can load.

## Skills

| Skill | What it does |
|---|---|
| [video-director](skills/video-director/) | Choose viewer-first topics, route the existing production skills, prepare coherent upload packages, and learn from results |
| [no-ai-slop-writing](skills/no-ai-slop-writing/) | Develop ideas and draft or edit in the writer's voice. Supplies the voice pass for specialist workflows and includes Will's (Vibe Coding Dad) profile |
| [script-my-video](skills/script-my-video/) | Plan a Short or YouTube video before you film: interview, provocative-but-true hooks, sourced claims, a shoot sheet with bridge lines and punchlines, and the screens to capture |
| [make-my-video-awesome](skills/make-my-video-awesome/) | Turn raw talking-head clips into an edited Short or YouTube video: story, jump cuts, color, zooms, captions, cards, render |
| [youtube-research](skills/youtube-research/) | Pull a public YouTube video's timestamped transcript, stats and frames, then report where it fails or drags, with timestamps |
| [clip-my-video](skills/clip-my-video/) | Turn a long video into ranked, captioned clips (9:16 or 16:9) with the creator's own words, then write a clip pack a person or posting bot can publish from |
| [roast-my-short](skills/roast-my-short/) | A blunt, independent review of a Short that predicts where viewers swipe away, from a reviewer that never saw the edit. Checks script hooks before filming and calibrates against your real stats |
| [when-can-i-retire](skills/when-can-i-retire/) | See when you could retire, how much you would need from savings each month, and what might remain after college and retirement. Compare spending, taxes, inflation, and market downturns in an editable dashboard. All examples are fictional. |
| [remember-my-research](skills/remember-my-research/) | Turn sources into reusable, evidence-backed research memory. Preserve provenance, contradictions, and honest freshness. Includes a fictional worked example. |
| [stock-thesis-to-ink](skills/stock-thesis-to-ink/) | Turn stock research into a readable, source-backed newsletter with a countercase and evidence appendix. |
| [awesome-animated-shorts](skills/awesome-animated-shorts/) | Make code-animated explainer Shorts that hold attention: topic gate, ranked hooks, five proven story arcs, a 1-3 second visual-change cadence, a voiceover check (long-chunk synthesis, transcript diff, playback speed), and an engagement check that separates real comments from keyword-funnel farming. Ships with the After Hours brand mapping |
| [engaging-social-posts](skills/engaging-social-posts/) | Draft, score, and iterate Threads, X, and Substack Notes from a build, essay, or video, in the writer's real voice. Mix text with screenshots and clips, run a test-then-repost loop, and follow the Buffer scheduling notes for approved drafts. Ships with Will's X voice profile. |
| [customer-discovery-research](skills/customer-discovery-research/) | Find firsthand accounts, existing workarounds, help conversations, and up to ten evidence-backed interview targets. End with one decision and a test that could change it. |

## Codex Cloud setup

In each environment's Bash install script, keep project setup and replace any previous shared skills installer with this line.

```bash
curl -fsSL https://raw.githubusercontent.com/willcheung/super-spectacular-skills/main/cloud.sh -o "$HOME/.will-cloud.sh" && bash "$HOME/.will-cloud.sh"
```

This runs the current installer from this public repository. Only use it if you trust the maintainers of main. Setup needs Git, curl, tar, sha256sum, Python 3, npm and network access to GitHub downloads and npm. It installs skills in the setup user's `~/.agents/skills`. It does not edit application repositories or install Chromium, the optional gstack security helper or the HyperFrames renderer.

Rerun setup and save the environment after publishing a new `skills/<name>/SKILL.md`. Start a fresh chat in that environment and check for `video-director`, `gstack-review`, `copywriting` and `hyperframes`. Third-party versions are pinned in `cloud.sh`. Update their versions and checksums there. Keep private instructions and credentials out of this repository.

## Install

Clone once, then link the skills you want into your agent's skills directory. The loops below assume the clone lives at `~/super-spectacular-skills`; change the path if you clone elsewhere. If a same-named real directory already exists, compare its contents, preserve unique changes and move it to a backup outside the skill-discovery directories before linking. Otherwise `ln` can put a link inside the old directory.

```sh
git clone https://github.com/willcheung/super-spectacular-skills.git ~/super-spectacular-skills
```

Claude Code:

```sh
mkdir -p ~/.claude/skills
for s in ~/super-spectacular-skills/skills/*/; do ln -sfn "${s%/}" ~/.claude/skills/"$(basename "$s")"; done
```

Codex:

```sh
mkdir -p ~/.agents/skills
for s in ~/super-spectacular-skills/skills/*/; do ln -sfn "${s%/}" ~/.agents/skills/"$(basename "$s")"; done
```

Linking (instead of copying) means both agents read the same files and lessons are saved back into the repo. Before replacing an existing real skill directory, compare it with the repository, preserve any unique changes, and move a recovery copy outside the agent's skill-discovery directories. Do not create nested links inside an existing directory. If Codex also has a copy under `~/.codex/skills`, reconcile that copy too so it cannot shadow the canonical skill. A running chat may need a fresh session to rediscover a new skill.

## Video workflow

Start with `video-director` for topic selection, upload packaging, or results. Use `script-my-video` to plan a talking-head shoot, `make-my-video-awesome` to edit raw footage, `awesome-animated-shorts` to make an animated explainer, and `clip-my-video` to extract clips from a finished video. Use `roast-my-short` for independent Shorts review and `youtube-research` to gather public video evidence. Each specialist can run directly.

`no-ai-slop-writing` is the default for general drafting, editing, and voice. For a specialist deliverable, use it for the voice pass and take the structure and checks from the specialist. Keep private trackers and research in the creator's project.

## Add a skill

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter. The description decides when an agent uses the skill, so say what it does and when to reach for it.
2. Put long guidance in `skills/<name>/references/`, code in `scripts/`, files the skill outputs in `assets/` or `templates/`.
3. Add a short `README.md` for humans and an `agents/openai.yaml` for Codex's display name.
4. Add a row to the table above.

## License

[MIT](LICENSE)
