---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Calibration Interview Questions and Scenario Answers"
raw: "llm-as-a-judge-calibration-interview-questions-and-scenario-answers"
url: "https://qabattle.com/blog/llm-judge-calibration-interview-questions-scenarios"
created_at: "2027-01-01T02:03:23Z"
updated_at: "2027-01-01T02:03:23Z"
---

# Notes on: LLM-as-a-Judge Calibration Interview Questions and Scenario Answers

- Source: [[llm-as-a-judge-calibration-interview-questions-and-scenario-answers]]
- Link: <https://qabattle.com/blog/llm-judge-calibration-interview-questions-scenarios>

## What it says

A 20-scenario interview guide for LLM-as-a-judge calibration, built around the position that a judge is a measurement instrument with failure modes, not an oracle attached to a test runner. It covers calibration-set design, abstention and ties, bias probes, and the change-control discipline that keeps a deployed judge honest. The operational spine is a set of recalibration triggers and a drift-detection loop that compares four lineages before any recalibration decision.

## Claims drawn from this source

- **Judge changes are part of the measured system, so calibration reruns after prompt, model, or configuration changes.** The guide states that recalibration should run after rubric, judge prompt, model, output format, domain mix, or application behavior changes, and whenever monitoring reveals drift in human disagreement patterns.
- **Drift diagnosis compares four lineages before recalibration.** Drift can originate in the judge, rubric, application distribution, or reference context, so diagnosis compares all four lineages before recalibration rather than jumping straight to a prompt rewrite.
- **Abstention reporting is separate from failure reporting.** The guide requires a structured abstention reason when required fields are absent or contradictory, routes high-risk abstentions to humans, and reports the abstention rate separately from failures; treating an abstention as a pass rewards missing telemetry.
- **Rare failures are sampled with a stable bridge subset across judge changes.** The calibration set combines representative traffic with enriched known failures, adversarial constructions, and near-boundary outputs, keeps source proportions as metadata, refreshes the rare-failure pool from incident reviews, and retains a stable bridge subset for comparison across judge changes.
- **Drift monitoring samples judged cases for blinded human review and watches a sentinel set.** Monitoring preserves a stable sentinel set, samples judged cases for blinded human review, and tracks disagreement by rubric criterion, language, task family, and output form; it also investigates changes in abstention, invalid output, and rationale evidence.
- **Focusing on aggregate agreement hides costly slice errors.** One agreement figure can conceal misses of unsupported citations while matching humans on easy formatting checks, so confusion matrices and rationales are inspected per criterion and risk slice.
- **A judge can rank failures well yet stay unfit for release gating.** The guide allows a judge to prioritize human queues or cluster regressions while banning reuse of its score as a release gate when it has unstable boundary decisions or unacceptable false passes in a critical slice.
- **Tie and abstain states are calibrated, not silently collapsed.** Forcing a pairwise winner creates false precision and can amplify position bias, so the judge defines when to return tie, both-fail, or abstain, and calibration measures those outcomes against human decisions.
