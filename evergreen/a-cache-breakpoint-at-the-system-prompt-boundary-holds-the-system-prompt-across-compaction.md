---
type: "evergreen"
title: "A cache breakpoint at the system prompt boundary holds the system prompt across compaction"
created_at: "2026-12-19T09:10:21Z"
updated_at: "2026-12-19T09:10:21Z"
inputs: ["notes-on-compaction-at-a-token-threshold", "cache-continuity-not-the-trigger-decides-compaction-payoff"]
provenance_urls: ["https://platform.claude.com/docs/en/build-with-claude/compaction-threshold", "https://codex.danielvaughan.com/2026/04/10/context-compaction-showdown-coding-agents/", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should compaction compaction quality be measured post-compaction, and does the cache-continuity rule survive providers with different prompt-caching semantics?"]
---

# A cache breakpoint at the system prompt boundary holds the system prompt across compaction

Agent synthesis

A cache_control breakpoint at the end of the system prompt, not the compaction trigger, keeps long system prompts cached across compaction events.

The mechanism is boundary placement. The compaction summary is new content, so without a breakpoint it also invalidates the cached system prompt and forces it to be re-cached along with the summary. With a breakpoint at the end of the system prompt, the system prompt cache stays valid and only the compaction summary is written as a new cache entry, so a long system prompt stays cached through many compaction events. In [[notes-on-compaction-at-a-token-threshold|the compaction docs]], the compact_20260112 strategy summarizes older context once the input reaches the threshold you set (default 150,000 input tokens), and the request's max_tokens caps that summary, so too low a limit cuts the summary off or drops it silently with no error.

According to [[cache-continuity-not-the-trigger-decides-compaction-payoff|the cache-continuity note]], payoff comes from cache continuity and the preservation checklist, not the trigger alone. The breakpoint is the mechanism that enforces that continuity at the API layer: the trigger decides when the summary fires, and the breakpoint decides whether the summary pays for itself. The two notes together say more than either alone: a threshold set by task type still leaves the system prompt cold if the breakpoint is missing, so the payoff depends on the boundary, not the trigger.

Set the trigger by task type, put the cache_control breakpoint at the end of the system prompt, and size max_tokens so the summary is never cut off. Read the post-compaction hit rate and the summary's actual content before crediting the compaction, because the API reports no error when the summary is truncated.

## Where it comes from

- [[notes-on-compaction-at-a-token-threshold|Compaction at a token threshold]]

## What this builds on

- [[cache-continuity-not-the-trigger-decides-compaction-payoff|Cache continuity, not the trigger, decides compaction payoff]]
