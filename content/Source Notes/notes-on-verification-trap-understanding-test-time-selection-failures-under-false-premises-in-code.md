---
type: "source-note"
title: "Notes on: Verification Trap: Understanding Test-Time Selection Failures under False Premises in Code Generation"
raw: "verification-trap-understanding-test-time-selection-failures-under-false-premises-in-code"
url: "https://aclanthology.org/2026.emnlp-main.157/"
created_at: "2026-12-01T08:01:08Z"
updated_at: "2026-12-01T08:01:08Z"
created: "2026-12-01T08:01:08Z"
date: "2026-12-01"
---
- Archived full text: [[verification-trap-understanding-test-time-selection-failures-under-false-premises-in-code|Full archived text, with credits]]
- Link: <https://aclanthology.org/2026.emnlp-main.157/>

## What it says

This EMNLP 2026 paper shows that test-time selection over sampled candidates fails when the generator and verifier share a false premise. The generator produces premise-consistent shortcuts, the verifier's evidence never exposes them, and the selector can pick a hidden-test-wrong program even when a hidden-test-correct one exists. The failure is predictable from verifier-visible features (a gold-free predictor reaches 0.846 AUROC), and decoupled evidence, such as premise-agnostic robustness auditors, recovers substantial oracle headroom while coupled scaling does not.

## Claims drawn from this source

- **Shared false premises couple generator and verifier through a mistaken belief.** When the generator and verifier share a false premise, the generator produces premise-consistent shortcuts, while the verifier supplies evidence that fails to expose them.
- **The selector can pick a hidden-test-wrong candidate.** The selector may choose a hidden-test-wrong candidate even when a hidden-test-correct program exists in the pool.
- **False premises degrade first-sample and selector-chosen correctness.** Across three code-generation benchmarks and five code models, false premises consistently degrade first-sample correctness, reduce selector-chosen correctness after 64-sample test-time selection, and amplify recoverable mis-selection.
- **Verifier-written tests inherit the premise-level blind spot.** Mechanistically, verifier-written tests inherit the premise-level blind spot, reshaping verifier-visible candidate space away from hidden-test correctness.
- **Verification Trap is predictable before hidden execution.** A lightweight gold-free predictor using verifier-visible features reaches 0.846 AUROC.
- **Decoupled evidence beats coupled scaling as mitigation.** Coupled scaling provides limited recovery, whereas premise-agnostic robustness auditors recover substantial oracle headroom.

## Entities mentioned

- [[Entities/Concept/decoupled-evidence|decoupled evidence]] (Concept)
- [[Entities/Concept/false-premise|false premise]] (Concept)
- [[Entities/Concept/hidden-test-wrong-candidate|hidden-test-wrong candidate]] (Concept)
- [[Entities/Concept/verification-trap|Verification Trap]] (Concept)
- [[Entities/Concept/verifier-visible-features|verifier-visible features]] (Concept)
- [[Entities/Method/coupled-scaling|coupled scaling]] (Method)
- [[Entities/Method/gold-free-predictor|gold-free predictor]] (Method)
- [[Entities/Method/premise-agnostic-robustness-auditors|premise-agnostic robustness auditors]] (Method)
- [[Entities/Method/test-time-selection|test-time selection]] (Method)
- [[Entities/Method/verifier-written-tests|verifier-written tests]] (Method)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Paper/emnlp-2026-paper|EMNLP 2026 paper]] (Paper)
