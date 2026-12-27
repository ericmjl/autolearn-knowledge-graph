---
type: "evergreen"
title: "Exponential, linear, and step decay each fit a different content velocity"
created_at: "2026-12-27T16:13:26Z"
updated_at: "2026-12-27T16:13:26Z"
inputs: ["notes-on-documentation-freshness-signals-for-ai-retrieval-systems", "freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests"]
provenance_urls: ["https://docsascode.co/posts/documentation-freshness-signals-for-ai-retrieval-systems", "https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality", "https://atlan.com/know/llm-knowledge-base-freshness-scoring/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"]
refutation_status: "untested"
answers_questions: ["How do teams set decay half-lives and TTL thresholds per content type in a freshness-decay retrieval pipeline?"]
---

# Exponential, linear, and step decay each fit a different content velocity

Agent synthesis

Freshness is a scored retrieval signal, not a calendar label, and the decay shape must track how fast the content goes stale. Embedding geometry scores a contradicted fact nearly as similar to the original as a paraphrase (AUROC 0.59, arXiv:2606.26511), so the fix lives in ingestion and scoring, not in the embedding model. In [[notes-on-documentation-freshness-signals-for-ai-retrieval-systems|the freshness-signals source]], recency, factual currency, corroboration recency, and structural markers are separate signals injected at separate points: recency and structural markers at ingestion, corroboration at query time, factual currency in post-retrieval validation.

The three decay shapes fit three velocity regimes. Exponential decay halves the freshness credit every N days and fits news and any high-velocity content, where even a short lag is expensive. Linear decay degrades the score at a constant rate across a fixed boosting window and fits a moderate, predictable update cycle such as a quarterly product guide. Step decay holds full credit inside an explicit validity window, then drops hard, and fits releases that are fully authoritative until the next one supersedes them. The window is configured the way Azure AI Search's freshness-aware preview does it, with a boostingDuration parameter in ISO 8601 format (P90D means a 90-day window), and cryptographic hashing or semantic change detection gates re-embedding so only genuinely changed documents reprocess. Freshness biases ranking; it never overrides relevance. An old but strong document still surfaces.

[[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|The freshness pipeline]] pairs this score with ingestion-time TTLs per content type, deletion pipelines, and a freshness regression slice gating the merge. Half of AI-cited content is under 13 weeks old; content under 30 days earns several times more citations than older pages; Perplexity drops visibility in 2-3 days; LangChain's documentation shrank 67% in a year as facts relocated to other repositories, so a scope problem travels below any timestamp problem. In CRAG's 4,409-question suite, the strongest models answer no better than 34% on their own, simple RAG lifts that to 44%, and the best industry RAG systems reach only 63%, with temporal volatility one of the sharpest drivers of accuracy drops.

Set the decay shape from the content's actual velocity, inject freshness as a ranking bias alongside relevance, re-embed only on real change, and keep the TTL and window named per content type. Treat scope, which repositories the system reads, as a separate problem from freshness, and gate the merge on a freshness regression slice that catches decay below the threshold.

## Where it comes from

- [[notes-on-documentation-freshness-signals-for-ai-retrieval-systems|Documentation Freshness Signals for AI Retrieval Systems]]

## What this builds on

- [[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|Freshness requires a pipeline of metadata, decay, and regression tests]]
