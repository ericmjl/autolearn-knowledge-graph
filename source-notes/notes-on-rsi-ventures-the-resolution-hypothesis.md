---
type: "source-note"
title: "Notes on: RSI Ventures · The Resolution Hypothesis"
raw: "rsi-ventures-the-resolution-hypothesis"
url: "https://lineshogan.github.io/resolution-hypothesis/"
created_at: "2026-12-11T01:03:35Z"
updated_at: "2026-12-11T01:03:35Z"
---

# Notes on: RSI Ventures · The Resolution Hypothesis

- Source: [[rsi-ventures-the-resolution-hypothesis]]
- Link: <https://lineshogan.github.io/resolution-hypothesis/>

## What it says

The Resolution Hypothesis audits how agent evolution measures its own progress. Evolution's bottleneck is identification, not proposal: frozen-weight edits act through noisy multi-turn rollouts, and the rollout noise (σ²) plus run-to-run drift (τ²) set an evaluation resolution floor that works like a high-pass filter. Genuine small gains fall below that floor, execution gates and LLM judges pick at chance, and the large gains papers report come from benchmark-wide shortcuts rather than fine-grained task skills. The fix is to publish σ and τ alongside point scores, decouple proposers from selectors, raise the validation budget, or use low-variance programmatic process checks.

## Claims drawn from this source

- **Proposers already find real gains.** Sampling 100 candidate skills once, Quality@100 reaches 61.8%, +3.4 pp above the equal-quality null pool, and shared skills span more than 15 pp.
- **Selectors sit near chance.** Execution gates (49.7% at 1 rollout, 48.6% at 2 rollouts) and LLM trajectory judges (45.4% to 49.0%) pick no better than chance at the same candidate pool.
- **Variance sets a resolution floor.** Frozen-weight edits act through noisy multi-turn rollouts. Rollout noise (σ²) and run-to-run drift (τ²) together define the resolution floor that acts as a high-pass filter.
- **Greedy acceptance drifts below the floor.** Greedy acceptance pushes in-loop validation up +6.9 to +9.0 pp while 8x re-evaluation stays at +0.35 to -3.21 pp, and τ² grows to 4.2-24.5 pp² across rounds.
- **Reported large gains are mostly shortcuts.** Across 12 benchmarks and 3 models, a single appended rule recovers a median 90% of reported gains above 3 pp; after evaluation repair, median gains drop from 17.6 to 0.8 pp.
- **Raising resolution restores gains.** Scaling validation to 16x lifts mean test score from 61.4% to 64.4% and the best run from 64.8% to 72.7%, at 16x inner-loop cost.
- **Low-variance process checks cut noise.** Programmatic behavioral diagnostics show 13x to 57x less noise than binary verdicts, which makes them a cheaper route to resolution than more rollouts.
- **Evaluation reports ignore variance.** Across 171 results in 9 papers, 0 report an error bar or variance, only 6 average over more than one evolution run, and the 3.4 pp median margin sits below single-run SD on more than 60% of pairs.
