---
type: "source-note"
title: "Notes on: Regime-Conditional Retrieval: Theory and a Transferable Router for Two-Hop QA"
raw: "regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa"
url: "https://arxiv.org/html/2604.09019"
created_at: "2026-12-23T16:02:49Z"
updated_at: "2026-12-23T16:02:49Z"
---

# Notes on: Regime-Conditional Retrieval: Theory and a Transferable Router for Two-Hop QA

- Source: [[regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa]]
- Link: <https://arxiv.org/html/2604.09019>

## What it says

Regime-conditional retrieval theory shows that two-hop QA queries split into two regimes determined by a binary surface-text predicate: Q-dominant queries (where the hop-2 target entity is named in the question) benefit from question-only retrieval, while B-dominant queries (where the bridge passage names the hop-2 entity) benefit from fusing a relation-bearing sentence sentence into the retrieval score. RegimeRouter is a five-feature, CPU-only binary router trained on 2WikiMultiHopQA that routes between these strategies with no oracle labels and no LLM at query time, achieving +5.6 pp R@5 in-domain, +5.3 pp zero-shot on MuSiQue, and +1.1 pp (non-significant) on HotpotQA, a near-ceiling Q-dominant dataset. A fixed conservative alpha=0.25 deployment rule, rather than a P-weighted adaptive value, is what keeps the router robust zero-shot.

## Claims drawn from this source

- **Two-hop QA splits into Q-dominant and B-dominant regimes.** Whether the hop-2 target entity is explicitly named in the question (Q-dominant, P1=True) or only in the bridge passage (B-dominant, P1=False, P2=True) determines which retrieval strategy wins; AUC flips sign precisely at the P1 boundary (p<0.001 across three datasets and three encoders).
- **Per-query AUC is a monotone function of the cosine separation margin.** Theorem 1 shows per-query AUC follows the standard normal CDF of the separation margin between gold and pool scores, with R^2 at least 0.90 for six of eight type x encoder pairs and 100% inversion accuracy for compositional and bridge_comparison types.
- **The bridge advantage comes from the relation-bearing sentence, not the entity name.** Theorem 3 shows removing the relation-bearing sentence B_rel from the bridge collapses performance by 8.6-14.1 pp (p<0.001), while B_rel alone matches full-bridge retrieval; the entity-name sentence is insufficient, and 56.2% of 2Wiki queries have no oracle relation sentence.
- **RegimeRouter needs no oracle labels or embeddings at query time.** The five-feature logistic-regression router (comparison word, yes/no start, question entity count, novel bridge entities, relation-sentence fraction) is trained on 881 embedding-score labels, with ~$1.2 micro-dollars per query and under 1 ms classifier inference.
- **A fixed conservative alpha is more robust than an adaptive rule.** in-domain alpha=0.5 improves 2Wiki to +6.6 pp, but the same P-weighted adaptive rule degrades zero-shot MuSiQue to +2.6 pp (ns) and HotpotQA to -0.2 pp; the frozen alpha=0.25 is the single deployment rule across all three datasets.
- **Routing accuracy, not sentence extraction, is the bottleneck.** The oracle router (+11.7 pp headroom) is reached via +4.6 pp from routing accuracy, while oracle B_rel extraction only adds +0.2 pp; the structural coverage limit (56.2% of queries lack an oracle relation sentence) bounds extraction-based approaches.
- **Aggregate statistics reverse the per-regime law.** Comparison queries dominate aggregate retrieval metrics (+0.650 delta), masking the B-dominant regime where the bridge outperforms the question; type- or predicate-stratified analysis is required.
