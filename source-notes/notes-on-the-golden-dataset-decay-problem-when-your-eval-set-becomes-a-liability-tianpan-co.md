---
type: "source-note"
title: "Notes on: The Golden Dataset Decay Problem: When Your Eval Set Becomes a Liability - TianPan.co"
raw: "the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co"
url: "https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability"
created_at: "2026-12-20T16:04:17Z"
updated_at: "2026-12-20T16:04:17Z"
---

# Notes on: The Golden Dataset Decay Problem: When Your Eval Set Becomes a Liability - TianPan.co

- Source: [[the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability>

## What it says

The source argues that golden eval sets decay quietly rather than failing loudly, through prompt leakage, cherry-picked composition, and label schema ossification. It describes the signals that surface staleness (score ceiling creep, embedding distribution divergence, judge calibration drift, failure mode coverage gaps), the interventions that maintain an eval set (expiry tagging, production sampling, contamination checks, versioned splits), and trigger-based maintenance cadences that fire when the prompt, model, or retrieval configuration changes, when production failure rate rises 10-15% without an eval pass-rate change, when embedding divergence crosses a baseline threshold, or when a new query surface ships.

## Claims drawn from this source

- **Eval sets decay through prompt leakage, cherry-picked composition, and label schema ossification.** Every prompt tweak and system-message adjustment against the same golden set implicitly optimizes toward those cases. New examples get added because they resemble recent failures, skewing the set away from the long tail. Label schema ossification happens when the definition of correct is frozen long after the users' expectations have moved.
- **Score ceiling creep is the earliest warning signal.** When the pass rate climbs steadily toward 90%+ without corresponding improvement in user outcomes, the benchmark can no longer distinguish system improvement from better gaming of the eval. Public benchmarks show the same pattern: frontier models exceed 90% on HumanEval and GSM8K.
- **Embedding distribution divergence is the more rigorous staleness check.** Embed the golden eval examples and embed a random sample of recent production queries, then compute Jensen-Shannon divergence or plot clusters. The check can run automatically weekly against a rolling production sample.
- **Judge calibration drift is detected by re-scoring 50 cases with a domain expert.** Periodically take 50 cases from the eval set and have a domain expert re-score them manually. If agreement with the LLM judge drops below ~80%, either the judge has drifted or the criteria embedded in its prompt no longer match expert intuition.
- **Failure mode coverage gaps are the most actionable signal.** Engineer failures in production get tagged by root cause, and each root cause type is tracked against the eval set. A root cause type appearing repeatedly in production with zero eval coverage indicates a systematic blind spot.
- **Expiry tagging and production sampling keep the set honest.** Tag each example with a creation date and an expiry date, typically 90 days, and re-validate before expiry. A daily production sampling job pulls 50 random queries, scores them with the LLM judge, and flags uncertain cases to a review queue.
- **Contamination checks and versioned splits prevent silent corruption.** Before a significant prompt change, compute embedding similarity between the modified prompt and each eval example, and run a continuation test where the model completes the beginning of a query. Maintain a fixed holdout never touched for iteration, plus a rotation pool refreshed from production sampling.
- **Trigger-based maintenance beats fixed schedules.** Rebuild or rotate the eval set when the system prompt, model, or major retrieval config changes; when the production failure rate rises 10-15% without a corresponding eval pass-rate change; when embedding divergence crosses a healthy-baseline threshold; or when a new query surface or user persona ships.
