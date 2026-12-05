---
title: "pass rate"
---

Pass rate is a metric for how often an agent or model succeeds on tasks; it is used in eval gates, regression suites, and capability evals to judge performance and drift.

**Type:** Metric  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "must ride alongside the pass rate"
- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "The deploy-time gate fails the build when pass rate drops below a bar"
- [[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]] — "Average pass rate hides the gap between a model that solves a task every time and one that solves it one time in three"
- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "decline in Terminal-Bench pass rate as task exposure increases"
- [[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]] — "Capability evals start at a low pass rate"
- [[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning"
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "Pass rate moving without product change"

## Relations

- part of [[Entities/Concept/detection-signals|detection signals]] — "Five detection signals for drift. Pass rate moving without product change" ([[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]])
- measures [[Entities/Concept/ci-eval-gate|CI eval gate]] — "A green CI eval gate protects the moment of deploy, and nothing after it; baselines and shadow evals catch the slow leaks the gate cannot see. The deploy-time gate fails the build when pass rate drops below a bar" ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])
- measures [[Entities/Method/ears|EARS]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measures [[Entities/Dataset/terminal-bench|Terminal-Bench]] — "decline in Terminal-Bench pass rate as task exposure increases" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
