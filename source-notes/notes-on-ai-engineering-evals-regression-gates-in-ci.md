---
type: "source-note"
title: "Notes on: AI Engineering Evals: Regression Gates in CI"
raw: "ai-engineering-evals-regression-gates-in-ci"
url: "https://www.kunalganglani.com/blog/ai-engineering-evals-gates"
created_at: "2026-12-13T20:02:44Z"
updated_at: "2026-12-13T20:02:44Z"
---

# Notes on: AI Engineering Evals: Regression Gates in CI

- Source: [[ai-engineering-evals-regression-gates-in-ci]]
- Link: <https://www.kunalganglani.com/blog/ai-engineering-evals-gates>

## What it says

The author treats LLM apps as CI/CD systems: prompts, tool calls, and RAG pipelines are versioned APIs gated on a curated golden set, with failure budgets, contract tests for tool calling, shadow evals on live traffic, and a governance loop that refreshes the golden set without turning evals into a second product.

## Claims drawn from this source

- **Golden sets come from production logs and need versioned, stratified slices.** Curation starts with production logs, stratified into slices like common, long-tail, high-value, risky intents, and edge cases, plus adversarial slices (prompt injection, tool abuse). Label minimally, score intelligently, and version every dataset v1, v2, etc.
- **200-500 examples per major capability is enough signal, 1000+ for core workflows.** Below 100 examples, you are basically doing vibes; a core business workflow wants 1,000+ with slices. For PR gates, 200-500 examples keep the suite small and high-signal.
- **Failure budgets beat a single pass/fail metric.** A failure budget is an agreed allowance for regressions on a slice, similar to an SLO error budget in SRE, e.g. at most 2% absolute drop in task success on a checkout-support slice of n=250. Product signs off on the budget or the argument continues forever.
- **Shadow evals catch drift the golden set cannot.** Shadow evals tee a sample of live traffic to a parallel pipeline, redact PII, replay deterministically, judge offline and score deltas by slice, then block rollout if a slice crosses the failure budget. Weekly top failure cases move into an incoming bucket, monthly a subset is promoted to the golden set after labeling, quarterly slices are rebalanced and dead cases retired.
- **Drift signals come from four places.** Watch for a spike in fallback/deflection rate, an increase in tool error rate, an increase in no-relevant-context retrieval outcomes, and distribution shift in input lengths or languages. Drift monitoring is a simple governance loop, not a second product.
- **PR gates stay fast and cheap.** A PR gate must finish in under 10 minutes with 200-500 examples; nightly suites run 2,000-10,000 with slice reports, cheaper judge models for coarse scoring, caching of tool mocks and retrieval results, and time limits as failing infrastructure.
- **Rollback and kill switches bound the blast radius after deploy.** Have a kill switch that disables tool use, model pinning, deployable config versions with history, graceful degradation that returns I'm-not-confident, and a config rollback path that answers in under 5 minutes.
