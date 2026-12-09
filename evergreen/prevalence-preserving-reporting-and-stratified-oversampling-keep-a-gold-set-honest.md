---
type: "evergreen"
title: "Prevalence-preserving reporting and stratified oversampling keep a gold set honest"
created_at: "2026-12-09T11:09:37Z"
updated_at: "2026-12-09T11:09:37Z"
inputs: ["notes-on-building-human-adjudicated-gold-sets-for-llm-judge-calibration", "judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number"]
provenance_urls: ["https://qabattle.com/blog/human-adjudicated-gold-sets-llm-judge-calibration", "https://dev.to/maya_andersson_dev/calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory-d1d", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How should a judge-calibration set handle a minority class whose base rate drifts weekly, without the oversampling biasing the chance-correction denominator?"]
---

# Prevalence-preserving reporting and stratified oversampling keep a gold set honest

Agent synthesis

A gold set stays honest as a governed measurement asset, not as a sizing calculation frozen at launch. According to [[notes-on-building-human-adjudicated-gold-sets-for-llm-judge-calibration|the new source]], the set needs scope, sampling rules, reviewer qualifications, blind labeling, adjudication, versioning, and a decision policy for judge errors before any label is collected.

The mechanism is a two-view cut that never collapses into one headline. Preserve natural prevalence in one view and oversample rare critical failures in a second, tag each case's stratum so a balanced cut is never presented as production incidence, keep related cases grouped before splitting partitions, and report chance-corrected agreement alongside prevalence and confusion details, since chance-corrected values are hard to interpret when one label dominates. Reviewers label blind and independently, with at least two labels where disagreement matters, so remembered or anchored labels never enter the gold set. Calibration runs by error class with intervals at the operational boundary, a zero-critical-false-pass veto that is an example policy and never a proof of zero future risk, and slices lacking evidence marked unsupported rather than borrowed from other cases. A fixed sentinel subset tracks reviewer and judge drift between releases, and fresh production failures enter only through controlled intake after adjudication. Recalibration follows changes to the task, rubric, traffic mix, judge configuration, output schema, risk policy, or label guidance, not a calendar.

According to [[judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|the sampled rarest-class note]], the set must be sized by the minority class because kappa's chance-correction denominator collapses as chance agreement approaches 1, and rare classes are oversampled weekly. The two halves join: sizing says how many minority examples to label; governance says how to keep those labels honest while the base rate drifts. Sizing and governance are one loop, not two controls.

Size the set for the rarest class you care about, preserve the prevalence view and the enriched diagnostic view side by side, monitor the sentinel subset, and mark any slice without evidence unsupported instead of borrowing confidence from elsewhere.

## Where it comes from

- [[notes-on-building-human-adjudicated-gold-sets-for-llm-judge-calibration|Building Human-Adjudicated Gold Sets for LLM Judge Calibration]]

## What this builds on

- [[judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]]
