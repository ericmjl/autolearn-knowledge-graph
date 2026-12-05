---
type: "source-note"
title: "Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit"
raw: "llm-model-routing-cost-optimization-without-the-quality-hit"
url: "https://beforeyouship.dev/blog/model-routing-cost-optimization"
created_at: "2026-12-03T20:01:24Z"
updated_at: "2026-12-03T20:01:24Z"
created: "2026-12-03T20:01:24Z"
date: "2026-12-03"
---
- Archived full text: [[llm-model-routing-cost-optimization-without-the-quality-hit|Full archived text, with credits]]
- Link: <https://beforeyouship.dev/blog/model-routing-cost-optimization>

## What it says

Model routing is the most reliable LLM cost optimization that does not touch quality: a per-request routing layer sends easy questions to a cheap model and escalates hard ones to a frontier model. Savings are real but decided by measurable inputs, not by the routing layer itself. A 52% saving at 20% escalation decays linearly toward baseline as escalation rises, so the estimate must be made from a traffic sample, not copied from an example.

## Claims drawn from this source

- **Routing cuts cost roughly in half when the easy/hard split is favorable.** With 1,000 requests/day, 1,000 input and 400 output tokens, the all-Sonnet baseline costs ~$257/mo; with a router (Gemini 2.5 Flash classifier, 80% Haiku 5.5, 20% escalated to Sonnet 5.5) the monthly cost drops to ~$65/mo, a 75% reduction in that example.
- **Escalation rate is the number that decides whether routing pays.** At 20% escalation savings are 52%; at 50% escalation only 32%; near 100% escalation the router is pure overhead, worse than no router. Savings decay roughly linearly with escalation rate.
- **Estimate the real easy/hard split from a traffic sample, not from a blog's example.** The 80/20 mix assumed in the example does all the work; a team should re-run the model on its own traffic.
- **The classifier call must run on the cheapest capable model.** On Gemini 2.5 Flash the classifier costs ~$4/mo; running that same call on Sonnet costs ~$36/mo, nine times the overhead, skimmed off savings before any request is answered.
- **Escalation rate is a monitored metric with a budget, not a set-and-forget config.** Routers drift toward caution as a few bad cheap answers trigger wider escalation criteria; six months later 60% of traffic may be hitting the premium model.
- **Retries concentrate on escalated (expensive) calls.** Failures concentrate on the hard requests, which are already on the premium model, often mid-chain; retry spend is disproportionately premium spend.
- **Routing pays only when traffic is mixed, volume matters, and quality per tier is measurable.** If 90% of requests need frontier reasoning, pick a single model; a 52% saving on $50/mo does not pay for the engineering time but on $3,000/mo it does; routing without evals is how escalation creep starts.

## Entities mentioned

- [[Entities/Concept/escalation-creep|escalation creep]] (Concept)
- [[Entities/Method/router|router]] (Method)
- [[Entities/Method/routing|routing]] (Method)
- [[Entities/Tool/gemini-2.5-flash|Gemini-2.5-Flash]] (Tool)
- [[Entities/Tool/haiku-5.5|Haiku 5.5]] (Tool)
- [[Entities/Tool/sonnet-5.5|Sonnet 5.5]] (Tool)
- [[Entities/Metric/escalation-rate|escalation rate]] (Metric)
