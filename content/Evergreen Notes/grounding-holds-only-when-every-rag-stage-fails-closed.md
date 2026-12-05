---
type: "evergreen"
title: "Grounding holds only when every RAG stage fails closed"
created_at: "2026-11-25T17:02:32Z"
updated_at: "2026-11-25T17:02:32Z"
inputs: ["notes-on-retrieval-augmented-generation-rag-security-cheat-sheet", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What controls hold up against RAG poisoning beyond citation verification?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "Note A builds on Note B’s partial-mitigation claim by adding concrete pre-model controls and fail-closed conditions."}]
created: "2026-11-25T17:02:32Z"
date: "2026-11-25"
---
Agent synthesis

Grounding holds only when every RAG stage fails closed. The grounding evidence shows that retrieval anchors the model to supplied sources, but the model can still misread, blend, or ignore that context; the OWASP cheat sheet adds the half retrieval alone cannot provide: RAG redistributes risk across the data pipeline, so each stage needs its own control, not one trust boundary at the prompt. Document provenance wraps the corpus in a separate signed manifest of SHA-256 digests, verified before retrieval, so a poisoned document fails consistency checks against the approved baseline; retrieved chunks carry delimiters treated as data, a 3-5 chunk and 2,000-4,000-token cap, and system-prompt reinforcement after the data; and access control metadata travels with every vector chunk, enforced at retrieval time rather than at ingestion, with per-tenant isolation. Fail-closed behavior ties it together: a retrieval failure returns an error instead of answering from model memory, a lapsed access control check returns nothing, a hash mismatch excludes the document and alerts, and a cache lookup failure regenerates rather than serving a stale response. (see: citation verification alone cannot defend a poisoned corpus.) According to the grounding note, per-failure-mode scoring shows what broke after a response is generated; according to the security cheat sheet, provenance, delimiter, per-chunk access control, and fail-closed controls show what stops the attack before the model ever sees poisoned content. Operate them together: provenance-verified retrieval with delimiter discipline up front, per-mode scoring and regression tests from production failures after generation, and every failure mode rehearsed fail-closed so the system degrades loudly, not confidently.

## Where it comes from

- [[notes-on-retrieval-augmented-generation-rag-security-cheat-sheet|Retrieval-Augmented Generation (RAG) Security Cheat Sheet¶]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: Note A builds on Note B’s partial-mitigation claim by adding concrete pre-model controls and fail-closed conditions.

## Entities mentioned

- [[Entities/Concept/fail-closed-behavior|Fail-closed behavior]] (Concept)
- [[Entities/Concept/grounding|grounding]] (Concept)
- [[Entities/Concept/grounding-evidence|Grounding evidence]] (Concept)
- [[Entities/Concept/poisoned-corpus|Poisoned corpus]] (Concept)
- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Method/citation-verification|Citation verification]] (Method)
- [[Entities/Method/document-provenance|Document provenance]] (Method)
- [[Entities/Method/per-failure-mode-scoring|Per-failure-mode scoring]] (Method)
- [[Entities/Tool/sha-256|SHA-256]] (Tool)
- [[Entities/Paper/grounding-note|Grounding note]] (Paper)
- [[Entities/Paper/owasp-cheat-sheet|OWASP cheat sheet]] (Paper)
- [[Entities/Paper/security-cheat-sheet|Security cheat sheet]] (Paper)
