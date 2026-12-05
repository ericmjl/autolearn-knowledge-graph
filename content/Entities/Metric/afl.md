---
title: "AFL"
---

AFL is average fidelity loss, a null-bias-corrected, within-window mean coarsened-KL statistic that tracks logprob-derived comparators but correlates weakly with GPQA-Diamond accuracy.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "AFL tracks a logprob-derived coarsened-KL comparator yet shows little detectable route-level association with GPQA-Diamond accuracy"
- [[Source Notes/notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Notes on: Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs]] — "reports average fidelity loss (AFL)"

## Relations

- contrasts with [[Entities/Metric/efl|EFL]] — "AFL tracks a logprob-derived coarsened-KL comparator yet shows little detectable route-level association with GPQA-Diamond accuracy, while pronounced EFL coincides with a decline in Terminal-Bench pass rate" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])
- contrasts with [[Entities/Metric/efl|EFL]] — "AFL tracks logprob-derived comparators but correlates weakly with GPQA-Diamond accuracy, while pronounced EFL coincides with a decline in Terminal-Bench pass rate" ([[Source Notes/notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Notes on: Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs]])
- measured by [[Entities/Metric/coarsened-kl-statistic|coarsened-KL statistic]] — "reports AFL as a null-bias-corrected, within-window mean coarsened-KL statistic" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
