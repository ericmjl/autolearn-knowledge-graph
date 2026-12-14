---
type: "source-note"
title: "Notes on: Secure Retrieval-Augmented Generation against Poisoning Attacks"
raw: "secure-retrieval-augmented-generation-against-poisoning-attacks"
url: "https://arxiv.org/html/2510.25025"
created_at: "2026-12-14T01:03:20Z"
updated_at: "2026-12-14T01:03:20Z"
---

# Notes on: Secure Retrieval-Augmented Generation against Poisoning Attacks

- Source: [[secure-retrieval-augmented-generation-against-poisoning-attacks]]
- Link: <https://arxiv.org/html/2510.25025>

## What it says

The paper introduces RAGuard, a detection framework for poisoned texts in retrieval-augmented generation. RAGuard retrieves more texts than the standard top-k and then filters the expanded set with chunk-wise perplexity tests and a text-similarity test, so poisoned texts are caught by linguistic anomalies rather than by matching a known attack signature.

## Claims drawn from this source

- **RAGuard expands retrieval from top-k to top-N (N=3k) to dilute poisoned texts among benign ones.** Expanding the retrieval scope increases the proportion of legitimate, benign texts, reducing the probability that poisoned texts dominate the retrieved set.
- **Chunk-wise perplexity filtering catches linguistic anomalies in poisoned texts.** Each text is split into two chunks and scored by Perplexity Difference (PD, the gap between chunks) and Perplexity Maximum (PM, the higher of the two). Thresholds come from empirical percentiles of 1000 sampled texts (alpha=2.5%), not parametric assumptions.
- **Text similarity filtering catches texts crafted to resemble the query.** Attackers embed query-mirroring phrases (e.g. HotFlip-style) to maximize retrieval, so RAGuard flags texts with unusually high similarity to the query under a one-tailed empirical percentile test.
- **RAGuard holds up against adaptive attacks designed to evade it.** Two strong adaptive attacks, GPT-4 paraphrasing of poisoned texts and manual rewriting by annotators, do not defeat RAGuard, which remains highly effective.
- **Detection-based defenses beat prevention-based defenses on detection but not everywhere.** Prevention-based methods like query paraphrasing, duplicate-text filtering, and RobustRAG never identify poisoned texts, so their output accuracy stays low. Detection methods such as PPL and PPL window miss most poisoned texts, while TrustRAG introduces a high false positive rate. RAGuard outperforms both with roughly 30% higher detection accuracy than PPL and about 20% higher than PPL window.
- **RAGuard degrades when poisoned texts overwhelm the clean pool.** Output accuracy declines once the attacker injects more than 7 poisoned texts per query, because most queries contain no more than 5 relevant clean texts.
