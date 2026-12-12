---
type: "source-note"
title: "Notes on: Benchmark Leakage and Contamination Checks | Dipankar Sarkar"
raw: "benchmark-leakage-and-contamination-checks-dipankar-sarkar"
url: "https://www.dipankar.cc/methods/benchmark-leakage-and-contamination/"
created_at: "2026-12-12T19:04:31Z"
updated_at: "2026-12-12T19:04:31Z"
---

# Notes on: Benchmark Leakage and Contamination Checks | Dipankar Sarkar

- Source: [[benchmark-leakage-and-contamination-checks-dipankar-sarkar]]
- Link: <https://www.dipankar.cc/methods/benchmark-leakage-and-contamination/>

## What it says

A contamination audit asks a narrower question than whether a benchmark is clean: if the overlap the declared checks can detect were removed, would the conclusion a decision depends on still hold? The method starts from the conclusion at risk, writes down the plausible leakage routes and their signatures, runs direct overlap checks against accessible corpora, uses indirect probes where data cannot be inspected, and recomputes the headline comparison on flagged-removed and lower-risk subsets with uncertainty. The verdict is phrased as robust or not robust to detectable overlap, never as clean, because overlap checks can show that contamination exists but cannot show that it is absent: paraphrased, translated, or summarised leakage can evade both n-gram and embedding matching, sealed training data is unreachable, and a performance drop on perturbed items is consistent with ordinary brittleness as well as memorisation.

## Claims drawn from this source

- **A contamination audit asks whether the conclusion survives, not whether the benchmark is clean.** If the overlap we can detect were removed, would the conclusion we are about to act on still hold? The checks start from the comparison a decision depends on and work backwards.
- **Overlap checks can show contamination exists but cannot show it is absent.** Paraphrased, translated or summarised leakage can evade both n-gram and embedding matching, and data nobody can inspect escapes every check.
- **Direct overlap checks need declared normalisation, n, and a similarity threshold calibrated on known pairs.** Exact and n-gram overlap finds verbatim reuse but depends heavily on normalisation and the choice of n, so both are fixed before matching; embedding near-duplicate search trades false matches against misses.
- **Indirect probes cover routes that cannot be inspected.** Canary strings, time splits relative to stated cutoffs, and perturbation sensitivity on meaning-preserving rewrites with re-drawn values each carry their own caveats.
- **Sensitivity analysis recomputes the conclusion on subsets, not just on the full set.** Re-score the comparison on (a) items with no detected overlap and (b) the lower-risk time-split or perturbed subset using the same uncertainty method as the original analysis.
- **A performance drop on perturbed items is a warning sign, not proof.** It is consistent with memorisation but also with ordinary brittleness; the two are not separable from scores alone.
- **The source audits whether route attribution follows from the data.** In its worked example, a five-point lead shrank to one point with an interval spanning zero on the staff-written subset, so the report concludes the five-point gap is not robust to detectable overlap and that the retrieval-index route, not pre-training, is the one the data supports.
- **The report must list untested routes alongside the verdict.** The deliverable includes an untested-routes statement so a reader knows where the residual risk sits, and the verdict is phrased as robust or not robust to detectable overlap, never as clean.
