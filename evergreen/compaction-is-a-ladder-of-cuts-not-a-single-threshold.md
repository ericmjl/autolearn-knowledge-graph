---
type: "evergreen"
title: "Compaction is a ladder of cuts, not a single threshold"
created_at: "2026-12-28T05:06:33Z"
updated_at: "2026-12-28T05:06:33Z"
inputs: ["notes-on-context-compaction-and-why-long-agent-sessions-degrade", "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers"]
provenance_urls: ["https://harnesslab.co/blog/context-compaction/", "https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["At the harness layer, does per-model compaction trigger design vary with model size and task type, and how would we know when one is wrong?"]
---

# Compaction is a ladder of cuts, not a single threshold

Agent synthesis

Every harness fires compaction on size, but the size is measured differently enough that the same 80% of the window means a different cut in Claude Code and a different cut in Codex. According to [[notes-on-context-compaction-and-why-long-agent-sessions-degrade|the compaction source]], nine harnesses measure the trigger as tokens, a share of the window, or a count of events or messages; Goose defaults to 80% of the window, the OpenHands code logs 240 events and keeps 2 at the start, and Codex compacts with /compact after a final response. The ladder under the trigger is the part that decides what survives: cap big results at arrival, clear old tool results first, summarize last.

The cheap rungs carry most of the win. Anthropic's API clears the oldest tool results first and keeps the 3 most recent, starting at 100,000 input tokens. JetBrains Research measured an unmanaged agent, a masking one, and a summarizing one: both managed paths cut cost by over 50% against the unmanaged baseline, and the hybrid that masks most steps and summarizes only after a big batch cut cost 7% against masking alone and 11% against summarization alone on Qwen3-Coder 480B. Compaction also adds the risk it fixes: governance decay, where violations rise from 0% in full context to 30% after compaction (59% for some models) and 78% across four rounds, unless the policy is pinned outside the summary.

[[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|The stable-state note]] puts the cost on the serving side: at 128 KiB per token, a 128K-token prompt is about 16 GiB before allocator overheads, and the harness settles when to compact per model while the serving layer settles how to reuse the compacted state. The harness side also has cut-point discipline the counter cannot do alone: a cut may not split a tool call from its result, so OpenHands removes every position between an action and its observation from the cut-point set, LangChain snaps the cut back to the matching tool-call message, and Codex drops both halves of a pair. Standing rules live in instruction files the harness reloads, not in the summary; Claude Code compacts at the model limit or an explicit token count (100K to 1M), Deep Agents lets the model compact on demand, and Cursor trains its Composer model to summarize itself at a fixed trigger, cutting the error from compaction by 50% in its tests.

A trigger that is wrong shows up as a re-fill, a stale cache, or a decay count: stop after a few attempts and report the thrashing error, and pin the governance constraints so the next compaction starts from a clean state. Treat compaction as a ladder of cuts: cap, clear, summarize, keep standing rules in instruction files, and measure the trigger per model (see: [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|compaction keeps stable state cached at both layers]]).

## Where it comes from

- [[notes-on-context-compaction-and-why-long-agent-sessions-degrade|Context compaction and why long agent sessions degrade]]

## What this builds on

- [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]
