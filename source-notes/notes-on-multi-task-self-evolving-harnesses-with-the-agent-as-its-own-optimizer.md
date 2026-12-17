---
type: "source-note"
title: "Notes on: Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer"
raw: "multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer"
url: "https://www.alphaxiv.org/abs/2609.38372"
created_at: "2026-12-17T18:03:50Z"
updated_at: "2026-12-17T18:03:50Z"
---

# Notes on: Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer

- Source: [[multi-task-self-evolving-harnesses-with-the-agent-as-its-own-optimizer]]
- Link: <https://www.alphaxiv.org/abs/2609.38372>

## What it says

The authors propose a framework where the same frozen model, on the same harness version, first solves tasks as the solver and then acts as the proposer, reading the complete run records and directly editing the harness that runs it. Each evolution batch draws tasks from five benchmarks across different domains, training and held-out tasks stay strictly separated, and five out-of-distribution benchmarks are evaluated that were not used in the first stage. The two stages, multi-task pretraining and continual training, borrow the deep learning shape. From a 49-line seed harness, harnesses evolved by GLM-5.3 and GPT-5.6 Sol gain about 5 points on in-distribution benchmarks and are on par with Claude Code and Codex; the GPT-5.6 Sol harness also matches Codex on the five out-of-distribution benchmarks. Weaker models benefit less: GLM-5.3-Flash gains under 2 points and the GPT-5.6 Luna harness scores below the seed. Continued evolution on Claw-Eval in the second stage further improves GPT-5.6 Sol and GLM-5.3-Flash on multimodal tasks.

## Claims drawn from this source

- **One frozen model acts as both solver and proposer.** The same frozen model, on the same version of the harness, first solves tasks as the solver and then, acting as proposer, reads the complete run records and directly edits the harness that runs it.
- **Multi-domain batches with strict train/held-out separation.** Each evolution batch draws tasks from five benchmarks in different domains; training and held-out tasks are strictly separated, and five out-of-distribution benchmarks are evaluated that were not used in the first stage.
- **Two-stage deep-learning-style protocol.** The design borrows from deep learning training and has two stages, multi-task pretraining and continual training.
- **Evolved harnesses gain about 5 points in-distribution.** Starting from a 49-line seed harness, harnesses evolved by GLM-5.3 and GPT-5.6 Sol gain about 5 points on the in-distribution benchmarks.
- **Evolved harnesses match Claude Code and Codex.** The evolved harnesses are on par with Claude Code and Codex on these benchmarks, and the GPT-5.6 Sol harness is also on par with Codex on five out-of-distribution benchmarks.
- **Weaker models benefit less from self-evolution.** GLM-5.3-Flash gains less than 2 points, and the harness evolved by GPT-5.6 Luna scores below the seed.
- **Stage two continues evolution on a held-out benchmark.** Continued evolution on Claw-Eval in the second stage further improves GPT-5.6 Sol and GLM-5.3-Flash on its multimodal tasks.
