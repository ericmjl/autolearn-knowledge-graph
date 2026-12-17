---
type: "evergreen"
title: "Token signals stay green through drift; weighted fingerprints catch it"
created_at: "2026-12-17T02:11:29Z"
updated_at: "2026-12-17T02:11:29Z"
inputs: ["notes-on-your-llm-is-lying-to-you-silently-4-statistical-signals-that-catch-drift-before-users-do", "token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows"]
provenance_urls: ["https://dev.to/aiwithmohit/your-llm-is-lying-to-you-silently-4-statistical-signals-that-catch-drift-before-users-do-4cg2", "https://github.blog/ai-and-ml/github-copilot/improving-token-efficiency-in-github-agentic-workflows/", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you detect quality drift after quality gates pass while token signals stay stable?"]
---

# Token signals stay green through drift; weighted fingerprints catch it

Agent synthesis

Token signals can stay green while output quality silently erodes, so output quality needs its own weighted fingerprint layer. The per-run cost instrument records turns, tokens, and cost per run, yet cannot see whether the output is still good: a run that passes every gate can keep flat latency and flat error rates while precision drops. According to [[notes-on-your-llm-is-lying-to-you-silently-4-statistical-signals-that-catch-drift-before-users-do|the four-signal drift source]], that gap is a distributional problem. KL divergence on output token-length distributions catches structural drift (rolling 7-day baseline, 25-token bins, alert at 0.15, ~87% correlation with user-perceived quality drops across 12 deployments), embedding centroid drift catches semantic change (PCA to 64 dimensions, cosine below 0.82, ~11 days ahead of the first user ticket), an LLM-as-judge pipeline scores relevance, completeness, accuracy, formatting, and safety 1-5 with a 0.3 baseline-drop alert, and refusal-rate fingerprinting with cluster decomposition catches safety recalibration.

Weighted voting across the four signals yields ~AUC 0.93 (KL 0.25, embedding 0.30, judge 0.30, refusal 0.15). The payoff is concrete: a GPT-4 code pipeline at 50K requests/day moved from 19-day detection lag and 340 affected users to 3.2 days and 12 users after wiring the signals into a Kafka-to-Flink-to-PagerDuty pipeline with tumbling 1-hour and sliding 24-hour windows. [[token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows|The token-efficiency evergreen]] holds the cost side of the same system: deterministic pre-steps remove avoidable work and proxy-level logging keeps the residue visible. One completion-event stream feeds both halves, the cost instrument and the fingerprint layer.

Token-count trends are cost signals, not quality evidence. Start with KL divergence and refusal fingerprinting, both under $0.10/day combined, add embedding and judge scoring as budget allows, keep the 7-day rolling window from a validated known-good baseline, and treat every green dashboard as unverified quality (see: [[silent-model-swaps-hide-from-infrastructure-metrics-production-fingerprints-output|silent model swaps hide from infrastructure metrics]]).

## Where it comes from

- [[notes-on-your-llm-is-lying-to-you-silently-4-statistical-signals-that-catch-drift-before-users-do|Your LLM Is Lying to You Silently: 4 Statistical Signals That Catch Drift Before Users Do]]

## What this builds on

- [[token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows|Token efficiency comes from removing avoidable work, not from smaller context windows]]
