---
type: "source-note"
title: "Notes on: Same model, same tasks, 4.4× the cost: the harness nobody reports"
raw: "same-model-same-tasks-4-4-the-cost-the-harness-nobody-reports"
url: "https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/"
created_at: "2026-12-11T15:05:29Z"
updated_at: "2026-12-11T15:05:29Z"
---

# Notes on: Same model, same tasks, 4.4× the cost: the harness nobody reports

- Source: [[same-model-same-tasks-4-4-the-cost-the-harness-nobody-reports]]
- Link: <https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/>

## What it says

Toloka compared two harnesses (Harbor with its native Terminus-2 agent and Toloka Forge, open source under Apache 2.0) across ten models and 3,000 trials on Terminal-Bench-format tasks built by Toloka and never published, holding provider, temperature, token ceiling, reasoning effort and per-trial time limit constant. The model, the tasks and the provider were identical; only the loop around the model changed. Accuracy mostly does not separate the harnesses, cost separates them on every model, and the way trials end is hidden from pass/fail status. The authors argue a benchmark score without its harness is incomplete and that two agent results should be compared by three checks: the harness that produced each number, the cost per solved task, and how trials ended.

## Claims drawn from this source

- **Every agent benchmark score comes out of a harness, and papers and leaderboards almost never say which harness they used.** Every agent benchmark score comes out of a harness: the software that gives a model a task, runs its commands, decides when it's done and tracks what it spent. Papers and leaderboards almost never say which harness they used.
- **The same model on the same tasks can differ by up to 4.4x in cost depending only on the harness.** Haiku 5.5 on the same 50 Terminal-Bench tasks cost $20 under Toloka Forge and $82 under Harbor, scoring 71% under Forge and 13 points lower under Harbor. Across ten models, Toloka Forge was cheaper on eight models, from 1.13x on Fable up to 4.4x on DeepSeek; across the board, $1,731 on Harbor against $1,414 on Toloka Forge for identical work, 1.22x in aggregate and 1.32x at the median.
- **Accuracy is a coin flip on most models; it separates on three of ten.** On seven of ten models the harness made no measurable difference: their 95% confidence intervals cross zero. On three, it moved scores by 13 to 18 points in both directions: DeepSeek v4.1 Flash runs 18 points better under Harbor, while Haiku 5.5 and Grok 4.7 run 13 points worse.
- **Harbor costs more per run and in machine time, even at the same accuracy.** Harbor cost 1.22x more in API spend and needed 2.7x more machine time: 523 trial-hours against 193, or 330 extra hours of occupied runners for identical work. Harbor's median trial is longer on all ten models, from 1.08x on Gemini to 5.45x on Sonnet.
- **The harness cost lives in turns and tool calls, not in the model's token speed.** Per-token speed tracks the model, not the harness: Harbor runs between 0.67x and 1.71x the engine's milliseconds-per-token, with the direction flipping model by model. Harbor takes more turns on nine of ten models (40 against 14 on Haiku, 29 against 15 on Luna) and up to 4.5x the tool calls (108 against 24 on DeepSeek).
- **Some turns produce no action, and Harbor's loop wastes more of them.** Under Toloka Forge, the share of turns that produced no action sits between -2% and +10% across every model. Under Harbor the range spans 182 points (-121% to +61%), with Haiku at +61%, Sonnet at +25% and Gemini at +14%. Haiku's 4.21x cost comes from 70 of 150 Harbor trials running to the 250-turn cap, where 74% of turns produce no command at all.
- **Trial endings are invisible in pass/fail status.** All 74 Harbor trials that hit the turn limit returned without raising anything, and pass/fail status cannot distinguish them from a trial that solved the task on turn nine. Harbor also under-reported DeepSeek's cost by 4.6x ($16 claimed against $74 paid), because that model returns most of its output as reasoning tokens and Harbor's accounting prices them at zero.
- **Three checks should precede comparing two agent results.** Which harness produced each number; how trials ended (comparing turn counts against the cap and checking costs against the invoice); and cost per solved task, not just cost per trial, because a harness that stops trials early can look cheaper per trial.
