---
type: "source-note"
title: "Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses"
raw: "what-is-rag-poisoning-attacks-risks-2026-defenses"
url: "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/"
created_at: "2026-12-02T19:01:20Z"
updated_at: "2026-12-02T19:01:20Z"
created: "2026-12-02T19:01:20Z"
date: "2026-12-02"
---
- Archived full text: [[what-is-rag-poisoning-attacks-risks-2026-defenses|Full archived text, with credits]]
- Link: <https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/>

## What it says

AIThinkerLab explains that RAG poisoning is an integrity attack on the retrieval corpus, not the model: an adversary plants semantically optimized documents that rank above the legitimate ones, so the clean LLM returns attacker-chosen answers, often with a citation. It separates RAG poisoning from training-data poisoning (baked into weights) and from prompt injection (hijacks instructions rather than facts), notes the attack chain and attack surfaces (internal wikis, public web, agent memory, MCP tools), and points to defenses in the data pipeline (authentication, validation, provenance, detection filters) instead of model tweaks.

## Claims drawn from this source

- **RAG poisoning targets the knowledge base, not the model weights.** The model itself stays clean; the corruption lives in the documents it trusts. Swap out the poisoned documents and the system behaves again.
- **A single poisoned document can flip a targeted answer.** The 2025 CorruptRAG research showed one injected text per query can achieve high success rates, dismantling the earlier assumption that an attacker needed to outnumber the clean documents.
- **Retrievers rank by semantic similarity, not trustworthiness.** The retriever pulls the most relevant chunks for a query; a well-crafted poison is denser in query-matching terms than the legitimate document and can outrank it, so the model presents the lie as grounded truth.
- **RAG poisoning is distinct from prompt injection and training poisoning.** Training poisoning corrupts the model before ship; prompt injection hijacks instructions while RAG poisoning corrupts facts. A factually poisoned document with no instructions is invisible to instruction-stripping guardrails.
- **Defenses live in the data pipeline.** Source authentication, ingestion validation, access control, provenance, and detection filters like RAGuard stop far more real attacks than any model tweak; OWASP tracks LLM04 (Data and Model Poisoning) and LLM08 (Vector and Embedding Weaknesses) specifically because RAG architectures introduced new attack surfaces.
- **Trigger-based and agent-memory poisoning extend the attack across time.** Trigger-based DoS behaves normally until a predefined trigger fires; agent-memory poisoning (AgentPoison, MINJA) plants corruption that persists between sessions across agent memory stores.

## Entities mentioned

- [[Entities/Concept/agent-memory-poisoning|agent-memory poisoning]] (Concept)
- [[Entities/Concept/llm04|LLM04]] (Concept)
- [[Entities/Concept/llm08|LLM08]] (Concept)
- [[Entities/Concept/rag-poisoning|RAG poisoning]] (Concept)
- [[Entities/Concept/training-poisoning|training poisoning]] (Concept)
- [[Entities/Method/agentpoison|AgentPoison]] (Method)
- [[Entities/Method/minja|MINJA]] (Method)
- [[Entities/Method/prompt-injection|prompt-injection]] (Method)
- [[Entities/Tool/mcp-tools|MCP tools]] (Tool)
- [[Entities/Tool/raguard|RAGuard]] (Tool)
- [[Entities/Paper/corruptrag|CorruptRAG]] (Paper)
- [[Entities/Organization/owasp|OWASP]] (Organization)
