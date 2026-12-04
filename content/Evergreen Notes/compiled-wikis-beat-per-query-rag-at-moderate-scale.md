---
type: "evergreen"
title: "Compiled wikis pay off when recurring synthesis outweighs ingest cost"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-12-03T06:02:20Z"
inputs: ["notes-on-llm-wiki-pattern-andrej-karpathy", "notes-on-retrieval-augmented-generation-wikipedia", "notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai"]
provenance_urls: ["https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://srisatyalokesh.is-a.dev/learn-ai/llm-wiki-vs-rag-when-to-use-each/"]
refutation_status: "untested"
answers_questions: ["At what scale does the compiled wiki pay off — when does per-query RAG with good chunking win again?"]
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Compiled wikis pay off when recurring, cross-document synthesis across a curated base outweighs the ingest-time processing cost. The mechanism is accumulation: RAG defers synthesis to query time, so a question spanning five documents costs a full retrieval-plus-synthesis pass every time, while a wiki pays that cost once at ingest and answers recurring patterns from a pre-built artifact. The Karpathy ingest pattern supplies the counter-evidence in the other direction: ingest touches many pages at once and lint flags contradictions and stale claims that vector search cannot see. The new source note sharpens the crossover into a decision framework rather than a single scale number. RAG wins for large, mostly static, shared corpora (a company documentation library, a research archive, a legal case database), for real-time or frequently updated content where ingest latency and cost are prohibitive, for one-off queries on corpora you do not own (legal discovery, due diligence), and for narrow, well-defined Q&A patterns where pre-synthesis is impractical. LLM Wiki wins for active accumulation over weeks or months, for recurring queries on the same base ('what does my research say about X?'), for cross-document synthesis as a primary use case, for contradiction detection over time, and when the human selects and curates the ingestion. Karpathy's own threshold sits at ~100 sources and hundreds of pages; RAG begins struggling with cross-document synthesis around the 50-document mark, and wikis strain past a few hundred pages without a search layer. So moderate scale is a regime, not a size: the wiki pays off when the same questions recur against a curated base, and RAG wins when the corpus is large, shared, volatile, or queried only once. Hybrids capture both: wiki-first with RAG fallback for newly ingested pages, or progressive compilation that makes sources queryable via RAG immediately and folds them into the wiki over time. If you would benefit from a Wikipedia article someone already wrote about your topic, compile; if you only need to find one fact in a pile of documents, retrieve (see: compiled wikis beat per-query RAG at moderate scale). Start small (5-10 sources) with a schema fitted to the domain, and route new sources into RAG first when ingestion is faster than supervision.

## Where it comes from

- [[notes-on-llm-wiki-pattern-andrej-karpathy|LLM Wiki pattern (Andrej Karpathy)]]
- [[notes-on-retrieval-augmented-generation-wikipedia|Retrieval-augmented generation (Wikipedia)]]
- [[notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|LLM Wiki vs RAG: When Does Each Approach Win? | LearnAI]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[past-the-synthesis-horizon-wikis-need-corpus-stratification-not-a-bigger-index|Past the Synthesis Horizon, wikis need corpus stratification, not a bigger index]]: Note A builds on Note B's moderate-scale verdict by adding a structural ceiling, a new mechanism (chain-of-custody fracture), and a new architecture (corpus stratification / wiki-over-RAG).
- Extended by [[scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]]: A builds on B’s moderate-scale wiki-versus-RAG claim and adds a hard token ceiling, enterprise-scale limits, and a governed-metadata alternative.

## Entities mentioned

- [[Entities/Concept/contradiction-detection|contradiction detection]] (Concept)
- [[Entities/Concept/hybrids|hybrids]] (Concept)
- [[Entities/Concept/llm-wiki|LLM Wiki]] (Concept)
- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Concept/schema|schema]] (Concept)
- [[Entities/Method/karpathy-ingest-pattern|Karpathy ingest pattern]] (Method)
- [[Entities/Method/progressive-compilation|progressive compilation]] (Method)
- [[Entities/Method/vector-search|vector search]] (Method)
- [[Entities/Tool/lint|lint]] (Tool)
- [[Entities/Tool/search-layer|search layer]] (Tool)
- [[Entities/Tool/wikipedia|Wikipedia]] (Tool)
- [[Entities/Person/karpathy|Karpathy]] (Person)
