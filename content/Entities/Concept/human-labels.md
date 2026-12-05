---
title: "Human labels"
---

Human labels are human-provided ground-truth judgments used to calibrate and score LLM judges and evaluation systems, measuring agreement with people on live traffic.

**Type:** Concept  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]] — "A production faithfulness judge is calibrated against human labels and re-checked after every upgrade"
- [[Evergreen Notes/judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]] — "calibrate against human labels on a sample"
- [[Source Notes/notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Notes on: Continuous LLM Evaluation: A Practical Guide for Production Teams \| MLflow]] — "Airbnb runs virtual judges against a golden dataset, measures agreement with human labels"
- [[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]] — "with calibration against human labels and re-calibration after judge-model upgrades"
- [[Source Notes/notes-on-how-to-align-llm-judge-with-human-labels-a-hands-on-tutorial|Notes on: How to align LLM judge with human labels: a hands-on tutorial]] — "score the judge against human labels with classification metrics"

## Relations

- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "It treats the LLM judge and the golden set as maintained assets rather than one-off fixtures, with calibration against human labels and re-calibration after judge-model upgrades" ([[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
