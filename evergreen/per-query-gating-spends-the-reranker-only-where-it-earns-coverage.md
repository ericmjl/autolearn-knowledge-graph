---
type: "evergreen"
title: "Per-query gating spends the reranker only where it earns coverage"
created_at: "2026-12-11T18:12:40Z"
updated_at: "2026-12-11T18:12:40Z"
inputs: ["notes-on-per-query-gating-of-llm-rerankers-for-multi-hop-retrieval", "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval"]
provenance_urls: ["https://arxiv.org/abs/2609.22880", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does a union-level sufficiency gate in multi-hop retrieval need per-hop validation, or does per-hop autorater accuracy compose to a union-level false-pass rate?"]
---

# Per-query gating spends the reranker only where it earns coverage

Agent synthesis

Per-query gating decides which queries spend an expensive reranker, and the honest output is the per-cell realized cost, not the aggregate promise. LLM rerankers add roughly $0.2-0.3 per 1,000 queries and about a second of tail latency on a graph-augmented dense pipeline such as HippoRAG2, and they improve final-hop top-K coverage on seven of nine (dataset, K) cells across 2WikiMultiHopQA, MuSiQue and HotpotQA, by up to +34.8 pp. According to [[notes-on-per-query-gating-of-llm-rerankers-for-multi-hop-retrieval|the gating source]], a learned gate using only pre-LLM-call features, 27 score and lexical statistics of the two retrieval lists plus a PCA of a small query embedding, skips 51% of reranker calls at an average held-out LastHop@K cost of 1.2 pp, and four cells meet a pre-registered 1 pp rule.

The mechanism is composition. The aggregate hides per-cell loss: harmful skips occur in eight cells, 190 harmful against 136 beneficial, and a budget on expected harm over Platt-calibrated probabilities promises 0.83 pp where six cells realize 1.45 pp, a selection optimism the authors quantify. Calibration is real but thin, with ECE 0.025 after Platt calibration and 0.094 before, and AUC of 0.16 to 0.70, so the gate inherits the weakness of the weakest link: per-cell behavior that does not add up to the aggregate the gate claims. A random gate at the same skip rate loses 2 to 11 pp on the high-lift cells, so the 51% skip is not a uniform trade.

This is the same trap as the union-level gate that [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|the sampled multi-hop note]] builds on top of passage relevance: a single verdict over per-item evidence looks trustworthy right up until the per-cell and per-set losses show up. The union gate certifies whether the retrieved set supports a definitive answer; the reranker gate certifies whether the re-ranking step earns its spend on this query. Neither substitutes for the other.

Answer the design question with the composition rule as the default. Per-hop or per-cell validation does not compose into a union-level false-pass rate unless the promise is re-checked on held-out data; make every choice in the training fold, apply it once to held-out queries, and report realized harm next to the aggregate, cell by cell. Set the threshold from a pre-specified budget on expected harmful skips, not from the training-fold average, and treat a gate that reports only the mean as a statistic, not a control.

## Where it comes from

- [[notes-on-per-query-gating-of-llm-rerankers-for-multi-hop-retrieval|Per-Query Gating of LLM Rerankers for Multi-Hop Retrieval]]

## What this builds on

- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]
