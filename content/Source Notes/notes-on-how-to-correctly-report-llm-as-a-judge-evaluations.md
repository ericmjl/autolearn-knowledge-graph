---
type: "source-note"
title: "Notes on: How to Correctly Report LLM-as-a-Judge Evaluations"
raw: "how-to-correctly-report-llm-as-a-judge-evaluations"
url: "https://arxiv.org/html/2511.21140"
created_at: "2026-12-04T02:02:32Z"
updated_at: "2026-12-04T02:02:32Z"
created: "2026-12-04T02:02:32Z"
date: "2026-12-04"
---
- Archived full text: [[how-to-correctly-report-llm-as-a-judge-evaluations|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2511.21140>

## What it says

A statistical framework for reporting LLM-as-a-judge evaluations. The naive metric (fraction of responses the judge marks correct) is biased whenever the judge is imperfect: it overestimates low accuracy and underestimates high accuracy. The authors estimate the judge's sensitivity and specificity from a small human-labeled calibration dataset, plug them into a Rogan-Gladen correction, and report confidence intervals that carry uncertainty from both the test and calibration sets. They add an adaptive allocation strategy for calibration samples, characterize regimes where calibrated LLM judging beats human-only evaluation, and prove the corrected estimator stays unbiased under distribution shift between test and calibration data, unlike prediction-powered inference and related alternatives.

## Claims drawn from this source

- **The naive LLM judge score is biased in both directions.** The expected raw score overestimates true accuracy theta when theta is below the threshold (1-q0)/(2-q0-q1), and underestimates it above it; the extreme case q1=1, q0=0 makes the naive score 1 regardless of true accuracy.
- **A human-labeled calibration dataset is required for bias correction.** The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable; with the true values known, the corrected estimator is unbiased, and with estimated values it still beats the naive estimator for sufficiently large calibration sets.
- **The reported confidence interval must carry both test-set and calibration-set uncertainty.** In the large test-set limit, interval length is set by calibration sample sizes m0 and m1; for q0=0.7, q1=0.9 and p-hat=0.3, an interval shorter than 0.1 requires m about 200 calibration examples.
- **Adaptive allocation of calibration samples shortens intervals.** A pilot set of 10 per label type yields an error ratio (1-q0)/(1-q1) that sets m0 and m1 to approximately minimize interval length, beating symmetric m0=m1 allocation at a fixed budget.
- **Calibrated LLM judging can beat human-only evaluation on variance in the right regime.** When the judge is reliable and the evaluation task is not too easy, a small calibration set plus large-scale LLM judgments attains lower variance than human-only scoring; on Chatbot Arena no current judge reaches the favorable region, but Claude-Opus-4.6 approaches it, and on AlpacaEval with GPT-4.1-mini as judge the condition already holds.
- **The corrected estimator stays unbiased under distribution shift between test and calibration data.** Existing correction methods assume invariance of the true-label marginal and become biased when test and calibration datasets differ in true accuracy; the misclassification-adjusted estimator depends only on the judge's conditional behavior Pr(Z-hat | Z) and remains unbiased.
- **Monte Carlo and Chatbot Arena validation confirm the correction and coverage.** Across 21 (q0,q1,theta) settings the naive estimator overestimates small theta while the corrected one tracks truth, with the proposed interval near 95% coverage where the naive interval gives near-zero coverage; on Chatbot Arena, the corrected estimator reduces bias toward zero for six models and improves ranking recovery.

## Entities mentioned

- [[Entities/Concept/calibration-samples|calibration samples]] (Concept)
- [[Entities/Concept/corrected-estimator|corrected estimator]] (Concept)
- [[Entities/Concept/human-only-evaluation|human-only evaluation]] (Concept)
- [[Entities/Concept/llm-as-a-judge-evaluations|LLM-as-a-judge evaluations]] (Concept)
- [[Entities/Concept/naive-estimator|naive estimator]] (Concept)
- [[Entities/Concept/naive-metric|naive metric]] (Concept)
- [[Entities/Concept/proposed-interval|proposed interval]] (Concept)
- [[Entities/Method/adaptive-allocation|adaptive allocation]] (Method)
- [[Entities/Method/calibrated-llm-judging|calibrated LLM judging]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/misclassification-adjusted-estimator|misclassification-adjusted estimator]] (Method)
- [[Entities/Method/monte-carlo|Monte Carlo]] (Method)
- [[Entities/Method/prediction-powered-inference|prediction-powered inference]] (Method)
- [[Entities/Method/rogan-gladen-correction|Rogan-Gladen correction]] (Method)
- [[Entities/Tool/claude-opus-4.5|Claude-Opus-4.5]] (Tool)
- [[Entities/Tool/gpt-4.1-mini|GPT-4.1-mini]] (Tool)
- [[Entities/Dataset/alpacaeval|AlpacaEval]] (Dataset)
- [[Entities/Dataset/calibration-set|calibration set]] (Dataset)
- [[Entities/Dataset/chatbot-arena|Chatbot Arena]] (Dataset)
- [[Entities/Dataset/human-labeled-calibration-dataset|human-labeled calibration dataset]] (Dataset)
- [[Entities/Metric/bias|bias]] (Metric)
- [[Entities/Metric/coverage|coverage]] (Metric)
- [[Entities/Metric/ranking-recovery|ranking recovery]] (Metric)
- [[Entities/Metric/sensitivity|sensitivity]] (Metric)
- [[Entities/Metric/sensitivity-q1|sensitivity q1]] (Metric)
- [[Entities/Metric/specificity|specificity]] (Metric)
- [[Entities/Metric/specificity-q0|specificity q0]] (Metric)
- [[Entities/Paper/2511.21140|2511.21140]] (Paper)
