---
type: "source-note"
title: "Notes on: LLM Eval Rubric Design Interrater Agreement: A Reliable Scoring Workflow | QASkills.sh"
raw: "llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh"
url: "https://qaskills.sh/blog/llm-eval-rubric-design-interrater-agreement"
created_at: "2026-12-13T00:02:23Z"
updated_at: "2026-12-13T00:02:23Z"
---

# Notes on: LLM Eval Rubric Design Interrater Agreement: A Reliable Scoring Workflow | QASkills.sh

- Source: [[llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh]]
- Link: <https://qaskills.sh/blog/llm-eval-rubric-design-interrater-agreement>

## What it says

The source walks through building an evaluation rubric as a testable artifact: start with a one-sentence decision contract, convert quality words into evidence-based criteria, anchor every level with observable evidence, calibrate raters on representative and borderline cases with independent scoring before discussion, measure exact and chance-corrected agreement per criterion, treat an LLM judge as just another rater, and run the release gate in CI with append-only ratings, coverage checks, and separate response-quality, coverage, and rater-health checks.

## Claims drawn from this source

- **Start with a one-sentence decision contract.** Before writing criteria, state what happens after the score, such as whether a support answer can be shown to a customer without human review. That sentence identifies the evaluated object, context, audience, and consequence, and prevents raters from judging general intelligence when the decision only depends on groundedness, policy compliance, and actionability.
- **Convert quality words into evidence-based criteria.** Rubrics should replace broad quality words (helpful, safe, concise, correct) with questions that point to evidence in the case packet, e.g. whether every factual claim about return eligibility matches the supplied policy. Criteria should be orthogonal: a fabricated deadline should not mechanically zero groundedness, correctness, and safety at once.
- **Anchors need boundary pairs and precedence.** Use 3-level scales with observable anchors; three levels often outperform five. For each threshold, build two nearly identical examples that belong on opposite sides, and define precedence so a valid action can still score on its own criterion while a fabrication on groundedness blocks the gate. Abstention (insufficient evidence) stays outside the quality scale and must cite missing case evidence.
- **Calibrate independently, not by group discussion.** Each rater scores 20-40 representative cases alone, then agreement is calculated and disagreements sorted by severity distance, with evidence-based discussion afterward. The calibration sample must deliberately enrich boundary and known-failure cases, and a fresh holdout set must be scored rather than reusing cases everyone remembers.
- **Report agreement per criterion with confusion data.** Exact agreement and Cohen's kappa are computed per criterion, plus a confusion matrix, label prevalence, sample size, and severity distance. No universal kappa threshold exists; teams must establish a local acceptance rule before looking at candidate model results.
- **Treat the LLM judge as another rater.** The judge receives the same bounded case packet, rubric version, and output schema as humans, with evidence required, compared on a blinded holdout set per criterion and slice. It must be recalibrated when the judge model, prompt, decoding behavior, or rubric changes, and pairwise evaluations should swap A and B on a subset to detect position bias.
- **Diagnose disagreement as a QA failure mode.** Preserve all rater scores and explanations in a disagreement record, adjudicate from evidence rather than majority vote, and distinguish a case-specific resolution from a rubric change; material rubric changes bump the version and require rescoring the affected holdout.
- **Operationalize rubric versions in CI.** Store ratings as append-only records with case version, rubric version, rater identity class, timestamp, and evidence; reports fail closed when required ratings are missing. The release gate requires no blocking failures plus a minimum coverage rate, and three checks run separately: response quality, rating coverage, and rater health, routing severe disagreements and agreement collapse to human review.
