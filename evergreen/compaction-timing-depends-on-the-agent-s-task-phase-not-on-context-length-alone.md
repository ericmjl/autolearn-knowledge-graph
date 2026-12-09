---
type: "evergreen"
title: "Compaction timing depends on the agent's task phase, not on context length alone"
created_at: "2026-12-06T03:03:36Z"
updated_at: "2026-12-06T03:03:36Z"
inputs: ["notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://autocompact.github.io/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the measured-compaction-timing approach transfer to very large context windows or long-horizon agent loops?"]
links: [{"to": "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers", "rel": "extends", "why": "B builds on A’s harness/serving division by adding a phase-dependent, learned compaction-timing policy rather than a fixed per-model threshold."}]
---

# Compaction timing depends on the agent's task phase, not on context length alone

Agent synthesis

Compaction timing depends on the agent's task phase, not on how much context it holds. A window that never fills still carries stale exploration: every SWE-bench task in [[notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents|the new source]] finishes before the 256k threshold, yet the SFT variant solves more tasks than the full-history baseline at every inference-cost budget. The mechanism is phase separation. Localization and exploration accumulate hypotheses that matter in the current step but pollute the next one, and the compaction summary that carries the working state, the ruled-out paths, and the next action lets the agent continue without revisiting dead ends. Even under a 16k window with forced compaction at the same threshold, AutoCompact beats the fixed-threshold baseline, because a token trigger cannot know that compaction would interrupt debugging or editing mid-phase.

The training recipe shows how timing can be learned. Judge-guided SFT on 1,052 cold-start examples from 379 SWE-rebench tasks (GPT-5.5-Codex as judge) teaches basic compact() behavior. GRPO with a binary pass/fail reward then raises proactive compaction from 44.3% to 58.5% of tasks, with 99.8% of summaries retaining relevant task and workspace state and 97.8% specifying a next action. The gains are largest at lower inference-cost budgets. Timing remains the weakest part: many summaries are still generated only after the agent has begun testing or validating, which suggests the model is more reliable at what to preserve than at when to compact.

[[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|The compaction-timing note]] says the right trigger is measured per model as tau, the budget share in use at the first compaction call, with the 85% instruction as a per-model starting point. AutoCompact adds that tau is not a constant either: the same window and the same model make compaction useful at different phases, so a measured threshold is a starting point for a task-state rule, not the policy. The division of labor still holds (clearing for the bulky output that can be re-fetched, memory for what must outlive the session) (see: context management divides by failure mode), but compaction now carries a learned timing policy rather than a harness constant.

Measure tau and compression per model, then teach the agent to compact at phase boundaries rather than at a token limit, and treat a fixed 85% or 80% trigger as a fallback, not the policy.

## Where it comes from

- [[notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents|AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]

## How it relates

- Extends [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]: B builds on A’s harness/serving division by adding a phase-dependent, learned compaction-timing policy rather than a fixed per-model threshold.
