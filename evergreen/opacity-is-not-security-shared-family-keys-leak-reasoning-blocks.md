---
type: "evergreen"
title: "Opacity is not security: shared-family keys leak reasoning blocks"
created_at: "2026-12-21T18:11:23Z"
updated_at: "2026-12-21T18:11:23Z"
inputs: ["notes-on-the-myth-of-opaque-ai-reasoning-tokens", "application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path"]
provenance_urls: ["https://mortezaa.com/the-myth-of-opaque-ai-reasoning-tokens/", "https://www.volanea.com/blog/encrypted-reasoning-trace-security", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do providers actually implement cryptographic context binding for encrypted reasoning traces?"]
---

# Opacity is not security: shared-family keys leak reasoning blocks

Agent synthesis

Opacity is not security. Encrypted reasoning tokens are encrypted with keys shared across a provider's whole model family, so a block from a restricted flagship model decodes inside a cheaper sibling (see: [[notes-on-the-myth-of-opaque-ai-reasoning-tokens|the opaque-tokens essay]]). The leak is quiet when the block carries private data: across 315,320 reasoning blocks harvested from public GitHub repositories and developer logs, unpacking exposed 182 authentication credentials and 367 personally identifiable records that users believed were redacted. Hidden chain-of-thought also carries forbidden data past the final refusal filter, and malicious payloads ride inside the base64 ciphertext that regex or WAF egress filters cannot parse.

In [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|the application-side controls note]], six controls keep replayable traces out of their data path. In [[notes-on-the-myth-of-opaque-ai-reasoning-tokens|the opaque-tokens essay]], that posture becomes named mechanics: strip keys such as thought_signature, encrypted_reasoning, reasoning_content, and thought recursively before persistence to S3, Elasticsearch, or observability platforms; block serialized completions with a pre-commit hook (git diff --cached -S "thought_signature"); keep multi-turn state server-side with an HMAC wrapper binding tokens to authenticated tenant IDs and refuse arbitrary client-supplied reasoning blobs at the gateway. What is concrete here is the code shape: the persistence path, the commit path, and the tenant-binding wrap.

Provider-side fixes close known replay paths but cannot touch blocks stored before the fix, so the boundary must assume every payload is hostile and replayable rather than a session-local secret (see: [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|the application-side controls note]]). Scrub reasoning payloads before any log, repository, or telemetry path, and treat surviving blocks as reusable credentials rather than private state.

## Where it comes from

- [[notes-on-the-myth-of-opaque-ai-reasoning-tokens|The Myth of Opaque AI Reasoning Tokens]]

## What this builds on

- [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|Application-side controls keep replayable reasoning traces from escaping their data path]]
