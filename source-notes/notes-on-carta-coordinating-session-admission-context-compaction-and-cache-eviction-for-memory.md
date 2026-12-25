---
type: "source-note"
title: "Notes on: CARTA: Coordinating Session Admission, Context Compaction, and Cache Eviction for Memory-Constrained LLM Agent Serving"
raw: "carta-coordinating-session-admission-context-compaction-and-cache-eviction-for-memory"
url: "https://arxiv.org/html/2612.14381"
created_at: "2026-12-25T17:03:13Z"
updated_at: "2026-12-25T17:03:13Z"
---

# Notes on: CARTA: Coordinating Session Admission, Context Compaction, and Cache Eviction for Memory-Constrained LLM Agent Serving

- Source: [[carta-coordinating-session-admission-context-compaction-and-cache-eviction-for-memory]]
- Link: <https://arxiv.org/html/2612.14381>

## What it says

CARTA coordinates session admission, context compaction, and cache eviction for memory-constrained LLM agent serving on vLLM. It plans compaction while sessions are idle, prices each tool result by the context tokens saved across remaining requests against the expected cost of re-fetching it, and applies a plan at prefix lookup only when the reusable cached prefix ends at or before the first masked token, so no reusable cached token is invalidated. Admission then budgets idle sessions at their projected compacted footprint and eviction weighs immediate memory release plus sustained compaction savings against re-prefill cost.

## Claims drawn from this source

- **Compaction is planned while a session is idle, not at request time.** When a request ends, the harness prices the session's older tool results and prepares a compaction plan of kept spans and fixed placeholders; the engine checks the plan at prefix lookup and applies it only when the cached prefix ends at or before the first masked token.
- **Tool results are masked by expected cumulative savings versus re-fetch cost.** The harness masks a result when the tokens saved across the remaining requests outweigh one extra inference request plus the retention of the recovered result; the re-fetch probability is learned offline from the target model's sessions with a logistic-regression feature set.
- **Admission budgets idle sessions at planned compacted footprints.** Every second CARTA estimates live-session capacity as (P minus I*v_F minus r_act) rounded down plus I, adapting concurrency without a manually tuned cap; disabling compaction can restore all-cold episodes.
- **Eviction ranks idle caches by memory savings over time per token re-prefilled.** The score is (v*R(a) plus Delta*T) divided by the tokens needed to reconstruct the compacted context, favoring larger planned reductions and longer benefit horizons.
- **More than 90% of masking, clearing, or summarization rewrites invalidate resident state.** Rolling masking produces the shortest prompts yet its rewrites account for 81% of prefill and serve fewer requests per second than no compaction.
- **CARTA improves throughput 14-32% over Concur on the same engine.** Across five paired seeds, CARTA improves mean request throughput over Concur by 24% and 14% on Qwen3.5-9B at 10.9 and 15.7 GiB, and by 32% and 17% on Qwen3.5-27B at 20.0 and 34.0 GiB.
- **Compaction cuts cumulative context tokens by 36% at a small resolution cost.** In a model-in-the-loop study of 106 continuations from 49 SWE-bench Verified tasks, CARTA's re-fetch-aware masking resolves 71.7% of tasks versus 72.6% without compaction (a -0.9 percentage point difference), using 36% fewer cumulative context tokens.
- **Rolling masking and SinkWin add steps that offset the token savings.** Rolling masking increases steps to 1.50x and SinkWin to 1.84x those without compaction, while their cumulative context ratios are 0.92 and 1.00.
