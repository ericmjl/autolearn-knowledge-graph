---
type: "source-note"
title: "Notes on: Detecting silent model drift with recorded baselines… — Rightshold"
raw: "detecting-silent-model-drift-with-recorded-baselines-rightshold"
url: "https://www.rightshold.com/answers/how-to-detect-silent-model-drift-between-ai-runs-with-recorded-baselines"
created_at: "2026-12-25T02:02:44Z"
updated_at: "2026-12-25T02:02:44Z"
---

# Notes on: Detecting silent model drift with recorded baselines… — Rightshold

- Source: [[detecting-silent-model-drift-with-recorded-baselines-rightshold]]
- Link: <https://www.rightshold.com/answers/how-to-detect-silent-model-drift-between-ai-runs-with-recorded-baselines>

## What it says

A recorded-baseline method for silent model drift: keep a fixed canary set of real inputs, replay it on a schedule against the same model ID and settings, and compare runs with confidence intervals rather than a single number. It separates three failure channels - provider identifier changes, exact-output-hash variation, and deterministic check pass rates - and requires signed receipts for the baseline and every comparison run so the baseline cannot be redrawn after the fact.

## Claims drawn from this source

- **Canary sets come from real traffic, not curated tasks.** Pick 50 to 500 canary inputs from real traffic, freeze and hash the inputs and expected properties, and do not tune prompts on them.
- **Every controllable input is pinned, including retrieved context.** Pin model ID, settings, prompt template commit, tool schemas, and retrieved context - store context rather than re-retrieving it - so drift you introduce yourself is not mistaken for model drift.
- **Repeats in the baseline define the normal spread.** Run each canary item several times (example 5) in the baseline to learn the exact-match rate between repeats and the natural variance of the score.
- **Identifier changes are a direct drift signal.** Log identifiers first on each replay: any change in reported model version or system_fingerprint is a drift event to investigate even if scores look fine.
- **Exact-match rate alone is weak.** Sampling and batching make even temperature-0 outputs vary; a changed output hash is a hint to choose items to inspect, not proof of drift.
- **Deterministic checks with confidence intervals are the stable alarm.** Alert on statistically clear drops in check pass rate or task accuracy with unchanged model ID; use a two-proportion test or bootstrap interval and alert only outside the baseline's own run-to-run spread.
- **Per-category and per-check results move before the average does.** Drift often shows up as one format or task class breaking while the overall mean barely moves.
- **Baseline and comparison runs are sealed before analysis.** Hash and record the baseline results file with a signed timestamp before looking at the result, and record each comparison run the same way with the same canary-set hash and settings hash.
