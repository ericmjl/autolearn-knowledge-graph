---
type: "evergreen"
title: "Safety-critical sufficiency gates are proved by refusal behavior, not citations"
created_at: "2026-12-30T14:04:47Z"
updated_at: "2026-12-30T14:04:47Z"
inputs: ["notes-on-citations-were-not-enough-for-safety-critical-requirements-rag-konstantin-tarandevich", "a-calibrated-set-level-gate-trades-coverage-for-reliability"]
provenance_urls: ["https://site.tarandevich.org/blog/citations-were-not-enough-safety-critical-requirements-rag/", "https://www.techscience.com/cmc/online/detail/28681", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.techscience.com/cmc/v90n1/70078"]
refutation_status: "untested"
answers_questions: ["What determines the right operating point for a sufficiency gate when unsupported-share and coverage trade off?"]
---

# Safety-critical sufficiency gates are proved by refusal behavior, not citations

Agent synthesis

A sufficiency gate is proved at the operating point where evidence is missing, not at its headline accuracy. In [[notes-on-citations-were-not-enough-for-safety-critical-requirements-rag-konstantin-tarandevich|the safety-critical requirements source]], the answerer looked strong on oracle evidence, with 31 of 38 answers safe-correct and no harmful answers, but on retrieved context it published 28 answers with ten harmful (35.7% selective risk), and after the supporting evidence was removed it still produced 20 answers with fourteen harmful. The automatic sufficiency rater failed the gate: AUROC 0.5625 with one-sided lower bound 0.4537 and a false-sufficient rate of 0.6875, so the sufficiency_only and combined families were removed from eligibility, and the remaining confidence_only family found no operating point that met the coverage and harmful-output reduction requirement. A frozen five-condition development gate ended in a STOP decision: two conditions passed, no policy family reached the target, and malformed outputs exceeded the 5 percent cap, so no calibrated threshold was implemented and no test split was opened.

That refusal behavior is the safety question. Citations, schemas, exact-quote checks, admissibility rules and deterministic guards are necessary but do not prove grounding; they catch malformed output, not missing evidence. The same trade-off appears when a set-level gate is tuned for coverage against precision: the unsupported share, reported next to coverage, is the metric that says how much reliability the gate actually bought (see: [[a-calibrated-set-level-gate-trades-coverage-for-reliability|a calibrated set-level gate trades coverage for reliability]]). Where reliability is the requirement, the gate must be measured on the refusal side, not the answer-volume side.

Measure the gate against the three-condition diagnostic: oracle, retrieved, and evidence-removed. Report the false-sufficient rate next to coverage, treat abstention as a first-class requirement, and stop rather than lowering the threshold when the gate fails.

## Where it comes from

- [[notes-on-citations-were-not-enough-for-safety-critical-requirements-rag-konstantin-tarandevich|Citations Were Not Enough for Safety-Critical Requirements RAG | Konstantin Tarandevich]]

## What this builds on

- [[a-calibrated-set-level-gate-trades-coverage-for-reliability|A calibrated set-level gate trades coverage for reliability]]
