---
type: "evergreen"
title: "Corpus growth re-gates a fused retriever"
created_at: "2026-12-07T13:05:55Z"
updated_at: "2026-12-07T13:05:55Z"
inputs: ["notes-on-measuring-retrieval-quality-without-vanity-metrics", "retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling"]
provenance_urls: ["https://berktugberke.com/blogs/measuring-retrieval-quality-without-vanity-metrics", "https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/", "https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["How should a fused hybrid retriever be re-validated when the wiki ceiling shifts as corpus size grows?"]
---

# Corpus growth re-gates a fused retriever

Agent synthesis

Corpus growth invalidates a fused retriever's abstention thresholds and its slice-level recall gates. The mechanism is a shift in the score distribution plus a move in the reference set of must-find documents: a threshold tuned at 500 documents may over-retrieve at 50,000, and an average recall number hides catastrophic regression in one high-risk slice while FAQ trivia improves. According to [[notes-on-measuring-retrieval-quality-without-vanity-metrics|the retrieval-measurement source]], systems that abstained correctly on a small index may over-retrieve after bulk imports, and recall, citation precision, and abstention accuracy should gate merges against a frozen baseline, slice-reported by tenant, language, content type, and risk tier, rather than reported as one mean-similarity hero chart. That pairs with [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|the wiki-ceiling note]]: the crossover where the wiki yields to per-query retrieval is a property of the fused stack, not of any token count, so the ceiling only stays trustworthy if the fused retriever is re-validated every time the corpus moves. Re-run the labeled slice set after bulk imports and after chunking or embedding changes, confirm the abstention threshold still holds on the new index, and re-publish the slice dashboards. Do not trust a single aggregate score to carry the release.

## Where it comes from

- [[notes-on-measuring-retrieval-quality-without-vanity-metrics|Measuring Retrieval Quality Without Vanity Metrics]]

## What this builds on

- [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]]
