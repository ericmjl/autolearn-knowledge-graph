---
type: "source-note"
title: "Notes on: RAG Security in Production | Mirror Academy"
raw: "rag-security-in-production-mirror-academy"
url: "https://mirrorsecurity.io/academy/A/vector-db-production"
created_at: "2026-12-31T19:01:09Z"
updated_at: "2026-12-31T19:01:09Z"
---

# Notes on: RAG Security in Production | Mirror Academy

- Source: [[rag-security-in-production-mirror-academy]]
- Link: <https://mirrorsecurity.io/academy/A/vector-db-production>

## What it says

A production RAG system needs three capabilities beyond build-time design: continuous output monitoring, structured red teaming, and an incident response plan. Output monitoring watches every retrieval and generation event for poisoning, drift, and policy violations; retrieval audit logging records each event tamper-evidently; drift detection compares the distribution of retrieval results against a known-good baseline; DiscoveR automates RAG red teaming; SBOM maintenance keeps the AI bill of materials current against CVEs; and an incident response playbook walks through detection, scoping, isolation, evidence preservation, and recovery.

## Claims drawn from this source

- **Access control cannot catch a poisoned RAG system.** A poisoned RAG system passes every access control check: the user is authorized, the collection is correct, the query is valid. Only output monitoring catches this.
- **Output monitoring scans chunks for instruction patterns and semantic consistency.** The pipeline flags retrieved chunks matching patterns like 'ignore (previous|all) instructions' and scores semantic consistency between retrieved context and the generated response (threshold ~0.45, tuned per system against known-good pairs).
- **Retrieval audit logs must be append-only and chain-hashed.** Each entry carries request ID, timestamp, user identity, collection, query vector hash, result document IDs and scores, RBAC policy applied, and a chained hash. Raw query vectors must never be logged; a truncated hash is used so vectors cannot be inverted to recover text.
- **Drift detection runs against a known-good baseline, not the raw count.** Three metrics are tracked: average similarity score, topic distribution (Jensen-Shannon divergence), and instruction-pattern rate. Alert when the mean drift exceeds 0.25 over a rolling window. Baselines are captured at ship time after a staging environment has run with realistic traffic for at least 48 hours.
- **DiscoveR automates RAG red teaming.** It covers six attack categories (RAG poisoning, indirect prompt injection, namespace boundary, embedding inversion, query poisoning, resource exhaustion) and completes in under 10 minutes. Run it before every deployment that changes vector store content, embedding model, retrieval config, LLM, or access control rules.
- **SBOM maintenance has three ongoing tasks.** Update the SBOM on every component change, check all components against the NVD CVE database weekly, and reconcile the SBOM monthly against what is actually running. A build-time SBOM that is not maintained is a false assurance within weeks.
- **Incident response has five phases.** Detection, scoping, isolation, evidence preservation, and recovery. Scoping identifies affected collections and the first appearance of anomalies in audit logs; isolation takes collections offline or read-only without deleting anything; recovery rolls back to the last known-good snapshot and re-runs a DiscoveR assessment before re-enabling the collection.
