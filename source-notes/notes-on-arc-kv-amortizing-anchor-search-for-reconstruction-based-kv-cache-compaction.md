---
type: "source-note"
title: "Notes on: ARC-KV: Amortizing Anchor Search for Reconstruction-Based KV Cache Compaction"
raw: "arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction"
url: "https://arxiv.org/html/2609.36835"
created_at: "2026-12-23T11:04:46Z"
updated_at: "2026-12-23T11:04:46Z"
---

# Notes on: ARC-KV: Amortizing Anchor Search for Reconstruction-Based KV Cache Compaction

- Source: [[arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction]]
- Link: <https://arxiv.org/html/2609.36835>

## What it says

ARC-KV splits KV-cache compaction into an amortized value-aware indexer that selects real-key anchors in one scoring pass and a context-specific reconstruction stage (convex-hull-constrained key merge plus closed-form attention-mass bias and compact-value fitting). The indexer is trained once per frozen base model with full-attention behavior as self-supervision and reused across contexts, while scoring, merging, and fitting rerun per context. On Llama-3.1-8B-Instruct, ARC-KV ranks first among the reported compacted methods in 13 of 15 benchmark-retention settings across QuALITY, RULER, and LongBench v1, and at 10% retention on QuALITY it improves over OMP-based Attention Matching (0.6409 to 0.6474) while cutting compaction time 25.73x from 959.8 s to 37.3 s. The approach targets one-shot compaction of static reusable context prefixes, and the authors note reference-query construction, not the indexer, becomes the dominant cost at long context.

## Claims drawn from this source

- **Amortized anchor selection is the decomposition that makes reconstruction-based compaction cheap.** ARC-KV learns one value-aware indexer per frozen base model that scores keys in a single pass, replacing iterative OMP anchor search, while retaining context-specific reconstruction of keys, attention mass, and values via convex-hull-constrained key merging and closed-form fitting. One frozen indexer is reused across contexts; reference-query construction, scoring, merging, and fitting are performed separately for each context.
- **Training is once per base model, not once per checkpoint.** ARC-KV trains one indexer per model on 600 context-only articles (plus 60 for development) with a 10-epoch KL-only warmup and five joint epochs, using full-attention behavior as self-supervision without OMP-generated anchor labels. The indexers add 0.57-2.13% of the backbone parameters and train once per model in 34-151 B200 GPU-hours.
- **At 10% retention on QuALITY, ARC-KV beats OMP-based Attention Matching on accuracy and speed.** At 10% retention, ARC-KV improves over Attention Matching from 0.6409 to 0.6474 on QuALITY while reducing reported per-sample compaction time from 959.8 s to 37.3 s (25.73x). Similar speedups and accuracy gains appear at 1% (1.30x) and 5% (8.47x) retention.
- **The same architecture needs a fresh indexer per model, not a checkpoint.** ARC-KV was evaluated cross-model with Qwen3-8B and Gemma-3-12B-IT at 5% retention, with separately trained indexers per model (0.5034 on QuALITY with Qwen3-8B, beating AM by 1.01 points; 0.6846 on QuALITY with Gemma-3-12B-IT). The paper contrasts this with Still, which must be trained separately for each base-model checkpoint.
- **The amortized selection is context-specific in effect, not a one-shot cache.** ARC-KV builds the compact cache once per context and reuses it for all future queries against the same context, but its scope is one-shot compaction of static reusable context prefixes; the authors list generated-state recompression and the dense reference-query construction as future work.
- **Pool aggregation matters for which anchors the amortized indexer keeps.** Root-mean-square (RMS) pooling of per-query scores beats mean and max pooling by 4.59-8.95 points on QuALITY at or below 5% retention, and replacing the per-head budget with a uniform one costs 1.68-16.22 points.
- **Reference-query construction becomes the dominant cost at long context.** A whole-model profile of 256 layer-KV-head pairs on synthetic 4K-64K contexts at 5% retention shows OMP key selection growing from 14.932 s to 29.49 min while the learned indexer needs 0.516-7.273 s (28.9-243.3x), and at 64K repeat prefill is 70.8 s of ARC-KV's 99.8 s total.
