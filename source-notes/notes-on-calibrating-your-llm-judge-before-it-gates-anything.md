---
type: "source-note"
title: "Notes on: Calibrating your LLM judge before it gates anything"
raw: "calibrating-your-llm-judge-before-it-gates-anything"
url: "https://agentreliability.dev/k/calibrating-your-llm-judge"
created_at: "2026-12-08T18:02:21Z"
updated_at: "2026-12-08T18:02:21Z"
---

# Notes on: Calibrating your LLM judge before it gates anything

- Source: [[calibrating-your-llm-judge-before-it-gates-anything]]
- Link: <https://agentreliability.dev/k/calibrating-your-llm-judge>

## What it says

The guide turns an LLM judge from vibes into an instrument: sample and audit real graded items, measure agreement with a human reference, probe position, verbosity, self-preference, and reasoning-limit biases directly, bound the noise with standard errors, write the promotion decision, and recalibrate on every judge-model or prompt or task-distribution change.

## Claims drawn from this source

- **Published agreement numbers do not transfer to your domain.** Published agreement numbers were measured on other domains, other prompts, and other judge models; none of it transfers to your setup automatically. Calibration is the transfer measurement.
- **Human-level agreement is the ceiling.** Strong LLM judges can reach over 80% agreement with human preferences, the same level humans reach with each other, so a judge at 80% agreement with a human panel that agrees 81% with itself is calibrated, not broken.
- **Probe the biases directly, not by hoping they average out.** Position: re-grade pairwise items with the order swapped and treat the flip rate as the position bias. Verbosity: grade length-controlled variants of the same content and measure the drift. Self-preference: if the judge also generates candidates, measure the delta it awards its own outputs. Reasoning limit: check agreement separately on the hardest stratum; judges degrade there first.
- **Judge-fed comparisons need error bars.** Treat graded items as samples from a larger population and report standard errors; re-run the judge on the same items to get run-to-run variance. The minimum score difference that means anything is defined by that variance plus sampling error, and the number ships next to every judge-fed comparison.
- **Recalibration is triggered, not spot-checked.** Recalibrate when the judge model changes (including provider-forced upgrades), when the judge prompt or rubric changes, when the task distribution being graded changes, or when the candidate model family changes. The instrument changed; its old calibration is a memory.
- **Promotion is precision-bounded.** The judge may gate only the decisions whose required precision its measured agreement supports. Everything else reports as telemetry.
- **The human reference sample is the expensive part.** Calibration bounds a judge; it does not make it deterministic. Gates that need reproducible verdicts stay on execution-based grading, and the standard tooling makes running the calibrated judge cheap; the expensive part is the 100-200 item human reference sample.
