---
type: "source-note"
title: "Notes on: AI Quality, Drift & Fairness: continuous evaluation"
raw: "ai-quality-drift-fairness-continuous-evaluation"
url: "https://www.dobryakov.net/blog/186/"
created_at: "2026-12-23T01:03:10Z"
updated_at: "2026-12-23T01:03:10Z"
---

# Notes on: AI Quality, Drift & Fairness: continuous evaluation

- Source: [[ai-quality-drift-fairness-continuous-evaluation]]
- Link: <https://www.dobryakov.net/blog/186/>

## What it says

The author argues that AI quality is a continuously gated property of a system, not a property verified once at launch. A credit-scoring case (Kovcheg) shows the failure mode: a base-LLM update shifts behavior while the version string stays the same, and the system degrades invisibly. The blog lays out a continuous evaluation pipeline with five steps, and treats judge calibration and golden-dataset freshness as recurring processes, not launch-time setup.

## Claims drawn from this source

- **Silent degradation is the most common quality failure.** A provider quietly updates the base model; the API is formally the same, the version string is unchanged, but behavior shifts. In the Kovcheg case, the system started inventing loan terms and treating one region's applications more strictly, surfacing months later as a complaints spike and a compliance question.
- **Golden datasets must cover hard cases and incident-derived examples.** A model or prompt update cannot ship without passing the golden-set run. The dataset includes hard cases and cases pulled from real incidents.
- **The golden dataset goes stale.** It stops covering new cases, so metrics stay green during real degradation. The fix is to refresh the dataset from incidents and production traffic.
- **Drift monitoring must measure on the uncached sample.** Semantic caching masks drift in query embeddings and answer quality; drift must be measured on the uncached sample.
- **Judge calibration drifts and needs recalibration.** Judge-human agreement that was solid six months ago goes stale as prompts, data, and model versions change. Recalibration is a recurring process, not a one-off.
- **LLM-as-judge carries documented biases.** Verbosity bias (longer = better), self-preference, and position bias distort judge scores. Mitigation: randomize order, clear rubrics, ensemble judges, human golden labeling. Without calibration, you evaluate the evaluator.
- **Fairness needs an attribute-swap test, not a dashboard metric.** Swap protected attributes (gender, age, region) while holding everything else equal, then compare decisions. A systematic difference is a bias signal; for Kovcheg the fairness test is a mandatory gate for the credit module.
- **An eval gate blocks deployment below thresholds.** The CI gate blocks release on failure, with example thresholds: faithfulness min 0.92, answer relevance min 0.85, fairness delta max 0.03 between attribute-swap decisions.
