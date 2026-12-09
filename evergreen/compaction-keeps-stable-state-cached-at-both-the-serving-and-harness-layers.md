---
type: "evergreen"
title: "Compaction keeps stable state cached at both the serving and harness layers"
created_at: "2026-12-08T16:09:58Z"
updated_at: "2026-12-08T16:09:58Z"
inputs: ["notes-on-shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory", "proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse"]
provenance_urls: ["https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do serving layers handle prefix-cache reuse and per-model compaction triggers when compaction policies change?"]
links: [{"to": "proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse", "rel": "extends", "why": "Note A keeps the harness-layer compaction result from Note B and extends it to the serving/KV-cache layer and the broader stable-prefix reuse picture."}, {"to": "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger", "rel": "extends", "why": "A builds on B’s per-model timing claim and adds the serving-layer reuse/cache division of labor."}]
---

# Compaction keeps stable state cached at both the serving and harness layers

Agent synthesis

Compaction keeps stable state cached at both the serving and harness layers. The stable prefix survives the turn, and only the new part is processed; the alternative is to process the full context every turn.

The KV cache makes the cost explicit. At 128 KiB per token for a Llama-3.1-8B style shape, a 128K-token prompt is about 16 GiB before allocator overheads, so the question is not whether the model supports the length but whether the cache stays cheap enough to reuse. According to [[notes-on-shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory|the KV-cache source]], compaction works at three levels. Eviction keeps a subset of original entries: Attention Sink keeps initial sink tokens plus the recent tail, L2 norm pruning ranks keys by -||k_i||_2, SnapKV scores prefix tokens from the observation window of the last query tokens, and H2O keeps heavy hitters plus recency under a fixed budget. Eviction has a hard ceiling, since a subset of original K/V entries cannot mix facts into one slot, so the cache stays query-shaped. Per-corpus compaction trains a compact cache for one stable source; the Cartridges recipe generates supervision conversations from the corpus, then optimizes the compact K/V with context distillation, and in one reported benchmark, query-time prefill drops roughly 8-38x, with the build cost amortized only when a stable corpus sees many follow-up queries. Amortized compaction trains one reusable compactor instead; STILL unrotates RoPE keys, runs perceiver latents over the cache, rerotates compact keys at latent positions, and adds an additive attention bias, and in one Qwen3-4B benchmark it reported the lowest online latency while still scoring 0.315 MCQ accuracy versus 0.885 for Cartridges and 0.950 for full context at 1024 latents.

[[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|The sampled compaction note]] makes the same bargain at the harness layer: proactive triggers plus selective span compression reach 60.2% resolve on SWE-Bench Verified at 32K with fewer total tokens than the uncompressed baseline, and threshold-based full-context compression doubles token usage while erasing the prefix cache the next turns depend on. Both layers treat the stable part as the thing later turns pay cached rates for. The new synthesis is the shape of the answer: the harness settles when to compact, per model, while the serving layer settles how to reuse the compacted state. A textual summary cannot hold facts non-linguistically, so it cannot carry a stable corpus the way a compact KV object can.

Keep the stable prefix intact and compact late and surgically at the harness, keep full prefill out of the per-query path at the serving layer, and measure the trigger per model at the harness while tracking build cost and online latency per compaction strategy at the serving side.

## Where it comes from

- [[notes-on-shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory|Shreyansh Singh | KV Cache Compaction and Compression: From Attention Sinks to Learned Memory]]

## What this builds on

- [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]]

## How it relates

- Extends [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]]: Note A keeps the harness-layer compaction result from Note B and extends it to the serving/KV-cache layer and the broader stable-prefix reuse picture.
- Extends [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]: A builds on B’s per-model timing claim and adds the serving-layer reuse/cache division of labor.
