---
title: "Self-preference"
---

Self-preference is a judge bias in which a model favors its own outputs or drafts regardless of quality, often because it recognizes its own formatting and phrasing.

**Type:** Concept  
**Mentioned in:** 8 notes

## Notes that mention it

- [[Evergreen Notes/faithfulness-judges-inflate-familiar-outputs-regardless-of-which-model-wrote-them|Faithfulness judges inflate familiar outputs regardless of which model wrote them]] — "8 of 20 models showed positive self-preference in the earlier framework"
- [[Evergreen Notes/judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]] — "splits judge quality into discriminability and self-preference"
- [[Evergreen Notes/judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]] — "Measured by construction, 8 of 20 models show positive self-preference"
- [[Evergreen Notes/calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]] — "the self-preference screen catches one that favors its own outputs regardless of quality"
- [[Evergreen Notes/judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]] — "screen for discriminability and self-preference"
- [[Source Notes/notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]] — "self-preference FPR gap increases"
- [[Source Notes/notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges|Notes on: Self- and Other-Labels Induce Bidirectional Bias in LLM Judges]] — "the well-studied self-preference bias in LLM judges is confounded"
- [[Evergreen Notes/uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]] — "self-preference when the judge comes from the agent's own family"

## Relations

- evaluated on [[Entities/Dataset/gsm8k|GSM8K]] — "On GSM8K and QuALITY, self-preference FPR gap increases with easier questions" ([[Source Notes/notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]])
- measured by [[Entities/Metric/fpr|FPR]] — "self-preference FPR gap increases with easier questions" ([[Source Notes/notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]])
- contrasts with [[Entities/Concept/blind-evaluation|Blind evaluation]] — "Under blind evaluation self-preference disappears" ([[Source Notes/notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges|Notes on: Self- and Other-Labels Induce Bidirectional Bias in LLM Judges]])
- improved on by [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] — "Structured multi-dimensional forced-choice evaluation reduces self-preference by 31.5% on average" ([[Evergreen Notes/calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]])
- improved on by [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] — "Structured multi-dimensional forced-choice evaluation reduces self-preference bias by about 31.5% on average" ([[Evergreen Notes/faithfulness-judges-inflate-familiar-outputs-regardless-of-which-model-wrote-them|Faithfulness judges inflate familiar outputs regardless of which model wrote them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
