---
title: "agreement"
---

Agreement is a metric for how closely a judge's scores track human labels; it is used to trigger re-calibration, gate alerts and release, and is checked against thresholds such as 0.6/0.7 or 0.8.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]] — "Calibration drift, agreement between the judge and humans decaying more than 0.05, triggers immediate re-calibration"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "judge calibration (agreement >= 0.8, verified within 30 days)"

## Relations

- measured by [[Entities/Metric/matthews|Matthews]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measured by [[Entities/Metric/rank-correlation|rank correlation]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measures [[Entities/Concept/calibration-drift|Calibration drift]] — "Calibration drift, agreement between the judge and humans decaying more than 0.05, triggers immediate re-calibration" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measures [[Entities/Concept/judge-calibration|judge calibration]] — "judge calibration (agreement >= 0.8, verified within 30 days)" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
