---
type: "evergreen"
title: "Judge validation is a recurring per-change gate plus a drift loop, not a launch check"
created_at: "2026-11-26T01:01:57Z"
updated_at: "2026-11-27T01:03:17Z"
inputs: ["notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow", "notes-on-the-lifecycle-of-llm-as-a-judge-for-large-scale-recommendation-explanations", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How often should claim-level faithfulness judges be re-validated, and what specific triggers should start a re-validation?", "How do calibration loops for eval judges degrade over time as production agents drift, and what maintenance cadence do production teams use?", "When should a calibrated judge be re-validated after the generator, prompt distribution, or catalogue changes, and what signals should trigger re-calibration?"]
links: [{"to": "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "rel": "extends", "why": "Note A builds on Note B's claim that judges need repeated re-validation and adds a concrete per-change/drift-loop mechanism, acceptance band, and release-gating scope."}, {"to": "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "rel": "extends", "why": "A builds on B’s calibration/re-calibration claim and adds the recurring per-change gate, drift loop, and acceptance-band mechanism."}]
created: "2026-11-26T01:01:57Z"
date: "2026-11-26"
---
Agent synthesis

Judge validation is a recurring per-change gate plus a drift loop, not a launch check. A judge calibrated at launch is quietly wrong within months when the model, prompt, tool, or policy shifts, so production teams run three loops: a pre-merge CI gate over a versioned golden set, a post-deploy loop that samples live traffic, and a learning loop that feeds production failures back into the dataset. The lifecycle source makes the mechanism concrete: a class-balanced, rationale-annotated benchmark of about 900 human-labeled explanations refreshed from live traffic, one tuned judge serving both the quality gate and the revision-loop critic, and a weekly human-in-the-loop loop that samples about 300 generated explanations stratified across served-without-revision, served-after-revision, and dropped outcomes, biased toward newer catalog items. The acceptance band is relative to human disagreement, not a fixed threshold: each explanation gets at least three raters, and the judge must score no worse than two standard deviations below the mean rater on each metric, computed on the full sample and separately on newly added titles, which turns the gate into a shift detector rather than a generic regression test. A sustained drop in the k=0 pass rate signals a generator-side regression rather than judge drift, and when drift fires the new rubric is staged behind a human review gate with the previous rubric retained for rollback. Raw agreement cannot carry this check either: chance-corrected agreement overstates reliability by 33 to 41 percentage points, and a stable judge can pass conventional validation while consistently measuring the wrong thing. (see: calibrated judges, not trusted ones, keep evaluation honest) Keep the calibration set frozen and versioned, gate releases on both the score and the validation evidence, and never read an output from an unvalidated judge as ground truth.

## Where it comes from

- [[notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Fix LLM Judge Consistency for Engineers: MVVP + MLflow | MLflow]]
- [[notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Continuous LLM Evaluation: A Practical Guide for Production Teams | MLflow]]
- [[notes-on-the-lifecycle-of-llm-as-a-judge-for-large-scale-recommendation-explanations|The Lifecycle of LLM-as-a-Judge for Large-Scale Recommendation Explanations]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Calibrated judges, not trusted ones, keep evaluation honest]]

## How it relates

- Extends [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]: Note A builds on Note B's claim that judges need repeated re-validation and adds a concrete per-change/drift-loop mechanism, acceptance band, and release-gating scope.
- Extends [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: A builds on B’s calibration/re-calibration claim and adds the recurring per-change gate, drift loop, and acceptance-band mechanism.

## Referenced by

- Extended by [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]: Note A builds on Note B’s recurring gate/drift-loop lifecycle and adds the component-trace and strategic-sampling detection/repair layer.

## Entities mentioned

- [[Entities/Concept/drift-loop|drift loop]] (Concept)
- [[Entities/Concept/human-review-gate|human review gate]] (Concept)
- [[Entities/Concept/judge-validation|Judge validation]] (Concept)
- [[Entities/Concept/tuned-judge|tuned judge]] (Concept)
- [[Entities/Method/human-in-the-loop-loop|human-in-the-loop loop]] (Method)
- [[Entities/Method/pre-merge-ci-gate|pre-merge CI gate]] (Method)
- [[Entities/Tool/mlflow|MLflow]] (Tool)
- [[Entities/Dataset/calibration-set|calibration set]] (Dataset)
- [[Entities/Dataset/versioned-golden-set|versioned golden set]] (Dataset)
- [[Entities/Metric/chance-corrected-agreement|chance-corrected agreement]] (Metric)
- [[Entities/Metric/k-0-pass-rate|k=0 pass rate]] (Metric)
- [[Entities/Metric/raw-agreement|Raw agreement]] (Metric)
