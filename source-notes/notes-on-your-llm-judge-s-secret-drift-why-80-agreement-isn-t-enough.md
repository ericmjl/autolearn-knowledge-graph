---
type: "source-note"
title: "Notes on: Your LLM Judge's Secret Drift: Why 80% Agreement Isn't Enough"
raw: "your-llm-judge-s-secret-drift-why-80-agreement-isn-t-enough"
url: "https://www.khetwal.com/blog/your-llm-judge-s-secret-drift-why-80-agreement-isn-t-enough"
created_at: "2026-12-09T19:04:17Z"
updated_at: "2026-12-09T19:04:17Z"
---

# Notes on: Your LLM Judge's Secret Drift: Why 80% Agreement Isn't Enough

- Source: [[your-llm-judge-s-secret-drift-why-80-agreement-isn-t-enough]]
- Link: <https://www.khetwal.com/blog/your-llm-judge-s-secret-drift-why-80-agreement-isn-t-enough>

## What it says

The article argues that LLM-as-a-judge metrics lie to teams because the judge itself drifts, in two forms: model drift when a provider quietly updates the judge model, and rubric drift when the team's own prompt improvements tighten the standard. It gives a four-step calibration process built on a locked golden set of human-labeled examples, agreement measurement against that set, a re-calibration cadence, and a control-variable diagnosis that separates a real product regression from a measurement artifact.

## Claims drawn from this source

- **Judge drift comes in two faces.** The judge is a system of a language model and a rubric prompt; both can change over time, and both look from the outside like the product getting worse or better.
- **Model drift is a black box.** Most teams call a third-party provider's judge model, so an update can silently change how it scores, even when the application being measured never changed.
- **Rubric drift moves the goalposts.** Adding a grounding clause to the rubric makes the judge stricter, so a response that scored 9/10 last week can score 1/10 afterward, eroding historical comparability of metrics.
- **A golden set is the anchor.** A static collection of 100-200 diverse production examples labeled by at least two experts against a stable rubric, then locked immutable, serves as the fixed point for every future judge.
- **Agreement targets are 75-90 percent.** Numerical scores can be compared within a tolerance or by Pearson correlation, and categorical labels by precision, recall, and F1; a target of 75-90% agreement with human labels is the practical bar.
- **Calibration needs a cadence, not a one-time run.** Re-calibrate when the provider announces a new judge model, when a significant rubric or prompt change ships, and at least quarterly to catch gradual unannounced drift; log each run with date, judge version, and agreement score.
- **Calibration score is a control variable.** When production scores drop and calibration agreement is stable, the problem is the application; when both move, the drop is a measurement artifact and the expectations should be re-baselined.
