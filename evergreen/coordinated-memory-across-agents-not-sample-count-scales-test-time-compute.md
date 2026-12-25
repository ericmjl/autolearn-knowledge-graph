---
type: "evergreen"
title: "Coordinated memory across agents, not sample count, scales test-time compute"
created_at: "2026-12-25T09:10:12Z"
updated_at: "2026-12-25T09:10:12Z"
inputs: ["notes-on-tmas-scaling-test-time-compute-via-multi-agent-synergy", "rollout-model-diversity-beats-deeper-search-in-one-tree"]
provenance_urls: ["https://arxiv.org/html/2605.10344", "https://arxiv.org/html/2506.12928v1", "https://arxiv.org/html/2412.09078v5", "https://arxiv.org/abs/2201.11903", "https://arxiv.org/abs/2305.10601"]
refutation_status: "untested"
answers_questions: ["What does rollout-model diversity mean in concrete multi-agent pipelines, and how does it compare against heavier single-model search at fixed test-time cost?"]
---

# Coordinated memory across agents, not sample count, scales test-time compute

Agent synthesis

Coordinated memory across agents, not more samples, scales test-time compute. TMAS runs five specialized agents, solution, verification, summary, experience, and guideline, over N parallel candidates per iteration, with the experience bank storing low-level verified conclusions and the guideline bank storing high-level routes that later rollouts are steered away from. The hybrid reward scheme then trains the model to exploit the bank when it works and to leave its redundant records behind, rather than optimizing final correctness alone.

According to [[notes-on-tmas-scaling-test-time-compute-via-multi-agent-synergy|the TMAS source]], Qwen3-30B-A3B-Thinking-2507 climbs from 64.9 to 77.2 Pass@1 on full IMO-AnswerBench, the 4B backbone reaches 73.5 with Hybrid-RL from 53.5, and the gap between the two backbones shrinks from 23.44 to 9.62 points on IMO-AnswerBench-50. Ablations separate the two memories: the guideline bank drives early-iteration gains, while the experience bank carries late-iteration refinement, with epsilon=0.2, 8 verification passes, and 8 parallel solutions each sitting at an interior optimum.

That is a different division of labor from where the samples come from: [[rollout-model-diversity-beats-deeper-search-in-one-tree|the rollout-diversity note]] shows that a pool of model families with complementary profiles beats deeper search inside one tree, and the TMAS evidence shows one backbone climbing through iterative rounds once its memories are coordinated. Sampling width alone stalls: past 8 parallel solutions the gains flatten, and without the guideline bank the early-iteration gains collapse, which echoes the same conclusion: parallel width does not beat a gated, diverse set of attempts. The two inputs meet on budget discipline. Independent perspectives and the gate that decides when to spend are what pay, not the raw size of the sample pool.

Budget test-time compute with a coordination substrate, not raw width: keep low-level verified conclusions in one bank, explored high-level strategies in the other, gate reflection to the failing steps, and select the final answer list-wise across the candidate set.

## Where it comes from

- [[notes-on-tmas-scaling-test-time-compute-via-multi-agent-synergy|TMAS: Scaling Test-Time Compute via Multi-Agent Synergy]]

## What this builds on

- [[rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]]
