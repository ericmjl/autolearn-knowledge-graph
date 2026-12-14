---
type: "evergreen"
title: "Cache continuity, not the trigger, decides compaction payoff"
created_at: "2026-12-14T06:12:50Z"
updated_at: "2026-12-14T06:12:50Z"
inputs: ["notes-on-context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full", "set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide"]
provenance_urls: ["https://codex.danielvaughan.com/2026/04/10/context-compaction-showdown-coding-agents/", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What trigger rules work for compaction in long-horizon agents: per-task thresholds, verbatim tails, or something else?"]
---

# Cache continuity, not the trigger, decides compaction payoff

Agent synthesis

Compaction payoff comes from cache continuity and the preservation checklist, not from the trigger alone.

According to [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|the sampled note]], the threshold is a per-task knob set by workload, and a verbatim tail of 30k-60k beats a wide window. According to [[notes-on-context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full|the new source]], the seven coding agents pick very different budgets: Gemini CLI fires at 50% of the window, OpenCode at 96-99% with the last 40,000 tokens of tool output protected, and Claude Code stacks five mechanisms before reaching a full summarisation.

The real cost sits in the KV cache. According to [[notes-on-context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full|the new source]], one compaction on a 125,000-token context costs $0.40, about 21 cached turns, because the summary is a new prefix that shares nothing with the old one; Anthropic charges roughly $0.019 for a cached read against $0.23 cold for 60,000 tokens. A structured preservation checklist grew the summary from 1,643 to 2,455 tokens at a cost of $0.013, with no earlier trigger fired.

Set the threshold by task type, but treat it as the budget knob, not the instrument. Delay compaction while the cache stays warm, add the seven-category preservation checklist to the summariser, split any session past three compactions into fresh subagents with a structured handoff, and read the post-compaction hit rate and summary quality before crediting the compaction.

## Where it comes from

- [[notes-on-context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full|Context Compaction Showdown: How Codex CLI, Claude Code, and 5 Other Agents Handle Full Context Windows]]

## What this builds on

- [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]]
