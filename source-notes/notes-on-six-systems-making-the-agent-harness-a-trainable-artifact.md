---
type: "source-note"
title: "Notes on: Six Systems Making the Agent Harness a Trainable Artifact"
raw: "six-systems-making-the-agent-harness-a-trainable-artifact"
url: "https://originshq.com/blog/six-systems-trainable-agent-harness/"
created_at: "2026-12-31T11:01:34Z"
updated_at: "2026-12-31T11:01:34Z"
---

# Notes on: Six Systems Making the Agent Harness a Trainable Artifact

- Source: [[six-systems-making-the-agent-harness-a-trainable-artifact]]
- Link: <https://originshq.com/blog/six-systems-trainable-agent-harness/>

## What it says

Six 2026 systems treat the agent harness as a separately learnable artifact alongside model weights rather than a static hand-written scaffold. Growing Harness compiles recurring control decisions into executable code, cutting LLM inference calls 76.0-91.8% and deployed cost 74.4-98.6%. Self-Harness has the target model propose and validate its own harness edits, lifting MiniMax M2.5 held-out pass rate from 40.5% to 61.9%. Harness-R1 post-trains a dedicated 9B harness engineer with online RL. HELIX closes the loop by turning harness evolution into a training-data pipeline for the next model update. JAZ argues a single expressive invoke primitive can subsume these specialized harnesses. Regression gates on held-out splits are the load-bearing safety mechanism, and none of the systems shows transfer across substantially different task families.

## Claims drawn from this source

- **The harness is a separately learnable artifact.** Six systems from June to September 2026 share the premise that the executable scaffold around a language model is a second learnable object sitting alongside model weights, not a fixed engineering artifact.
- **Growing Harness compiles recurring control into executable code.** By converting recurring control decisions from model context into persistent code, it reduces LLM calls by 76.0-91.8% and deployed-agent inference cost by 74.4-98.6%, and holds 44.7-45.3% on WebArena-Verified across 4B to 120B scales while Tool-Calling falls to 6.7% at 4B.
- **Self-Harness closes the loop with the target model as proposer.** The current harness runs the target model on tasks, the model clusters failed traces, proposes minimal harness edits, and promotes an edit only if it improves without degradation on held-out tasks. MiniMax M2.5 held-out pass rate rises from 40.5% to 61.9%, an absolute gain of 21.4 points.
- **Harness-R1 makes harness editing itself a learned capability.** A dedicated 9B harness engineer is post-trained with online reinforcement learning (GRPO) to read failure trajectories and emit executable runtime patches at four lifecycle hooks, raising vanilla Qwen3.5-9B success from 44.3% to 53.6% across WebShop, ALFWorld, and DBBench.
- **HELIX treats harness evolution as a training-data pipeline.** The build, update, rebuild cycle decomposes codebases into typed ports and recipes, turns matched rollouts into verified sibling trajectories, and yields 438 verified SFT, critic, filter, and preference records from a 200-slot slice for the next model update.
- **JAZ argues a single invoke primitive subsumes specialized harnesses.** With GPT-5.4 nano, JAZ reaches 70% on the recall-heavy StuLife subset versus Letta at 62% and CodeAct+subagents at 32%, and 74% on AppWorld versus ACE at 70%, with ordinary code as the orchestration layer.
- **Regression gates separate transferable gains from overfit tricks.** Growing Harness, Self-Harness, and Harness-R1 all use some form of explicit regression control that blocks updates harmful to prior capability; systems without one risk compiling environment-specific rules, and none of the six demonstrates transfer across substantially different task families.
