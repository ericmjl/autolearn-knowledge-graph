---
title: "golden set"
---

A golden set is a curated, versioned collection of cases, such as real production inputs with reviewed expected outputs or human-adjudicated cases, used as a fixed reference for regression checks, calibration and deploy gates.

**Type:** Concept  
**Also called:** Golden sets, golden-set  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]] — "A judge calibrated once on last year's golden set is not calibrated"
- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "the golden set ages while the gate stays green"
- [[Evergreen Notes/golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]] — "Golden sets built from production traffic beat benchmarks built from imagined edge cases"
- [[Evergreen Notes/held-out-tool-tests-not-end-to-end-scores-prove-tool-selection-quality|Held-out tool tests, not end-to-end scores, prove tool-selection quality]] — "promote every degraded live session back into the golden set"
- [[Source Notes/notes-on-building-trust-in-ai-agents-a-production-ready-evaluation-framework-with-amazon-bedrock|Notes on: Building trust in AI agents: A production-ready evaluation framework with Amazon Bedrock AgentCore \| Amazon Web Services]] — "At each level (tool, agent, multi-agent) a golden set is built from production-derived, failure-derived, and synthetic sources"
- [[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]] — "Online instrumentation catches regressions the golden set misses."
- [[Source Notes/notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Notes on: Part 2: Evals as a deployment gate — and how to know when they drift]] — "feed failures back into the golden set"
- [[Source Notes/notes-on-performance-drift-in-agent-systems|Notes on: Performance Drift in Agent Systems]] — "**A golden set is the only absolute reference when everything else drifts.**"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "a dataset health dashboard comparing a recent production window against the golden set"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "it stays true only while the team re-measures it on a golden set"
- [[Evergreen Notes/frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]] — "the golden set, 100-500 human-adjudicated cases frozen at least six months"

## Relations

- depends on [[Entities/Concept/real-failures|real failures]] — "the golden set is a maintained asset, refreshed on a schedule with real failures from production" ([[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]])
- improves on [[Entities/Concept/benchmarks-built-from-imagined-edge-cases|benchmarks built from imagined edge cases]] — "Golden sets built from production traffic beat benchmarks built from imagined edge cases" ([[Evergreen Notes/golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]])
- depended on by [[Entities/Dataset/replay-datasets|replay datasets]] — "a held-out set of inputs from the golden set where the correct answer is already known is scored against what the tool actually returns, then the validated answers are frozen into a replay dataset the agent sees during the gate" ([[Source Notes/notes-on-building-trust-in-ai-agents-a-production-ready-evaluation-framework-with-amazon-bedrock|Notes on: Building trust in AI agents: A production-ready evaluation framework with Amazon Bedrock AgentCore \| Amazon Web Services]])
- depended on by [[Entities/Concept/tolerance|tolerance]] — "the tolerance to set on it is a recall number, not an accuracy number, and it stays true only while the team re-measures it on a golden set." ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])
- improved on by [[Entities/Method/online-instrumentation|online instrumentation]] — "Online instrumentation catches regressions the golden set misses." ([[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
