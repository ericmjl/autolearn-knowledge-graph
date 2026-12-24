---
type: "evergreen"
title: "Learned compaction shifts the failure mode from the trigger to the continuation"
created_at: "2026-12-24T22:15:22Z"
updated_at: "2026-12-24T22:15:22Z"
inputs: ["notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e", "proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse"]
provenance_urls: ["https://arxiv.org/html/2610.02163", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does a learned compaction policy like SWE-MeM transfer across agent harnesses and benchmarks, and what are its failure modes on long-horizon tasks?"]
---

# Learned compaction shifts the failure mode from the trigger to the continuation

Agent synthesis

Learned compaction shifts the failure mode from when to compact to how the agent continues from the compacted state. In [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|the SWE-MeM note]], proactive triggers plus selective span compression reach 60.2% resolve on SWE-Bench Verified at 32K, and the gains come from the trigger and the span: dropping the proactive triggers lowers the policy to 57.4%, and replacing selective spans with full-trajectory compression lowers it to 57.6%. Fixed thresholds leave the same context untouched until the window forces a rewrite, which wastes both tokens and cache.

In [[notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e|the AutoCompact source note]], the failure that survives trigger selection is the continuation: a summary can record the working state and still propose a next action the recorded state does not support, and the authors call that gap summary self-consistency. Their fix is to judge-correct the trigger, the summary, and [[notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e|the first post]]-compaction action on 1,052 trajectories from 379 SWE-rebench tasks before the environment executes anything, supervising the trigger in 24% of the examples, working-state construction in 53%, and continuation in 23%. After outcome-based RL with a binary task-success reward, compact() fires on 58.5% of tasks while key-state omissions fall from 3.1% to 0.2% and next-action omissions fall from 8.2% to 2.2%.

The two training recipes share a wall: both tune the policy for a single scaffold, AutoCompact uses a terminal-REPL harness, and Codex and Claude Code still compact length-triggered, so the policy has to be re-tuned per harness and the 32K training sequences may understate a 256K evaluation window. Executing compaction pays for itself on every evaluated budget: the same checkpoint with compact() calls skipped loses 19.9% at a $0.10 inference budget and 1.9% at $4.00, so the gain is not training alone. Measure tau per model and harness (see: [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|compaction timing is a per-model measurement]]), and test every compacted summary for self-consistency, not only for stated coverage.

## Where it comes from

- [[notes-on-autocompact-learning-when-to-compact-context-in-long-horizon-coding-agents-5c772e|AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents]]

## What this builds on

- [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]]
