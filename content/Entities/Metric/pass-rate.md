---
title: "pass rate"
---

Pass rate is a metric for scoring evaluation outcomes, used in deploy-time gates and to compare how often a model solves a task; averages can hide per-task gaps.

**Type:** Metric  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "must ride alongside the pass rate"
- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "The deploy-time gate fails the build when pass rate drops below a bar"
- [[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]] — "Average pass rate hides the gap between a model that solves a task every time and one that solves it one time in three"
- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "decline in Terminal-Bench pass rate as task exposure increases"

## Relations

- measures [[Entities/Concept/ci-eval-gate|CI eval gate]] — "A green CI eval gate protects the moment of deploy, and nothing after it; baselines and shadow evals catch the slow leaks the gate cannot see. The deploy-time gate fails the build when pass rate drops below a bar" ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])
- measures [[Entities/Dataset/terminal-bench|Terminal-Bench]] — "decline in Terminal-Bench pass rate as task exposure increases" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
