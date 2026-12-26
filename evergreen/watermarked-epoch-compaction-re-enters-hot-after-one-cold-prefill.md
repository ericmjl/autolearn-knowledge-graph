---
type: "evergreen"
title: "Watermarked epoch compaction re-enters hot after one cold prefill"
created_at: "2026-12-26T10:09:48Z"
updated_at: "2026-12-26T10:09:48Z"
inputs: ["notes-on-context-compaction-without-busting-your-prompt-cache-mugesh-rao", "kv-cache-hit-rate-is-the-alertable-signal-that-prefix-discipline-is-holding"]
provenance_urls: ["https://mugeshrao.com/blogs/context-compaction-cache-busting-ai-agents", "https://madkangyu.github.io/prompt-caching-slides/", "https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339", "https://developers.openai.com/api/docs/guides/tools-tool-search"]
refutation_status: "untested"
answers_questions: ["What threshold should the post-compaction cache hit rate be for a coding-agent session, and how does the trigger re-enter once compression fires?"]
---

# Watermarked epoch compaction re-enters hot after one cold prefill

Agent synthesis

Watermarked epoch compaction keeps the prefix frozen: compaction fires only when the appended tail crosses a hard token watermark, and the session returns to a cache-hot tail after one cold prefill.

The mechanism is prefix discipline. According to [[notes-on-context-compaction-without-busting-your-prompt-cache-mugesh-rao|the new source]], prompt caches in Anthropic Claude, OpenAI, and vLLM match exact prefixes, so a changed byte near the start of the messages array breaks the prefix hash and forces full input cost on every turn. The EpochState splits the session into a frozen static prefix (system instructions, tool JSON schemas, domain rules), an append-only tail of user, assistant, and tool messages, and an epoch summary that stays immutable until the next watermark. At 32,000 uncached tail tokens, the flow runs one structured compaction pass, extracts decisions, modified files, and open blockers into a single epoch_summary message, resets the tail to zero, and starts the next epoch. The fast path keeps the prefix and prior tail 100% cache-hot; the boundary pays exactly one cold prefill, then stays hot for the next 32k tokens.

The entry threshold comes from telemetry, not from the raw token count. According to [[notes-on-context-compaction-without-busting-your-prompt-cache-mugesh-rao|the new source]], cache reads under 50% on multi-turn loops trigger the switch: freeze the prefix ordering, move dynamic timestamps and RAG snippets into the tail, and adopt watermarked epoch compaction. [[kv-cache-hit-rate-is-the-alertable-signal-that-prefix-discipline-is-holding|The KV-cache hit-rate evergreen]] treats the hit rate as the single live metric a team pages on; the epoch rule makes that metric re-enter hot after each compaction rather than stay cold.

Truncate tool outputs before they enter the tail, keeping head, tail, and error lines or a scratch file the agent can grep on demand, so the watermark is reached predictably instead of after 15-25 turns of raw payloads. Watch cache_read_input_tokens against input_tokens in production, freeze the prefix, move time and retrieval to the tail, and gate the next compaction on the watermark rather than the raw count.

## Where it comes from

- [[notes-on-context-compaction-without-busting-your-prompt-cache-mugesh-rao|Context Compaction Without Busting Your Prompt Cache — Mugesh Rao]]

## What this builds on

- [[kv-cache-hit-rate-is-the-alertable-signal-that-prefix-discipline-is-holding|KV-cache hit rate is the alertable signal that prefix discipline is holding]]
