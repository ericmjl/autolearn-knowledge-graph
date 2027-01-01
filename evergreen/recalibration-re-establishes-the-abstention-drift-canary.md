---
type: "evergreen"
title: "Recalibration re-establishes the abstention-drift canary"
created_at: "2027-01-01T02:04:20Z"
updated_at: "2027-01-01T02:04:20Z"
inputs: ["notes-on-llm-as-a-judge-calibration-interview-questions-and-scenario-answers", "abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale"]
provenance_urls: ["https://qabattle.com/blog/llm-judge-calibration-interview-questions-scenarios", "https://arxiv.org/html/2606.00093", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["What happens to the abstention-drift canary when the judge is retrained or recalibrated - does it reset, or does the drift signal survive the recalibration?"]
---

# Recalibration re-establishes the abstention-drift canary

Agent synthesis

Recalibration does not reset the abstention-drift canary in place: the canary has to be re-established on a stable bridge subset after any judge change, because the change itself can re-enter the drift lineages.

The mechanism is in the change-control loop. The [[notes-on-llm-as-a-judge-calibration-interview-questions-and-scenario-answers|interview-questions source]] names rubric, judge prompt, model, output format, domain mix, and application behavior as the recalibration triggers, and it requires drift diagnosis to compare four lineages (judge, rubric, application distribution, reference context) before recalibration. That discipline answers the question of what happens to [[abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale|the abstention-drift canary]] across a recalibration: a recalibrated judge does not certify the drift away. The old covered accuracy may still hold on current traffic, and the abstention share may look flat on the fresh calibration set, while the drift actually originates in the reference context or the domain mix and survives the prompt fix.

The [[notes-on-llm-as-a-judge-calibration-interview-questions-and-scenario-answers|interview-questions source]] keeps the rare-failure pool stable across judge changes: a stable bridge subset is retained for comparison, and the monitoring side leans on a sentinel set plus blinded human review with disagreement tracked by rubric criterion, language, task family, and output form. Reading the abstention rate against that stable comparison is how the team separates "the judge change fixed the drift" from "the calibration set hid it".

The practical consequence is that recalibration is a re-measurement, not a stamp. After any recalibration, re-run the bridge subset and the sentinel set, compare abstention and disagreement by criterion and slice, and demand that the abstention share return to its pre-drift band before a release gate re-opens. The canary survives the recalibration only when that re-measurement holds.

## Where it comes from

- [[notes-on-llm-as-a-judge-calibration-interview-questions-and-scenario-answers|LLM-as-a-Judge Calibration Interview Questions and Scenario Answers]]

## What this builds on

- [[abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale|Abstention drift is the leading canary for judge reliability at scale]]
