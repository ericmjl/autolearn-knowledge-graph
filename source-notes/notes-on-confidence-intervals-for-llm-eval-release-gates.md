---
type: "source-note"
title: "Notes on: Confidence Intervals for LLM Eval Release Gates"
raw: "confidence-intervals-for-llm-eval-release-gates"
url: "https://qabattle.com/blog/confidence-intervals-llm-eval-release-gates"
created_at: "2026-12-09T00:02:26Z"
updated_at: "2026-12-09T00:02:26Z"
---

# Notes on: Confidence Intervals for LLM Eval Release Gates

- Source: [[confidence-intervals-for-llm-eval-release-gates]]
- Link: <https://qabattle.com/blog/confidence-intervals-llm-eval-release-gates>

## What it says

A release gate compares point estimates only and turns ordinary sampling variation into false confidence. The guide argues that a defensible gate binds each run to a frozen dataset, candidate, baseline, grader bundle, and analysis plan; pairs baseline and candidate by stable example identity; chooses the interval to match the estimand and design; sizes the sample around the largest regression that matters in the deciding slice; keeps grader and annotation uncertainty separate from sampling uncertainty; protects predeclared critical slices; and returns ship, hold, or review when bounds cross policy regions, never relabeling inconclusive evidence as no regression.

## Claims drawn from this source

- **Point estimates on LLM eval scores are not release evidence.** An LLM eval score is an estimate, not a property engraved into the model; change the sampled cases, grader decisions, or execution randomness and the score moves. Confidence intervals show whether the evaluation can distinguish a material regression, a meaningful improvement, or an unresolved region, and adding a generic error bar after aggregation is not enough.
- **Baseline and candidate must be paired by example identity.** Evaluate baseline and candidate on the same examples whenever the comparison permits, pair by example identity rather than row order, and exclude a pair only through predefined rules. Related turns and variants from one document are not independent units; cluster identifiers and cluster-level resampling keep a large conversation from creating an artificially narrow interval.
- **Leakage must be controlled before precision is estimated.** Check exact and near duplicates, shared source families, prompt-development records, fine-tuning data, retrieval content, and grader-calibration cases; keep transformed siblings in one split; and reserve a fresh or tightly controlled confirmation set for the release claim instead of repeatedly querying the same release holdout.
- **Sample size should be planned around material harm, not case counts.** Ask what regression size must be detectable in the slice that drives the decision. Required evidence depends on outcome variance, pairing correlation, confidence level, desired power, slice prevalence, clustering, and tolerated harm. Pilot data selected from known failures will not represent the release population, and rare critical outcomes may require targeted sampling, longer collection windows, or a veto rule based on confirmed failures rather than a precise rate estimate.
- **Ten transformations from one source case do not count as ten independent users.** More rows are not always more independent evidence: ten transformations from one source case improve debugging breadth but should not count like ten unrelated users for statistical precision.
- **Grader and annotation uncertainty stays separate from sampling uncertainty.** The basic interval treats recorded scores as correct, so human disagreement and model-grader error violate that assumption. Calibrate annotators on shared cases, preserve abstentions, adjudicate severe disagreements, report how many final labels required adjudication, and run sensitivity analysis that recomputes the candidate-baseline effect after plausible disputed labels are reversed. Deterministic graders handle exact properties; model graders use narrow rubrics, frozen configurations, and independent human calibration.
- **Critical slices get their own intervals and cannot hide inside a narrow top line.** Predeclare slices tied to product risk and report estimate, interval, denominator, abstentions, and integrity status for each. A top-line interval can be narrow while a rare slice remains unresolved, and a confirmed event in a critical slice can veto the aggregate regardless of the aggregate interval.
- **Crossing bounds mean review, not ship.** Use an interval against a predeclared non-inferiority margin or minimum improvement; for improvement claims require the interval to clear the minimum effect worth acting on. If the interval crosses both acceptable and unacceptable regions, return review or collect more data and never relabel inconclusive evidence as no regression. A gate is ready when an inconclusive interval produces an explicit next action instead of a hopeful interpretation.
