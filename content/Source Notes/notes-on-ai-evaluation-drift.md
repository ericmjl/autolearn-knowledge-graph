---
type: "source-note"
title: "Notes on: AI Evaluation Drift"
raw: "ai-evaluation-drift"
url: "https://www.systemdesigner.net/genai/ai-evaluation-drift"
created_at: "2026-12-06T11:01:30Z"
updated_at: "2026-12-06T11:01:30Z"
created: "2026-12-06T11:01:30Z"
date: "2026-12-06"
---
- Archived full text: [[ai-evaluation-drift|Full archived text, with credits]]
- Link: <https://www.systemdesigner.net/genai/ai-evaluation-drift>

## What it says

The article lays out how to tell product drift apart from measurement drift in production evals: instrument the four surfaces (system behavior, evaluator, population, instrumentation), version five stores (golden and holdout sets, production samples, evaluation runs, change ledgers, decision logs), and use paired comparisons (frozen judge, stable anchors, matched slices) before changing the product. It turns drift signals into bounded release actions with slice-aware sampling, exposure caps, and regression-set refreshes that preserve a hidden holdout.

## Claims drawn from this source

- **One score move can hide four different drift surfaces.** A five-point drop can mean a product regression, a stricter evaluator, a harder traffic mix, or a broken measurement path; the fix differs for each.
- **Continuous evaluation is a join across five versioned stores.** Golden and holdout sets, production samples, evaluation runs, change ledgers, and decision logs each carry the identity needed to reproduce a result.
- **Paired comparisons isolate which side moved.** A frozen judge isolates application behavior; stable anchor cases reveal judge movement; reweighting or matched traffic slices separates within-slice behavior from population mix.
- **Monitoring should track slices, not averages.** Random samples can leave a rare, high-impact slice with too few cases; stratified, risk-weighted sampling spends evidence where decisions are made, and sparse evidence should cap exposure rather than silently convert uncertainty into approval.
- **Drift signals should drive bounded release actions.** Declare the change, compare stable evidence, observe production, diagnose slices and bounds, cap exposure with an owner and abort threshold, and learn by promoting confirmed failures into a new regression-set version while preserving a hidden holdout.
- **Judge drift imitates product drift and needs paired replay.** A judge-model, rubric, prompt, or reviewer-policy update moves scores while application behavior stays constant, so recalibrate on stable anchors and preserve the old judge for paired replay.

## Entities mentioned

- [[Entities/Concept/bounded-release-actions|bounded release actions]] (Concept)
- [[Entities/Concept/continuous-evaluation|Continuous evaluation]] (Concept)
- [[Entities/Concept/five-versioned-stores|five versioned stores]] (Concept)
- [[Entities/Concept/judge-drift|judge drift]] (Concept)
- [[Entities/Concept/measurement-drift|measurement drift]] (Concept)
- [[Entities/Concept/product-drift|product drift]] (Concept)
- [[Entities/Method/frozen-judge|frozen judge]] (Method)
- [[Entities/Method/paired-comparison|paired comparison]] (Method)
- [[Entities/Method/paired-replay|paired replay]] (Method)
- [[Entities/Method/random-samples|Random samples]] (Method)
- [[Entities/Method/regression-set-refreshes|regression-set refreshes]] (Method)
- [[Entities/Method/stratified-risk-weighted-sampling|stratified risk-weighted sampling]] (Method)
