---
type: "source-note"
title: "Notes on: Canary evaluation for production AI agents: a practical guide"
raw: "canary-evaluation-for-production-ai-agents-a-practical-guide"
url: "https://prefactor.tech/blog/canary-evaluation-silent-drift-production-agents"
created_at: "2027-01-02T09:01:17Z"
updated_at: "2027-01-02T09:01:17Z"
---

# Notes on: Canary evaluation for production AI agents: a practical guide

- Source: [[canary-evaluation-for-production-ai-agents-a-practical-guide]]
- Link: <https://prefactor.tech/blog/canary-evaluation-silent-drift-production-agents>

## What it says

The article describes canary evaluation, a hybrid offline-online scoring pattern for production AI agents. It covers the three failure signatures that infrastructure metrics miss, the threshold math for tiered alerting, and the cost case for continuous scoring.

## Claims drawn from this source

- **Canary evaluation pairs daily offline golden-dataset replay with live-traffic sampling.** Maintain a golden dataset of representative requests with known-good answers; replay it daily against production model IDs and separately sample two to five percent of live traffic, scoring each trace against the same rubric with a judge model.
- **Daily offline replays catch regressions infrastructure metrics miss.** Getia Consulting's May 2026 field practice report found daily canary replays catch one to two silent regressions per quarter; JPMorgan deployed the pattern and caught regressions within hours rather than weeks.
- **Three failure signatures defeat latency and error-rate monitoring.** Context drift (upstream RAG/vector database changes shifting retrieval results), off-policy renegotiation (agents using their own past outputs as implicit training signal), and retrieval poisoning from document churn.
- **Cost tiering puts cheap checks on all traffic and expensive judge calls on flagged traces.** Noveum.ai's June 2026 case study ran groundedness checks on all traffic and expensive judge calls only on flagged traces; the customer support agent's hallucination score moved from 2.8 to 9.5 out of 10 and overall success rose from 84 to 95 percent.
- **Thresholds are set per request category, not globally.** Lloyds Banking Group's 2025-2026 deployment used a two percent drift from baseline to trigger investigation and a five percent drift to trigger a priority alert, calibrated with business teams on what degradation meant at the output level.
- **Tiered alerting runs from engineer review to circuit breaker.** Level one: score drops two to three percent below rolling seven-day baseline triggers engineer review with no pager. Level two: a five percent or more drop or a complete canary category failure triggers an on-call alert. Level three: a ten percent or more drop across two consecutive runs triggers automated rollback or a human override gate.
- **Golden dataset size is thirty to one hundred representative requests per category.** The guide recommends building the golden dataset first with scored reference answers agreed on by the team responsible for the outcome, then running a single offline replay to establish the baseline before instrumenting live sampling.
- **Canary replay costs two to four percent of daily inference cost.** Evaluation infrastructure costs ten to twenty-five percent of agent operating costs, and teams that skip it spend three to five times more on incident response; continuous scoring pays for itself when the fraction of affected transactions and the cost of a wrong outcome are multiplied.
