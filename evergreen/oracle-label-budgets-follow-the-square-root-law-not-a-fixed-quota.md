---
type: "evergreen"
title: "Oracle label budgets follow the square-root law, not a fixed quota"
created_at: "2026-12-30T12:07:48Z"
updated_at: "2026-12-30T12:07:48Z"
inputs: ["notes-on-causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems", "judge-validation-needs-fresh-per-policy-oracle-labels-not-a-change-event-checklist"]
provenance_urls: ["https://arxiv.org/html/2512.11150", "https://www.cimolabs.com/blog/agreement-not-calibration", "https://datrick.com/llm-as-judge-calibration-code", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How expensive is the fresh-oracle transport test, and what do teams do when the label budget is tight?"]
---

# Oracle label budgets follow the square-root law, not a fixed quota

Agent synthesis

Fresh per-policy oracle labels buy transport validity, and their budget follows a square-root law, not a fixed label quota. Per [[notes-on-causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems|the CJE source]], a 5% oracle slice reaches 99% pairwise ranking accuracy at 14x lower cost on 4,961 Arena prompts (94% on average across 5-50% oracle configurations), so the per-policy transport audit does not need a full oracle rerun. The audit runs a mean-residual test on a small oracle slice in each target policy; when the calibration share of total variance omega satisfies omega/(1-omega) above the ratio of oracle spend to surrogate spend, the run is under-investing in oracle labels, and the square-root law balances evaluation and calibration uncertainty under the cost constraint instead of matching a quota.

Calibration variance spans 0% at 100% oracle fraction to over 50% at 5%, so the honest confidence interval refits the calibration each time; a change-event checklist cannot see that drift. In [[judge-validation-needs-fresh-per-policy-oracle-labels-not-a-change-event-checklist|the transport-validation evergreen]], fresh per-policy oracle labels are the required instrument. The price tag comes from [[notes-on-causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems|the CJE source]]: a failed mean residual must recalibrate or refuse the level claim for that cell, never reuse last week's calibration.

(see: [[judge-validation-needs-fresh-per-policy-oracle-labels-not-a-change-event-checklist|transport must be audited per policy, not only re-checked when the configuration changes]]). Spend oracle labels until the variance share and the cost ratio balance, gate on the TTC >= 0.70 floor before trusting logged data, and refuse level claims instead of reusing a stale calibration.

## Where it comes from

- [[notes-on-causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems|Causal Judge Evaluation: Calibrated Surrogate Metrics for LLM Systems]]

## What this builds on

- [[judge-validation-needs-fresh-per-policy-oracle-labels-not-a-change-event-checklist|Judge validation needs fresh per-policy oracle labels, not a change-event checklist]]
