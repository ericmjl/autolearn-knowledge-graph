---
type: "source-note"
title: "Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision"
raw: "standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision"
url: "https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d"
created_at: "2026-12-03T07:01:26Z"
updated_at: "2026-12-03T07:01:26Z"
created: "2026-12-03T07:01:26Z"
date: "2026-12-03"
---
- Archived full text: [[standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Full archived text, with credits]]
- Link: <https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d>

## What it says

According to the article, standard RAG, which decides how to retrieve at design time, fails on multi-hop questions because a single vector search hands the model topically adjacent but factually useless chunks, while agentic RAG moves the retrieval decision to runtime: a planner decomposes the question, retrieval fans out across heterogeneous backends, memory carries state across turns, and the whole thing loops with a termination condition. A sufficiency gate, a hard ceiling on hops and tokens, and a queryable trace are what make the agentic loop viable in production.

## Claims drawn from this source

- **Standard RAG embeds the whole query and returns one top-k lookup, which fails on multi-hop questions.** The Northeast shipping question needs a policy document, a rate table, a transactional aggregate, and a filtered re-computation; embedding the whole sentence and taking the three nearest chunks returns topically adjacent but factually useless text.
- **Agentic RAG defers the retrieval decision to runtime.** A planner decomposes the question before anything gets embedded (ReAct/chain-of-thought), retrieval fans out across heterogeneous backends in their native language, MCP servers serve as the declarative integration seam, and short- and long-term memory carry state across turns.
- **The sufficiency gate is what keeps the agentic loop's cost viable.** Checking whether the context already in hand is enough before adding another hop (next_gap returning None) lets a single-hop question cost one hop instead of four, instead of paying multi-hop prices on lookup questions that are most of traffic.
- **The loop must be bounded.** MAX_HOPS and TOKEN_BUDGET give a worst case you can name; an unbounded loop against a live SQL tool is a denial-of-service vector pointed at the warehouse.
- **Agentic RAG failures are harder to reproduce and evaluate.** The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request.
- **Structured data is the clearest signal to switch to agentic retrieval.** Embeddings are a lossy representation of a relational schema; if answers require joins, aggregations, or filters, no chunking strategy saves you and the system needs a tool that queries the database directly.

## Entities mentioned

- [[Entities/Concept/agentic-loop|agentic loop]] (Concept)
- [[Entities/Concept/agentic-rag|Agentic RAG]] (Concept)
- [[Entities/Concept/short--and-long-term-memory|short- and long-term memory]] (Concept)
- [[Entities/Concept/sufficiency-gates|Sufficiency gates]] (Concept)
- [[Entities/Method/react-chain-of-thought|ReAct/chain-of-thought]] (Method)
- [[Entities/Method/standard-rag|Standard RAG]] (Method)
- [[Entities/Method/top-k-lookup|top-k lookup]] (Method)
- [[Entities/Method/trace|TRACE]] (Method)
- [[Entities/Tool/mcp-servers|MCP servers]] (Tool)
- [[Entities/Metric/hops-per-query|hops per query]] (Metric)
- [[Entities/Metric/redundant-retrieval-rate|redundant retrieval rate]] (Metric)
- [[Entities/Metric/tool-selection-precision|tool selection precision]] (Metric)
