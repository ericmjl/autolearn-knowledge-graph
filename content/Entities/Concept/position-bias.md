---
title: "Position bias"
---

Position bias is a systematic bias in LLM-as-judge evaluation in which a judge favors the answer in position A; it is detected by running pairs in AB and BA order and counting flips.

**Type:** Concept  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]] — "a non-tie result exposes position bias"
- [[Source Notes/notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center|Notes on: A Practitioner's Guide to LLM-as-a-Judge Calibration on Amazon Bedrock \| AWS Builder Center]] — "position bias (<=0.04)"
- [[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]] — "Test-retest reliability above 0.95 can coexist with severe position bias."
- [[Source Notes/notes-on-llm-judge-bias-and-reliability-learnixo|Notes on: LLM Judge Bias and Reliability \| Learnixo]] — "position bias (GPT-4 judge prefers position A 65-75% of the time at equal quality)"
- [[Source Notes/notes-on-llm-judge-calibration-measure-correct-and-report-mlflow|Notes on: LLM Judge Calibration: Measure, Correct and Report \| MLflow]] — "Test position bias by running every pair in AB and BA order and counting flips"
- [[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]] — "Position bias flips up to 40% of verdicts on closely matched pairs."

## Relations

- part of [[Entities/Concept/llm-as-a-judge-evaluations|LLM-as-a-judge evaluations]] — "Learnixo catalogues four systematic biases in LLM-as-judge evaluation and their mitigations: position bias" ([[Source Notes/notes-on-llm-judge-bias-and-reliability-learnixo|Notes on: LLM Judge Bias and Reliability \| Learnixo]])
- contrasts with [[Entities/Concept/style-bias|style bias]] — "style bias coefficients of 0.10-0.76 dwarf position bias (<=0.04)" ([[Source Notes/notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center|Notes on: A Practitioner's Guide to LLM-as-a-Judge Calibration on Amazon Bedrock \| AWS Builder Center]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
