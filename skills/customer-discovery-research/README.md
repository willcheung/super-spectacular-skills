# Customer Discovery Research

A portable [Agent Skill](https://agentskills.io) for answering four practical customer-discovery questions with firsthand evidence:

1. Who recently experienced the product's problem?
2. What have they already tried, paid for, or kept doing by hand?
3. Where do they ask questions and get help?
4. Who is worth interviewing (aim for ten), why, and what should you ask?

It searches public conversations, ranks direct accounts above market commentary, maps workarounds and communities, and returns up to ten evidence-backed interview targets. It labels evidence based only on snippets and does not equate product use with payment.

## Use it

```text
Use customer-discovery-research for https://example.com.

Find recent firsthand accounts, attempted solutions and manual work, specific help conversations, and up to ten people worth interviewing. Link every account, separate confirmed spend from price context, and recommend one test that could change a decision.
```

A narrower prompt also works:

```text
Use customer-discovery-research to investigate independent developers running three or more coding agents. Use the last 12 months, prioritize people maintaining homemade dashboards, and tell me where a concise activity feed would be too shallow.
```

## What you get

- A one-sentence customer pattern
- Recent firsthand accounts with direct links and retrieval limitations
- Existing software, workarounds, payment evidence, and manual residue
- Specific communities and conversations
- Up to ten interview targets with a reason and tailored question
- Product boundaries, risks, interview order, and reusable questions
- One decision, the smallest credible test, and what result would change the decision

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | Research workflow, evidence rules, payment guardrails, community mapping, and output contract |
| `references/evidence-rubric.md` | Scores firsthand strength, product fit, interview value, and payment evidence |
| `references/acceptance-tests.md` | Behavioral checks for links, dates, counts, specificity, and unsupported claims |
| `templates/report.md` | Reusable report structure |

No scripts, private data, paid API, or particular research provider is required. The agent needs public web retrieval/search tools. Some platforms may block automated access; the skill requires honest coverage notes rather than invented results.

See the [repository installation instructions](../../README.md#install).
