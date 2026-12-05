---
title: "Release gate"
---

A release gate is a binary check that blocks promotion when it fails, using evidence such as Pass^k, cost per successful task, capability and regression suites, reliability, trajectory, judge calibration, and economics rather than one-run success.

**Type:** Concept  
**Also called:** Release gates, release gates  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]] — "a release gate should consume the receipt, not the badge"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "Release gates are binary with a red gate blocking the promote."
- [[Source Notes/notes-on-llm-judge-groundedness-evaluation-calibration-protocol|Notes on: LLM Judge Groundedness Evaluation Calibration Protocol]] — "A release gate needs per-class metrics, intervals, calibration, and a human-review path."
- [[Source Notes/notes-on-stop-flaky-ai-agent-evals-from-gating-releases|Notes on: Stop Flaky AI Agent Evals From Gating Releases]] — "Release gates must separate trials from retries."
- [[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]] — "Release gates need Pass^k and cost per successful task, not one-run success"

## Relations

- contrasts with [[Entities/Concept/one-run-success|one-run success]] — "Release gates need Pass^k and cost per successful task, not one-run success" ([[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
