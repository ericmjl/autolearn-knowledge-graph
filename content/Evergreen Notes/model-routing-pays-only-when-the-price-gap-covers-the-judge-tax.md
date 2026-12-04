---
type: "evergreen"
title: "Model routing pays only when the price gap covers the judge tax"
created_at: "2026-11-25T03:02:47Z"
updated_at: "2026-12-03T20:02:22Z"
inputs: ["notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model", "agentic-spend-is-engineered-not-priced-by-the-token", "notes-on-auto-router-for-llms-when-automatic-model-routing-pays-off", "notes-on-llm-model-routing-cost-optimization-without-the-quality-hit"]
provenance_urls: ["https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router", "https://beforeyouship.dev/blog/model-routing-cost-optimization"]
refutation_status: "untested"
answers_questions: ["How do teams decide which tasks warrant expensive model routing versus cheap models, and what signals predict a task will fail automated verification?", "When does model routing pay off for a team with a small model price gap, and does the judge tax shrink with better judge models?", "What evidence should a team collect before enabling model routing, and what is the measurable quality floor?"]
links: [{"to": "agentic-spend-is-engineered-not-priced-by-the-token", "rel": "extends", "why": "A builds on B’s routing lever and adds a concrete condition/mechanism: the price gap must cover the judge tax while escalation stays low and measurable."}]
created: "2026-11-25T03:02:47Z"
date: "2026-11-25"
---
Agent synthesis

Model routing pays only when the price gap between cheap and frontier models covers the judge tax and the escalation rate stays low and measurable. The mechanism is a per-request classifier that sends easy calls to a cheap model and escalates hard ones; the frontier model carries a minority of calls but the majority of spend, and routing survives only when the gap is wide enough to pay for the classification step on every request. The new source adds the arithmetic that decides whether to build: an all-Sonnet baseline at roughly $257/mo falls to ~$65/mo at 20% escalation, but the saving decays linearly toward baseline as escalation rises, from 52% at 20% to 32% at 50%, to worse than no router near 100%. The classifier must run on the cheapest capable model, Gemini 2.5 Flash at ~$4/mo versus Sonnet at ~$36/mo, because the routing call is skimmed straight off the savings when it is not. Escalation rate is a monitored metric with a budget, not a set-and-forget config, since a few bad cheap answers widen the criteria and six months later 60% of traffic may hit the premium model; and retries concentrate on escalated, mid-chain calls, so worst-case retry spend belongs in the model. The evidence in the existing note frames routing as one of the levers in managing fixed-human-cost: compute the price gap, compute the judge tax, and the new source adds the third input, the escalation rate, which must be estimated from a traffic sample rather than copied from an example. Before enabling routing, sample real traffic to estimate the easy/hard split, run a 50-prompt eval from your own prompts with a quality floor per tier, read the per-request routing logs, and plan against the top of the cost band rather than the average (see: public eval headlines hide reliability, grader noise, and single-shot limits). Route a slice of traffic first; if the real mix is 90% frontier-worthy, pick a single model instead.

## Where it comes from

- [[notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|How many of your agent's calls actually need a frontier model?]]
- [[notes-on-auto-router-for-llms-when-automatic-model-routing-pays-off|Auto Router for LLMs: When Automatic Model Routing Pays Off]]
- [[notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|LLM Model Routing: Cost Optimization Without the Quality Hit]]

## What this builds on

- [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]

## How it relates

- Extends [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]: A builds on B’s routing lever and adds a concrete condition/mechanism: the price gap must cover the judge tax while escalation stays low and measurable.

## Referenced by

- Extended by [[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|Tight price gaps make the evaluation trust tax erase routing savings]]: Note A builds on Note B’s price-gap/judge-tax arithmetic by adding in-environment evaluation, per-model monitoring, and audit-trail requirements.

## Entities mentioned

- [[Entities/Concept/classifiers|classifiers]] (Concept)
- [[Entities/Concept/judge-tax|judge tax]] (Concept)
- [[Entities/Method/50-prompt-eval|50-prompt eval]] (Method)
- [[Entities/Method/model-routing|Model routing]] (Method)
- [[Entities/Tool/gemini-2.5-flash|Gemini-2.5-Flash]] (Tool)
- [[Entities/Tool/sonnet|Sonnet]] (Tool)
- [[Entities/Metric/escalation-rate|escalation rate]] (Metric)
