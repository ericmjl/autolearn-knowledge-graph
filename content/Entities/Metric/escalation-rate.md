---
title: "escalation rate"
---

Escalation rate is a monitored metric for model routing: it tracks how often requests are escalated to a higher-tier model and is used to judge whether routing pays and to watch divergence and budget.

**Type:** Metric  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|A frozen canary settles model drift apart from input drift in minutes]] — "escalation rate, watched on both edges, is the single most useful signal"
- [[Evergreen Notes/model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]] — "Escalation rate is a monitored metric with a budget, not a set-and-forget config"
- [[Source Notes/notes-on-are-ai-agents-already-more-expensive-than-the-humans-they-replace-managed-code-blog|Notes on: Are AI agents already more expensive than the humans they replace? \| Managed Code Blog]] — "escalate hard cases while watching the escalation rate as the budget line"
- [[Source Notes/notes-on-confidence-thresholds-for-model-escalation-routing|Notes on: Confidence Thresholds for Model Escalation Routing]] — "Log the score distribution, escalation rate, and error rate on non-escalated answers, and re-tune on every change."
- [[Source Notes/notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit]] — "Escalation rate is the number that decides whether routing pays."
- [[Source Notes/notes-on-monitoring-judge-drift|Notes on: Monitoring Judge Drift]] — "Escalation rate, watched on both edges, is the single most useful signal."

## Relations

- depended on by [[Entities/Method/model-routing|Model routing]] — "Model routing pays only when the price gap between cheap and frontier models covers the judge tax and the escalation rate stays low and measurable." ([[Evergreen Notes/model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]])
- depended on by [[Entities/Method/routing|routing]] — "Escalation rate is the number that decides whether routing pays." ([[Source Notes/notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
