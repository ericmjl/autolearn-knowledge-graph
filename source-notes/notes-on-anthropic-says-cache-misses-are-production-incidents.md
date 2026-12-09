---
type: "source-note"
title: "Notes on: Anthropic Says Cache Misses Are Production Incidents"
raw: "anthropic-says-cache-misses-are-production-incidents"
url: "https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/"
created_at: "2026-12-09T16:04:05Z"
updated_at: "2026-12-09T16:04:05Z"
---

# Notes on: Anthropic Says Cache Misses Are Production Incidents

- Source: [[anthropic-says-cache-misses-are-production-incidents]]
- Link: <https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/>

## What it says

The article covers how Anthropic's Claude Code team and Manus independently arrived at the same design rule: keep the prompt prefix byte-identical across requests, and treat any drop in cache hit rate as a production incident. The Claude Code team runs every feature, plan mode, tool search, compaction, around the prefix. Auto-caching, a single cache_control parameter with 10%-of-standard cached read pricing, packages the lesson for external developers. Manus independently confirmed the KV-cache hit rate as the single most important production agent metric and built its framework on stable prefixes, append-only context, no mid-session tool changes, logits masking, reversible context compression, and keeping error traces in context.

## Claims drawn from this source

- **Cache hit-rate drops are treated as severity-rated production incidents.** Thariq Shafi wrote that the Claude Code team builds its entire harness around prompt caching and treats drops in cache hit rate as production incidents, triggering severity alerts when the numbers slip. A two-point drop in cache hit rate triggers a pager.
- **Auto-caching caches the prefix with a single cache_control parameter.** Anthropic's auto-caching adds a single cache_control field at the top level of a Messages API request; the system advances the breakpoint to the last cacheable block as conversations grow. Five-minute writes cost 1.25x the base rate, one-hour writes 2x, and reads cost one-tenth ($0.30 per million tokens on Sonnet versus $3.00 uncached).
- **Plan mode works by making the mode a tool, never by swapping the toolset.** When a user enters plan mode, the obvious move (strip write tools, keep read-only) would blow the cache and lose tens of thousands of cached tokens. EnterPlanMode and ExitPlanMode are callable functions; a system message tells the model to restrict itself to read operations, so tool definitions never change and the prefix stays warm.
- **Tool search defers full schemas behind lightweight stubs.** Claude Code loads dozens of MCP tools through placeholder entries: a name with a defer_loading flag. When the model needs the full schema it calls ToolSearch. The stubs sit in the prefix, unchanging, in the same order, every request.
- **Compaction preserves the exact parent prefix.** Compaction runs with the exact same system prompt, tools, and conversation prefix as the parent request, tacking the summarization instruction on as the final user message, so the request is nearly identical and only the compaction instruction is new tokens. The article notes a cache breakpoint on the system prompt keeps instructions cached even across compaction events.
- **Static content goes first in the prefix; variable content goes last.** The Claude Code team puts system prompt, tool definitions, and project configuration first and the conversation last, citing past incidents where a timestamp in the system prompt or non-deterministic tool ordering silently killed cache hit rates. A model switch mid-session would require rebuilding a 100,000-token prefix, so the team routes such requests through subagents with handoff messages.
- **Manus independently reached the same rules and diverged on two points.** Manus founder Peak Ji confirmed the KV-cache hit rate as the single most important production agent metric, running an average 100-to-1 input-to-output token ratio. Manus blocks categories of tools by masking token logits during decoding (with consistent name prefixes) and treats the file system as extended context whose content stays recoverable by keeping the path, never scrubbing errors from context.
