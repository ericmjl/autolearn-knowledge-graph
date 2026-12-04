---
type: "evergreen"
title: "Judge calibration re-baselines on judge change, task-mix shift, or slice failure"
created_at: "2026-12-02T13:03:02Z"
updated_at: "2026-12-03T12:03:53Z"
inputs: ["notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces", "notes-on-analyzing-ai-model-behavior-in-production"]
provenance_urls: ["https://www.opentrain.ai/blog/llm-judge-reliability/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://scorable.ai/post/analyzing-ai-model-behavior-in-production"]
refutation_status: "untested"
answers_questions: ["How often should an evaluation calibration set be re-frozen and re-versioned, and what triggers a re-validation gate?", "What production-traffic signals should trigger a fresh human-labeled re-calibration sample for a judge, and how large should that sample be?"]
created: "2026-12-02T13:03:02Z"
date: "2026-12-02"
---
Agent synthesis

Judge calibration re-baselines on judge change, task-mix shift, or slice failure, not on a calendar. The calibration set measures a specific release distribution, so its freeze and re-versioning are event-driven: the moment any of those triggers fires, the versioned set, the pinned rubric, and the gating decision move together, and nothing else justifies an update. The new production-analysis note makes those events measurable. Calibration drift, agreement between the judge and humans decaying more than 0.05, triggers immediate re-calibration rather than waiting for the monthly cadence; score drift beyond two standard deviations from the trailing 8-week mean and slice-level regression with a flat aggregate force root-cause work; and the worked example relabels 40 of 80 examples after an upstream judge-model update, restoring agreement from 0.52 to 0.66. Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7, recomputed weekly against fresh labels, and every alert binds to an owner. The sampled measurement-systems note already pins that the set must match the release distribution including high-risk slices, with chance-corrected agreement plus separability reported rather than a single average score. Together, re-baseline on named events and gate on drift signals, with the calendar as a floor, not a trigger. (see: judges need recalibration when their model, prompt, or product changes) Provision alerts tied to the versioned tuple, relabel until agreement returns above threshold, and refuse to refresh a frozen set on schedule pressure.

## Where it comes from

- [[notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|LLM Judges Are Measurement Systems, Not Oracles | OpenTrain AI]]
- [[notes-on-analyzing-ai-model-behavior-in-production|Analyzing AI Model Behavior in Production]]

## What this builds on

- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]

## Referenced by

- Supported by [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]: B gives the mechanism/evidence that judge changes shift scoring behavior before aggregate metrics move, supporting A’s event-driven re-baseline and drift-signal gating.

## Entities mentioned

- [[Entities/Concept/calibration-drift|Calibration drift]] (Concept)
- [[Entities/Concept/judge-calibration|judge calibration]] (Concept)
- [[Entities/Concept/monthly-cadence|monthly cadence]] (Concept)
- [[Entities/Concept/re-calibration|re-calibration]] (Concept)
- [[Entities/Concept/slice-failure|slice failure]] (Concept)
- [[Entities/Concept/task-mix-shift|task-mix shift]] (Concept)
- [[Entities/Concept/upstream-judge-model-update|upstream judge-model update]] (Concept)
- [[Entities/Concept/versioned-tuple|versioned tuple]] (Concept)
- [[Entities/Metric/agreement|agreement]] (Metric)
- [[Entities/Metric/chance-corrected-agreement|chance-corrected agreement]] (Metric)
- [[Entities/Metric/matthews|Matthews]] (Metric)
- [[Entities/Metric/rank-correlation|rank correlation]] (Metric)
- [[Entities/Metric/separability|separability]] (Metric)
- [[Entities/Metric/single-average-score|single average score]] (Metric)
