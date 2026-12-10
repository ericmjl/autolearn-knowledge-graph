---
type: "source-note"
title: "Notes on: Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It"
raw: "verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and"
url: "https://arxiv.org/html/2608.00585v1"
created_at: "2026-12-10T18:02:51Z"
updated_at: "2026-12-10T18:02:51Z"
---

# Notes on: Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It

- Source: [[verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and]]
- Link: <https://arxiv.org/html/2608.00585v1>

## What it says

This paper measures how well a chunk-level verifier can separate gold evidence from distractors in multi-hop retrieval-augmented generation, and finds that per-chunk verification cannot work: scoring each chunk as a sufficient premise against the original question fails on every multi-hop dataset, deepening with hop count, and no threshold or embedder rescues it. The repair it shows is to condition the verification hypothesis on the decomposed sub-question instead of the original query, lifting later-hop entailment from chance to 0.840.

## Claims drawn from this source

- **Per-chunk entailment scoring fails on multi-hop retrieval.** Entailment reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD; embedding similarity reaches only 0.76 to 0.89.
- **The failure has a direction.** All three signals prefer the paragraph named in the question; on comparison questions where both entities are named, the deficit collapses (embedding advantage drops from +0.271 to +0.002, AUC rises to 0.974).
- **The failure deepens with hop count.** On MuSiQue, embedding AUC falls monotonically from 0.819 at two hops to 0.677 at four.
- **Sufficiency, not length, drives scoring.** Scoring both gold paragraphs gives 0.881 AUC; a gold chunk paired with a distractor gives 0.127, far below 0.540 for the gold pair even though it is longer.
- **Per-chunk gating is worse than no filtering.** Across three datasets, three generator sizes and two prompts, per-chunk gating is significantly worse than not filtering (-13.4 Exact Match on HotpotQA, -6.2 on 2Wiki, -11.2 on MuSiQue), and the penalty grows with generator capability, from 4.6 Exact Match at 0.5B to 19.4 at 3B.
- **Decomposed sub-questions repair later-hop verification.** Conditioning the hypothesis on the gold sub-question lifts entailment on a later hop from 0.546 (chance) to 0.840, a paired lift of +0.355 with interval [0.331, 0.382]; an off-the-shelf Qwen2.5-7B decomposer reaches 0.637, captures 31% of the ceiling, and only at two hops.
- **High pair AUC does not imply a deployable selector.** Set-level pair AUC of 0.811 still leaves the deployed argmax landing on the correct gold pair only 44.4% of the time (92.2% of the time it contains at least one gold paragraph), and no selector beats unfiltered retrieval except the oracle, which sits up to 23.6 points above.
