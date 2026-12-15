---
type: "evergreen"
title: "A trial-level canary turns a score dip into a sized response"
created_at: "2026-12-15T12:15:44Z"
updated_at: "2026-12-15T12:15:44Z"
inputs: ["notes-on-llm-eval-canary-separate-regression-from-sampling-noise", "eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline"]
provenance_urls: ["https://www.itechguides.com/how-to-build-a-post-launch-eval-canary-that-separates-llm-regression-from-sampling-noise/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How many repeat samples and what majority threshold should a grader require before a single flip counts as a real regression?"]
---

# A trial-level canary turns a score dip into a sized response

Agent synthesis

A score dip is only a signal to act when the record keeps results for each item and each trial and the team has declared in advance what size of decline matters operationally. According to [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|the canary source]], a lower score cannot by itself show whether a shift is concentrated in a few difficult items, reflects unstable outputs on the same items, or spreads across the set. The per-item, per-trial record is the mechanism that separates those readings, and it is also what lets the analysis target the question the score was built to answer instead of a vague quality number.

The per-trial machinery comes from [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|the grader note]]: unreliable cases get three samples with a majority decision, and five more samples when a case disagrees with its baseline. A flip that shows once reads as noise; a flip that shows on every sample reads as a change. In [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|the canary source]], the practical degradation threshold is written before the comparison and names the smallest decline worth investigating, and NIST's 22 models, 198 items, and 8 trials are treated as details of one study, not as a production recipe. The synthesis is that the trial count and the majority rule serve the declared boundary rather than the other way around: more trials characterize variability on the frozen set, more distinct items give coverage beyond it, and neither alone proves a regression is real.

The decision point follows from this pairing. In [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|the grader note]], gains stay in the baseline and losses wait for a person. In [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|the canary source]], threshold crossing starts a defined response, investigate, reproduce, and contain, and never declares cause. In [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|the canary source]], repeated fixed-sample checks stopped at a threshold break the advertised false-positive guarantee, so the analysis predefines the sample size and time of analysis or uses a sequential inference method. In [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|the grader note]], a missing result is never a pass; in [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|the canary source]], the set stays honest by freezing and versioning it per comparison and by folding production failures into a later version, so each comparison stays stable while the set can grow.

Declare the boundary before the first run, keep trial-level records, and let the score start a response rather than a verdict: investigate, reproduce, and contain, then add what production taught the team to a later version of the set.

## Where it comes from

- [[notes-on-llm-eval-canary-separate-regression-from-sampling-noise|LLM Eval Canary: Separate Regression From Sampling Noise]]

## What this builds on

- [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]]
