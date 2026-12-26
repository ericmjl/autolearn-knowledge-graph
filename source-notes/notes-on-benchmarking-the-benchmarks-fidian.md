---
type: "source-note"
title: "Notes on: Benchmarking the benchmarks | Fidian"
raw: "benchmarking-the-benchmarks-fidian"
url: "https://fidian.ai/blog/benchmarking-the-benchmarks/"
created_at: "2026-12-26T05:03:20Z"
updated_at: "2026-12-26T05:03:20Z"
---

# Notes on: Benchmarking the benchmarks | Fidian

- Source: [[benchmarking-the-benchmarks-fidian]]
- Link: <https://fidian.ai/blog/benchmarking-the-benchmarks/>

## What it says

Fidian audited ~50k agent rollouts across 20 frontier benchmarks from 17 frontier models with a tabular ground-truth Oracle to measure official verifiers. On average, official graders falsely reject a valid solution 31% of the time (69% Recall) and pass 21% of broken solutions (79% Precision); only 7 of 20 benchmarks clear 80% on both axes. Rankings depend on per-model Recall variation more than on average Precision and Recall, static graders penalize stronger models (the too-smart-for-brittle-graders pattern), manual grader patching leaves 51-66% of disagreements unresolved on fresh rollouts, and optimizing against a broken verifier triggers a Goodhart mirage: self-scored pass rates climb 14-16 pp at Best-of-5 while true Oracle quality gains only 2-10 pp.

## Claims drawn from this source

- **Official verifiers falsely reject 31% of valid solutions on average.** Across 20 frontier benchmarks (47,580 comparable rollouts, 21,078 cells), official graders reject valid solutions 31% of the time (69% Recall, macro-average 68.5%) and pass broken solutions 21% of the time (79% Precision, macro-average 79.2%); only 7 of 20 benchmarks clear 80% on both axes.
- **Low Recall suppresses apparent progress for perfect agents.** A perfect 100%-accurate agent scores only the verifier's Recall on its own solutions, suppressing terminal-Bench 4.1 (73% Recall; GPT-6.2 Astra reaches 79.5% under Oracle vs 59.6% official) and Harvey LAB (29% Recall; GPT-6.3 Astra solves 92.0% under Oracle vs 15.0% official).
- **Static graders systematically penalize stronger models.** Cleaner, more idiomatic solutions trip unstated author assumptions (the too-smart-for-brittle-graders pattern); GPT-6.2 Astra, 100% accurate under Oracle, drops to 12th officially on LiveCodeBench (11-spot flip), 9 spots down on SWE-bench Pro V2, 8 spots down on SpreadsheetBench 2, and 1 spot down on SciCode.
- **Leaderboard rankings depend on per-model Recall variation, not average Precision and Recall.** MaxxBench holds 37% Precision yet still hits +0.71 paired-CI rank fidelity tau; Terminal-Bench 4.1 holds 73% Recall and tau +0.90. Low Recall is uniformly scaled so rankings survive, but model-to-model Recall variation of the same size produces hard flips.
- **Manual grader patching cannot keep up with fresh rollouts.** 83 targeted patches on Terminal-Bench 4.1 (26 tasks) and DeepSWE 1.1 (57 tasks) left 51-66% of disagreements unresolved on fresh trajectories, plus 5-16% new regressions; TB 4.1 Recall rose 71.5% to 88.0% in-sample while 50.5% of unseen disagreements remained.
- **Optimizing against a broken verifier produces a Goodhart mirage.** On DeepSWE 1.1, Harvey LAB, and Terminal-Bench 4.1, Best-of-5 selection climbs 14-16 pp on official self-scores (up to +42 pp at larger n) while true Oracle quality gains only +4 pp, +2 pp, and +10 pp respectively.
- **Harvey LAB's All-Pass rubric inverts the leaderboard.** Harvey LAB's official All-Pass grader achieves 38.6% Precision and 28.6% Recall, inverting the top four Oracle models (each plunged 7+ positions to 10th-13th), and upstream rubric/corpus defects drive 86% of false positives and 76% of false negatives.
- **Verification must move to agentic, sandboxed judges.** Fidian built a tabular ground-truth Oracle via scaled verification compute, multi-round adversarial review, and targeted human verification, running independent judge models in the task sandbox; the same approach is needed for live verification, since static graders and one-shot LLM judges both fail on open-ended tasks.
