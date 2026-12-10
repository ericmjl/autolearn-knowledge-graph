---
type: "source-note"
title: "Notes on: Agreement Measurement for Rubric-based LLM Judges: What to Report and Why"
raw: "agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why"
url: "https://arxiv.org/html/2606.00093"
created_at: "2026-12-10T00:03:50Z"
updated_at: "2026-12-10T00:03:50Z"
---

# Notes on: Agreement Measurement for Rubric-based LLM Judges: What to Report and Why

- Source: [[agreement-measurement-for-rubric-based-llm-judges-what-to-report-and-why]]
- Link: <https://arxiv.org/html/2606.00093>

## What it says

A rubric-based LLM judge's reported agreement number is a measurement protocol, not a statistic: the judgment scale, the population of cases retained, the handling rule for abstentions and invalid outputs, and the aggregation rule jointly decide what the number estimates. The authors restate known psychometrics and reliability results for this setting, show that five binary agreement metrics collapse to one statistic, and quantify how much protocol choices move reported accuracy on the same verdicts. Their headline case studies show 34 points of accuracy spread from handling rules alone on a judge cascade, and 34.8 points from four protocol choices on a rubric benchmark, with no single verdict changed.

## Claims drawn from this source

- **Five binary agreement metrics are one statistic.** On non-degenerate binary verdict vectors, Pearson's r, Spearman's rho, Kendall's tau-b, the phi coefficient, and the Matthews correlation coefficient are exactly the same number; reporting several repeats one statistic under different names.
- **Kappa differs from phi only through a marginal-mismatch factor.** Cohen's kappa equals q(pi, pi_hat) times phi, where q in (0,1] depends on the human and judge MET rates; the two are equal when the rates match, and they share asymptotic variance there.
- **Protocol choices can move reported accuracy by tens of points.** On 2,007 real rubric decisions, verdict extraction, MET threshold, abstention rule, and aggregation level together move reported accuracy from 0.551 to 0.899 without changing a single verdict; on the judge cascade, exclusion versus recoding versus three-class handling alone spans 0.874 to 0.534 on the same predictions.
- **Exclusion identifies full-set accuracy only as an interval whose width is the uncovered fraction.** At joint coverage gamma, full-set forced-choice accuracy is known only to an interval as wide as 1 - gamma; a judge covering 60% of cases at 0.90 covered accuracy guarantees only 0.54 full-set accuracy, so covered accuracy must never be reported without joint coverage.
- **Abstention drift is a leading indicator.** Tracked over time, the abstention rate is often the first observable symptom of prompt instability or distribution shift, and abstention rate should be tracked separately from covered accuracy as a canary.
- **Abstention needs per-criterion, per-side tracking.** Human and judge abstention rates belong in the report separately, with tie and invalid rates, and joint coverage when both sides may abstain; the authors show coverage ranging from 0.655 to 1.000 across nine criteria of one benchmark, and that reweighting only recovers the full latent table when abstention is conditionally independent of the latent verdicts given observed features.
- **Micro and macro averaging answer different questions.** Pooling every covered decision gives micro-kappa 0.040 while per-criterion macro-averaging gives 0.009, because pooling weights frequent criteria and macro weights criteria equally; the report must name the aggregation level and never compare judges across levels.
- **Agreement among ensemble members is one statistic, but never validates against a human reference.** On complete binary judge panels, Krippendorff's alpha and Fleiss' kappa determine each other exactly, with alpha >= kappa_F and equality as the panel grows; inter-judge disagreement can reflect rubric ambiguity, judge-specific bias, or sampling instability, and high agreement within an ensemble never substitutes for validation against a human reference.
