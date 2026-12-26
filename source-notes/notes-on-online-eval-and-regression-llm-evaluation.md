---
type: "source-note"
title: "Notes on: Online eval and regression · LLM evaluation"
raw: "online-eval-and-regression-llm-evaluation"
url: "https://learnaiengineering.dev/series/llm-evaluation/chapter/online-eval-and-regression"
created_at: "2026-12-26T15:02:26Z"
updated_at: "2026-12-26T15:02:26Z"
---

# Notes on: Online eval and regression · LLM evaluation

- Source: [[online-eval-and-regression-llm-evaluation]]
- Link: <https://learnaiengineering.dev/series/llm-evaluation/chapter/online-eval-and-regression>

## What it says

A Learn AI Engineering lesson on the eval-driven deploy loop: CI eval gates on every PR catch known regressions, while online eval samples 1% of production traffic, scores it with a judge, and alerts with auto-rollback on drift. The loop runs continuously, with a weekly golden-set refresh from real traffic and quarterly judge recalibration, and the chapter frames CI-only as blind to unknown regressions while online-only lets known regressions reach users.

## Claims drawn from this source

- **CI eval catches known regressions before deploy.** The CI stage runs the golden set on every pull request; if the candidate regresses beyond a threshold (threshold 0.05 in the worked example), the merge is blocked before deploy.
- **Online eval catches unknown regressions in production.** The online stage samples 1% of production traffic, scores the answers with a judge (e.g. judge_faithfulness on answer and context), and alerts on score drops.
- **Drift alerts trigger auto-rollback.** A deque of the last 1000 scores feeds a running average; an 8% drop below a baseline of 0.82 fires an alert and triggers a rollback.
- **The production eval loop combines CI and online stages.** The loop is: PR opens, CI runs eval, gate blocks or approves, deploy, 1% online sampling, score drop triggers alert and auto-rollback, then fix and repeat.
- **Golden set refreshes weekly from real traffic.** The production eval loop pairs the CI gate with online eval on 1% of traffic, drift alerts with auto-rollback, a weekly golden-set refresh from real traffic, and quarterly judge recalibration.
- **CI-only is blind to unknown failures.** CI-only misses unknown regressions: production queries the golden set does not cover, model provider silent changes, and data drift. Online-only lets known regressions reach users.
