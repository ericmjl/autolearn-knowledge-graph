---
type: "source-note"
title: "Notes on: Still: Amortized KV Cache Compaction in a Single Forward Pass"
raw: "still-amortized-kv-cache-compaction-in-a-single-forward-pass"
url: "https://arxiv.org/html/2606.07878"
created_at: "2026-12-16T05:02:24Z"
updated_at: "2026-12-16T05:02:24Z"
---

# Notes on: Still: Amortized KV Cache Compaction in a Single Forward Pass

- Source: [[still-amortized-kv-cache-compaction-in-a-single-forward-pass]]
- Link: <https://arxiv.org/html/2606.07878>

## What it says

Still is a small per-layer Perceiver module trained once against a frozen base model that turns a long token prefix into a compact KV cache in a single forward pass, amortized across queries instead of optimized per context. The authors place it on the speed-quality frontier between token-selection methods (lightweight but subset-bound) and per-context synthesis (expressive but slow): at 8x-200x compression over 8k-128k contexts it is the only method in the sweep that stays accurate, beats amortized selection (KV-Distill) by 8-22 points on RULER at matched training, and transfers across Qwen3 and Gemma-3 architectures. The same compactor supports iterative long-horizon compaction at a fixed compression ratio, where repeated compression is a forward pass per chunk rather than a per-invocation optimization, and free-form summarization, recovering 74-95% of the full-context gain on multi_lexsum. The paper's caveat is the training horizon: a compactor trained at 8k collapses below the no-context floor at 128k, and the cache grows at rate 1/c rather than staying constant.

## Claims drawn from this source

- **Still trains one Perceiver module against a frozen base model and compacts the cache in a single forward pass.** A small per-layer Perceiver produces compact keys and values in one forward pass; compaction is lightweight enough to call at inference, expressive enough to preserve context, and reusable across a trajectory.
- **Amortized synthesis beats both selection and per-context synthesis across the compression sweep.** Sweeping 8x-200x compression over 8k-64k contexts, selection methods (H2O, SnapKV, StreamingLLM) degrade under tight budgets and prompted summaries pass through a lossy text bottleneck; Still is the only method that remains accurate across the sweep. A 256k single-pass compactor at 100x reaches 40.7% compact accuracy versus 55% full-context and 22% no-context on a QuALITY-concat diagnostic.
- **At matched training, Still beats amortized selection (KV-Distill) by 8-22 accuracy points on RULER in 16 of 18 cells.** RULER at 32k/64k/128k shows the margins; the two exceptions (64k/K=82 and 128k/K=82) sit within seed-level noise, isolating the failure regime as long context combined with extreme compression.
- **The compactor transfers across model scales and attention architectures.** Across Qwen3 dense 4B-32B and a 30B-A3B MoE with identical architecture, training corpus, optimizer, schedule, and compactor depth, the compact cache stays usefully inside the no-context-to-full-context band; Gemma-3 4B transfers by compacting only global-attention layers at beta=0.
- **Iterative compaction at a fixed compression ratio retains the cache growing at rate 1/c, and training horizon gates where it breaks.** On Long-MCQ, an 8k-trained compactor reaches 51.0% at 32k but collapses to 1.5% at 128k (below the no-context floor) even though it retains more slots than the 32k-trained checkpoint; the 16k- and 32k-trained compactors reach 35.2% and 39.2% at 128k. The binding constraint is the training horizon, not the cache budget.
- **The compact cache supports free-form summarization, not only answer selection.** On multi_lexsum scored by HELMET GPT-4o judge, Still recovers 74-95% of the full-context gain across 8k-64k and 59% at 128k; on held-out GovReport/QMSum it wins 300 of 500 pairwise LongBench v1 comparisons and improves the mean GPT-5.5 judge score by 5.4 points over KV-Distill at the same 16k context and K=1024 budget.
- **Still is not lossless and remains weak on exact retrieval under recurrence.** Full-context inference remains substantially better at 128k; the recurrence holds only a fixed compression ratio with bounded per-chunk growth rather than O(1) memory, and the method is untested on exact-retrieval and needle-style tasks.
