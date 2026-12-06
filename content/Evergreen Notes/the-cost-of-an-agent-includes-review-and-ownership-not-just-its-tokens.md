---
type: "evergreen"
title: "The cost of an agent includes review and ownership, not just its tokens"
created_at: "2026-12-01T21:03:45Z"
updated_at: "2026-12-01T21:03:45Z"
inputs: ["notes-on-what-does-it-cost-to-run-an-ai-agent-in-production", "agentic-spend-is-engineered-not-priced-by-the-token"]
provenance_urls: ["https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams measure cost per accepted result in production, and which signals (escalation rate, review queue) act as early warnings?"]
links: [{"to": "agentic-spend-is-engineered-not-priced-by-the-token", "rel": "extends", "why": "Note A builds on Note B’s cost-per-accepted-result framing by adding the review/ownership budget, acceptance standard, and Quarter Rule threshold."}]
created: "2026-12-01T21:03:45Z"
date: "2026-12-01"
---
Agent synthesis

The cost of an agent includes review and ownership, not just its tokens. The token line is only the runtime line of a three-line budget: runtime (model calls, tools, hosting, retries), review (reading, checking facts, deciding what is ready to use) and ownership (maintaining access, testing changes, adjusting the workflow). In the worked example, 100 drafts accepted in a month cost €320 in software and €1,570 in human time, €18.90 each, while the software alone would suggest €3.20 per draft. The €1.27 figure for a single proposal draft is a useful anchor but useless alone, because it never appears next to the 15-25 minutes of review the same draft needs to become usable.

The mechanism that ties this to the spend note is the unit of accounting: cost per accepted result, not cost per token, and the definition of "accepted" is load-bearing. A named reviewer applies a written quality standard, and attempts that are rejected still enter the total. Same work and review time buys 80 accepted drafts at €23.63 each, not the €18.90 of 100 accepted, and zero accepted results leave the cost undefined. Early warnings follow: the review queue and the escalation rate are the signals in the spend note, and the concrete threshold is the Quarter Rule, flag an agent for review when checking its work takes more than 25% of the hours it returns. If review eats the gains, narrow the role (the ABC Framework separates human judgment, shared expert work and routine operations), not the model.

The freed-hour math is the second trap. A freed hour can clear a backlog or spend more with a client, but it does not reduce payroll, and setup, integration and incident costs stay visible even when spread across months. The combined rule with the spend note is that scope, routing and gates decide whether you pay once or twice, and the measurement discipline is that you budget the people around the agent first, then decide whether the work is worth that time.

Define the acceptance standard with a named reviewer before the trial, budget runtime, review and ownership as three separate lines, record every attempt including retries, and flag an agent with the Quarter Rule the moment review time approaches the 25% threshold before any token saving can be credited.

## Where it comes from

- [[notes-on-what-does-it-cost-to-run-an-ai-agent-in-production|What does it cost to run an AI agent in production?]]

## What this builds on

- [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]

## How it relates

- Extends [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]: Note A builds on Note B’s cost-per-accepted-result framing by adding the review/ownership budget, acceptance standard, and Quarter Rule threshold.

## Entities mentioned

- [[Entities/Concept/freed-hour-math|freed-hour math]] (Concept)
- [[Entities/Concept/human-judgment|human judgment]] (Concept)
- [[Entities/Concept/ownership|ownership]] (Concept)
- [[Entities/Concept/payroll|payroll]] (Concept)
- [[Entities/Concept/quarter-rule|Quarter Rule]] (Concept)
- [[Entities/Concept/review|review]] (Concept)
- [[Entities/Concept/three-line-budget|three-line budget]] (Concept)
- [[Entities/Method/abc-framework|ABC Framework]] (Method)
- [[Entities/Tool/runtime|runtime]] (Tool)
- [[Entities/Metric/25|25%]] (Metric)
- [[Entities/Metric/cost-per-accepted-result|cost per accepted result]] (Metric)
- [[Entities/Metric/cost-per-token|cost per token]] (Metric)
