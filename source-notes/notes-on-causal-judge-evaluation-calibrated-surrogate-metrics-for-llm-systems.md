---
type: "source-note"
title: "Notes on: Causal Judge Evaluation: Calibrated Surrogate Metrics for LLM Systems"
raw: "causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems"
url: "https://arxiv.org/html/2512.11150"
created_at: "2026-12-30T12:01:47Z"
updated_at: "2026-12-30T12:01:47Z"
---

# Notes on: Causal Judge Evaluation: Calibrated Surrogate Metrics for LLM Systems

- Source: [[causal-judge-evaluation-calibrated-surrogate-metrics-for-llm-systems]]
- Link: <https://arxiv.org/html/2512.11150>

## What it says

Causal Judge Evaluation (CJE) reframes LLM-as-judge evaluation as calibrated surrogate estimation: a small oracle-labeled slice trains a mean-preserving calibrator for cheap judge scores, and each new policy gets a fresh mean-residual transport test on its own oracle audit slice. The paper reports that at 5% oracle fraction, calibration plus Direct evaluation achieves 99% pairwise ranking accuracy at 14x lower cost than full oracle, and that naive confidence intervals on uncalibrated scores achieve 0% coverage while bootstrap with bias correction reaches ~95%. It also shows importance-weighted OPE fails even after weight stabilization lifts ESS above 80%, because the logger rarely visits target-typical regions (TTC 19-49%, CLE factors 24-61x), and recommends Direct mode plus a TTC >= 0.70 gate for logged data.

## Claims drawn from this source

- **Uncalibrated judge scores invert rankings and give zero-coverage intervals.** Without calibration, higher judge scores can predict lower true value; naive 95% CIs on uncalibrated scores capture the true value in 0 of 50 seeds. Bootstrap inference with bias-corrected estimation (hat theta_aug) restores ~95% coverage.
- **5% oracle fraction reaches 99% pairwise ranking accuracy at 14x lower cost.** On 4,961 Arena prompts with 5 policies and a 16x oracle/judge cost ratio, Direct with two-stage calibration achieves 99% pairwise ranking accuracy at 5% oracle fraction; across 5-50% oracle and varying n, accuracy averages 94% (vs 38% for SNIPS).
- **Importance-weighted OPE fails despite healthy effective sample size.** Weight stabilization lifts ESS from <1% to >80%, yet calibrated IPS stays near-random (47% pairwise). The CLE bound explains this: TTC ranges 19-49% with CLE factors of 24-61x, so the logger rarely visits target-typical regions and the precision floor cannot be beaten by weight tuning.
- **Gate on TTC >= 0.70 before relying on logged data.** Mean-per-token surprisal defines the 90th-percentile target-typical region; if TTC is below 0.70 (calibrated for MDE ~0.02 at n ~5k), standard errors are too large to distinguish realistic policy differences, so prefer Direct or DR. In the benchmark, only near-clone policies pass the threshold.
- **Transport is audited per policy with a mean residual test.** For each target policy, CJE tests whether E[Y - f(S,X)] sits at zero on a fresh oracle audit slice. The base-trained calibration transports to clone, premium, and prompt-engineered policies but fails for an adversarial unhelpful policy (-0.31 level shift), which is flagged; on failure, recalibrate or refuse level claims for that cell.
- **Calibration uncertainty share ranges from 0% to over 50%.** At 100% oracle fraction no calibration is needed (0% share); at 5% oracle fraction calibration variance accounts for over 50% of total variance (~90% at 5% in one figure), so ignoring it produces catastrophically narrow intervals.
- **Optimal oracle budget follows a square-root law.** The optimal ratio of oracle labels m to judge scores n follows a closed-form square-root law from costs and variances; if the calibration-uncertainty share omega satisfies omega/(1-omega) > Spend_oracle/Spend_surrogate, the experiment is under-investing in oracle labels.
- **Teacher forcing is unreliable and rarely supported by providers.** Even for a clone policy (identical to logger), raw ESS is 26% rather than the theoretical 100%; 39 of 5,000 prompts were filtered (11 TF conformance failures, 28 missing target-policy logprobs), and major closed-source providers (OpenAI, Anthropic, Google) do not support teacher forcing for chat models.
