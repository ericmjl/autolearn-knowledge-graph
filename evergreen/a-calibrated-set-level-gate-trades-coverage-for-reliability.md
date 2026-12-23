---
type: "evergreen"
title: "A calibrated set-level gate trades coverage for reliability"
created_at: "2026-12-18T11:11:09Z"
updated_at: "2026-12-23T06:10:15Z"
inputs: ["notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context", "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval", "notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context-5cbdba"]
provenance_urls: ["https://www.techscience.com/cmc/online/detail/28681", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.techscience.com/cmc/v90n1/70078"]
refutation_status: "untested"
answers_questions: ["How do we validate a union-level sufficiency gate for multi-hop retrieval against human-built multi-hop gold labels?", "How can a union-level sufficiency gate be trained and validated against multi-hop gold labels, and what does it cost against atomic-question benchmarks?"]
---

# A calibrated set-level gate trades coverage for reliability

Agent synthesis

A sufficiency gate earns its keep at an operating point, not at its headline accuracy. The unsupported share of answered questions, reported next to coverage, is the metric that says how much reliability the gate actually bought. The mechanism is the calibration: a gate tuned for coverage admits more partially complete unions, while a gate tuned for precision refuses more sufficient ones, so the same precision figure means different things at different coverages. Four scorers, built without sufficiency-labelled training data, replace the relevance rank: a heuristic, a single-passage cross-encoder, a set-level cross-encoder that scores the retrieved passages jointly, and the generator prompted as the judge. On 500 HotpotQA and 500 MuSiQue questions, vanilla RAG is unsupported on 26.2% and 30.8% of answers; the set-level cross-encoder reaches 17.1% unsupported at 57.2% coverage on HotpotQA, while the generator-as-judge reaches 27.0% at 71.0% coverage on MuSiQue with no sufficient contexts wrongly refused. The judge is the only scorer that beats a random abstainer matched to its own coverage on both datasets, which is why abstention, not answer volume, is the decision the gate buys. Reliability is paid for in usefulness: on HotpotQA, exact match rises from 32.0% to 43.9% among answered questions, then falls to 25.0% once abstentions count as wrong. Gold supporting passages remove about two thirds of answer-quality failures and a third to a half of unsupported answers, so most of the failure lives in retrieval rather than the generator (see: [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|gate on whether the set supports the conclusion]]). According to [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|the union-level note]], the gate must be built at the union level against human-built multi-hop gold labels; [[notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context|the new source note]] adds the calibration discipline and the scorer ranking, with the NLI check of every answer against the retrieved set before it counts. Threshold the gate on held-out data, report the unsupported rate and coverage side by side, and treat an abstention as a decision, not a failure.

## Where it comes from

- [[notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context|Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation]]
- [[notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context-5cbdba|Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation]]

## What this builds on

- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]
