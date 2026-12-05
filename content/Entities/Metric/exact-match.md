---
title: "exact match"
---

Exact match is a metric used to score outputs and judge agreement. It can slide even when pass rate stays high, and it overstates chance-corrected judge agreement by 33-41 points.

**Type:** Metric  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "exact match slides from 0.942 to 0.913"
- [[Evergreen Notes/multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|Multi-agent debate separates ambiguity from misinformation in RAG]] — "scores 32.60 exact match"
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511"

## Relations

- contrasts with [[Entities/Method/kappa|kappa]] — "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- part of [[Entities/Method/minimum-viable-validation-protocol|Minimum Viable Validation Protocol]] — "The recommended Minimum Viable Validation Protocol: chance-correct, swap positions, replicate, cross-validate, audit the paradox. Before deploying a judge: report Cohen's kappa or Krippendorff's alpha alongside exact match" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
