---
type: "evergreen"
title: "A golden set detached from live traffic becomes a green lie"
created_at: "2026-12-13T15:16:19Z"
updated_at: "2026-12-13T15:16:19Z"
inputs: ["notes-on-eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it", "golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases"]
provenance_urls: ["https://tianpan.co/blog/2026/04/19/eval-set-decay-benchmark-drift", "https://openrouter.ai/blog/tutorials/building-a-golden-eval-dataset-from-production-traffic/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do binary rubrics and a quarterly refresh protocol keep a production-traffic golden set from drifting or from overfitting to recent failures?"]
---

# A golden set detached from live traffic becomes a green lie

Agent synthesis

A golden set detached from live traffic becomes a green lie. According to [[notes-on-eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it|the new source note]], an eval set is a frozen snapshot of the user distribution at the moment it is built, and real traffic diverges from it in a directional, accelerating way: misleading green metrics, invisible failure classes, and benchmark saturation. The mechanism is not a model regression. The set stopped representing the traffic the model now serves.

The construction comes from [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|the golden-sets note]]: real production inputs, deduplicated and clustered toward the failures users hit, reviewed expected outputs under binary rubrics, run in CI, refreshed on a schedule, with a Git-diff-visible rubric so a pass-rate move stays attributable. According to [[notes-on-eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it|the new source note]], decay is measurable in the same space: production-eval semantic distance and coverage heatmaps point at query types with zero eval coverage, and PSI or KS tests on the same embeddings turn the measurement into an alert above roughly 0.2.

According to [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|the golden-sets note]], the set stays stable for regression deltas and refreshes quarterly, with no retirement of passing items. According to [[notes-on-eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it|the new source note]], the set is a living artifact: cases older than six months get retired, new samples are prioritized toward low-coverage, high-uncertainty, and production-failure regions, and the refresh runs monthly rather than on a release calendar. The synthesis is that binary rubrics hold a single case, not the population. The gate is a coverage statement: a pass rate bound to a frozen baseline, published with its coverage heatmap and eval version, says more than any per-case agreement number. A release that moves pass rates on a rotating set without those two numbers is a number without a denominator.

Run the coverage heatmap and the PSI check weekly, keep the regression baseline frozen for comparability, refresh the population monthly, retire stale cases, and publish the eval version next to the pass rate on every release.

## Where it comes from

- [[notes-on-eval-set-decay-why-your-benchmark-becomes-misleading-six-months-after-you-build-it|Eval Set Decay: Why Your Benchmark Becomes Misleading Six Months After You Build It - TianPan.co]]

## What this builds on

- [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]]
