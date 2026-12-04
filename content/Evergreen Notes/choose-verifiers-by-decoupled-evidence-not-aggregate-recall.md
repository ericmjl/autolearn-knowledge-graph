---
type: "evergreen"
title: "Choose verifiers by decoupled evidence, not aggregate recall"
created_at: "2026-12-01T08:01:28Z"
updated_at: "2026-12-01T08:01:28Z"
inputs: ["notes-on-verification-trap-understanding-test-time-selection-failures-under-false-premises-in-code", "per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved"]
provenance_urls: ["https://aclanthology.org/2026.emnlp-main.157/", "https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How should a verifier be chosen when aggregate recall looks solved but per-question lift is brittle?"]
links: [{"to": "per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved", "rel": "extends", "why": "A builds on B’s per-question brittleness finding and adds the Verification Trap mechanism, premise-blindness, and a decoupled-evidence selection rule."}]
created: "2026-12-01T08:01:28Z"
date: "2026-12-01"
---
Agent synthesis

Aggregate recall over a verifier says almost nothing about which questions it will fail, and when the verifier shares the generator's premises the failure is structural rather than statistical. The mechanism is the Verification Trap: when generator and verifier share a false premise, the generator produces premise-consistent shortcuts and the verifier's tests inherit the same premise-level blind spot, reshaping verifier-visible candidate space away from hidden-test correctness, so the selector can pick a hidden-test-wrong candidate even when a hidden-test-correct program exists in the pool. The sampled per-question verification note shows the same blindness at the grading unit: mid-ranked configurations flip up to 28% of per-error outcomes between identical runs, and the best recall configuration (Codex 5.6 Sol, 99% recall) scores 0.72 AUROC on confidence discrimination while Fable 5 med, at lower recall, reaches 0.85. When both sources describe the same gap, choosing a verifier on aggregate lift picks the wrong tool. Grade the verifier on per-question lift, per-error flip rate, compounding-error drop, confidence AUROC, and premise-blindness: gold-free verifier-visible features predict the trap at 0.846 AUROC, and premise-agnostic robustness auditors recover substantial oracle headroom where coupled scaling recovers little. Keep a decoupled evidence channel (separate tests, separate auditor) rather than trusting verifier-visible verdicts produced under shared premises, and never pick the verifier a headline recall number recommends (see: per-question verification lift is brittle even when aggregate recall looks solved).

## Where it comes from

- [[notes-on-verification-trap-understanding-test-time-selection-failures-under-false-premises-in-code|Verification Trap: Understanding Test-Time Selection Failures under False Premises in Code Generation]]

## What this builds on

- [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|Per-question verification lift is brittle even when aggregate recall looks solved]]

## How it relates

- Extends [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|Per-question verification lift is brittle even when aggregate recall looks solved]]: A builds on B’s per-question brittleness finding and adds the Verification Trap mechanism, premise-blindness, and a decoupled-evidence selection rule.

## Entities mentioned

- [[Entities/Concept/aggregate-recall|aggregate recall]] (Concept)
- [[Entities/Concept/false-premise|false premise]] (Concept)
- [[Entities/Concept/verification-trap|Verification Trap]] (Concept)
- [[Entities/Concept/verifier-visible-verdicts|verifier-visible verdicts]] (Concept)
- [[Entities/Method/coupled-scaling|coupled scaling]] (Method)
- [[Entities/Method/decoupled-evidence-channel|decoupled evidence channel]] (Method)
- [[Entities/Method/gold-free-verifier-visible-features|gold-free verifier-visible features]] (Method)
- [[Entities/Method/premise-agnostic-robustness-auditors|premise-agnostic robustness auditors]] (Method)
- [[Entities/Tool/codex-5.6-sol|Codex 5.6 Sol]] (Tool)
- [[Entities/Tool/fable-5-med|Fable 5 med]] (Tool)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/per-question-lift|per-question lift]] (Metric)
