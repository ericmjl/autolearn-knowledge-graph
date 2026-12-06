---
type: "evergreen"
title: "Re-calibrating a judge starts with labeled data, not criteria"
created_at: "2026-12-06T15:10:22Z"
updated_at: "2026-12-06T15:10:22Z"
inputs: ["notes-on-why-your-llm-evaluators-are-miscalibrated-and-the-data-first-fix-tianpan-co", "judges-need-recalibration-when-their-model-prompt-or-product-changes", "judge-validation-is-a-recurring-per-change-gate-not-a-launch-check"]
provenance_urls: ["https://tianpan.co/blog/2026/02/18/llm-evaluator-calibration-data-first-approach", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3"]
refutation_status: "untested"
answers_questions: ["What triggers re-calibration of a production judge beyond a weekly human-in-the-loop loop, and how does the team distinguish generator-side regressions from judge drift?"]
---

# Re-calibrating a judge starts with labeled data, not criteria

Agent synthesis

Re-calibrating a production judge starts with labeled data, not criteria. The trigger for re-calibration is not a weekly calendar event but any change to the judge model, the rubric, the prompt, or the production distribution, plus the drop in agreement between the judge and human reviewers. Criteria written before the data is read produce an evaluator that grades the model the team imagined, not the model that ships, so the first step of re-calibration is to label fresh outputs and let the failure modes become the criteria.

According to [[notes-on-why-your-llm-evaluators-are-miscalibrated-and-the-data-first-fix-tianpan-co|the new source note]], the workflow is label first, define second, validate third: 20 to 50 real outputs labeled pass or fail with no rubric, then criteria derived from the patterns that emerge, then a held-out test set scored once and cold. Binary labels beat multi-point scales because reviewers' cognitive effort on a 5-point scale lands on the adjacent-boundary call, and small ensembles of specialized evaluators beat one general judge because a failure localizes to a dimension. According to the existing re-calibration note, the trigger set is model, prompt or product changes, drift alerts, and a scheduled hold-out set plus fresh production failures, with the before-and-after delta as the gate.

The two ideas meet in the handoff: the trigger says when, the workflow says what to do next. A weekly human-in-the-loop loop and the judge-validation drift loop catch the two sides of a moved score: a sustained drop in the k=0 pass rate signals a generator-side regression, while a break in judge-versus-human agreement or a moved rubric version signals judge drift. Once the trigger fires, the team labels fresh production outputs, rebuilds the criteria from whatever patterns surface, re-validates against a held-out set, and re-runs the discriminability and agreement checks rather than trusting the old rubric. (see: the internal gate is the only thing that turns a public benchmark headline into signal)

Treat re-calibration as a triggered event with a fixed method, not a standing meeting: label fresh outputs, re-derive the criteria, re-validate on held-out data, and only then re-admit the judge to the gate.

## Where it comes from

- [[notes-on-why-your-llm-evaluators-are-miscalibrated-and-the-data-first-fix-tianpan-co|Why Your LLM Evaluators Are Miscalibrated — and the Data-First Fix - TianPan.co]]

## What this builds on

- [[judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]]
- [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]
