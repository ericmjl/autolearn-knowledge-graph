---
type: "source-note"
title: "Notes on: AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents"
raw: "autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e"
url: "https://arxiv.org/html/2610.02163"
created_at: "2026-12-24T22:03:28Z"
updated_at: "2026-12-24T22:03:28Z"
---

# Notes on: AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents

- Source: [[autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e]]
- Link: <https://arxiv.org/html/2610.02163>

## What it says

AutoCompact trains a coding agent to compact context as part of its own policy: it rolls out a base agent, has a judge correct the agent's compaction decisions, the summary it writes, and the actions taken after compaction, then fine-tunes on the corrected trajectories and applies outcome-based RL with binary task-success reward. Evaluations on SWE-bench Verified and SWE-PolyBench Verified show pass-rate gains of 9.2% and 5.0% over the base model, holding across all inference budgets and both 256K and 16K context settings, with compaction itself contributing most at tight budgets.

## Claims drawn from this source

- **Judge-corrected trajectories teach compaction behavior the base policy rarely produces.** Prompting alone did not induce proactive compaction in the authors' preliminary experiments; 1,052 judge-corrected trajectories built on 379 SWE-rebench tasks were used for supervised fine-tuning, with 24% supervising compaction triggers, 53% supervising working-state construction, and 23% supervising post-compaction continuation.
- **Three failure modes need supervision: trigger, working state, and continuation.** Trigger correction checks whether the current point is appropriate for compaction, working-state correction checks whether the # Auto Context Summary preserves the needed information, and continuation correction checks whether the first actions after compaction follow the resulting working state rather than revisiting completed exploration.
- **Corrections happen before execution, not after the fact.** When the judge finds an output unsatisfactory, it writes a corrected output that the environment executes in place of the original, so each trajectory continues from the corrected decisions; this differs from post-hoc annotation and from SWE-Compressor's offline insertion of compaction calls into completed trajectories.
- **Outcome-based RL jointly optimizes coding and compaction with no compaction-specific reward.** Starting from the SFT checkpoint, the policy is trained with GRPO on SWE-Gym using binary outcome reward from the final patch passing the test suite; within each rollout group, outcomes become relative advantages shared across all model-generated tokens, including the compact() call, the summary, and the continuation.
- **AutoCompact beats base model, fixed compaction, SelfCompact, and SWE-Compressor.** AutoCompact reaches 39.6% on SWE-bench Verified and 24.5% on SWE-PolyBench Verified, improving over Base by 9.2% and 5.0%; fixed length-triggered compaction underperforms Base by 1.6% and 0.9%, AutoCompact-SFT exceeds SWE-Compressor by 1.2% and 1.6%, and RL adds a further 7.4% and 2.8%.
- **Proactive compaction helps even when the full history fits.** Under the 256K setting, where no trajectory reaches the forced-compaction threshold, AutoCompact-SFT achieves higher pass rates than Base across all evaluated inference budgets, showing that stale exploration and verbose tool outputs distract the model before the context window becomes a bottleneck.
- **RL reduces summary omissions while using compaction on more tasks.** AutoCompact-SFT already invokes compact() on 44.3% of tasks; after RL, use rises to 58.5% of tasks while key-state omissions drop from 3.1% to 0.2% and next-action omissions drop from 8.2% to 2.2%, computed on all 500 SWE-bench Verified tasks via keyword-based screening with random manual spot checks.
- **Compaction contributes beyond training alone, and summary self-consistency is a distinct quality axis.** A Summary-ignored variant of the same trained checkpoint, which skips compact() calls and keeps the learned parameters, lowers pass rates, with the largest advantage under tight budgets (19.9% at $0.10, 1.9% at $4.00). SFT and RL summaries also differ in self-consistency: SFT imitates demonstrated summaries without forcing the recorded state to constrain the next action, while RL rewards the summary only through the success of the actions that follow it.
