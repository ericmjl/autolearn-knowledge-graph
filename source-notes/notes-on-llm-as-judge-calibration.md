---
type: "source-note"
title: "Notes on: LLM-as-Judge Calibration"
raw: "llm-as-judge-calibration"
url: "https://eval.qa/learn/llm-judge-calibration"
created_at: "2026-12-22T23:02:50Z"
updated_at: "2026-12-22T23:02:50Z"
---

# Notes on: LLM-as-Judge Calibration

- Source: [[llm-as-judge-calibration]]
- Link: <https://eval.qa/learn/llm-judge-calibration>

## What it says

The eval.qa Learn page lays out what an uncalibrated LLM judge gets wrong, distinguishes calibration (agreement with human judgment) from alignment (correct values), and gives a production protocol for detecting calibration drift: a 50-100 example gold-rated validation set re-scored monthly, with alert thresholds and remediation options.

## Claims drawn from this source

- **Uncalibrated judges are worse than no eval.** A carefully calibrated human evaluator achieving 0.75 kappa agreement is far superior to an untested LLM judge claiming 0.95 accuracy. 62% of teams using LLM judges without validation report systematic bias in their eval results.
- **Calibration and alignment are separate.** Calibration means the judge agrees with human judgments (Spearman correlation 0.75+). Alignment means the judge has correct values and understands what good means in the domain; a judge can be well-calibrated to flawed human judgment.
- **Drift is caught by re-scoring a validation set monthly.** Maintain a calibration validation set of 50-100 examples with gold-standard human ratings and re-evaluate it monthly. Track Spearman correlation (should stay 0.70+), rank correlation, agreement on extreme cases, and bias across categories.
- **Three alert thresholds trigger investigation.** If Spearman drops below 0.65, investigate; if bias metric increases 20%+ month-over-month, investigate; if agreement on extreme cases drops below 80%, investigate.
- **Drift remediation options.** On drift: recalibrate on newer data, use a different model version, revert to the previous version, or apply a correction function mathematically if correlation is still 0.65+.
- **Ensembles cancel bias and plateau at five judges.** Single-judge agreement with humans runs 0.52-0.65 Spearman; three judges give 0.68-0.72; five judges give 0.71-0.76. Disagreement between judges is itself signal: high disagreement flags ambiguous examples for human review.
- **Position and verbosity biases are measured, not assumed.** A 20-pair position test with known ground truth measures position bias: GPT-4 +0.15 to +0.25, Claude +0.10 to +0.20, Llama +0.20 to +0.35. 60-75% of judges rate longer responses higher even when shorter responses are equally correct. Mitigations include randomizing order, blind evaluation, explicit length-control criteria, and instruction to balance both sides.
- **Production gate needs monitoring, not just a one-time pass.** Before deployment: 0.70+ Spearman on calibration and on the specific domain, position/verbosity bias under 0.15, 18+ of 20 battery scenarios passed, monitoring setup, complete calibration report, and a rollback plan.
