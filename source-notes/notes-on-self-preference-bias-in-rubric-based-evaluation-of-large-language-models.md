---
type: "source-note"
title: "Notes on: Self-Preference Bias in Rubric-Based Evaluation of Large Language Models"
raw: "self-preference-bias-in-rubric-based-evaluation-of-large-language-models"
url: "https://arxiv.org/abs/2604.06996"
created_at: "2026-12-14T05:03:10Z"
updated_at: "2026-12-14T05:03:10Z"
---

# Notes on: Self-Preference Bias in Rubric-Based Evaluation of Large Language Models

- Source: [[self-preference-bias-in-rubric-based-evaluation-of-large-language-models]]
- Link: <https://arxiv.org/abs/2604.06996>

## What it says

The authors present the first study of self-preference bias (SPB) in rubric-based evaluation, where judges issue binary verdicts on individual criteria instead of holistic scores or rankings. Using IFEval and LiveCodeBench (programmatically verifiable rubrics), they show SPB persists even when criteria are objective: when the generator fails a rubric, judges can be more than 50% more likely to mark it satisfied when the output is their own. On HealthBench, a medical chat benchmark with subjective rubrics, SPB skews model scores by up to 10 points. Negative rubrics and subjective topics like communication and emergency referrals are particularly susceptible. Ensembling multiple judges helps mitigate SPB but does not eliminate it. (Captured at abstract level only; the full text was not captured.)

## Claims drawn from this source

- **First study of SPB in rubric-based evaluation.** The paper is the first study of self-preference bias in rubric-based evaluation, an increasingly popular benchmarking paradigm where judges issue binary verdicts on individual evaluation criteria rather than holistic scores or rankings.
- **SPB persists even with objective criteria.** Using IFEval and LiveCodeBench, benchmarks with programmatically verifiable rubrics, the authors show SPB persists even when evaluation criteria are entirely objective: among rubrics where generators fail, judges can be more than 50% more likely to incorrectly mark them as satisfied when the output is their own.
- **Ensembling mitigates but does not eliminate SPB.** Ensembling multiple judges helps mitigate SPB, but without fully eliminating it, similarly to other evaluation paradigms.
- **HealthBench shows score skew up to 10 points.** On HealthBench, a medical chat benchmark with subjective rubrics, SPB skews model scores by up to 10 points, a potentially decisive margin when ranking frontier models.
- **Negative rubrics and subjective topics drive SPB.** Across their analysis, negative rubrics and subjective topics like communication and emergency referrals are particularly susceptible to SPB.
