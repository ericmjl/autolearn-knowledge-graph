---
type: "source-note"
title: "Notes on: Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents"
raw: "beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents"
url: "https://arxiv.org/html/2603.29231v1"
created_at: "2026-12-01T15:01:17Z"
updated_at: "2026-12-01T15:01:17Z"
created: "2026-12-01T15:01:17Z"
date: "2026-12-01"
---
- Archived full text: [[beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2603.29231v1>

## What it says

According to the paper, capability (pass@1) and reliability diverge systematically as task duration increases, so benchmarks that report only short-horizon pass@1 are structurally blind to reliability. It defines four metrics (Reliability Decay Curve, Variance Amplification Factor, Graceful Degradation Score, Meltdown Onset Point) and evaluates 10 open-source models across 396 tasks in four duration buckets and three domains (software engineering, web research, multi-file document processing), 23,392 episodes. Across the four buckets, aggregate pass@1 falls from 76.3% to 52.1%, SE collapses (GDS 0.90 to 0.44) while document processing stays flat, capability and reliability rankings diverge with multi-rank inversions, frontier models show the highest meltdown rates, and memory scaffolds universally hurt long-horizon GDS.

## Claims drawn from this source

- **Reliability decays super-linearly with task duration.** Aggregate pass@1 drops from 76.3% (short) to 52.1% (very-long), and observed long-horizon drops exceed the geometric i.i.d.-step prediction by 1.5x to 2.4x, consistent with positive inter-step error correlation.
- **Capability rank and reliability rank diverge.** Llama 3.3 70B ranks 5th at short horizon (74.7%) but recovers to 3rd-4th at very-long (54.5%), while GLM-4.5 Air falls from 1st (94.9%) to 4th (66.7%).
- **High variance amplification is a capability signature, not instability.** The top four models have VAF 2.37-2.60 while the bottom six have VAF below 1.3; a model cannot have high VAF without substantial long-horizon pass@1 to amplify.
- **Frontier models melt down most at very-long horizons.** DeepSeek V3 and MiniMax M2.5 achieve the best very-long GDS (0.87, 0.89) and also the highest very-long meltdown rates (19% and 13%), because they pursue ambitious multi-step strategies that spike sliding-window tool-call entropy when they spiral.
- **Naive memory scaffolds universally hurt long-horizon reliability.** Across all 10 models the memory-augmented scaffold never improves long-horizon GDS over the ReAct baseline; hurt concentrated in mid-capability-tier models with the largest penalties on Kimi K2.5 (-0.14) and Mistral 24B (-0.13).
- **Software engineering collapses while document processing is resilient.** SE aggregate GDS drops from 0.90 (short) to 0.44 (very-long) while DP stays nearly flat (0.74 to 0.71), showing human-estimated duration and agent-relevant complexity are orthogonal.
- **Task decomposition is the highest-leverage reliability intervention.** Decomposing a long task into shorter independent segments improves expected completion from p_VL toward p_S, a 13.1 pp gain for DeepSeek V3 and a 41.5 pp gain for Qwen3 30B.
- **MOP meltdown signals should trigger context reset, not abandonment.** Because frontier models carry both high GDS and high meltdown, MOP should trigger saving state, restarting with a fresh context window, and continuing from the last verified checkpoint.

## Entities mentioned

- [[Entities/Concept/pass-1|pass@1]] (Concept)
- [[Entities/Method/memory-augmented-scaffold|memory-augmented scaffold]] (Method)
- [[Entities/Method/react|ReAct]] (Method)
- [[Entities/Method/task-decomposition|task decomposition]] (Method)
- [[Entities/Tool/deepseek-v3|DeepSeek-V3]] (Tool)
- [[Entities/Tool/glm-4.5-air|GLM-4.5 Air]] (Tool)
- [[Entities/Tool/llama-3.3-70b|Llama 3.3 70B]] (Tool)
- [[Entities/Tool/qwen3-30b|Qwen3 30B]] (Tool)
- [[Entities/Metric/mop|MOP]] (Metric)
- [[Entities/Metric/reliability|Reliability]] (Metric)
- [[Entities/Metric/vaf|VAF]] (Metric)
