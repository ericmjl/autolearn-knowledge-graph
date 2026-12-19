---
type: "source-note"
title: "Notes on: Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly"
raw: "replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget"
url: "https://arxiv.org/html/2512.10787v2"
created_at: "2026-12-19T22:03:06Z"
updated_at: "2026-12-19T22:03:06Z"
---

# Notes on: Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly

- Source: [[replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget]]
- Link: <https://arxiv.org/html/2512.10787v2>

## What it says

SEAL-RAG treats multi-hop retrieval as a fixed-k evidence-set optimization rather than an append-only log: a controller runs Search, Extract, Assess, Loop over an explicit entity ledger and gap specification, targeted micro-queries refill the slots, and entity-first eviction swaps in gap-closing evidence instead of accumulating distractors. On HotpotQA at k=3 it lifts answer correctness +3 to +13 points and evidence precision +12 to +18 points over Self-RAG (p<0.001); on 2WikiMultiHopQA at k=5 it beats Adaptive-k by +8.0 points in accuracy, holding 96% evidence precision against 22% for CRAG. Loop cost is bounded at O(k*L) with the generator invoked once on the fixed context, and the first repair step carries the majority of the gain.

## Claims drawn from this source

- **Fixed-k replacement beats add-only RAG on multi-hop benchmarks.** On HotpotQA (k=3), SEAL-RAG improves Judge-EM by +3 to +13 percentage points and evidence precision by +12 to +18 points over Self-RAG, with p<0.001 across backbones.
- **Replacement beats pruning for bridge-fact recovery.** On 2WikiMultiHopQA (k=5), SEAL-RAG outperforms Adaptive-k by +8.0 percentage points in accuracy and maintains 96% evidence precision, compared to 22% for CRAG.
- **Explicit gap specification drives targeted repair.** The controller extracts entities, relations, and qualifiers into a ledger with a verbatim constraint, subtracts present facts from the question's needs, and issues micro-queries for exactly the missing entities, relations, or qualifiers rather than broad rewrites.
- **Entity-first utility evicts low-value distractors.** Candidates are scored on gap coverage, corroboration, novelty, and redundancy penalties, and the lowest-scoring incumbent is swapped for a candidate only when the margin exceeds a small hysteresis epsilon; a dwell-time guard protects newly inserted items for one loop.
- **Fixed-k bounds the inference cost.** The generator runs once on a constant context of size k, so total cost is bounded by O(k*L) rather than growing super-linearly with the loop budget.
- **The first repair step carries the majority of the gain.** On HotpotQA at k=1 the average gain is about +35 points at the first repair step (L=1), with smaller marginal gains at L=3 and L=5.
- **Sufficiency is scored on four signals, not a scalar confidence.** The sufficiency gate aggregates coverage (fraction of required attributes present), corroboration (multi-source agreement), contradiction detection, and a calibrated answerability confidence.
- **Selection-based methods inherit a ceiling SEAL-RAG bypasses.** Adaptive-k with no buffer reaches 86% precision but only 41.5% accuracy, while with a buffer reaches 77% recall but 26% precision; SEAL-RAG matches the 77% recall with 96% precision by fetching bridge evidence that was never in the initial pool.
