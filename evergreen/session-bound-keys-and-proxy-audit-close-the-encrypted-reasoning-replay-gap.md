---
type: "evergreen"
title: "Session-bound keys and proxy audit close the encrypted reasoning replay gap"
created_at: "2026-12-27T17:12:47Z"
updated_at: "2026-12-27T17:12:47Z"
inputs: ["notes-on-encrypted-reasoning-is-still-agent-state", "application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path"]
provenance_urls: ["https://rye.ai/blog/reasoning-trace-leakage-llm-api-encrypted-blobs/", "https://www.volanea.com/blog/encrypted-reasoning-trace-security", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do providers migrate encrypted reasoning traces to session-bound encryption, and what does re-encryption cost clients?"]
---

# Session-bound keys and proxy audit close the encrypted reasoning replay gap

Agent synthesis

Session-bound keys and proxy-level audit close the encrypted reasoning replay gap. Providers hand opaque signature blobs to clients so stateless calls can resume later, and a block from Claude Opus 4.8 validated against Claude Haiku 4.5, so an opaque artifact was accepted in a context that never produced it. Binding the blob to the account, session, model version, and timestamp in the HMAC input makes a block from session A cryptographically invalid in session B, and per-model-version or per-session keys remove the cross-model extraction path. A policy-aware proxy can then enforce the binding without the provider key: flag requests that carry reasoning fields when extended thinking is off, alert on size anomalies, compare a session's recorded model version against the block's before forwarding, strip thinking and signature fields before any third-party integration, and keep an audit record with reasoning_block_present, size_bytes, model, session_id, and turn.

According to [[notes-on-encrypted-reasoning-is-still-agent-state|the Rye source]], the standard observability stack skips opaque blobs because it assumes plaintext fields are what matter, so secrets the model reasoned about never surface in any field the tooling inspects; according to [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|the application-side controls note]], builders own retention, telemetry exclusion, and tenant boundaries after the provider ships fixes. The proxy adds the boundary layer the application side cannot: a server-side endpoint that may reject mismatched blocks after mitigation, but a proxy that logs the attempt and the structure regardless, since the provider's endpoint is the weaker check.

This is the boundary story for traces, the same shape as the replay-across-sessions story, with the enforcement moved to the edge (see: [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|application-side controls keep replayable reasoning traces from escaping their data path]]). Treat every encrypted reasoning block as replayable state with an expiry schedule and a boundary policy, not as an invisible blob: bind it at the provider, strip it before third parties, log structure without content, and alert on the mismatch rather than trusting the provider's endpoint alone.

## Where it comes from

- [[notes-on-encrypted-reasoning-is-still-agent-state|Encrypted Reasoning Is Still Agent State]]

## What this builds on

- [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|Application-side controls keep replayable reasoning traces from escaping their data path]]
