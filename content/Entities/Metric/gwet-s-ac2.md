---
title: "Gwet's AC2"
---

Gwet's AC2 is a measure of agreement recommended for judging alongside Spearman and Kendall rank correlations rather than Cohen's kappa or Krippendorff's alpha on skewed production distributions.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]] — "Agreement should use Gwet's AC2 or Spearman and Kendall rank correlations"
- [[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]] — "Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew."

## Relations

- contrasts with [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] — "Agreement should use Gwet's AC2 or Spearman and Kendall rank correlations, not Cohen's kappa or Krippendorff's alpha" ([[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]])
- improves on [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] — "Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew." ([[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]])
- improves on [[Entities/Metric/krippendorff-s-alpha|Krippendorff's alpha]] — "Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew." ([[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
