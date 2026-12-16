---
type: "source-note"
title: "Notes on: Context Compression and Caching"
raw: "context-compression-and-caching"
url: "https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching"
created_at: "2026-12-16T02:03:09Z"
updated_at: "2026-12-16T02:03:09Z"
---

# Notes on: Context Compression and Caching

- Source: [[context-compression-and-caching]]
- Link: <https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching>

## What it says

Hermes Agent documents a dual compression system and Anthropic prompt caching layer to manage context windows. The agent compressor fires at a configurable threshold (default 50%), while a gateway session-hygiene safety net fires at a fixed 85%. Per-model threshold overrides let a 1M-context model compress later than a 128K model, with a 0.75 floor for windows under 512K. Thresholds derive from the main model's context window, never the auxiliary summary model's. A 4-phase algorithm (prune old tool results, align boundaries, summarize, assemble) plus a prepared-compaction background pass within 12% of the trigger keeps summaries cheap and overlap-safe. Failure cooldown escalates 60s to 300s to 900s, and provider-proven overflow ignores the cooldown for one bounded attempt. Prompt caching uses a system_and_3 breakpoint strategy, with 1h TTL for human-paced sessions and 5m for machine-paced ones.

## Claims drawn from this source

- **Two independent compression layers.** The agent ContextCompressor (default 50% threshold, configurable) runs inside the tool loop, while gateway session hygiene fires as a fixed 85% safety net before the agent processes a message.
- **Per-model threshold overrides with a floor.** compression.model_thresholds maps substring-matched model names to thresholds; the longest key wins, provider-scoped keys (<provider>:<substring>) restrict a key to one route, and windows under 512K are floored at 0.75 regardless of the override.
- **Threshold derives from the main model window.** threshold_tokens = threshold x context_length of the main agent model, not the auxiliary summary model; on a 262,144-token model at the default 0.50 the threshold is 131,072 tokens.
- **Codex OAuth autoraise.** On the ChatGPT Codex OAuth route, gpt-5.4/5.5/5.6 and GPT-6 Astra are hard-capped at a 272K window, and Hermes raises the default 50% trigger to 85% (about 231K) so compaction does not fire at half of a window the model can actually use.
- **Four-phase compaction algorithm.** Prune old tool results over 200 chars outside the protected tail; align boundaries so tool_call/tool_result groups stay intact (tail capped at 20% of the context window, only the required last-user/last-assistant anchors may exceed it); generate a structured summary sized content_tokens x 0.20 with a 2,000-token minimum and a 12,000-token maximum; assemble the final list with orphaned-tool-pair cleanup.
- **Prepared compaction pass.** When the last provider-reported prompt count sits within 12% of the trigger, a background pass builds the summary before the trigger fires, so the live transcript, system prompt, and prompt cache stay untouched until compaction.
- **Failure cooldown and overflow recovery.** A failed or stalled summary attempt arms a per-session failure cooldown escalating 60s, 300s, 900s; provider-proven overflow, where the provider rejects the request with a context-length error, ignores the cooldown for one bounded attempt.
- **system_and_3 caching strategy, 1h vs 5m.** Hermes injects cache_control markers on the system prompt plus the last three messages; the default TTL is 1h for human-paced sessions and 5m for machine-paced ones (subagents, cron, oneshot, webhooks).
