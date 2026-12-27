---
type: "source-note"
title: "Notes on: Documentation Freshness Signals for AI Retrieval Systems"
raw: "documentation-freshness-signals-for-ai-retrieval-systems"
url: "https://docsascode.co/posts/documentation-freshness-signals-for-ai-retrieval-systems"
created_at: "2026-12-27T16:03:12Z"
updated_at: "2026-12-27T16:03:12Z"
---

# Notes on: Documentation Freshness Signals for AI Retrieval Systems

- Source: [[documentation-freshness-signals-for-ai-retrieval-systems]]
- Link: <https://docsascode.co/posts/documentation-freshness-signals-for-ai-retrieval-systems>

## What it says

Freshness is a retrieval property that embeddings cannot see, so it has to be injected as an explicit scoring input rather than hoped for. The author separates freshness into recency, factual currency, corroboration recency, and structural markers, and places each at a different pipeline point. Decay runs steeply (about half of cited content is under 13 weeks old, and Perplexity visibility drops within 2-3 days), technical documentation relocates rather than vanishes, benchmarks such as CRAG show accuracy collapse on volatile facts, and streaming pipelines with CDC plus exponential, linear, or step decay functions turn freshness into a ranking bias instead of a hard filter.

## Claims drawn from this source

- **Cosine similarity barely distinguishes a contradicted fact from a paraphrased duplicate.** A study on this failure mode (arXiv:2606.26511) measured AUROC of 0.59 in distinguishing a contradicted fact from a duplicated one, and found contradicted facts on average more similar in embedding space to the original than paraphrased duplicates.
- **Freshness is four separate signals, each injected at a different pipeline point.** Recency and structural markers are captured at ingestion, corroboration recency at query/scoring time, and factual currency in post-retrieval validation. Collapsing them into one freshness score tends to produce a number that is technically real but practically useless.
- **AI citation freshness decays on a cliff, not a gentle slope.** Roughly half of content cited by AI systems is less than 13 weeks old; content under 30 days earns several times more AI citations; Gander models the decay as about a one-year half-life; Perplexity starts dropping visibility just 2-3 days after publication.
- **Technical documentation relocates instead of vanishing.** A study (Still Fresh?) comparing ten GitHub repositories in October 2024 and October 2025 found LangChain's documentation shrank 67% while Chroma's grew several times over, with facts migrating to other repositories, so a system locked to one doc site can miss answers that exist elsewhere.
- **Benchmarks show temporal volatility as a sharp driver of accuracy drops.** In CRAG (4,409 question-answer pairs), the most advanced models answer no better than 34% on their own, simple RAG lifts to 44%, and even the best industry RAG systems reach only 63% without hallucinating; FreshStack found retrieval out of the box underperforms an oracle baseline on all five topics.
- **Freshness should be a ranking bias, not a hard filter.** Azure AI Search's freshness-aware preview describes freshness as a boostingDuration window (ISO 8601, e.g. P90D) that nudges scoring toward recency without amputating older documents; only genuinely changed documents should trigger re-embedding, via cryptographic hashing or semantic change detection.
- **Exponential, linear, and step decay fit different content velocities.** Exponential decay halves credit every N days for news and high-velocity content, linear decay degrades at a constant rate across a window for quarterly guides, and step decay gives full credit inside a validity window then drops hard.
- **Streaming RAG with CDC keeps embeddings current and cost scales with change rate.** Change Data Capture routes creation/update events into a stream processor within milliseconds (RisingWave connects to a PostgreSQL write-ahead log with one CREATE SOURCE); LiveVectorLake (arXiv:2601.05270) reports 10-15% reprocessing versus 100% full re-index, 65 ms median query latency, and 100% accuracy on change detection, and version-aware retrieval hits 90% versus a 58% baseline but requires manual version tagging.
