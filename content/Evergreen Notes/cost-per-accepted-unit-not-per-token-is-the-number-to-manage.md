---
type: "evergreen"
title: "Cost per accepted unit, not per token, is the number to manage"
created_at: "2026-12-03T18:02:22Z"
updated_at: "2026-12-03T18:02:22Z"
inputs: ["notes-on-a-token-is-not-a-unit-of-work", "agentic-spend-is-engineered-not-priced-by-the-token"]
provenance_urls: ["https://www.paterhn.ai/impact-and-insights/a-token-is-not-a-unit-of-work", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should an organization measure cost per accepted agent result, and which metrics are the early warning signals?"]
links: [{"to": "agentic-spend-is-engineered-not-priced-by-the-token", "rel": "extends", "why": "Note A builds on Note B by adding the accepted-unit metric discipline, crossover arithmetic, and budget-by-consequence structure."}]
created: "2026-12-03T18:02:22Z"
date: "2026-12-03"
---
Agent synthesis

Agentic spend should be managed as cost per accepted unit of work, not as token volume: every accepted result must carry its full cost (model calls, routing, failed runs, review time, rework), and the number that should fall quarter over quarter is that, not the token bill. The mechanism is crossover arithmetic. On the 145-task routing benchmark, frontier-only cost $11.45 at 86% accuracy, routed $3.00 at 80%, and the efficient model alone $0.72 at 77.7%; per accepted task that is roughly 9.2, 2.6, and 0.6 cents. On sticker price the small model wins by a wide margin, but charging each configuration for its escaped failures flips the ranking: below roughly $0.70 of failure cost the small model wins, between $0.70 and $1.00 the routed configuration wins, and beyond $1.00 the frontier is cheapest. The task costs cents, so quality becomes economical almost immediately.

This sharpens the agentic-spend note, which argues that agentic spend is engineered through scope, routing, automated verification, and token control: it names the levers but not the metric discipline. The new source note fills that gap by turning "engineered" into a computable rule, define the accepted unit first (what must be complete, correct, and evidenced before a result counts), hold the quality bar fixed per task class, and let the cost fall to meet it. A falling token bill with rising review burden is not a saving, and the benchmark's 67% cost swing across five runs shows escalation frequency is the sharpest line in the budget.

Budget by consequence across three pools: routine capacity on low-cost paths that cleared evaluation, exception capacity for frontier escalation and accountable review as a tested range rather than an average, and learning capacity for the evaluation sets, observability, and evidence retention that keep the other two honest. Every run leaves a record (which model, what it cost, whether it was accepted, what the reviewer corrected) that moves crossover points from estimates to measurements and lets the budget compound; left inside a vendor's platform, the same record accrues on the vendor's terms. (see: agentic spend is engineered, not priced by the token)

Start by writing the accepted-unit contract for your highest-volume workflow, one sentence engineering can validate, finance can price, and operations can reject, then compute your own crossover points on your own cases.

## Where it comes from

- [[notes-on-a-token-is-not-a-unit-of-work|A token is not a unit of work]]

## What this builds on

- [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]

## How it relates

- Extends [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]: Note A builds on Note B by adding the accepted-unit metric discipline, crossover arithmetic, and budget-by-consequence structure.

## Entities mentioned

- [[Entities/Concept/accepted-unit-contract|accepted-unit contract]] (Concept)
- [[Entities/Concept/agentic-spend|agentic spend]] (Concept)
- [[Entities/Concept/escalation-frequency|escalation frequency]] (Concept)
- [[Entities/Concept/token-volume|token volume]] (Concept)
- [[Entities/Method/crossover-arithmetic|crossover arithmetic]] (Method)
- [[Entities/Dataset/145-task-routing-benchmark|145-task routing benchmark]] (Dataset)
- [[Entities/Metric/67-cost-swing|67% cost swing]] (Metric)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/cost-per-accepted-unit|cost per accepted unit]] (Metric)
