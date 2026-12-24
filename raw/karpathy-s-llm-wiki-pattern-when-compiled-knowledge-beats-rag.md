---
type: "raw-source"
title: "Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG"
url: "https://particula.tech/blog/karpathy-llm-wiki-compiled-knowledge-vs-rag"
url_aliases: []
url_sha256: "dff136496af30d98"
fetched_at: "2026-12-24T01:02:32Z"
fetch_status: "ok"
added: "2026-12-24T01:02:32Z"
---

# Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG

- What this is: Web page from First Given, by First Given; Sebastian Mondragon, dated 2026-04-16.
- Topics it supports: [[Retrieval]]
- Why you kept it: How does a compiled wiki handle source updates: does it version, re-verify, or re-compile dependent pages when a source changes?
- Link: <https://particula.tech/blog/karpathy-llm-wiki-compiled-knowledge-vs-rag>

---

On this page
Most internal documentation RAG pipelines fail the same way. Picture a standard RAG over 80 product spec documents that handles simple lookups well, but breaks the moment a product team asks "how does our pricing model interact with the enterprise SLA terms?" The retriever returns chunks about pricing from one document and chunks about SLAs from another, never connects the two, and produces a confident-sounding paragraph that contradicts an exception clause buried in a third document the retrieval step never surfaced.
This is the failure mode that RAG's architecture makes inevitable. Each query is a fresh start. The system has no memory of what it learned from previous queries, no pre-built understanding of how documents relate, and no mechanism to flag contradictions before a user asks the right question. It's a search engine, not a knowledge system.
Then Andrej Karpathy published a GitHub gist in April 2026 that reframed the problem entirely. His "LLM Wiki" pattern, which hit 16 million views and spawned five-plus open-source implementations within two weeks, proposes treating an LLM not as a retrieval engine but as a full-time research librarian. One that reads your sources, builds a structured knowledge base, maintains cross-references, and flags contradictions before anyone asks a question.
The Problem RAG Doesn't Solve
Traditional RAG solves the "how do I get relevant context to the LLM" problem. It does not solve the "how do I build and maintain a coherent understanding of my knowledge base" problem. These are fundamentally different challenges, and conflating them is where most teams go wrong.
Here's what happens in a standard RAG pipeline: you split documents into chunks, embed them, store vectors, and retrieve the top-k most similar chunks per query. Every query re-derives knowledge from raw text fragments. The system never learns that Document A's pricing section contradicts Document B's terms addendum. It never builds a concept of "pricing model" that spans multiple sources. It never notices that three documents reference an API endpoint that was deprecated last quarter.
The symptoms show up in production as retrieval noise, the system returns chunks that are semantically similar to the query but contextually wrong. We've written extensively about why chunking strategies matter and how agentic retrieval loops can help, but both are patches on a fundamentally stateless architecture. The knowledge is never compiled, it's re-interpreted from scratch every time.
Karpathy's insight is that for many knowledge bases, this is backwards. The expensive work, reading, synthesizing, cross-referencing, flagging contradictions, should happen once, before any query arrives. The query should run against a pre-compiled knowledge artifact, not against raw source text.
The Three-Layer Architecture
The LLM Wiki pattern has three layers, and understanding each is critical to implementing it correctly.
Layer 1: Raw Sources
The raw/ folder holds your original documents: articles, PDFs, meeting notes, code, specifications. These are immutable. The LLM reads them but never modifies them. This guarantees that every claim in the wiki traces back to an original source, giving you an audit trail that RAG's chunk-level citations cannot match. The discipline here matters. You curate what goes into raw/, this isn't a dump of every document you own. It's the 50-200 sources that represent your actual knowledge base. Internal wikis, product specs, research papers, regulatory documents, onboarding guides. If a document changes, you add the revised version as a new source rather than editing the old one, and ingest it so the LLM updates the affected wiki pages and records what it superseded.
Layer 2: The Compiled Wiki
The wiki/ folder is where the LLM's work lives. It contains structured markdown files organized by type: Two structural files hold the architecture together: This is the critical difference from RAG. When you add a new source about pricing, the LLM doesn't just embed it, it reads the existing pricing-model.md concept page, identifies what's new, updates the page with the additional information, cross-references against enterprise-sla.md, and flags any contradictions in the log. The knowledge compounds.
- Concept pages like attention-mechanism.md or pricing-model.md that synthesize what your sources say about a specific topic
- Entity pages like anthropic.md or product-v3.md that aggregate information about a specific thing
- Source summaries, one per ingested document, that capture key facts and flag how each source relates to existing wiki pages
- index.md, a catalog of every page, designed to fit in a single context window so the LLM can navigate the entire knowledge base without retrieval
- log.md, an append-only operation log that records every compilation action for transparency and debugging
Layer 3: The Schema
A schema file, CLAUDE.md for Claude Code or AGENTS.md for Codex, defines page structure, naming conventions, templates, and operational workflows. This transforms generic LLM behavior into disciplined knowledge work. Without it, the LLM will write wiki pages however it feels like on a given day. With it, every page follows a consistent structure that makes navigation and querying predictable.
The Compiler Analogy
Karpathy frames this as a compiler for knowledge, and the analogy is precise enough to be actionable.
Traditional RAG is interpreted execution. Every query reads raw source documents (source code), re-parses them (lexing/parsing), and generates an answer (execution) at runtime. It works, but it's slow, inconsistent, and throws away all the work between queries.
The LLM Wiki is compiled execution. Raw sources are compiled into optimized artifacts (wiki pages) ahead of time. Queries run against pre-compiled knowledge: faster, more consistent, and benefiting from cross-source analysis that runtime interpretation cannot perform.
The compilation step is where the real value lives. When the LLM compiles a new source, it doesn't just summarize: it identifies entities, maps relationships to existing concept pages, detects contradictions with prior sources, and updates the index. This is the work that RAG skips entirely and that human knowledge workers do intuitively but slowly.
Three Core Operations
The LLM Wiki runs on three operations that map cleanly to how a research librarian works.
Ingest
When a new source arrives, the LLM reads it against the existing wiki index, creates or updates relevant concept and entity pages, establishes cross-references, writes a source summary, and logs every action. This is the compilation step, expensive upfront but amortized across every future query. A 10-page technical specification takes roughly 2-3 minutes to ingest with Claude Opus and costs about $0.15-0.30. The same document in a RAG pipeline would be embedded in seconds, but every future query that touches it pays retrieval and synthesis costs.
Query
Users don't search embeddings, they ask the LLM to navigate the wiki via the index. The LLM reads index.md, identifies relevant pages, retrieves only those pages, and synthesizes an answer with traceable citations back to specific wiki pages and ultimately to raw sources. Because the index fits in a single context window, there's no retrieval noise. The LLM knows exactly which pages exist and what they cover. This eliminates the top-k relevance lottery that plagues vector search, the LLM chooses pages by semantic understanding, not cosine similarity.
Lint
The lint operation is the maintenance layer. The LLM scans the wiki for contradictions between pages, orphaned pages with no backlinks, stale information that conflicts with newer sources, and missing concepts that sources reference but no wiki page covers. Think of it as eslint for knowledge, a health check that keeps the knowledge base coherent as it grows. This is something RAG systems fundamentally cannot do. A vector database doesn't know that two chunks contradict each other. It doesn't know that an embedding is stale. The LLM Wiki makes knowledge maintenance a first-class operation.
How to Update an LLM Wiki Incrementally Without a Full Rewrite
The pattern is built for incremental updates. The gist never recompiles the wiki: each new source is integrated into the pages that already exist, and the index and log are what make that possible. Here is the update loop, step by step.
1. Ingest one source at a time
Drop the new document into raw/ and ask the LLM to ingest that one source. The LLM reads it, writes a source summary page, then reads index.md to find the existing concept and entity pages the source touches, and edits only those. The gist puts a typical single source at 10 to 15 touched pages, so an update is a handful of targeted edits, not a rebuild. Its author prefers ingesting one source at a time and reviewing the summaries; batch ingestion works too, with less supervision.
2. Never edit raw sources in place
Raw sources are immutable: the LLM reads them and never modifies them. When a document changes, add the new version as its own file (for example pricing-2026-11.md next to pricing-2026-04.md) and ingest it. The LLM then revises the pages that cite the old version and notes in them where the new data contradicts the old claims, so the history stays traceable instead of silently overwritten.
3. Keep the index and log current on every ingest
Every ingest updates index.md (one line per page, with a link and a one-line summary) and appends an entry to log.md. Give log entries a consistent prefix such as ## [2026-11-11] ingest | Pricing addendum, and the log becomes parseable with plain shell tools: The log is also what tells the LLM what changed recently, so the next session can pick up where the last one stopped.
4. Put the update workflow in the schema
Write the ingest procedure into CLAUDE.md or AGENTS.md: which page types to create, how to mark a superseded claim, what the log entry looks like, when to ask before editing. That file is what makes every future update follow the same steps instead of whatever the model decides that day.
5. Run lint after a batch of updates
Incremental edits accumulate drift. Periodically ask the LLM to lint the wiki: contradictions between pages, stale claims that newer sources superseded, orphan pages with no inbound links, concepts mentioned but missing their own page, and missing cross-references. Lint is the step that catches what single-source ingests miss.
6. Version the wiki with git and file good answers back
The wiki is a folder of markdown, so make it a git repository and commit after each ingest. You can review exactly which pages an update changed and revert a bad ingest with one command. The gist also recommends filing useful query answers (a comparison, an analysis) back into the wiki as new pages, so questions compound the knowledge base the same way sources do.
When incremental updates stop being enough
The gist reports the index-first approach working at moderate scale, around 100 sources and hundreds of pages. Past that, add a local search tool over the wiki pages so the LLM can find affected pages without reading the whole index, and keep the same ingest, log and lint loop on top.
When Compiled Knowledge Beats RAG
The LLM Wiki isn't a RAG replacement, it's a different architecture for a different scale and stability profile. Here's the decision framework I use with clients.
Use the LLM Wiki when:
- Your knowledge base is stable. Product docs that change quarterly, research paper collections, regulatory frameworks, internal process guides. If the corpus updates less than weekly, compilation amortizes well.
- You need answer consistency. RAG answers vary with chunking parameters, embedding model versions, and retrieval randomness. Compiled wiki answers are deterministic against the same wiki state.
- Traceability matters. Healthcare, legal, financial services, anywhere you need to trace an answer back to a specific source document. The raw → wiki → answer chain is cleaner than RAG's chunk-level citations.
- Your corpus is under ~400K words. The index must fit in a single context window. At roughly 100 core documents, you're well within this boundary.
- You want zero infrastructure. No vector database, no embedding pipeline, no chunking strategy to tune. Markdown folders and an LLM API key.
Keep RAG when:
For more on where RAG alternatives fit, including Cache-Augmented Generation and GraphRAG, see our comprehensive comparison of RAG alternatives.
- You have 100K+ documents. The LLM Wiki's index doesn't scale past a few hundred pages. RAG scales to millions.
- Data changes hourly. Real-time feeds, live dashboards, news aggregation. Recompilation latency is minutes, not milliseconds.
- You need sub-second latency at scale. Wiki navigation adds 3-8 seconds per query. RAG retrieval is 200-500ms. For customer-facing chatbots with latency SLAs, RAG wins.
- Multiple teams need different access controls. RAG systems can filter retrieval by permission. A shared wiki folder is harder to partition.
The Hybrid Pattern Most Teams Should Build
The real-world answer isn't "LLM Wiki or RAG", it's both. The hybrid pattern uses compiled knowledge for your core, stable information and RAG for volatile or high-volume data.
Here's the architecture I recommend:
The agent router, which is itself a lightweight LLM call, decides per-query whether the answer lives in the compiled wiki or requires RAG retrieval. "What's our refund policy?" routes to the wiki. "What did the customer say in yesterday's support ticket?" routes to RAG. "How does our refund policy apply to this customer's complaint?" hits both.
This mirrors the context engineering principle that the information environment determines the quality of the answer. The wiki provides stable, pre-verified context. RAG provides fresh, dynamic context. The router decides which the query needs.
Implementation: Cost and Latency Comparison
The numbers below come from three reference implementations and our internal testing, to give you realistic benchmarks.
The latency gap is real, wiki navigation is slower per-query than vector retrieval. But the consistency and traceability gains are substantial for knowledge bases where accuracy matters more than speed. And the total cost of ownership is lower because you're not running a vector database, managing embedding model upgrades, or debugging chunking strategies that lose context.
What the Community Built in Two Weeks
The velocity of open-source adoption signals that Karpathy hit a real nerve. Within two weeks of the gist, five-plus implementations emerged:
- CacheZero packages the pattern as a single NPM CLI tool, npx cachezero ingest ./docs and you have a compiled wiki
- McpTube applies the pattern to YouTube video transcripts, using vision models to detect scene changes and describe key frames alongside the transcript
- LLM Wiki v2 extends the architecture with agent memory layers: episodic, semantic, and procedural memory with Ebbinghaus-curve-based decay to handle knowledge staleness
- llmwiki integrates with Claude via MCP, letting Claude Code and other MCP-capable agents query the wiki as a tool
- Karpathy-LLM-Wiki-Stack provides an Obsidian-integrated reference implementation for teams already using Obsidian as their knowledge base
The MCP integration is particularly interesting for teams already using MCP for agent tool access. It means the compiled wiki can serve as a knowledge tool alongside database queries, API calls, and file system access, all through a single protocol.
Getting Started: The 30-Minute Version
If you want to try this pattern before committing to an implementation:
- Pick 10-20 core documents from your knowledge base. Product docs, FAQs, process guides, the sources that answer 80% of internal questions.
- Create three folders: raw/, wiki/, and put a CLAUDE.md schema file at the root defining page structure (concept pages, entity pages, naming conventions).
- Run the ingestion using Claude, GPT-5, or any frontier model with a large context window. Point the model at each raw document and instruct it to create/update wiki pages following your schema.
- Build the index, a single wiki/index.md file listing every page with a one-line description.
- Query by navigation: ask the model to read the index, find relevant pages, and answer your question with citations.
The entire setup takes 30 minutes for a 20-document corpus and costs under $5 in API calls. You'll know within the first five queries whether the pattern fits your use case better than your current RAG pipeline.
The Bigger Picture
The LLM Wiki pattern is part of a broader shift across production AI work: the move from retrieval-centric to knowledge-centric architectures. RAG solved the "LLMs don't know about my data" problem. But it solved it with a search engine, and search engines don't build understanding.
The next generation of knowledge systems, whether they look like Karpathy's wiki, GraphRAG's entity graphs, or agentic RAG's self-correcting loops, all share a common principle: invest compute upfront to build structured knowledge, rather than spending it per-query to re-derive answers from raw text.
For teams with stable, high-value knowledge bases under a few hundred documents, the LLM Wiki pattern is the simplest version of this idea. No vector database. No embedding pipeline. No chunking strategy. Just markdown, an LLM, and the discipline to treat knowledge as something you compile rather than retrieve.
