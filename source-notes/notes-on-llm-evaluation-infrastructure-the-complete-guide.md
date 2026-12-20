---
type: "source-note"
title: "Notes on: LLM Evaluation Infrastructure: The Complete Guide"
raw: "llm-evaluation-infrastructure-the-complete-guide"
url: "https://blog.prompt20.com/posts/eval-infrastructure/"
created_at: "2026-12-20T13:03:00Z"
updated_at: "2026-12-20T13:03:00Z"
---

# Notes on: LLM Evaluation Infrastructure: The Complete Guide

- Source: [[llm-evaluation-infrastructure-the-complete-guide]]
- Link: <https://blog.prompt20.com/posts/eval-infrastructure/>

## What it says

The guide treats eval infrastructure as an engineering system, not a scoreboard. Every serious deployment runs its own workload-conditioned regression suite (Layer 4), because static public benchmarks are contaminated and collapse true capability into a coarse summary. The guide gives concrete construction rules: sample stratified items from production traffic (500-5000 items for the workload sample, refreshed monthly), run tiered gates (smoke per PR, full suite on merge to main, comprehensive pre-release), size budgets per-stratum rather than in aggregate, and gate on paired bootstrap confidence intervals against a frozen baseline instead of aggregate means. It also prices the cost: a serious release gate runs 1000-5000 items across strata at roughly $0.01 per item with a judge ($10-50 per release, $30-250 with multi-seed and bootstrap), and a full eval per PR ($50-500) forces stratified subsampling for PR runs while release runs keep the full set.

## Claims drawn from this source

- **Workload evals need stratified sampling from production traffic, refreshed monthly.** A workload sample is a stratified sample of 500-5000 production-trace items, refreshed monthly, grouped by difficulty, user segment, length, and domain. The aggregate score stays informative, but per-stratum scores are where decisions get made.
- **PR runs subsample; release runs keep the full set.** Running the full eval suite on each PR costs $50 to $500 per run. Tiered eval is the fix: smoke tests on each PR, full eval on merge to main, comprehensive eval pre-release, with stratified sampling for PR runs and the full set for release runs.
- **Budgets are planned per-stratum, not in aggregate.** A 128k-token input costs 100x a 1k-token input, so long-context strata blow the budget if not sized carefully. Agent evals cost $0.10-$1.00 per item, and pass@k with k=10+ costs k-times inference, so per-stratum budgeting is required.
- **A serious release gate runs 1000-5000 items across strata with paired bootstrap CIs.** The gate covers 1000-5000 items across strata at roughly $0.01 per item with a judge ($10-50 per release, $30-250 with multi-seed re-runs and bootstrap intervals), compares each stratum against the currently-shipped baseline with paired bootstrap CIs, and escalates borderline cases within CI noise to a human reviewer.
- **Flaky tests get quarantined with majority-pass evidence.** Per-test pass rates are tracked over time; flaky tests are quarantined until stabilised. A flaky test is re-run with N=10 and must pass a majority before it re-enters the gate.
- **Annualized cost of a serious eval infrastructure runs $250k-$500k.** A serious harness costs $50k-$500k per year to operate at an application company: engineering time, API calls, human review, judge calls. Total annualized eval infrastructure is $250k-$500k at a weekly cadence, and the first model-selection decision it informs typically saves 10-100x that.
