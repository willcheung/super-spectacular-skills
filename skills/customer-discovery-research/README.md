# Customer Discovery Research

A portable [Agent Skill](https://agentskills.io) for answering four practical customer-discovery questions with firsthand evidence:

1. Who recently experienced the product's problem?
2. What have they already tried, paid for, or kept doing by hand?
3. Where do they ask questions and get help?
4. Which ten people are worth interviewing, why, and what should you ask?

It searches public conversations, ranks direct accounts above market commentary, reconstructs the manual work left after existing tools, maps communities and live threads, and returns ten evidence-backed interview targets. It also prevents a common research error: claiming someone pays for a product merely because they use it.

## Use it

```text
Use customer-discovery-research for https://example.com.

Find recent firsthand accounts from people who have the problem, what they already tried and still do manually, the communities and conversations where they ask for help, and ten people worth interviewing. Link every account. Separate confirmed spend from price context.
```

A narrower prompt also works:

```text
Use customer-discovery-research to investigate independent developers running three or more coding agents. Use the last 12 months, prioritize people maintaining homemade dashboards, and tell me where a concise activity feed would be too shallow.
```

## What you get

- A one-sentence customer pattern
- Eight to fifteen recent firsthand accounts with direct links
- Existing software, workarounds, payment evidence, and manual residue
- Specific communities and conversations
- Exactly ten interview targets with a reason and tailored question
- Product boundaries, risks, interview order, and reusable questions

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | Research workflow, evidence rules, payment guardrails, community mapping, and output contract |
| `references/evidence-rubric.md` | Scores firsthand strength, product fit, interview value, and payment evidence |
| `references/acceptance-tests.md` | Behavioral checks for links, dates, counts, specificity, and unsupported claims |
| `templates/report.md` | Reusable report structure |

No scripts, private data, paid API, or particular research provider is required. The agent needs public web retrieval/search tools. Some platforms may block automated access; the skill requires honest coverage notes rather than invented results.

See the [repository installation instructions](../../README.md#install).
