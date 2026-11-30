---
type: "source-note"
title: "Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab"
raw: "capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab"
url: "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"
created_at: "2026-11-29T01:01:48Z"
updated_at: "2026-11-29T01:01:48Z"
created: "2026-11-29T01:01:48Z"
date: "2026-11-29"
---
- Archived full text: [[capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Full archived text, with credits]]
- Link: <https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/>

## What it says

MIT Media Lab (Park et al., 2026, Nature Machine Intelligence) reports a controlled experiment on multi-agent coordination that holds task prompts, tools, and per-system compute budgets constant while varying coordination structure and model capability. Across 260 configurations spanning six benchmarks, five architectures, and three LLM families, single-agent baseline performance emerges as the most robust predictor of whether coordination helps or hurts, and an empirical capability-saturation threshold (roughly 45% baseline) predicts the sign of multi-agent gains in 94% of validation configurations on SWE-bench Verified and Terminal-Bench.

## Claims drawn from this source

- **Single-agent baseline performance is the most robust predictor of coordination benefit.** Across benchmarks, single-agent baseline performance emerges as the most robust predictor of whether coordination improves or decreases performance.
- **Capability-saturation threshold predicts when multi-agent coordination adds no benefit.** Baselines above approximately 45% predict zero-to-negative multi-agent gains; the threshold correctly predicts the effect of multi-agent coordination on performance in 94% of validation configurations on SWE-bench Verified and Terminal-Bench.
- **Baseline-scaled error amplification survives cluster-robust inference.** A second effect, baseline-scaled error amplification, survives cluster-robust inference (P_robust = 0.030) and supports the failure-mode taxonomy.
- **Predictive model selects the best architecture in 87% of held-out configurations.** The fitted model achieves cross-validated R2 = 0.373 (0.413 with a task-grounded capability metric) and selects the best architecture in 87% of held-out configurations.
- **Coordination benefit is architecture-task aligned, not universal.** Across 260 configurations spanning six benchmarks, five architectures and three LLM families, the results provide a quantitative framework for within-domain architecture selection and for estimating when multi-agent coordination is likely to improve performance or add overhead.
