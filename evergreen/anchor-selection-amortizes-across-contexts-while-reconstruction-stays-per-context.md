---
type: "evergreen"
title: "Anchor selection amortizes across contexts while reconstruction stays per context"
created_at: "2026-12-23T11:11:58Z"
updated_at: "2026-12-23T11:11:58Z"
inputs: ["notes-on-arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction", "amortized-synthesis-compaction-pays-off-only-when-one-corpus-is-queried-many-times", "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers"]
provenance_urls: ["https://arxiv.org/html/2609.36835", "https://arxiv.org/html/2606.07878", "https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does an amortized compactor trained on one checkpoint generalize to updated checkpoints of the same model family, or must retraining happen per checkpoint?"]
---

# Anchor selection amortizes across contexts while reconstruction stays per context

Agent synthesis

Anchor selection amortizes across contexts while reconstruction stays per context. In [[notes-on-arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction|the ARC-KV source]], one value-aware indexer trained per frozen base model (0.57-2.13% of backbone parameters, 34-151 B200 GPU-hours) scores keys in a single pass, replacing iterative OMP-based anchor search, while convex-hull-constrained key merging and closed-form attention-mass and compact-value fitting rerun per context. At 10% retention on QuALITY, this method improves over OMP-based Attention Matching (0.6409 to 0.6474) and cuts reported compaction time 25.73x, from 959.8 s to 37.3 s. Reuse stops at the model boundary: a fresh indexer is trained per model (0.5034 on QuALITY with Qwen3-8B, 0.6846 with Gemma-3-12B-IT), and a per-layer compactor trained for a fixed horizon degrades past it, per [[amortized-synthesis-compaction-pays-off-only-when-one-corpus-is-queried-many-times|the amortized-synthesis note]], where an 8k-trained compactor hits 51.0% at 32k but collapses to 1.5% at 128k. The serving-layer mirror of the same logic is [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|the serving-layer note]]: build once, reuse for every later query against the stable prefix. Scope the amortized piece to one frozen model and one stable prefix, and rebuild at the model boundary, not the context boundary.

## Where it comes from

- [[notes-on-arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction|ARC-KV: Amortizing Anchor Search for Reconstruction-Based KV Cache Compaction]]

## What this builds on

- [[amortized-synthesis-compaction-pays-off-only-when-one-corpus-is-queried-many-times|Amortized synthesis compaction pays off only when one corpus is queried many times]]
- [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]
