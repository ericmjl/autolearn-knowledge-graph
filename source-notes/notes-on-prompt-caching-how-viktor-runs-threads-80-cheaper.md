---
type: "source-note"
title: "Notes on: Prompt caching: how Viktor runs threads 80% cheaper"
raw: "prompt-caching-how-viktor-runs-threads-80-cheaper"
url: "https://viktor.com/blog/how-we-built-viktor-around-prompt-caching"
created_at: "2026-12-15T03:04:15Z"
updated_at: "2026-12-15T03:04:15Z"
---

# Notes on: Prompt caching: how Viktor runs threads 80% cheaper

- Source: [[prompt-caching-how-viktor-runs-threads-80-cheaper]]
- Link: <https://viktor.com/blog/how-we-built-viktor-around-prompt-caching>

## What it says

Viktor's thread engine treats the provider's prompt cache as a first-class lifecycle component, not a billing optimization. Because model APIs are stateless, every agent call re-sends the full history, so a 40-step thread transmits about 2.17M input tokens for an 85K-token transcript, and caching turns re-sent tokens into 0.1x reads, dropping the running example from $11.35 to $2.07 on Claude Opus 4.8. The engine keeps the prefix byte-stable by exposing tools as SDK functions in code instead of schemas in the prompt, running every thread as an append-only log with no clock in the system prompt, placing cache breakpoints on the system prompt, tool block, and last user messages, and compacting inside the thread's own cache so a summary rides a 0.1x read rather than a full-price re-process. Compaction timing follows the cache lifecycle: hot threads wait past roughly 50K tokens before compacting, idle threads compact at a much lower bar (~16K) just before the 5-minute Anthropic cache dies, and the most recent ~13K tokens always survive verbatim.

## Claims drawn from this source

- **Stateless APIs make agent loops quadratic in tokens.** Each step re-sends the entire history. A 25,000-token stable prefix with 40 model calls and ~1,500 tokens appended per step transmits about 2.17M input tokens across the thread, even though the final transcript is ~85,000 tokens.
- **Prompt caching turns re-sent tokens into 0.1x cache reads.** On Claude Opus 4.8, a 25% premium writes a prefix into the cache and every subsequent read costs a tenth of the normal price; the running example drops from $11.35 to $2.07, an 81.8% reduction.
- **Cache safety is structural, not a discipline.** The engine exposes 9,800+ tools as SDK functions in the sandbox instead of tool schemas in the prompt, keeps the thread as an append-only log with no timestamps injected into the prefix, and places cache breakpoints on the system prompt, the tool block, and the last two user messages.
- **Compaction rides the thread's own cache.** The summary request is the live thread, byte-for-byte, with one user message appended and sent with matching tool definitions and tool_choice=none; summarizing 60,000 tokens costs about $0.03 in-cache versus about $0.30 as a standalone call, which makes the frontier model's summary as cheap as the budget model's worse one.
- **Compaction timing follows the cache lifecycle.** A mid-conversation compaction rewrites the prefix near the start and kills the thread's cache, so active threads compact only past roughly 50,000 tokens; the moment a thread goes quiet, the calculus inverts and compaction fires at minute 3 of idleness, inside the 5-minute cache TTL, at a much lower bar of roughly 16,000 tokens.
- **The most recent ~13K tokens always survive verbatim.** Compaction is never an amputation: the newest ~13,000 tokens of conversation survive verbatim, and only what lies beyond them is folded into the summary, so a cold thread restarts at roughly 25,000 tokens instead of 60,000 or more.
- **Provider behavior differs, so the engine adapts per provider.** Anthropic uses explicit breakpoints, a 1.25x write premium, and a 5-minute sliding TTL tuned for the 3-minute idle clock; OpenAI caches automatically and bills 0.1x, with no breakpoints, so the just-before-cold timing matters less and the high hot-thread threshold matters more; self-hosted and edge providers pin threads to a replica with a session-affinity header keyed by the same cache key.
