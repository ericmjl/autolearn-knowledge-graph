---
type: "source-note"
title: "Notes on: Stratified Eval Sets for Rare High-Risk Cases | SourceX"
raw: "stratified-eval-sets-for-rare-high-risk-cases-sourcex"
url: "https://sourcex.si/ai-data/evaluation/stratified-eval-sets-rare-high-risk-cases"
created_at: "2026-12-29T23:02:07Z"
updated_at: "2026-12-29T23:02:07Z"
---

# Notes on: Stratified Eval Sets for Rare High-Risk Cases | SourceX

- Source: [[stratified-eval-sets-for-rare-high-risk-cases-sourcex]]
- Link: <https://sourcex.si/ai-data/evaluation/stratified-eval-sets-rare-high-risk-cases>

## What it says

SourceX explains how to allocate a fixed eval-set budget across rare and high-risk slices instead of sampling in proportion to traffic. Proportional sampling leaves a 0.4% high-risk slice with about 8 examples in a 2,000-example sample, which cannot distinguish a 90% pass rate from a 70% one. The recipe: define small slices from risk and failure analysis (intent, risk tier, segment, failure mode), set each gated slice's floor from the smallest regression the release gate must detect, fund those floors first, spread the rest of the budget by traffic share, and report the traffic-weighted score, the unweighted pooled score, and per-slice scores with intervals separately. Gate rules and thresholds get fixed before the candidate model runs.

## Claims drawn from this source

- **Proportional sampling hides rare high-risk regressions.** A slice at 0.4% of traffic yields about 8 examples in a 2,000-example random sample, which cannot distinguish a 90% pass rate from a 70% one; the aggregate pass rate is dominated by frequent request types so a model can regress badly on a rare slice while the overall score barely moves.
- **Slices come from risk and failure analysis, not convenient metadata.** Practitioners cut four axes: intent, risk tier, customer segment and known failure mode. One primary stratum (usually intent crossed with risk tier) is chosen for allocation and the rest are stored as tags; fully crossing four axes creates hundreds of cells most of which never reach a usable count.
- **Per-slice floors come from the detectable regression, not round numbers.** For a pass rate near 90%, the 95% interval half-width is about ±8 points at n=50, ±6 at n=100, ±4 at n=200 and ±3 at n=400. Detecting a change between two versions needs about 12 points at n=100 per slice and about 6 points at n=400 at 80% power, α=0.05.
- **Small slices break CLT-based intervals.** An ICML 2025 position paper argues CLT-based intervals are too narrow below a few hundred datapoints; Wilson, Clopper-Pearson or a Bayesian beta-binomial posterior should be used instead. Zero failures in 60 examples is still consistent with a 5% failure rate under the rule of three (3/n upper bound).
- **Fund floors first, then allocate the rest by traffic share.** The practical scheme funds every gated slice to its floor, then distributes the remainder roughly in proportion to traffic. Neyman allocation minimizes variance of the overall estimate but still starves rare slices, so it should be used, if at all, for the remainder only; oversampling the high-risk slices takes 25% of the budget in an illustrative example while carrying under 4% of traffic.
- **Three reports must stay separate: traffic-weighted, unweighted pooled, and per-slice with intervals.** The traffic-weighted score estimates production quality, the unweighted pooled score describes the set and should not be compared across versions, and per-slice scores with intervals are what the release gate reads. Mixing them causes misplaced trust (reporting the pooled score as accuracy) or invisible high-risk slices (gating on the weighted number).
- **Gate rules are fixed before the candidate run.** A gate specification names, for each slice: the metric, the threshold, the interval method, the comparison baseline and what happens on a miss. The gate should be written before the candidate model runs so it cannot be tuned to the result; a 200-example slice gated on zero critical failures still bounds the failure rate only at about 1.5% by the rule of three.
- **Rare-slice labeling double-checks and calibrates against the rubric.** Northcutt and colleagues estimated at least 3.3% average label error across widely used test sets; in a 60-example slice, two wrong gold labels move the pass rate by more than 3 points. Rare-slice items are double-labeled with adjudication, and cases near the rubric boundary are included on purpose in LLM-judge calibration.
- **Allocations go stale as traffic shifts.** Slice allocations are recomputed on a fixed cadence and whenever a new incident class appears; new production failures enter as regression fixtures immediately and are promoted into a funded slice once they recur; slices whose risk has been engineered away are retired but their fixtures are kept.
