---
type: "source-note"
title: "Notes on: Model Routing Sounds Simple Until Production Proves Otherwise"
raw: "model-routing-sounds-simple-until-production-proves-otherwise"
url: "https://supergood.solutions/blog/model-routing-sounds-simple-until-production-proves-otherwise/"
created_at: "2026-12-19T23:02:24Z"
updated_at: "2026-12-19T23:02:24Z"
---

# Notes on: Model Routing Sounds Simple Until Production Proves Otherwise

- Source: [[model-routing-sounds-simple-until-production-proves-otherwise]]
- Link: <https://supergood.solutions/blog/model-routing-sounds-simple-until-production-proves-otherwise/>

## What it says

The author argues that routing requests to the cheapest capable model sounds solved on diagrams but breaks in production over ambiguous intent, silent cascade drift, and the confusion of routing with failover. The production-safe pattern tags intent at the call site, tracks escalation rate as a first-class canary, and keeps a quality signal beyond cost.

## Claims drawn from this source

- **Classifying by complexity proxies misses task fit.** Teams classify routing by token length, keyword match, or embedding distance; these measure surface features, not what actually requires reasoning. A two-sentence legal question is not simple.
- **Cascade drift fails silently on output-format changes.** A provider-side output formatting change can silently flip a schema validator, escalating 90% of traffic to the frontier model with no alert fired and no error log. TrueFoundry documented an engineer who cut his LLM bill 41%, then watched it triple the following week as a cheap model's output format changed and the verifier started failing on nearly every response.
- **Routing and failover share machinery but need separate logic.** Cost-optimized routing and availability fallback both use a candidate list and a dispatch policy, but the goals differ; teams that bolt them together end up with routers that silently send traffic to cheaper models during outage-adjacent degradation, when they actually need the opposite.
- **Tag intent at the call site, not at the router.** Application code that knows it is doing structured extraction versus open-ended generation should pass that as metadata (routing_hint), and not ask a classifier to infer what the code already knows.
- **Escalation rate is the canary for cascade drift.** In a model cascade, the percentage of requests escalating to a higher tier is the alerting metric: if it moves more than a few points without a traffic explanation, something upstream changed.
- **A quality signal is needed alongside a cost signal.** Routing on vibes ships a regression unnoticed; at minimum the router needs an offline eval set for the query types it classifies and a lightweight online judge (another model or a structured output validator) that samples live traffic and flags drift.
- **Start explicit; graduate to semantic routing only when proven.** Start with explicit task tags from application code, two or three model tiers, and escalation-rate alerting; treat the router as infrastructure with its own observability budget, and treat semantic routing as a last resort.
