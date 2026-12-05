---
title: "RAG Knowledge Base Freshness: The Staleness Problem Teams Solve Last - TianPan.co"
type: "raw-source"
url: "https://tianpan.co/blog/2026/04/20/rag-knowledge-base-freshness-index-rot"
author: "Tian Pan"
publication: "Tianpan_Co"
published: "2026-04-20"
archived: "2026-12-05T11:02:23Z"
created: "2026-12-05T11:02:23Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Tian Pan  
> **Title:** RAG Knowledge Base Freshness: The Staleness Problem Teams Solve Last - TianPan.co  
> **Published in:** Tianpan_Co  
> **Date:** 2026-04-20  
> **Original:** <https://tianpan.co/blog/2026/04/20/rag-knowledge-base-freshness-index-rot>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-rag-knowledge-base-freshness-the-staleness-problem-teams-solve-last-tianpan-co|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: How does coverage drift measurement work in practice, and what thresholds make it a leading indicator of corpus decay?

## Archived text

Most RAG teams spend months tuning chunk sizes, experimenting with embedding models, and debating hybrid search configurations. Then they ship to production, declare success, and move on. Six months later, users start complaining that the system gives wrong answers — and the team discovers that the index they so carefully built has quietly rotted.

Index freshness is the problem that gets solved last, usually after a customer incident rather than before. Unlike retrieval quality failures that show up immediately in evals, staleness degrades silently: latency stays flat, retrieval appears functional, and standard RAG metrics like context recall and faithfulness score well — right up until the moment your system confidently returns a policy that was updated months ago.

This is the knowledge decay problem. And it's more common than the papers suggest. Studies of enterprise RAG deployments find that 60% of projects that fail after a successful proof of concept fail not because of retrieval quality, but because they cannot maintain data freshness at scale.

Why Freshness Is Harder Than Chunking

When you misconfigure chunking — wrong size, no semantic boundary detection, too much overlap — you get immediate feedback. Retrieval quality suffers visibly. You tune it, you fix it, you ship.

Staleness doesn't work that way. Consider what happens to a typical knowledge base over time:

- A policy document is updated, but the old version remains indexed. Queries about that policy return confident, semantically relevant results — they're just wrong.
- A product pricing page changes. The RAG system continues serving last quarter's prices.
- A deprecated API endpoint is removed from the docs. The system keeps recommending it.

In each case, the embedding for the stale document is still semantically meaningful. It still matches relevant queries. Vector search has no mechanism to prefer a newer document over an older one unless freshness signals are explicitly injected. Standard RAG evaluation suites — which measure faithfulness and relevance against a fixed ground truth — have no temporal component. A system can score 95% on all standard metrics while returning information superseded for weeks.

The deeper problem is that staleness compounds. A single stale document is a bug. A corpus where 20% of documents are past their useful lifespan is an architectural failure. And most teams don't measure this until users tell them something is wrong.

Change Detection Strategies

Before you can refresh stale documents, you need to know they've changed. The right detection strategy depends on where your source data lives.

Timestamp-based polling is the simplest approach. Record the last_modified timestamp for each indexed document; periodically query for documents modified since the last index run. This works well for file systems and databases where modification timestamps are reliable. The failure mode is deletion: deleted rows can't be queried, so hard deletes silently leave orphaned vectors in your index.

Transaction log mining is the production-grade approach for database-backed knowledge bases. Tools like Debezium and Striim watch the database transaction log rather than polling records. Every insert, update, and delete generates a change event. This approach adds no write performance overhead (unlike trigger-based CDC) and catches deletions that timestamp polling misses. The event stream can feed directly into your ingestion pipeline, enabling near-real-time index updates.

Webhook and event-driven integration works for third-party sources. Notion, Google Drive, Confluence, and most enterprise content platforms can emit change events. Build an event consumer that maps source document updates to re-indexing jobs. The main operational challenge is reliability: event queues can lag, and you need dead-letter handling for failed updates.

Crawl-based refresh is the fallback for web sources without event APIs. Crawl the full source site or sitemap on a schedule, compare content hashes against indexed versions, and re-process only changed documents. Hash comparison — not timestamp comparison — is the right signal here, since web crawlers can't reliably trust HTTP Last-Modified headers.

Incremental Re-indexing vs. Full Rebuilds

The natural instinct when something is wrong with your index is to rebuild it from scratch. Full rebuilds give you a clean slate, but they're operationally expensive and often unnecessary.

Incremental re-indexing processes only documents that have changed: detect the change, extract modified chunks, re-embed only those chunks, update the corresponding vectors in the store, and invalidate any caches that touched that document. For a typical document update that modifies 5-20 chunks, this completes in seconds. For a corpus of a million documents, this is the only viable approach — full rebuilds would run for hours and block your team's ability to ship corpus updates.

When full rebuilds are actually required:

- You're upgrading the embedding model. Old vectors and new vectors live in geometrically incompatible spaces. Mixing them produces unreliable nearest-neighbor results.
- You've changed your chunking configuration. Different chunk boundaries produce different semantic representations; mixing generations causes silent retrieval degradation.
- You're seeing widespread embedding drift — a condition where the vector space has gradually distorted due to accumulated partial re-indexing from different pipeline versions.

The operational rule: treat full rebuilds like schema migrations. They're rare, planned, and require a cutover strategy (dual-index serving, gradual traffic shift, or maintenance window depending on your SLA tolerance). Everything else should be incremental.

LangChain's Record Manager and LlamaIndex's ingestion pipeline both implement hash-based change detection to enable incremental updates automatically. The hash is computed over document content and metadata; if it matches the stored hash, the document is skipped. If not, it's re-processed and the old vectors are replaced.

Document Lifecycle: Additions, Updates, and Deletions

Most ingestion pipelines are built for additions. Updates and deletions are afterthoughts, and that's where freshness failures concentrate.

Additions are straightforward: chunk, embed, write to the vector store. The only mistake is doing it synchronously in the user request path, which adds latency. Background ingestion with a queue is the right pattern.

For members

The rest is for members.

Members get the rest — the frameworks, decisions, and reasoning behind every idea I publish in public.

- Complete essays, including the parts I keep off the public archive
- Working frameworks with the trade-offs spelled out
- Early access to new pieces before they go public

Cancel anytime · One subscription, every essay
