---
type: "source-note"
title: "Notes on: Eval Set Refresh: Saturation, Drift, Leakage | SourceX"
raw: "eval-set-refresh-saturation-drift-leakage-sourcex"
url: "https://sourcex.si/ai-data/evaluation/eval-set-refresh-cadence-saturation"
created_at: "2026-12-26T09:03:15Z"
updated_at: "2026-12-26T09:03:15Z"
---

# Notes on: Eval Set Refresh: Saturation, Drift, Leakage | SourceX

- Source: [[eval-set-refresh-saturation-drift-leakage-sourcex]]
- Link: <https://sourcex.si/ai-data/evaluation/eval-set-refresh-cadence-saturation>

## What it says

SourceX lays out a refresh cadence for eval sets driven by three separate triggers: saturation (frontier models cluster near the ceiling), drift (production traffic moves), and leakage (items escape into training data). Each has different telemetry and different fixes. The recommended pattern is a frozen anchor subset for trend continuity plus a rotating pool on a fixed cadence, event-driven additions for new failure clusters, retirement rules with logged reasons, and version manifests with a reserve pool. Saturation is diagnosed before any retirement by error-auditing residual failures, checking per-stratum ceilings, and running a contamination probe comparing scores before and after each model's training cutoff; on 500-item binary sets, a 95% score has a standard error near one point, so bootstrap or Bayesian intervals apply below a few hundred items.

## Claims drawn from this source

- **Saturation, drift and leakage are separate triggers with separate thresholds.** An eval set needs attention when it saturates, drifts or leaks, and each failure shows up in different telemetry, so the fix differs per trigger.
- **A 95% score on a 500-item binary set has a standard error near one point.** With sqrt(0.95 x 0.05 / 500), a 95% confidence interval spans roughly plus or minus 2 points, so top three candidates at 94, 95 and 96 cannot be ranked.
- **Use bootstrap or Bayesian intervals below a few hundred items.** ICML 2025 argues CLT-based intervals become too narrow below a few hundred datapoints, so per-slice results need bootstrap or Bayesian intervals.
- **Average label error rate across ten widely used test sets is at least 3.3%.** Label noise lowers the ceiling below 100%, so on a noisy set the last points of improvement can be models agreeing with wrong gold labels.
- **Per-stratum ceilings can hide a rare-case stratum.** An aggregate of 95% can hide a rare-case stratum at 60%, so saturation in easy strata argues for reallocating items rather than replacing the set.
- **A contamination probe separates leakage from saturation.** Comparing scores on items created before and after each candidate model's training cutoff: a large gap points to leakage rather than saturation.
- **Retire items with logged reasons.** Retire an item when every tracked model passes it for N consecutive versions, when its gold label is disputed and cannot be adjudicated, or when it has been exposed outside the eval boundary, logging the retirement reason.
- **Cadence follows how fast the domain moves.** Customer support and sales agents: quarterly rolling additions from recent tickets; coding agents: favor held-out private-codebase tasks; finance workflows: larger anchor with annual refreshes; long-context and RAG: refresh toward real document sets rather than longer haystacks.
- **Frozen anchor plus rotating pool with a reserve pool.** Keep a fixed anchor sized by power analysis for trend continuity, roll items on a fixed cadence, document the version with sources and annotation method, and keep a reserve pool so a leakage event does not force an emergency sourcing cycle.
