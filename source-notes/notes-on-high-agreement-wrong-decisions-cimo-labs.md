---
type: "source-note"
title: "Notes on: High Agreement, Wrong Decisions | CIMO Labs"
raw: "high-agreement-wrong-decisions-cimo-labs"
url: "https://www.cimolabs.com/blog/agreement-not-calibration"
created_at: "2026-12-14T07:02:48Z"
updated_at: "2026-12-14T07:02:48Z"
---

# Notes on: High Agreement, Wrong Decisions | CIMO Labs

- Source: [[high-agreement-wrong-decisions-cimo-labs]]
- Link: <https://www.cimolabs.com/blog/agreement-not-calibration>

## What it says

The source argues that judge development and judge validation are two different steps that teams collapse into one. Prompt iteration on a golden set is legitimate; reporting the final agreement as proof of calibration is not, because the same labels were used to improve the judge and to validate it. Agreement proves ranking, not level calibration: a judge that perfectly orders responses can still assign wrong means, so Cohen's kappa and Spearman rho do not prove that 0.8 means 80% human quality. Reusing the same labels across iteration rounds also makes the golden set non-independent of the judge. Widening the data does not fix the problem: more judge samples tighten confidence intervals around the judge's own mean, not the oracle's quality, so you become more confidently wrong. The fix is a three-step protocol: split human labels between development and validation, run a transport test with 50-200 oracle labels per new policy against the null that residuals E[Y - f(S)] are zero, and bootstrap confidence intervals with refits of the calibration function so coverage reflects calibration uncertainty.

## Claims drawn from this source

- **Prompt iteration is legitimate; reusing the same labels as validation evidence is not.** Iterating the judge prompt on the golden set is how a judge gets built. The break is reporting the final agreement score on that same data as independent evidence of calibration: development and validation collapse into one step.
- **Criteria drift loosens the validation the longer a judge iterates.** Shankar et al. (2024) documented that labeling criteria co-evolve with the data during iteration. Each round of rubric refinement implicitly narrows what the judge considers good to match the specific golden examples.
- **Agreement metrics prove ranking, not calibration.** Spearman rho and Kendall tau are invariant to monotone transforms of the judge's scores; a judge with perfect rho can still assign means that map to wrong quality. Cohen's kappa measures category agreement, not level calibration either.
- **More judge data tightens the interval around the wrong quantity.** On 10,000+ samples the standard error shrinks and the confidence interval tightens around E[S], not E[Y]. If the bias b = E[S] - E[Y] is nonzero, coverage for E[Y] goes to zero as n grows: you become more confidently wrong.
- **Validated once is unfalsifiable.** Without fresh oracle labels per policy, the claim that calibration holds for future policies cannot be falsified. A new policy, prompt template, or population shift can move the calibration surface with no way to detect it.
- **Transport test catches calibration break.** For each policy, spend 50-200 oracle labels on its outputs and test H0: E[Y - f(S,X)] = 0. Well-behaved policies pass with residuals at zero; the adversarial 'Unhelpful' policy failed with delta equals -0.31, p < 0.001.
- **Calibration-aware bootstrap restores coverage.** Naive confidence intervals miss calibration uncertainty: at 5% oracle coverage, calibration variance accounts for over 50% of total variance. Calibration-aware CIs achieve nominal ~95% coverage; the uncalibrated approach achieved 0% coverage for oracle policy values in the Chatbot Arena benchmark.
- **The label budget has a principled stopping rule.** Budget m approximately (2.8 sigma / delta)^2 oracle labels to detect a bias of delta at 80% power, two-sided alpha = 0.05. With sigma approximately 0.25 and delta = 0.05, that is about 200 labels.
