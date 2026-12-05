---
title: "MT-Bench"
---

MT-Bench is a benchmark used to evaluate LLM-as-a-judge models, where raw agreement and Cohen's kappa are compared. It is one of the benchmarks in large-scale judge-model evaluations.

**Type:** Dataset  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]] — "On MT-Bench, the gap between raw agreement and Cohen's kappa runs 33.8 to 41.3 percentage points"
- [[Source Notes/notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|Notes on: LLM Judges Are Measurement Systems, Not Oracles \| OpenTrain AI]] — "MT-Bench could preserve rough ranking order while failing much harder on separability."
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "run across MT-Bench, JudgeBench, and RewardBench"

## Relations

- contrasts with [[Entities/Dataset/judgebench|JudgeBench]] — "JudgeBench spreads the cohort over 60.4 pp of kappa versus 13.5 pp on MT-Bench, a 4.5x sharper discriminator." ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- measured by [[Entities/Metric/separability|separability]] — "MT-Bench could preserve rough ranking order while failing much harder on separability." ([[Source Notes/notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|Notes on: LLM Judges Are Measurement Systems, Not Oracles \| OpenTrain AI]])
- used to evaluate [[Entities/Tool/gemini-3.1-pro|Gemini 3.1 Pro]] — "On MT-Bench, every judge in the cohort shows kappa deflation of 33.8-41.3 percentage points (cohort mean 38.6 pp); the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511." ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- used to evaluate [[Entities/Tool/llama-3.3-70b|Llama 3.3 70B]] — "Seven of the 16 judges in the consistency protocol show position flip-rate increases of at least 1.5x from MT-Bench to JudgeBench (Llama 3.3 70B 3.3x, GPT-4o-mini 3.0x, GLM-5 2.4x)" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- used to evaluate [[Entities/Metric/test-retest-reliability|test-retest reliability]] — "The cohort mean test-retest reliability on MT-Bench is about 0.943" ([[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
