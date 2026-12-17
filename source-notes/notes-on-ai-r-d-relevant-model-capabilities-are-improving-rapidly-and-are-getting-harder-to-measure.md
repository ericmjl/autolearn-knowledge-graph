---
type: "source-note"
title: "Notes on: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure"
raw: "ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure"
url: "https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
created_at: "2026-12-17T22:05:30Z"
updated_at: "2026-12-17T22:05:30Z"
---

# Notes on: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure

- Source: [[ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure]]
- Link: <https://metr.org/blog/2026-11-20-q4-2026-capability-update/>

## What it says

METR's Q4 2026 capability post argues that AI R&D-relevant tasks split into verifiable work with clear scores and judgment-heavy work with no cheap check. Models match or beat skilled humans on verifiable optimization tasks, but on hard-to-verify and judgment tasks they lack a cheap success signal, so final outputs are judged by humans or by models given a human-written rubric. Models performing worse on high-lifecycle-cost tasks suggests realism and verifiability trade off, and AI judges are overgenerous when judging outputs from similarly strong models.

## Claims drawn from this source

- **Hard-to-verify tasks lack a cheap check for success.** Agents work on an open-ended research problem with no cheap check for success or progress; final outputs are typically judged by humans or a model given a human-written rubric.
- **Judgment means choosing well without clear, fast empirical feedback.** By judgment, METR refers to the ability to make good choices in the absence of clear and fast empirical feedback, often driven by strong argument and reasoning or by experience applied through learned heuristics; it short-circuits otherwise necessary and expensive feedback loops.
- **AI judges overestimate outputs from similarly strong models.** When asked to score tasks for usefulness, frontier models agree with human ratings on tasks made by weaker models but give inappropriately high scores on tasks made by stronger or similarly strong models. The judge with the highest agreement (Opus 5.5) scores Astra's tasks about 0.2 out of 1 more highly than the human.
- **High lifecycle cost tasks penalize time horizon.** Lifecycle Cost is roughly the cost to develop a containerized environment for the task and run and score it 100 times. A doubling of lifecycle cost for a task of a given length imposes a difficulty penalty roughly equivalent to halving the time horizon.
- **Models outperform most humans on verifiable optimization tasks but not top experts.** On TH2 verifiable task families with large pools of pre-existing human data, AI agents had high-percentile performance but generally could not beat the very top performing humans.
- **Agent swarms help on verifiable tasks, unclear or negative elsewhere.** Swarms are helpful on verifiable tasks with a clear metric and fast feedback compared to best-of-k, and have unclear or negative effects on other tasks; the swarm experiments used approximately $500k in tokens.
- **Time horizons double roughly every 3.6 months.** Across the TH1.1 and TH2 suites, time horizons are doubling roughly every 3.6 months (95% CI 2.08-4.94), or 110 days; the combined-suite doubling time is similar to the trend OpenAI recently reported on internal research tasks.
