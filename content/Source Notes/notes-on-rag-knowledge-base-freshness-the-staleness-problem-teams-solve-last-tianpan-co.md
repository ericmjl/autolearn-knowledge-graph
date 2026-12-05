---
type: "source-note"
title: "Notes on: RAG Knowledge Base Freshness: The Staleness Problem Teams Solve Last - TianPan.co"
raw: "rag-knowledge-base-freshness-the-staleness-problem-teams-solve-last-tianpan-co"
url: "https://tianpan.co/blog/2026/04/20/rag-knowledge-base-freshness-index-rot"
created_at: "2026-12-05T11:03:13Z"
updated_at: "2026-12-05T11:03:13Z"
created: "2026-12-05T11:03:13Z"
date: "2026-12-05"
---
- Archived full text: [[rag-knowledge-base-freshness-the-staleness-problem-teams-solve-last-tianpan-co|Full archived text, with credits]]
- Link: <https://tianpan.co/blog/2026/04/20/rag-knowledge-base-freshness-index-rot>

## What it says

The source argues that RAG freshness is the problem teams solve last, and that standard retrieval metrics miss it entirely. It walks through change detection (timestamp polling, transaction log mining with Debezium or Striim, webhook consumers, hash-based crawl-based refresh), incremental re-indexing versus full rebuilds (full rebuilds only as schema migrations for embedding model upgrades, chunking changes, or widespread drift), document lifecycle handling (tombstoning as the safer default for deletions), and four measurement metrics: embedding lag at the 95th percentile, stale retrieval rate, coverage drift as a time series, and age distribution, plus a weekly benchmark query suite. It ends with a five-phase roadmap from baseline instrumentation through deletion handling, incremental updates, CDC, and weekly benchmark drift monitoring.

## Claims drawn from this source

- **60% of enterprise RAG projects that fail after a successful proof of concept fail on freshness, not retrieval quality.** Studies of enterprise RAG deployments find that 60% of projects that fail after a successful proof of concept fail not because of retrieval quality, but because they cannot maintain data freshness at scale.
- **Standard RAG metrics have no temporal component, so a system can score 95% while returning weeks-old answers.** Standard RAG evaluation suites measure faithfulness and relevance against a fixed ground truth, with no temporal component. A system can score 95% on all standard metrics while returning information superseded for weeks.
- **Coverage drift is the fraction of the total corpus past its staleness threshold, tracked as a time series.** Coverage drift is the percentage of your total corpus that is past its staleness threshold. Track it as a time series. A corpus where coverage drift is increasing week-over-week means the ingestion pipeline is not keeping up with source change velocity.
- **Stale retrieval rate is the earliest warning signal, and it requires per-document-type thresholds.** Stale retrieval rate measures what fraction of queries return at least one document past its acceptable freshness threshold, requiring staleness thresholds per document type (zero tolerance for compliance documents, 24 hours for policies, 30 days for reference material) and age tracking of retrieved documents in query logs. A rising stale retrieval rate is the earliest warning signal.
- **Embedding lag should be tracked at the 95th percentile, not the median.** Embedding lag is the delay between a document's source update timestamp and when its vectors are updated in the index. Batch pipelines bound maximum lag by batch cadence (nightly means 24 hours), and outliers matter, so the 95th percentile is the tracking point.
- **Incremental re-indexing is the default; full rebuilds are schema migrations and are rare.** Incremental re-indexing processes only changed documents (typically 5-20 chunks, completing in seconds). Full rebuilds are required for embedding model upgrades, chunking configuration changes, or widespread embedding drift, and should be treated like schema migrations: rare, planned, with a cutover strategy.
- **Deletions are the highest-impact fix, and tombstoning with deferred cleanup is the safer default.** Hard deletes silently leave orphaned vectors that continue surfacing in retrieval indefinitely. Tombstoning marks the document as deleted in metadata and filters it from retrieval, and supports compliance retention and rollback; actual vector removal is scheduled as a background cleanup job. The cost of a slightly larger index is lower than the risk of losing documents to a failed deletion event.
- **A weekly benchmark query suite catches both staleness and embedding drift before users do.** A weekly suite of 50-100 representative queries and their expected answers, run against the live index, detects answer quality drops that point to either embedding drift or a staleness problem, and the timing of the drop usually points to which.
