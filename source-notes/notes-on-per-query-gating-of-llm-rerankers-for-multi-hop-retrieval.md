---
type: "source-note"
title: "Notes on: Per-Query Gating of LLM Rerankers for Multi-Hop Retrieval"
raw: "per-query-gating-of-llm-rerankers-for-multi-hop-retrieval"
url: "https://arxiv.org/abs/2609.22880"
created_at: "2026-12-11T18:05:33Z"
updated_at: "2026-12-11T18:05:33Z"
---

# Notes on: Per-Query Gating of LLM Rerankers for Multi-Hop Retrieval

- Source: [[per-query-gating-of-llm-rerankers-for-multi-hop-retrieval]]
- Link: <https://arxiv.org/abs/2609.22880>

## What it says

Per-query gating of LLM rerankers in multi-hop retrieval. The authors ask whether a learned gate can skip the reranker on the queries where it will not help, using only features available before the LLM call, with an executable fallback, and they report the harmful-skip cost alongside the aggregate coverage gain. The central finding: the gate skips half the reranker calls at about 1.2 pp average held-out LastHop@K cost across nine cells, but harm-based thresholds overpromise: realized harm exceeds the expected promise in six cells, and the calibrated harm probabilities are barely discriminative.

## Claims drawn from this source

- **LLM rerankers cost roughly \$0.2-0.3 per 1,000 queries and about a second of tail latency over a graph-augmented dense pipeline such as HippoRAG2.** Abstract: rerankers add of the order of $0.2-0.3 per 1,000 queries and about a second of tail latency on top of a graph-augmented dense pipeline such as HippoRAG2.
- **On three multi-hop benchmarks, LLM rerankers improve final-hop top-K coverage on seven of nine (dataset, K) cells, by up to +34.8 pp.** Abstract: on three multi-hop benchmarks they improve final-hop top-K coverage on seven of nine (dataset, K) cells, by up to +34.8 pp.
- **A learned per-query gate skips the reranker using only pre-LLM-call features: 27 score and lexical statistics of the two retrieval lists plus a PCA of a small query embedding, with an executable fallback.** Abstract: the gate uses only features available before the LLM call (27 score and lexical statistics of the two retrieval lists plus a PCA of a small query embedding) with an executable fallback.
- **Every choice including the fallback and the threshold is made inside the training fold and applied once to held-out queries, with harmful skips reported next to aggregate coverage.** Abstract: every choice, including the fallback and the threshold, is made inside the training fold and applied once to held-out queries, and harmful skips (the rerank would have found the target, the fallback did not) are reported next to the aggregate coverage.
- **Across nine cells on 2WikiMultiHopQA, MuSiQue and HotpotQA, the gate skips 51% of calls at an average held-out LastHop@K cost of 1.2 pp, with four cells meeting a pre-registered 1 pp rule.** Abstract: across nine cells on 2WikiMultiHopQA, MuSiQue and HotpotQA the gate skips 51% of calls at an average held-out LastHop@K cost of 1.2 pp; four cells meet a pre-registered 1 pp rule.
- **Harmful skips occur in eight cells (190 harmful against 136 beneficial), and a random gate at the same skip rate loses 2 to 11 pp on the high-lift cells.** Abstract: harmful skips occur in eight (190 harmful against 136 beneficial), and a random gate at the same skip rate loses 2 to 11 pp on the high-lift cells.
- **A budget-based threshold over Platt-calibrated harm probabilities realizes worse harm than promised: at a 1 pp budget the gate skips 42% at -0.8 pp with 66 harmful skips, but realized harm exceeds the promise in six cells (mean 1.45 vs 0.83 pp), while a 0.5 pp budget realises about 1 pp.** Abstract: at a 1 pp budget the gate skips 42% at -0.8 pp with 66 harmful skips and six cells within 1 pp, but realised harm exceeds the promise in six cells (mean 1.45 vs 0.83 pp), a selection optimism we quantify; a 0.5 pp budget realises about 1 pp.
- **Harm probabilities are calibrated but barely discriminative, with AUC 0.16 to 0.70 (ECE 0.025 after Platt calibration, 0.094 before).** Abstract: harm probabilities are calibrated but barely discriminative (AUC 0.16 to 0.70); Platt calibration gives ECE 0.025 after calibration and 0.094 before.
- **An earlier version reported 73% lossless savings that rested on an oracle fallback and a wrong MuSiQue target, both documented.** Abstract: an earlier version reported 73% "lossless" savings; that figure rested on an oracle fallback and a wrong MuSiQue target, and we document both.
