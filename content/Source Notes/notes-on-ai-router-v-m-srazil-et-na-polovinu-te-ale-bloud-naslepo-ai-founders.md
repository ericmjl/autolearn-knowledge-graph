---
type: "source-note"
title: "Notes on: AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders"
raw: "ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders"
url: "https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/"
created_at: "2026-12-05T00:02:39Z"
updated_at: "2026-12-05T00:02:39Z"
created: "2026-12-05T00:02:39Z"
date: "2026-12-05"
---
- Archived full text: [[ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Full archived text, with credits]]
- Link: <https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/>

## What it says

A team halved AI inference costs with a pre-sorting classifier that sent easy queries to a cheap model and hard ones to a frontier model; after three months, customer satisfaction slid and nobody could explain why, because the classifier had been silently misrouting since roughly week two as production traffic drifted from the traffic it was trained on. The article argues for replacing pre-sorting with confidence-based escalation, where the cheap model attempts the query first and a confidence score decides whether the answer ships or escalates. The pattern is now official policy in vLLM Semantic Router v0.3 (Themis, June 5, 2026), and the article's central point is that a confidence threshold is an uncoupled policy you tune, while a classifier is bound to a specific model roster and goes stale silently when the roster changes.

## Claims drawn from this source

- **Pre-sorting classifiers fail silently.** A classifier does not crash when it stops working; it degrades gradually, misrouting a growing share of queries while it keeps sorting with full confidence, and nothing in the pipeline notices until customer satisfaction slides months later.
- **Teams that instrument cost only watch the invoice, not routing accuracy.** The team that hit the savings dashboard had instrumented cost but never routing accuracy, so the drift was discovered on a satisfaction chart, not on a routing metric.
- **Confidence-based escalation moves the routing decision after generation.** The cheap model attempts the query first; only then does a confidence score (logprob margin, hybrid score, or self-verification pass) decide whether the answer ships or the query escalates to a stronger model.
- **Unfamiliar queries trigger automatic escalation.** An unfamiliar query does not get labeled easy and shipped wrong; the cheap model's confidence collapses on contact with it and the request escalates automatically, so the cost of that turn rises but the failure mode does not.
- **vLLM Semantic Router v0.3 formalizes escalation as a named loop.** The v0.3 Themis release (June 5, 2026) names the pattern a Confidence loop: try the cheaper candidate, score it, escalate to the next candidate only if the score misses a threshold, with thresholds, failure behavior, and stopping conditions exposed as tunable router policy rather than buried in a team's internal script.
- **Confidence escalation is model-agnostic while a classifier is not.** A classifier is trained against a specific roster of models and its calibration goes stale silently when either the cheap or frontier tier is swapped, the same way it goes stale under traffic drift; confidence escalation does not care which model produced the candidate answer because every model in the roster generates its own confidence signal per request.
- **A router that fails loud is the only router you can operate.** The article's prescription is to own the failure mode instead of hiding it behind a classifier that cannot tell you when it is wrong; a router that escalates when it cannot verify is the only kind that is reliable at 3am.

## Entities mentioned

- [[Entities/Concept/classifiers|classifiers]] (Concept)
- [[Entities/Concept/confidence-loop|Confidence loop]] (Concept)
- [[Entities/Concept/roster-of-models|roster of models]] (Concept)
- [[Entities/Concept/traffic-drift|traffic drift]] (Concept)
- [[Entities/Method/confidence-escalation|confidence escalation]] (Method)
- [[Entities/Tool/vllm-semantic-router-v0.3|vLLM Semantic Router v0.3]] (Tool)
- [[Entities/Metric/customer-satisfaction|customer satisfaction]] (Metric)
- [[Entities/Metric/routing-accuracy|routing accuracy]] (Metric)
- [[Entities/Metric/satisfaction-chart|satisfaction chart]] (Metric)
- [[Entities/Organization/ai-founders|AI Founders]] (Organization)
