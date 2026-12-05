---
title: "weekly strata"
---

Weekly strata is a sampling pattern that pulls traces in weekly batches, samples within each week proportionally and oversamples rare classes so a kappa outside last week's interval signals drift.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]] — "Pull traces in weekly strata"

## Relations

- improves on [[Entities/Method/naive-sampling|naive sampling]] — "Naive sampling breaks over time: a factual-accuracy judge went from kappa 0.61 on dev to 0.39 three weeks later after the input distribution shifted. Pull traces in weekly strata" ([[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
