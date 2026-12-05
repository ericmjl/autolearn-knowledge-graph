---
title: "JudgeBench"
---

JudgeBench is a benchmark across 20 NLP tasks and 11 judge models that measures agreement and kappa for LLM-as-judge models, spreading the cohort over 60.4 pp of kappa.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|Notes on: LLM Judges Are Measurement Systems, Not Oracles \| OpenTrain AI]] — "JudgeBench found many strong judges, including GPT-4o, perform only slightly better than random guessing on harder response pairs."
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "JudgeBench spreads the cohort over 60.4 pp of kappa versus 13.5 pp on MT-Bench"

## Relations

- contrasts with [[Entities/Dataset/mt-bench|MT-Bench]] — "JudgeBench spreads the cohort over 60.4 pp of kappa versus 13.5 pp on MT-Bench, a 4.5x sharper discriminator." ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- used to evaluate [[Entities/Tool/gpt-4o|GPT-4o]] — "JudgeBench found many strong judges, including GPT-4o, perform only slightly better than random guessing on harder response pairs." ([[Source Notes/notes-on-llm-judges-are-measurement-systems-not-oracles-opentrain-ai|Notes on: LLM Judges Are Measurement Systems, Not Oracles \| OpenTrain AI]])
- used to evaluate [[Entities/Tool/llama-3.3-70b|Llama 3.3 70B]] — "the largest shift is Llama 3.3 70B moving 15 positions (MT rank 5 to JudgeBench rank 19)" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- used to evaluate [[Entities/Tool/qwen-3-8b|Qwen 3 8B]] — "Qwen 3 8B achieves 0.992 test-retest reliability while exhibiting position bias of 0.192 and the third-lowest JudgeBench kappa (0.289)" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
