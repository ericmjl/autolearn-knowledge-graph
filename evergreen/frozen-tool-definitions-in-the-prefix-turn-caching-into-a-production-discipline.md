---
type: "evergreen"
title: "Frozen tool definitions in the prefix turn caching into a production discipline"
created_at: "2026-12-09T16:14:17Z"
updated_at: "2026-12-09T16:14:17Z"
inputs: ["notes-on-anthropic-says-cache-misses-are-production-incidents", "stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix", "hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery"]
provenance_urls: ["https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339", "https://developers.openai.com/api/docs/guides/tools-tool-search"]
refutation_status: "untested"
answers_questions: ["How does an app decide when to remove or refresh a loaded tool mid-conversation without breaking the prompt cache prefix?"]
---

# Frozen tool definitions in the prefix turn caching into a production discipline

Agent synthesis

Freezing tool definitions in the cached prefix is a production-safety discipline, not only a token-saving trick.

According to [[notes-on-anthropic-says-cache-misses-are-production-incidents|the new source]], Claude Code keeps every tool present in every request through lightweight stub entries, a name plus a defer_loading flag, and loads the full schema only when the model calls ToolSearch. The same logic bends the other features around the prefix. Plan mode is a callable tool rather than a configuration switch, so entering read-only mode sends a system message and swaps no tool definitions, and the prefix holds. Compaction runs with the exact same system prompt, tools, and conversation prefix as the parent request, appending the summarization instruction as the final user message. Static content leads the prefix (system prompt, tool definitions, project configuration), the variable conversation sits at the end, and a drop in cache hit rate is treated as a severity-rated production incident.

The economics are measured. Auto-caching adds a single cache_control parameter, and cached reads cost one-tenth of standard pricing ($0.30 per million tokens on Sonnet versus $3.00 uncached). A 200,000-token conversation drops from about $0.60 in input to roughly $0.06 per turn, so a 50-turn session lands thirty dollars instead of three dollars sixty. Manus independently reached the same rule from a different angle: founder Peak Ji calls the KV-cache hit rate the single most important metric for a production-stage AI agent, runs a 100-to-1 input-to-output token ratio, blocks categories of tools by masking logits during decoding instead of touching definitions, and keeps error traces in context as correction signal.

According to [[stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix|the stability evergreen]], stability is framed as a billing side of deferral. [[notes-on-anthropic-says-cache-misses-are-production-incidents|The new source]] upgrades that into an operational layer: the loaded set cannot move mid-conversation, mode switches ride inside the prefix as tools, and compaction stays prefix-identical. Which mode to pick comes from [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|the hosted/client-mode note]]: hosted for a known inventory, client-executed for state-dependent discovery. Either way the cache contract holds, and the two notes agree on the freeze.

Defer full schemas behind unchanged stubs, freeze the loaded set, make mode switches and compaction prefix-transparent, and page when the hit rate slips.

## Where it comes from

- [[notes-on-anthropic-says-cache-misses-are-production-incidents|Anthropic Says Cache Misses Are Production Incidents]]

## What this builds on

- [[stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix|Stability of the loaded tool set preserves the prompt cache prefix]]
- [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|Hosted mode for known inventories, client-executed for state-dependent discovery]]
