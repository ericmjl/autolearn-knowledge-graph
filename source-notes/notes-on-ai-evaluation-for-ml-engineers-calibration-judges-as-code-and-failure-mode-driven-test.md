---
type: "source-note"
title: "Notes on: AI Evaluation for ML Engineers: Calibration, Judges as Code, and Failure-Mode Driven Test Design"
raw: "ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test"
url: "https://scorable.ai/post/ai-evaluation-for-ml-engineers"
created_at: "2026-12-20T12:02:14Z"
updated_at: "2026-12-20T12:02:14Z"
---

# Notes on: AI Evaluation for ML Engineers: Calibration, Judges as Code, and Failure-Mode Driven Test Design

- Source: [[ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test]]
- Link: <https://scorable.ai/post/ai-evaluation-for-ml-engineers>

## What it says

Ari Heljakka's Scorable essay argues for a production-grounded eval suite with five invariants: failure-mode taxonomy from production traces, the lightest evaluator that clears the gate, MCC-calibrated judges, versioned artifacts, and offline/online execution sharing one evaluator set. It names the mechanical re-check loop: judge calibration drifts when the judge provider ships a new checkpoint, so MCC must be re-measured on every judge-model change, with gates downgraded to advisory until re-calibrated.

## Claims drawn from this source

- **Derive failure modes from production traces first.** Sample 50-100 production traces, tag every observable failure with two reviewers, cluster the tags into named failure modes with one-sentence definitions, worked examples, and severity. The starter set covers tool selection error, tool response misinterpretation, constraint violation, goal drift, hallucination, scope violation, context loss, and premature termination.
- **Pick the lightest evaluator per failure mode.** The bias is toward the cheapest evaluator that clears the alignment gate; a regex hitting MCC 0.85 on schema violations beats a judge costing 100x as much and hitting 0.65.
- **Calibrate every judge against human labels with MCC.** Hold out typically 20% of the labelled set, run the evaluator against the held-out inputs, compute Matthews correlation coefficient, and apply severity-scaled thresholds: critical failure modes MCC >= 0.7 to gate, >= 0.4 to monitor; high severity >= 0.6; medium >= 0.5.
- **Treat judges as versioned artifacts.** Evaluator prompts, classifier weights, rule definitions, and calibration datasets are all versioned. A score change has exactly two possible causes; both should be inspectable from a hash.
- **Judge calibration drifts with judge-model changes.** A new checkpoint from the judge provider can shift alignment overnight. Re-measure MCC on every judge-model change and downgrade gates to advisory until re-calibrated.
- **Minimum sample sizes set the blocking-gate floor.** Statistical power, not vibes, sets the floor: small calibration slices block nothing; below ~50 labelled examples MCC is noisy and early MCCs are directional, not gating. Smaller sets can bootstrap monitor-only evaluators with explicit uncertainty.
- **Offline and online are the same evaluators on different data.** Offline runs the panel against a versioned dataset snapshot for CI and release gates; online re-scores a stratified sample of production traces (100% safety-relevant, 10-30% semantic quality, 5% secondary) with per-failure-mode rate alerts. The seam is the dataset registry.
- **Gate on significance and effect size, not raw deltas.** A Welch's t-test on per-trace scores plus Cohen's d above the per-dimension floor; a 0.02 drop on 200 samples is noise, a 0.05 drop on 2,000 may not be.
