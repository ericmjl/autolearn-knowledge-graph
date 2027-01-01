---
type: "evergreen"
title: "Rolling-window calibration plus ACI feedback restore coverage under drift"
created_at: "2027-01-01T05:04:38Z"
updated_at: "2027-01-01T05:04:38Z"
inputs: ["notes-on-conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold", "conformal-set-size-plus-a-drift-gate-re-derive-the-risk-band"]
provenance_urls: ["https://dev.to/whatsonyourmind/conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold-466g", "https://groundy.com/articles/calibrated-llm-monitoring-conformal-prediction-with-drift-detection/", "https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/", "https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do conformal risk-sharing certificates get re-certified under temporal drift without re-fitting the whole policy?"]
---

# Rolling-window calibration plus ACI feedback restore coverage under drift

Agent synthesis

Rolling-window calibration plus Adaptive Conformal Inference restore the advertised coverage when residuals drift. A rolling pool slides the calibration set forward each step so the score scale tracks the current regime, and the ACI feedback loop nudges alpha up when coverage runs too high and down when it runs too low, holding realized coverage at the target with no exchangeability assumption. According to [[notes-on-conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold|the drift source]], a frozen 90% band calibrated on the first 500 points reaches 58% coverage overall and only 35% in the last quarter of a 4000-step series whose residual spread grows quadratically. ACI alone still caps out once residuals pass the largest score ever seen, and the rolling window alone still drifts off target, so the pair lands at 0.900 coverage where the static method collapses to 0.35.

The coverage guarantee is a live contract, not a one-time certificate. In [[conformal-set-size-plus-a-drift-gate-re-derive-the-risk-band|the drift-gate note]], the guarantee is suspended when a drift detector fires and downstream rules fall back to conservative defaults until re-calibration completes. The rolling-plus-ACI design moves that re-derivation into the run itself, continuously, with no waiting interval for a re-calibration job. Coverage is itself a cheap drift signal: a 90% estimate over a 100-point window carries a plus-or-minus 3-point sampling wobble, so sustained deviation across many points is the trigger, not one short window.

Pick gamma in the 0.01-0.05 range and tune it against the realized coverage trace, not in the abstract. Normalize the score (|y - yhat|/sigma_hat) or use Conformalized Quantile Regression when noise is heteroscedastic, so bands widen where the data is actually noisy. On any served interval where a too-narrow band is expensive, run a rolling window plus ACI feedback and watch the realized coverage trace as the drift alarm.

## Where it comes from

- [[notes-on-conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold|Conformal prediction silently breaks under drift - and how to make it hold]]

## What this builds on

- [[conformal-set-size-plus-a-drift-gate-re-derive-the-risk-band|Conformal set size plus a drift gate re-derive the risk band]]
