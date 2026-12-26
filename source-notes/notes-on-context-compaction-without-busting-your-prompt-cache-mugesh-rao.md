---
type: "source-note"
title: "Notes on: Context Compaction Without Busting Your Prompt Cache — Mugesh Rao"
raw: "context-compaction-without-busting-your-prompt-cache-mugesh-rao"
url: "https://mugeshrao.com/blogs/context-compaction-cache-busting-ai-agents"
created_at: "2026-12-26T10:02:44Z"
updated_at: "2026-12-26T10:02:44Z"
---

# Notes on: Context Compaction Without Busting Your Prompt Cache — Mugesh Rao

- Source: [[context-compaction-without-busting-your-prompt-cache-mugesh-rao]]
- Link: <https://mugeshrao.com/blogs/context-compaction-cache-busting-ai-agents>

## What it says

Mugesh Rao argues that prompt caches in Anthropic Claude, OpenAI, and vLLM work strictly on exact prefix matches, so rolling summarization or injected memory at the top of the prompt invalidates the whole KV cache downstream and forces full input cost and prefill latency every step. The fix is epoch-based append-only compaction: freeze the system prompt, tool definitions, and prior epoch summary, append each turn strictly at the tail, and compact only when the tail crosses a hard token watermark (e.g. 32,000 tokens), producing a single epoch_summary and resetting the tail. The article adds tool-output truncation (head + tail + error lines, or scratch-file offload) as the complement that keeps noisy payloads out of the tail, and production guidance to audit cache_read_input_tokens vs input_tokens, freeze prefix ordering, move dynamic timestamps and RAG snippets to the tail, and switch to watermarked epoch compaction when cache reads fall under 50% on multi-turn loops.

## Claims drawn from this source

- **Prefix caches match exact prefixes.** Prompt caches in Anthropic Claude, OpenAI, and vLLM work strictly on exact prefix matches; one changed byte near the start of the messages array breaks the prefix hash and invalidates the entire KV cache downstream.
- **Rolling summarization destroys the cache.** Summarizing the oldest 5 turns or prepending dynamic memory bullets on every request turns a 20-turn loop that should cost 0.1x cached-prefix tokens into a 1.0x-per-turn loop, turning a $0.08 workflow into a $0.65 workflow while tripling time-to-first-token.
- **Epoch compaction freezes the prefix.** The session divides into epochs with a static immutable prefix (system instructions, tool JSON schemas, repository rules), an append-only tail, and compaction only when the tail exceeds a watermark such as 32,000 tokens, extracting decisions, modified files, and open blockers into a single epoch_summary message.
- **Cached-prefix economics favor frozen prefixes.** Anthropic charges 0.1x base input price for cache reads (after a 1.25x write on the first turn of a 5-minute TTL), so keeping a 12,000-token prefix frozen cuts prefix input cost by roughly 85%+ over a 20-turn loop compared to busting the cache every turn.
- **Tool outputs should never enter the tail raw.** Verbose logs, build outputs, and HTML scrapes should be truncated to deterministic head + tail + error-line slices or offloaded to a scratch file the agent can grep on demand, keeping 40,000-120,000 tokens of tool outputs from accumulating in the tail.
- **Cache-busting byproducts.** Injecting current_time in the system prompt (Date.now() with seconds) busts the cache on every call, sorting tools from an unordered map changes JSON key order and breaks prefix hashes, and prepending RAG chunks above history invalidates the prefix; timestamps and RAG snippets belong in the tail.
- **Decision threshold for switching.** Audit cache_read_input_tokens vs input_tokens in production; if cache reads fall under 50% on multi-turn loops, freeze prefix ordering, move dynamic timestamps and RAG snippets to the tail, and switch to watermarked epoch compaction.
