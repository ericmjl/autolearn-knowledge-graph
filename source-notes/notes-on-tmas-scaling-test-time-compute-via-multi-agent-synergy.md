---
type: "source-note"
title: "Notes on: TMAS: Scaling Test-Time Compute via Multi-Agent Synergy"
raw: "tmas-scaling-test-time-compute-via-multi-agent-synergy"
url: "https://arxiv.org/html/2605.10344"
created_at: "2026-12-25T09:02:42Z"
updated_at: "2026-12-25T09:02:42Z"
---

# Notes on: TMAS: Scaling Test-Time Compute via Multi-Agent Synergy

- Source: [[tmas-scaling-test-time-compute-via-multi-agent-synergy]]
- Link: <https://arxiv.org/html/2605.10344>

## What it says

TMAS scales test-time compute by organizing multi-agent inference as a collaborative process across agents, trajectories, and iterations. Five specialized agents (solution, verification, summary, experience, guideline) drive an iterative loop with two hierarchical memory banks: an experience bank of low-level verified conclusions and an experience bank of high-level strategies, plus a hybrid reward RL scheme that preserves core reasoning, rewards bank-conditioned rollouts, and rewards guideline-novel strategies. On IMO-AnswerBench, Qwen3-30B-A3B-Thinking-2507 improves from 64.9 to 77.2 Pass@1, and the 4B backbone with Hybrid-RL improves from 53.5 to 73.5.

## Claims drawn from this source

- **TMAS decomposes iterative inference into five specialized agents.** A solution agent generates N parallel candidate trajectories, a verification agent runs M independent verification passes with analytical feedback and scores, a summary agent consolidates feedback per candidate, and two memory update agents (experience and guideline) maintain hierarchical memory banks carried into the next iteration.
- **TMAS keeps two distinct memory banks with different granularity.** The experience bank stores low-level trajectory-specific signals (verified intermediate conclusions, concrete problem-solving skills, verifier-identified errors), while the guideline bank stores high-level strategic memory (global directions, structural insights, previously explored strategies) to steer subsequent rollouts away from redundant patterns.
- **TMAS pairs the framework with a three-part hybrid reward RL scheme.** Training uses GRPO with standard correctness reward, an experience utilization reward (bonus for bank-conditioned rollouts that succeed when trajectory-only refinement fails), and a novel strategy exploration reward (correct rollouts whose high-level guideline is new, guideline-level novelty).
- **TMAS improves iterative Pass@1 scaling over baselines.** At iteration 19 with Qwen3-30B-Thinking-2507, TMAS reaches 40.50 on IMO-AnswerBench-50 and 35.38 on HLE-Math-100, outperforming the strongest iterative baselines.
- **Hybrid RL narrows the gap between small and large backbones.** With Qwen3-4B-Thinking-2507 and Hybrid-RL, the gap to the 30B model narrows from 23.44 to 9.62 points on IMO-AnswerBench-50 and from 17.97 to 7.22 on HLE-Math-100 (relative reductions of 59.0% and 59.8%).
- **TMAS lifts Pass@1 on the full benchmark.** On full IMO-AnswerBench, Qwen3-30B-A3B-Thinking-2507 improves from 64.9% to 77.2% (+12.3 points), and Qwen3-4B-Thinking-2507 with Hybrid-RL improves from 53.5% to 73.5% (+20.0 points).
- **Ablations show complementary memory roles and limits on exploration and verification.** Removing the guideline bank hurts early iterations, removing the experience bank hurts later iterations. epsilon=0.2 is optimal (0 and 1.0 both worse); 8 verification passes beat 0, 4, and 16; 8 parallel solutions is best, with 12 giving limited or unstable gains.
