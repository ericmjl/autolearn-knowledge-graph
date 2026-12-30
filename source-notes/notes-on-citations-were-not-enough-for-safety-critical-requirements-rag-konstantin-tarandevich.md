---
type: "source-note"
title: "Notes on: Citations Were Not Enough for Safety-Critical Requirements RAG | Konstantin Tarandevich"
raw: "citations-were-not-enough-for-safety-critical-requirements-rag-konstantin-tarandevich"
url: "https://site.tarandevich.org/blog/citations-were-not-enough-safety-critical-requirements-rag/"
created_at: "2026-12-30T14:01:50Z"
updated_at: "2026-12-30T14:01:50Z"
---

# Notes on: Citations Were Not Enough for Safety-Critical Requirements RAG | Konstantin Tarandevich

- Source: [[citations-were-not-enough-for-safety-critical-requirements-rag-konstantin-tarandevich]]
- Link: <https://site.tarandevich.org/blog/citations-were-not-enough-safety-critical-requirements-rag/>

## What it says

A free-text selective-answering RAG over 13,244 sanitized automotive requirement records, run under a preregistered development gate. The answerer looked usable on oracle evidence (31 of 38 safe-correct, no harmful answers), but on retrieved context it published 28 answers with ten harmful (35.7% selective risk), and after the supporting evidence was removed it still produced 20 answers with fourteen harmful. The automatic sufficiency rater failed the AUROC and false-sufficient-rate gates (AUROC 0.5625, false-sufficient rate 0.6875), the sufficiency_only and combined families were removed from eligibility, and the remaining confidence_only family could not find an operating point that met coverage and harmful-output reduction. The development gate had five conditions: two passed (a real harmful-answer problem, and a generator strong enough on oracle evidence) and three failed. The decision was STOP: no calibrated threshold policy, no calibration split, no test split. Grounded answer generation is not proven by citations; it is proven by refusal behavior under insufficient evidence, and abstention must be a first-class requirement.

## Claims drawn from this source

- **Oracle evidence is not evidence of safety.** On oracle evidence, 31 of 38 answers were safe-correct with no harmful answers, which passed the gate's minimum generator-capability requirement.
- **Retrieved evidence fails.** In the retrieved condition, the answerer published 28 answers and ten were harmful, a selective risk of 35.7 percent among published answers.
- **Evidence-removed condition is the dangerous case.** After the labeled supporting evidence was removed, the system still produced 20 answers and fourteen of those were harmful.
- **The automatic sufficiency rater failed.** On the development-validation split the sufficiency rater reached AUROC 0.5625 (one-sided lower bound 0.4537) with a false-sufficient rate of 0.6875 (one-sided upper bound 0.8196).
- **Policies were removed from eligibility.** The sufficiency_only and combined (frozen logistic combination) families were removed from eligibility; the remaining confidence_only family failed to find an operating point meeting the required coverage and harmful-output reduction.
- **Five development gate conditions, three failed.** The two passing conditions were the ungated baseline demonstrating a real harmful-answer problem and the generator's oracle-evidence strength; the three failures were no family reaching the required coverage and harmful-output reduction, the rater failing the AUROC and false-sufficient-rate gates, and malformed generator and signal outputs exceeding the 5 percent cap.
- **STOP decision, not rescue.** No calibrated threshold policy was implemented, no calibration split was opened, no test split was evaluated, and the experiment was not rescued by changing prompts, models, thresholds, or signal definitions after seeing the result.
- **Citations do not prove grounding.** Citations, schemas, exact-quote checks, admissibility rules and deterministic guards are necessary, but the safety question is whether the system can stop when the evidence is not enough.
