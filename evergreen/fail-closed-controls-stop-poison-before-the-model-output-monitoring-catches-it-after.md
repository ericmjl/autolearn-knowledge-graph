---
type: "evergreen"
title: "Fail-closed controls stop poison before the model; output monitoring catches it after"
created_at: "2026-12-31T19:03:35Z"
updated_at: "2026-12-31T19:03:35Z"
inputs: ["notes-on-rag-security-in-production-mirror-academy", "grounding-holds-only-when-every-rag-stage-fails-closed"]
provenance_urls: ["https://mirrorsecurity.io/academy/A/vector-db-production", "https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What monitoring does RAG-grounding need to detect poisoned or misleading retrieved sources in production?"]
---

# Fail-closed controls stop poison before the model; output monitoring catches it after

Agent synthesis

Fail-closed controls stop poison before the model; output monitoring catches it after. Build-time RAG controls, like the fail-closed design in [[grounding-holds-only-when-every-rag-stage-fails-closed|the fail-closed grounding note]], protect the ingestion and retrieval stages but cannot catch a vector store that is already poisoned. In [[notes-on-rag-security-in-production-mirror-academy|the production security source]], a poisoned RAG system passes every access control check: the user is authorized, the collection is correct, and the query is valid. Only output monitoring catches this.

Output monitoring watches every retrieval and generation event. In [[notes-on-rag-security-in-production-mirror-academy|the production security source]], the pipeline scans each retrieved chunk for instruction patterns like "ignore (previous|all) instructions" and scores the semantic consistency between the retrieved context and the generated response, flagging a consistency score below the tuned threshold (~0.45). Retrieval audit logging writes an append-only, chain-hashed entry per request: request ID, timestamp, user identity, collection, query vector hash, result document IDs and scores, RBAC policy applied, and a chained hash, so forensics can reconstruct when poisoning started and which queries received the affected documents. Raw query vectors are never logged, only a truncated hash, so they cannot be inverted back to text. Drift detection compares the distribution of retrieval results against a known-good baseline captured at ship time after at least 48 hours of realistic staging traffic: average similarity, topic distribution (Jensen-Shannon divergence), and instruction-pattern rate, alerting when the mean drift exceeds 0.25 over a rolling window.

The two layers complement each other. Pre-model fail-closed controls and provenance verification stop poisoned content at the gate; production output monitoring, audit logging, and drift detection catch what slips through and localize it. Drift detection also feeds the red team: an automated red team pass (DiscoveR) covers the six RAG attack categories and completes in under 10 minutes before any deployment that changes the vector store, embedding model, retrieval config, LLM, or access control rules, and SBOM maintenance keeps the AI bill of materials current with scheduled CVE checks.

Operate the two layers together. Capture the baseline at ship time, tune the consistency threshold on known-good query-response pairs per use case, re-run the red team pass before each deployment, and rehearse the incident response playbook annually. A poisoned store that passes every access control check is still caught: fail-closed gates stop it up front, and output monitoring plus drift detection catch it after.

## Where it comes from

- [[notes-on-rag-security-in-production-mirror-academy|RAG Security in Production | Mirror Academy]]

## What this builds on

- [[grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]]
