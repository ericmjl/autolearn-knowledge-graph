---
type: "evergreen"
title: "Judge variance is a named-component budget problem, not a temperature problem"
created_at: "2026-12-21T19:12:51Z"
updated_at: "2026-12-21T19:12:51Z"
inputs: ["notes-on-hidden-measurement-error-in-llm-pipelines-distorts-annotation-evaluation-and-benchmarking", "quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers"]
provenance_urls: ["https://arxiv.org/html/2604.11581v3", "https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci", "https://tianpan.co/blog/2026-07-02-flaky-tests-poison-agent-loops", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["How do teams empirically decompose LLM-as-judge variance, and does temperature zero or repeat matrices actually remove it?"]
---

# Judge variance is a named-component budget problem, not a temperature problem

Agent synthesis

Judge variance becomes actionable when it is decomposed into named components; temperature zero and retry loops only hide it. The recipe has two steps: quantify each source of variance, then spend the budget where the decomposition says it buys precision.

Per [[notes-on-hidden-measurement-error-in-llm-pipelines-distorts-annotation-evaluation-and-benchmarking|the TEE source]], a crossed-random-effects linear mixed model splits the score into item, prompt, temperature, judge, and replication components, and a D-study projects the standard error of a grand mean under any proposed design. In the AILuminate demo (141 items, three judges, five prompt variants), the item-by-judge interaction accounts for 43.9% of total variance while prompt wording contributes 4%. Doubling items cuts variance by 38.7%, committing to a single judge adds 106%, and the gains flatten after roughly 1,000 calls: 49% smaller standard error at 9x the cost, only 3% more at 120x the cost. A pilot of ~180 calls (N>=30, V>=2, R>=3, under $1) identifies the dominant component.

Temperature zero does not fix any of this. Greedy decoding masks the variance sampling at T>0 would reveal: infrastructure nondeterminism shifted results by up to nine points even at temperature zero, and chain-of-thought decoding compounds early token choices into a single path. Single-configuration benchmarks also expose a gaming surface: with K=10 configurations reported, expected score inflation is 0.26 units on a 1-5 scale, and 73% of the exploitable variance traces to judge main effects, which developers control by choice of judge.

The quarantine-and-attribution discipline from [[quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers|quarantine and attribution]] names the per-case environment record, and per [[notes-on-hidden-measurement-error-in-llm-pipelines-distorts-annotation-evaluation-and-benchmarking|the TEE source]], the discipline scales to an aggregate plan: freeze the configuration, decompose the variance, and let a D-study, not a retry loop, decide where the budget goes.

Quarantine and attribute first, then decompose: run a small pilot, name the variance components, and hand the decision to a D-study (see: [[quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers|quarantine and attribution]]).

## Where it comes from

- [[notes-on-hidden-measurement-error-in-llm-pipelines-distorts-annotation-evaluation-and-benchmarking|Hidden Measurement Error in LLM Pipelines Distorts Annotation, Evaluation, and Benchmarking]]

## What this builds on

- [[quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers|Quarantine and attribution turn flaky judge scores into named failure layers]]
