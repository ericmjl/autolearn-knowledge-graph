---
type: "evergreen"
title: "Amortized synthesis compaction pays off only when one corpus is queried many times"
created_at: "2026-12-16T05:07:01Z"
updated_at: "2026-12-16T05:07:01Z"
inputs: ["notes-on-still-amortized-kv-cache-compaction-in-a-single-forward-pass", "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers"]
provenance_urls: ["https://arxiv.org/html/2606.07878", "https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does per-corpus compaction cost amortize, and at what query volume does it beat full preprocessing?"]
---

# Amortized synthesis compaction pays off only when one corpus is queried many times

Agent synthesis

Amortized synthesis compaction pays off only when one corpus is queried many times: the training pass is paid once, and the per-query cost is a forward pass, while per-context methods re-optimize at every invocation. According to [[notes-on-still-amortized-kv-cache-compaction-in-a-single-forward-pass|the Still source]], the compactor is a small per-layer Perceiver trained once against the frozen base model, and it produces compact keys and values in a single forward pass. At 8x to 200x compression across 8k to 128k contexts it stays accurate where selection methods degrade and prompted summaries pass through a lossy text bottleneck. On matched RULER training, Still beats KV-Distill, the amortized selection neighbor, by 8 to 22 points in 16 of 18 cells, and the two exceptions sit within seed-level noise at long context with extreme compression.

The same amortization logic shows up at the serving layer in [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|the sampled compaction evergreen]], where stable prefix state carries cached-rate economics. Per-corpus compaction is the stronger claim: it trains one compact cache for one stable source, then amortizes the build across every follow-up query against that corpus, with query-time prefill dropping roughly 8x to 38x in the reported benchmark. The harness layer settles when to compact; the serving layer settles how to reuse the compacted state; amortized compaction is the serving-layer answer to what it costs to keep a stable corpus compressed. The trade is explicit: one compactor per checkpoint, plus training data proportional to the lengths and cache states deployment will actually hit.

The compounding cost is the one the amortized bet hides. A 256k-token single-pass Still compactor at 100x reaches 40.7% compact accuracy (3-seed sigma 3.2) against 55% full-context and 22% no-context, and iterative compaction at fixed compression ratio is where the long-horizon case is decided. An 8k-trained compactor hits 51.0% at 32k but collapses to 1.5% at 128k, below the no-context floor, even though it retains more slots than the 32k-trained checkpoint; the 16k- and 32k-trained compactors reach 35.2% and 39.2% at 128k. The binding constraint is the training horizon, not the cache budget, because one compactor that never saw 128 stacked compactions cannot generalize to them. The recurrence also holds only a fixed compression ratio, so the retained cache grows at rate 1/c rather than staying constant.

The free-form summarization result extends the same claim past answer selection: multi_lexsum scored by a GPT-4o judge recovers 74 to 95% of the full-context gain across 8k to 64k and 59% at 128k, and on held-out GovReport/QMSum at the same 16k context and K=1024 budget Still wins 300 of 500 pairwise LongBench v1 comparisons and improves the mean GPT-5.5 judge score by 5.4 points over KV-Distill. The honest boundary is where [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|the harness-layer note]] points: amortization buys one query per corpus the same way caching buys one token per turn, but only when the corpus is stable and queried repeatedly. Train the compactor for the horizon the workload will actually hit, and do not let a per-query-speed win hide a training horizon that is too short to survive recurrence.

## Where it comes from

- [[notes-on-still-amortized-kv-cache-compaction-in-a-single-forward-pass|Still: Amortized KV Cache Compaction in a Single Forward Pass]]

## What this builds on

- [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]
