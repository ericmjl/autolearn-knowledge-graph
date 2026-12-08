---
type: "source-note"
title: "Notes on: Shreyansh Singh | KV Cache Compaction and Compression: From Attention Sinks to Learned Memory"
raw: "shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory"
url: "https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/"
created_at: "2026-12-08T16:03:53Z"
updated_at: "2026-12-08T16:03:53Z"
---

# Notes on: Shreyansh Singh | KV Cache Compaction and Compression: From Attention Sinks to Learned Memory

- Source: [[shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory]]
- Link: <https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/>

## What it says

A code-first tour of KV cache compaction and compression in long-context serving. The author distinguishes compression (keep a subset of existing KV entries) from compaction (build a smaller KV object that is not a subset of the original tokens). He works through token-selection methods (Attention Sink, L2 norm pruning, SnapKV, H2O), then the two learned-compaction methods he implemented in detail: per-corpus Cartridges and amortized STILL. Each method carries a distinct placement of cost (per-query, per-corpus, or one-time training), a distinct retained-representation shape, and a different answer to what signal decides importance. The takeaway is that KV compaction is three levels: eviction, per-corpus compaction, and amortized compaction, with the hard part being to preserve full-context behavior while paying less than full-context serving cost.

## Claims drawn from this source

- **Long-context serving is a memory residency problem before it is a modeling problem.** For a Llama-3.1-8B style configuration (L=32, H_kv=8, d_head=128, bf16), each token costs 128 KiB of KV cache, so a 128K-token prompt is about 16 GiB before allocator overheads.
- **Compression and compaction are different moves.** Compression keeps a subset of existing KV entries; compaction makes a smaller KV object that is not just a subset of the original tokens, so compact slots can move away from their original token identity.
- **Attention Sink keeps initial tokens plus a recent tail.** Pure sliding-window attention collapses even with a recent window present; the initial positions act as attention sinks where excess attention mass is safely allocated, so StreamingLLM keeps the first G tokens and the last W tokens.
- **L2 norm pruning is query-agnostic.** Low-norm keys tend to receive higher attention, so the cache can be pruned by scoring keys with -||k_i||_2 before future queries arrive, without an observation window or stored attention history.
- **SnapKV scores prefix positions from an observation window.** The prompt's final tokens reveal what the model will look for during decoding; the method pools attention from the last window_size query tokens to older prefix tokens, keeps the top positions plus the recent window, and needs a manual attention path because highly optimized kernels avoid materializing attention probabilities.
- **H2O keeps heavy hitters plus recent tokens under a fixed budget.** It maintains an average attention-history score per token, evicts the lowest-scoring token once the cache is full, and still preserves original K/V entries, so a token that is gone is gone.
- **Cartridges train a per-corpus compact KV cache as offline compilation.** The Cartridges recipe generates supervision conversations from the full corpus, then optimizes the compact cache with a context-distillation objective so future queries reuse the cartridge instead of re-prefilling; in one report, query-time prefill drops 8-47x depending on the corpus, and the build cost is only amortized when a stable corpus sees many follow-up queries.
- **STILL amortizes compaction across corpora.** STILL learns a reusable compactor f_phi(K_s, V_s) -> C_s instead of re-optimizing a cache per corpus; it unrotates RoPE keys, runs perceiver latents over the cache, rerotates compact keys at latent positions, adds an additive attention bias, and in a Qwen3-4B benchmark reports the lowest online latency with lowest MCQ accuracy (0.315 vs 0.885 cartridges and 0.950 full context), leaving the quality gap the central open engineering problem.
