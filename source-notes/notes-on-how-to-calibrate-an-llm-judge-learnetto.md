---
type: "source-note"
title: "Notes on: How to Calibrate an LLM Judge | Learnetto"
raw: "how-to-calibrate-an-llm-judge-learnetto"
url: "https://learnetto.com/calibrate-llm-judge"
created_at: "2026-12-27T04:02:26Z"
updated_at: "2026-12-27T04:02:26Z"
---

# Notes on: How to Calibrate an LLM Judge | Learnetto

- Source: [[how-to-calibrate-an-llm-judge-learnetto]]
- Link: <https://learnetto.com/calibrate-llm-judge>

## What it says

A practical calibration workflow for LLM judges: define one observable decision criterion, build a balanced human reference set, establish inter-reviewer agreement, run the judge blind, diagnose false passes and failures, confirm on a held-out set, and monitor drift after deployment. It warns that overall agreement alone can hide a judge that approves dangerous failures, and pairs judge calibration with bias probes and deterministic checks for code-verifiable properties.

## Claims drawn from this source

- **A judge is ready only when it agrees with expert labels on the cases that matter and catches failures the release rule cares about.** The source defines readiness by agreement on the cases that matter plus failure capture, not by overall agreement.
- **Define one observable criterion instead of mixing correctness, tone, completeness and safety.** Step 1: choose one criterion such as whether every consequential claim is supported.
- **Build a balanced human reference set with at least two qualified reviewers and adjudicated disagreements.** Steps 2-3: sample real outputs across clear passes, failures, borderline cases and costly failure slices; require at least two reviewers on an overlap and revise the criterion when experts cannot apply it consistently.
- **Run the judge blind with the prompt, examples and schema pinned.** Step 4: hide human labels, provider names and irrelevant formatting so the run can be reproduced.
- **Diagnose every false pass and false failure before tuning; freeze the prompt before the confirmation run.** Step 5 revises the rubric only with a clear cause; step 6 freezes the prompt so a gain on tuning examples does not prove generalization.
- **Report the confusion matrix instead of one agreement percentage, with failure recall and per-slice error rates.** A dataset with 90 passes and 10 failures gives 90% agreement to a judge that always says pass while missing every failure.
- **Probe position, length and family bias with label-preserving transformations.** Run pairwise order swaps, plain-text vs formatted versions, length variation, and name removal, and use an abstain label when evidence is missing.
- **Keep deterministic checks for anything code can verify; use the judge for one narrow open-ended property.** Deterministic checks cover schemas, exact state, tool arguments and arithmetic; the judge handles a narrow property reviewers can label consistently.
- **Relabel a production sample when traffic, task policy, generator model or judge version changes.** Step 7: version the judge beside every reported eval result.
