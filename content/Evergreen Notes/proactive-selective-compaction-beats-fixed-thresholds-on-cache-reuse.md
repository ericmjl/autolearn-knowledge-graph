---
type: "evergreen"
title: "Proactive selective compaction beats fixed thresholds on cache reuse"
created_at: "2026-12-04T15:04:09Z"
updated_at: "2026-12-04T15:04:09Z"
inputs: ["notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does the per-model compaction measurement say about KV-cache reuse and serving cost when the trigger moves?"]
created: "2026-12-04T15:04:09Z"
date: "2026-12-04"
---
Agent synthesis

Compaction triggers that fire late and fully waste both tokens and cache.

SWE-MeM trains agents to pick when and which span to compress, replacing the Codex CLI default of a 200,000-token threshold that summarises the whole context in one pass. Threshold-based compression doubles total token usage (about 203.9% of baseline) while erasing the prefix cache the next turns depend on; a 125,000-token compaction at an 85% cache hit rate costs roughly $0.40, about 21 follow-up turns at cached rates. The learned policy, proactive triggers plus selective span compression, reaches 60.2% resolve on SWE-Bench Verified at 32K with fewer total tokens than the uncompressed baseline. Removing proactive triggers drops this to 57.4%; replacing selective spans with full-trajectory compression drops it to 57.6%.

The findings extend the per-model compaction measurement: the trigger is per-model, but the mechanism matters as much as the value. TraceLab found prefix tokens are 59.5% of total cost despite a 10x cache discount, with average prefill amplification of 5.3x. Self-GC complements the learned policy by pruning 43.95% of prefix tokens while leaving 84.85% of future continuations unaffected on a 33-session hard set (91-95% no-impact on a 332-session suite), and a real-time budget display elicits self-managed context decisions with no training at all. Codex CLI encodes the same posture in config: raise the threshold toward 90% of the window, scope it to body growth after the prefix (body_after_prefix), cap tool output at source, route sessions with named profiles, and use the flex tier to offset the cache reset with the 90% cached-input discount.

The durable rule is fewer, larger, surgically placed compressions instead of frequent all-context rewrites. Measure tau and compression per model (see: compaction timing is a per-model measurement), push the trigger to late budget share, and keep the stable prefix intact so later turns keep paying cached rates.

## Where it comes from

- [[notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]

## Entities mentioned

- [[Entities/Concept/fixed-thresholds|fixed thresholds]] (Concept)
- [[Entities/Concept/prefix-tokens|prefix tokens]] (Concept)
- [[Entities/Method/learned-policy|learned policy]] (Method)
- [[Entities/Method/proactive-selective-compaction|proactive selective compaction]] (Method)
- [[Entities/Method/self-gc|Self-GC]] (Method)
- [[Entities/Method/swe-mem|SWE-MeM]] (Method)
- [[Entities/Tool/codex-cli|Codex CLI]] (Tool)
- [[Entities/Tool/flex-tier|flex tier]] (Tool)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Metric/resolve|resolve]] (Metric)
- [[Entities/Organization/tracelab|TraceLab]] (Organization)
