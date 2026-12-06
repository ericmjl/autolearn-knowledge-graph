---
type: "source-note"
title: "Notes on: AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents"
raw: "autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents"
url: "https://autocompact.github.io/"
created_at: "2026-12-06T03:01:27Z"
updated_at: "2026-12-06T03:01:27Z"
created: "2026-12-06T03:01:27Z"
date: "2026-12-06"
---
- Archived full text: [[autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents|Full archived text, with credits]]
- Link: <https://autocompact.github.io/>

## What it says

AutoCompact teaches coding agents to decide when to compact context, what to preserve, and how to continue from the compacted state, instead of compacting on a fixed token threshold. The authors collect training data from SWE-rebench tasks with GPT-5.5-Codex as a judge, run judge-corrected SFT, then GRPO with a binary pass/fail reward, and evaluate on SWE-bench Verified. Under a 256k window where no threshold is ever reached, the SFT model solves more tasks than the full-history baseline at every inference-cost budget; under a 16k window with forced compaction at the same threshold, AutoCompact still beats the fixed-threshold baseline. RL further improves over SFT at every budget, raises proactive compaction from 44.3% to 58.5% of tasks, and yields summaries that retain relevant state in 99.8% of cases and specify a next action in 97.8%. The residual gap sits in trigger timing: many summaries come only after the agent has already started testing or validating.

## Claims drawn from this source

- **AutoCompact turns compaction from a fixed threshold rule into a learned agent behavior.** Existing methods summarize once context exceeds a fixed threshold (OpenAI's training and deployment approach in ChatGPT and Codex); AutoCompact lets the model proactively call compact() at task-phase boundaries such as after localizing an issue and before making the edit.
- **Judge-guided SFT provides initial supervision for compaction.** A judge evaluates and revises the base model's proposed action, summary, or continuation using an annotation protocol; SFT is performed on the corrected trajectories, with 1,052 cold-start examples from 379 SWE-rebench tasks using GPT-5.5-Codex as judge.
- **Adaptive compaction helps even when the context limit is never reached.** On SWE-bench Verified with a 256k window and no forced compaction, AutoCompact-SFT solves more tasks than the full-history baseline at every inference-cost budget.
- **A fixed token threshold is not enough, even when compaction is forced at the same threshold.** Under a 16k window where both models are forcibly compacted at the same threshold, AutoCompact still outperforms the baseline at equal inference-cost budgets, because compaction may interrupt an ongoing phase or come too late.
- **RL on outcome reward jointly optimizes solving and compacting.** GRPO with a 0/1 pass/fail reward applies the same trajectory-level advantage to coding actions, the compact() decision, the summary, and the continuation; on SWE-bench Verified, RL improves over SFT at every inference-cost budget.
- **Compaction-related behavior becomes more active after RL.** Proactive compaction rises from 44.3% of tasks after SFT to 58.5% after RL; 99.8% of summaries retain relevant task and workspace state and 97.8% specify a next action.
- **Trigger timing remains the weakest part of the learned behavior.** Many summaries are generated only after the agent has begun testing or validating its changes, suggesting the model is more reliable at what to preserve than at when to compact.

## Entities mentioned

- [[Entities/Concept/full-history-baseline|full-history baseline]] (Concept)
- [[Entities/Method/autocompact-sft|AutoCompact-SFT]] (Method)
- [[Entities/Method/grpo|GRPO]] (Method)
- [[Entities/Method/sft|SFT]] (Method)
- [[Entities/Tool/autocompact|AutoCompact]] (Tool)
- [[Entities/Tool/compact|compact()]] (Tool)
- [[Entities/Tool/gpt-5.2-codex|gpt-5.2-codex]] (Tool)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/swe-rebench|SWE-rebench]] (Dataset)
