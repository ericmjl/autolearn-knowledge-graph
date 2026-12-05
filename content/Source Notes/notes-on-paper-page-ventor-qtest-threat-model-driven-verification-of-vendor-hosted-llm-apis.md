---
type: "source-note"
title: "Notes on: Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs"
raw: "paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis"
url: "https://huggingface.co/papers/2608.16391"
created_at: "2026-12-01T04:01:32Z"
updated_at: "2026-12-01T04:01:32Z"
created: "2026-12-01T04:01:32Z"
date: "2026-12-01"
---
- Archived full text: [[paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Full archived text, with credits]]
- Link: <https://huggingface.co/papers/2608.16391>

## What it says

Ventor-QTest audits hosted open-weight model APIs by formalizing hosted model routing as a stochastic process and running a composite black-box audit that needs no probability information from the target API. Its repeated-request component reconstructs a categorical output distribution from returned text counts and reports average fidelity loss (AFL), a null-bias-corrected, within-window mean coarsened-KL statistic; its long-sequence component reports extreme fidelity loss (EFL) from the empirical upper tail of a run-level reference-centered-surprisal statistic. Across route snapshots, AFL tracks logprob-derived comparators but correlates weakly with GPQA-Diamond accuracy, while pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases, which motivates reporting both statistics jointly when auditing long-horizon agentic tasks.

## Claims drawn from this source

- **Hosted model routing can be formalized as a stochastic process.** The paper formalizes hosted model routing as a stochastic process and proposes Ventor-QTest to audit it.
- **Ventor-QTest is a composite black-box audit that requires no probability information from the target API.** It needs no probability information from the target API and runs repeated and long-sequence probes against hosted open-weight model APIs.
- **The repeated-request component measures average fidelity loss (AFL).** Each frozen constrained context is sent to the target multiple times; a categorical output distribution is reconstructed from returned text counts, and AFL is reported as a null-bias-corrected, within-window mean coarsened-KL statistic.
- **The long-sequence component measures extreme fidelity loss (EFL).** Independent runs report EFL through the empirical upper tail of a run-level reference-centered-surprisal statistic.
- **AFL agrees linearly with a logprob-derived comparator.** Across three logprob-capable route conditions, AFL shows strong linear descriptive agreement with a logprob-derived coarsened-KL comparator.
- **EFL varies by route.** Across seven route snapshots, 20-run sequence probes reveal route-specific EFL variation.
- **AFL and EFL correlate weakly with GPQA-Diamond accuracy but EFL tracks Terminal-Bench decline.** AFL and EFL have little detectable route-level association with GPQA-Diamond accuracy; pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases.
- **AFL and EFL should be reported jointly, especially for long-horizon agentic tasks.** The results motivate reporting AFL and EFL jointly, particularly when auditing long-horizon agentic tasks.

## Entities mentioned

- [[Entities/Concept/hosted-model-routing|hosted model routing]] (Concept)
- [[Entities/Concept/long-horizon-agentic-tasks|long-horizon agentic tasks]] (Concept)
- [[Entities/Concept/stochastic-process|stochastic process]] (Concept)
- [[Entities/Method/composite-black-box-audit|composite black-box audit]] (Method)
- [[Entities/Method/logprob-derived-coarsened-kl-comparator|logprob-derived coarsened-KL comparator]] (Method)
- [[Entities/Method/long-sequence-component|long-sequence component]] (Method)
- [[Entities/Method/repeated-request-component|repeated-request component]] (Method)
- [[Entities/Tool/hosted-open-weight-model-apis|hosted open-weight model APIs]] (Tool)
- [[Entities/Tool/ventor-qtest|Ventor-QTest]] (Tool)
- [[Entities/Dataset/gpqa-diamond|GPQA-Diamond]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/afl|AFL]] (Metric)
- [[Entities/Metric/efl|EFL]] (Metric)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
