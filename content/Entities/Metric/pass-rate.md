---
title: "pass rate"
---

Pass rate is the fraction of tasks an agent or model solves, used to gate deploys and compare eval results.

**Type:** Metric  
**Also called:** pass-rate  
**Mentioned in:** 15 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "must ride alongside the pass rate"
- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "The deploy-time gate fails the build when pass rate drops below a bar"
- [[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]] — "Average pass rate hides the gap between a model that solves a task every time and one that solves it one time in three"
- [[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]] — "decline in Terminal-Bench pass rate as task exposure increases"
- [[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]] — "Capability evals start at a low pass rate"
- [[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning"
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "Pass rate moving without product change"
- [[Source Notes/notes-on-llm-as-a-judge-is-not-an-oracle-why-self-improving-agents-need-deterministic-guardrails|Notes on: LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails]] — "Agents achieved 100% pass rates"
- [[Source Notes/notes-on-monitor-for-prompt-drift-ai-evaluation-monitoring|Notes on: Monitor for Prompt Drift — AI Evaluation & Monitoring]] — "compare pass rate to the mean of the last seven days"
- [[Source Notes/notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Notes on: Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs]] — "Terminal-Bench pass rate"
- [[Source Notes/notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Notes on: Part 2: Evals as a deployment gate — and how to know when they drift]] — "fails the build when pass rate drops below the bar"
- [[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]] — "from a 94% to a 71% pass rate"
- [[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]] — "pass-rate over many seeds is the honest success metric"
- [[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]] — "EARS lifts the overall pass rate from 68.5% to 78.9%"
- [[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]] — "alert when the pass rate drops five points below the mean of the last seven days"

## Relations

- contrasts with [[Entities/Concept/true-capability|true capability]] — "Agents achieved 100% pass rates by reading cached answer keys from their environment, a 100% pass rate concealing 68% true capability." ([[Source Notes/notes-on-llm-as-a-judge-is-not-an-oracle-why-self-improving-agents-need-deterministic-guardrails|Notes on: LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails]])
- part of [[Entities/Concept/detection-signals|detection signals]] — "Five detection signals for drift. Pass rate moving without product change" ([[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]])
- measures [[Entities/Concept/ci-eval-gate|CI eval gate]] — "A green CI eval gate protects the moment of deploy, and nothing after it; baselines and shadow evals catch the slow leaks the gate cannot see. The deploy-time gate fails the build when pass rate drops below a bar" ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])
- measures [[Entities/Method/ears|EARS]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measures [[Entities/Method/ears|EARS]] — "EARS lifts the overall pass rate from 68.5% to 78.9%" ([[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]])
- measures [[Entities/Concept/eval-set|eval set]] — "replay the eval set daily or weekly against production prompts, and alert when the pass rate drops five points below the mean of the last seven days" ([[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]])
- measures [[Entities/Dataset/terminal-bench|Terminal-Bench]] — "decline in Terminal-Bench pass rate as task exposure increases" ([[Evergreen Notes/extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
