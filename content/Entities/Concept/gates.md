---
title: "gates"
---

Gates are checks or admission criteria used to validate agent work and releases, including independent checks at the seam and release gates that account for statistical uncertainty.

**Type:** Concept  
**Also called:** gate  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]] — "gates keyed to the onset beat an always-on final check"
- [[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]] — "The gate recovers the verifiable reward ordering at rho=0.94 across the 25-agent ladder"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "Gates must account for statistical uncertainty."
- [[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]] — "admitted by all seven gates"

## Relations

- depends on [[Entities/Concept/binomial-statistics|binomial statistics]] — "Gates must account for statistical uncertainty. The error of a pass-rate estimate follows binomial statistics" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- improves on [[Entities/Concept/always-on-final-check|always-on final check]] — "gates keyed to the onset beat an always-on final check" ([[Evergreen Notes/eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]])
- measured by [[Entities/Metric/rho|rho]] — "The gate recovers the verifiable reward ordering at rho=0.94 across the 25-agent ladder" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])
- contrasts with [[Entities/Method/runtime-judging|runtime judging]] — "Promote judge catches into gates during construction and reserve runtime judging for the semantic class." ([[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]])
- depended on by [[Entities/Method/calibrated-abstention|calibrated abstention]] — "Calibrated abstention is the one signal that reduces near-equal error. Declining pairs whose gate gap is within sampling noise halves error on the pairs it ranks (14.8%)." ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
