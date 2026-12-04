---
type: "evergreen"
title: "Extreme fidelity loss, not average accuracy, exposes degraded hosted routing"
created_at: "2026-12-01T04:02:04Z"
updated_at: "2026-12-01T04:02:04Z"
inputs: ["notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis", "a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie"]
provenance_urls: ["https://huggingface.co/papers/2608.16391", "https://arxiv.org/abs/2607.20860", "https://www.fiddler.ai/blog/llm-routers-cost-vs-quality", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router"]
refutation_status: "untested"
answers_questions: ["How does a black-box backend audit extend to multi-provider routing where the served model varies per request?"]
links: [{"to": "a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie", "rel": "extends", "why": "Note A builds on Note B’s re-verification discipline and adds a new tail-focused fidelity mechanism."}]
created: "2026-12-01T04:02:04Z"
date: "2026-12-01"
---
Agent synthesis

Extreme fidelity loss, not average accuracy, exposes degraded hosted routing. Ventor-QTest separates average fidelity loss (AFL) from extreme fidelity loss (EFL): AFL tracks a logprob-derived coarsened-KL comparator yet shows little detectable route-level association with GPQA-Diamond accuracy, while pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases. A route can pass every mean check and still fail long-horizon agents.

The mechanism is stochastic routing plus a two-legged probe. The repeated-request component sends each frozen constrained context to the target multiple times, reconstructs a categorical output distribution from the returned text counts, and reports AFL as a null-bias-corrected, within-window mean coarsened-KL statistic. The long-sequence component runs independent 20-run probes and reports EFL through the empirical upper tail of a run-level reference-centered-surprisal statistic, exposing route-specific tail behavior even when the mean looks healthy. On seven route snapshots, EFL varied by route; on three logprob-capable route conditions, AFL agreed linearly with the logprob-derived comparator.

According to the sampled routing note, the other half is that the served-backend trail is a claim the gateway wrote, not an evidence base, and a black-box audit running inside the environment is the re-verification. Ventor-QTest extends that discipline down the tail. Identity and substitution checks answer who served the request; AFL and EFL answer whether the backend stayed faithful, and only the tail statistic predicts long-horizon failure. The synthesis says: a routing log, an accuracy board, and a fidelity audit are three different evidence types, and only the fidelity audit sees the EFL that Terminal-Bench exposes.

(see: a routing audit trail must be re-verified or it reports a lie). Operate the two together: verify the served backend on a self-sized black-box budget, then report AFL and EFL side by side, and gate long-horizon agentic workloads on EFL rather than on accuracy.

## Where it comes from

- [[notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs]]

## What this builds on

- [[a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]]

## How it relates

- Extends [[a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]]: Note A builds on Note B’s re-verification discipline and adds a new tail-focused fidelity mechanism.

## Entities mentioned

- [[Entities/Method/black-box-audit|black-box audit]] (Method)
- [[Entities/Tool/ventor-qtest|Ventor-QTest]] (Tool)
- [[Entities/Dataset/gpqa-diamond|GPQA-Diamond]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/afl|AFL]] (Metric)
- [[Entities/Metric/coarsened-kl-statistic|coarsened-KL statistic]] (Metric)
- [[Entities/Metric/efl|EFL]] (Metric)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
- [[Entities/Metric/reference-centered-surprisal-statistic|reference-centered-surprisal statistic]] (Metric)
