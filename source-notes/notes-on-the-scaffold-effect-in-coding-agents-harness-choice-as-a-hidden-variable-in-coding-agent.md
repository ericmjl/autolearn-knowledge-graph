---
type: "source-note"
title: "Notes on: The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation"
raw: "the-scaffold-effect-in-coding-agents-harness-choice-as-a-hidden-variable-in-coding-agent"
url: "https://arxiv.org/html/2607.22585"
created_at: "2026-12-12T20:02:03Z"
updated_at: "2026-12-12T20:02:03Z"
---

# Notes on: The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation

- Source: [[the-scaffold-effect-in-coding-agents-harness-choice-as-a-hidden-variable-in-coding-agent]]
- Link: <https://arxiv.org/html/2607.22585>

## What it says

The scaffold effect in coding-agent evaluation: across Qwen 3.6 Plus and MiniMax M2.5 on a 50-task subset of Terminal-Bench Pro, harness choice (Goose, OpenCode, OpenHands-SDK) drives up to a 40x difference in tokens per solved task, while paired within-model pass-rate differences stay within 0-8 points. The harness is a causal, model-independent variable, so the unit of comparison should be the harness-model pair, not the model name.

## Claims drawn from this source

- **Harness choice drives up to a 40x difference in tokens per solved task.** Across 300 trials (3 harnesses x 2 models x 50 tasks), OpenCode consumes roughly 40x more tokens per solved task than Goose, while paired within-model pass-rate differences stay within 0-8 percentage points (95% paired-task bootstrap CIs include zero for all but the largest gap).
- **The harness-model pair is the right unit of evaluation.** The authors argue that model-to-model comparison is valid only when the harness is fixed; when it varies, performance and efficiency conflate model and scaffold effects, so leaderboards should adopt harness-model pairs with tokens per solved task, average no-action turns, and the failure-category vector as first-class metrics alongside pass rate.
- **No-action turns are a per-task oversight tax.** OpenCode averages 2.0-2.16 no-action turns per task versus 0.2-0.3 for Goose, about a 10x ratio, replicating across both models; each idle turn is a full round-trip the user waits through.
- **Failure fingerprints replicate across models.** Goose is REASON-dominated (20/15 REASON failures, zero VERIFY), OpenHands-SDK is VERIFY + MAX_TURNS (6/8 VERIFY, 6/6 MAX_TURNS), and OpenCode is TIME + idle spinning (5/10 TIME, 4/1 HANG, zero VERIFY), an harness-level bias that is largely model-independent.
- **Token cost is amortized across solved tasks.** Tokens per solved task is the cell-wide sum of tokens_total divided by the cell's solved count, with failed and infrastructure-error trials included in the numerator, so it is the cost a deployer absorbs per successful task.
- **The token gap is not a turn-count artifact.** Average turn counts are 21-27 for OpenCode versus 18-25 for Goose (~1.2x), so the per-task token gap comes from per-turn context growth, tool serialization, and harness-specific token accounting, not longer runs.
