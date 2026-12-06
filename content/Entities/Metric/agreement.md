---
title: "agreement"
---

Agreement is a measure of how closely a judge's scores match human raters, used to trigger re-calibration and to gate promotion.

**Type:** Metric  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]] — "Calibration drift, agreement between the judge and humans decaying more than 0.05, triggers immediate re-calibration"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "judge calibration (agreement >= 0.8, verified within 30 days)"
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "guaranteed over 80% agreement"
- [[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]] — "score the judge and measure agreement"
- [[Evergreen Notes/uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]] — "require agreement above an explicit floor"

## Relations

- measured by [[Entities/Metric/matthews|Matthews]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measured by [[Entities/Metric/rank-correlation|rank correlation]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measures [[Entities/Concept/calibration-drift|Calibration drift]] — "Calibration drift, agreement between the judge and humans decaying more than 0.05, triggers immediate re-calibration" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measures [[Entities/Concept/candidate-judge|candidate judge]] — "score the candidate judge under a fixed protocol (model id, prompt hash, temperature, pairwise order policy), require agreement above an explicit floor" ([[Evergreen Notes/uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]])
- measures [[Entities/Method/cascaded-selective-evaluation|Cascaded Selective Evaluation]] — "The 2024 'Trust or Escalate' paper proposed Cascaded Selective Evaluation: cheaper judges go first, stronger ones only when needed, with a statistical guarantee of agreement with human raters. On a Chatbot Arena subset it guaranteed over 80% agreement with almost 80% coverage using models as small as Mistral-7B." ([[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]])
- measures [[Entities/Concept/judge|judge]] — "score the judge and measure agreement" ([[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]])
- measures [[Entities/Concept/judge-calibration|judge calibration]] — "judge calibration (agreement >= 0.8, verified within 30 days)" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
