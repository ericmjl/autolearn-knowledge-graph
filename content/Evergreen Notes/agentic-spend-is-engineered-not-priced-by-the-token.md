---
type: "evergreen"
title: "Agentic spend is engineered, not priced by the token"
created_at: "2026-11-22T19:01:46Z"
updated_at: "2026-11-22T19:01:46Z"
inputs: ["notes-on-are-ai-agents-already-more-expensive-than-the-humans-they-replace-managed-code-blog", "agentic-workflows-trade-latency-and-cost-for-performance"]
provenance_urls: ["https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should a team plan for rising token costs against fixed human salaries in agentic workflows?"]
links: [{"to": "agentic-workflows-trade-latency-and-cost-for-performance", "rel": "extends", "why": "Note A builds on Note B's latency/cost-for-performance trade and adds new 2026 evidence, levers, and a concrete accounting rule."}]
created: "2026-11-22T19:01:46Z"
date: "2026-11-22"
---
Agent synthesis

Agentic spend is engineered, not priced by the token: the only way an agent beats the human it replaces is by owning a bounded task end to end. The mechanism is two lines of cost, not one. Across the two inputs, Anthropic frames agentic systems as an explicit trade of latency and tokens for better outcomes, and Faye shows the cost side rising while employee costs stay fixed. Managed Code adds the sharp 2026 evidence: heavy agentic setups run $60,000 to $300,000 per year in compute, a single run billed $303,030 in 29 days, public reports of $2,000 per engineer per month and rehiring after token bills hit developer-salary levels, and agentic workflows burn 10 to 50 times more tokens per task than a chatbot. The hidden second bill is the human reviewer still in the loop: salaries plus token bills only rise, which is why the naive framing fails.

Together the inputs make one structural point: the unit to manage is cost per accepted result, not cost per token, and the levers are scope (bounded, verifiable, end to end), routing (routine work on cheap models, escalate hard cases), automated verification (tests and quality gates that stop the babysitting tax), and token control (cache stable prefixes, bound loops, prune context, cap retries). Anthropic's start-simple guidance and Managed Code's levers are the same discipline seen at different heights: Anthropic says add complexity only when it demonstrably improves outcomes, Managed Code shows that scope decides whether you pay once or twice. That is the difference between an agent that saves money and one that adds a line to the payroll.

This is a concrete accounting rule for the fixed-human-cost problem: budget the token line as a real operating expense, not a rounding error, and measure every agent by the accepted results it delivers after retries and review. Treat the escalation rate and the review queue as the early warning signals for the second bill.

Start with the smallest bounded, verifiable workflow you can, route routine steps to cheap models, put automated gates in front of anything that ships, and re-check the focused-vs-full signal only after scoping, since an over-sized context is one more way to burn the budget before it earns its tokens (see: the focused-vs-full gap is the metric that tells you which tokens carry signal).

## Where it comes from

- [[notes-on-are-ai-agents-already-more-expensive-than-the-humans-they-replace-managed-code-blog|Are AI agents already more expensive than the humans they replace? | Managed Code Blog]]

## What this builds on

- [[agentic-workflows-trade-latency-and-cost-for-performance|Agentic workflows trade latency and cost for performance]]

## How it relates

- Extends [[agentic-workflows-trade-latency-and-cost-for-performance|Agentic workflows trade latency and cost for performance]]: Note A builds on Note B's latency/cost-for-performance trade and adds new 2026 evidence, levers, and a concrete accounting rule.

## Referenced by

- Extended by [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|Cost per accepted unit, not per token, is the number to manage]]: Note A builds on Note B by adding the accepted-unit metric discipline, crossover arithmetic, and budget-by-consequence structure.
- Extended by [[model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]]: A builds on B’s routing lever and adds a concrete condition/mechanism: the price gap must cover the judge tax while escalation stays low and measurable.
- Extended by [[the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|The cost of an agent includes review and ownership, not just its tokens]]: Note A builds on Note B’s cost-per-accepted-result framing by adding the review/ownership budget, acceptance standard, and Quarter Rule threshold.

## Entities mentioned

- [[Entities/Concept/agentic-spend|agentic spend]] (Concept)
- [[Entities/Concept/agentic-workflows|agentic workflows]] (Concept)
- [[Entities/Concept/scope|scope]] (Concept)
- [[Entities/Method/routing|routing]] (Method)
- [[Entities/Method/token-control|token control]] (Method)
- [[Entities/Tool/chatbot|chatbot]] (Tool)
- [[Entities/Metric/cost-per-accepted-result|cost per accepted result]] (Metric)
- [[Entities/Metric/cost-per-token|cost per token]] (Metric)
- [[Entities/Metric/focused-vs-full-gap|focused-vs-full gap]] (Metric)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/managed-code|Managed Code]] (Organization)
- [[Entities/Organization/managed-code-blog|Managed Code Blog]] (Organization)
- [[Entities/Person/faye|Faye]] (Person)
