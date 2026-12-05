---
type: "source-note"
title: "Notes on: Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration"
raw: "can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble"
url: "https://arxiv.org/html/2609.12002v1"
created_at: "2026-12-01T11:02:38Z"
updated_at: "2026-12-01T11:02:38Z"
created: "2026-12-01T11:02:38Z"
date: "2026-12-01"
---
- Archived full text: [[can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2609.12002v1>

## What it says

The paper studies absolute-scoring bias in LLM judges across QuALITY, GSM8K, MBPP, and AIME (six models, 36 judge-examinee pairs) and proposes calibrated weighted majority voting (WMV): an ensemble that weights each judge by online estimates of its false-positive and false-negative rates. It shows that task accuracy strongly predicts judging accuracy and inversely predicts directional bias, but stronger examinee models receive more lenient judgments from every judge, a capability-dependent leniency that is broader than self-preference. A disagreement-based estimator derives FPR/FNR purely from inter-judge agreement patterns with no ground-truth labels, and tracks an oracle with perfect error-rate knowledge within 0.5 percentage points under 12-week simulated task-distribution drift, outperforming individual judges and unweighted majority vote.

## Claims drawn from this source

- **Task accuracy strongly predicts judging accuracy.** Across four benchmarks and six models, a model's own task accuracy correlates with its judging accuracy against other models (Pearson r >= 0.90 on most models).
- **Accuracy inversely predicts directional bias.** Excluding DeepSeek as a judge, the average Pearson r across examinees is > 0.9 in absolute value between a model's task accuracy and its directional bias when judging others: the more accurate a judge, the less biased.
- **Stronger examinees receive systematically more lenient judgments.** Judges are more likely to accept wrong answers from more capable examinee models, with r >= 0.83 between examinee accuracy and directional bias in each judge's evaluation.
- **Self-evaluation points fall along the same capability-leniency trend.** For most models, self-evaluation data points fall along the regression lines of the cross-model capability trend, so elite-model preference dominates over self-preference; GPT-5 is the exception, with clear self-leniency above the trend.
- **Label-swap and confound experiments rule out simple causes.** Adding an explicit model identity label to the judge prompt made judges stricter than blind, so the elite-model leniency is not simple self-recognition; length is not a confound except for GPT-4.1-mini on AIME, where it proxies for examinee strength.
- **Self-preference persists across difficulty strata.** On GSM8K and QuALITY, self-preference FPR gap increases with easier questions (+16.9 to +31.3 and +10.5 to +19.4); bias persists at all difficulty levels, so difficulty stratification alone does not eliminate it.
- **Calibrated WMV matches an oracle without labels.** Under a simulated 12-week deployment with drifting task mix, the disagreement-based WMV estimator tracks an oracle with perfect FPR/FNR knowledge within 0.5 percentage points on average, while unweighted majority vote degrades under drift.
- **Use per-judge FPR/FNR, not aggregate accuracy, in evaluation reports.** A judge can score accurate overall while systematically inflating the scores of stronger models; evaluation reports should include per-judge FPR and FNR, and when multiple judges are available, calibrated WMV should be preferred over single-judge or unweighted voting.

## Entities mentioned

- [[Entities/Concept/absolute-scoring-bias|absolute-scoring bias]] (Concept)
- [[Entities/Concept/judging-accuracy|judging accuracy]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/disagreement-based-wmv-estimator|disagreement-based WMV estimator]] (Method)
- [[Entities/Method/unweighted-majority-vote|unweighted majority vote]] (Method)
- [[Entities/Method/wmv|WMV]] (Method)
- [[Entities/Tool/gpt-4.1-mini|GPT-4.1-mini]] (Tool)
- [[Entities/Dataset/aime|AIME]] (Dataset)
- [[Entities/Dataset/gsm8k|GSM8K]] (Dataset)
- [[Entities/Metric/fpr|FPR]] (Metric)
- [[Entities/Metric/pearson-r|Pearson r]] (Metric)
- [[Entities/Paper/can-we-trust-llm-judges|Can We Trust LLM Judges]] (Paper)
