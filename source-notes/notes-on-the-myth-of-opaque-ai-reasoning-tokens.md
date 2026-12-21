---
type: "source-note"
title: "Notes on: The Myth of Opaque AI Reasoning Tokens"
raw: "the-myth-of-opaque-ai-reasoning-tokens"
url: "https://mortezaa.com/the-myth-of-opaque-ai-reasoning-tokens/"
created_at: "2026-12-21T18:04:03Z"
updated_at: "2026-12-21T18:04:03Z"
---

# Notes on: The Myth of Opaque AI Reasoning Tokens

- Source: [[the-myth-of-opaque-ai-reasoning-tokens]]
- Link: <https://mortezaa.com/the-myth-of-opaque-ai-reasoning-tokens/>

## What it says

The author argues that encrypted reasoning tokens are not secure, server-bound secrets. Tokens are encrypted with keys shared across a whole model family, so a block from a restricted flagship model can be injected into a cheaper model from the same provider and used to extract the hidden chain-of-thought. The piece reports the resulting credential and PII exposure, the safety-filter circumvention, and the covert prompt-injection channel, then gives a three-step application-side defense: scrub opaque payloads before persistence, block serialized completions in git pre-commit hooks, and keep conversation state server-side with tenant-bound tokens.

## Claims drawn from this source

- **Reasoning tokens are not bound to a session, user, or API key.** Encrypted reasoning tokens are encrypted with keys shared across an entire model family, not bound to a specific user session, project ID, or API key, and are interchangeable across models within the same provider ecosystem.
- **Cross-model replay extracts hidden chain-of-thought verbatim.** An attacker injects a reasoning block from a tightly restricted flagship model into the prompt context of a cheaper, less safeguarded model from the same vendor. The weaker model holds the cryptographic key and, with a simple extraction prompt, dumps the decrypted chain-of-thought into plaintext output.
- **Leakage in the wild.** Researchers scanned 315,320 reasoning blocks harvested from public GitHub repositories and developer logs, and unpacking them exposed 182 authentication credentials and 367 personally identifiable records users believed were safely redacted.
- **Safety filters leak dangerous intermediate steps.** Even when a flagship model ultimately rejects a prompt, its internal chain-of-thought frequently reasons through dangerous intermediate steps before the final refusal filter triggers, so extracting the hidden block exposes forbidden data.
- **Covert prompt injection passes inspection.** Attackers can craft encrypted payloads containing malicious instructions; because inspection tooling sees only high-entropy base64 ciphertext, standard regex and WAF egress filters pass the payload straight into downstream agent memory.
- **Scrub opaque state before persistence.** The author recommends recursive stripping of sensitive keys (thought_signature, encrypted_reasoning, reasoning_content, thought) from API responses before dispatching to S3, Elasticsearch, or observability platforms.
- **Block serialized completions in git.** A git pre-commit hook greps staged files for thought_signature and encrypted_reasoning and exits non-zero, so unredacted reasoning blocks never reach remote repositories.
- **Bind state server-side and to tenants.** The author recommends keeping multi-turn state server-side in a Redis cache and never passing arbitrary client-supplied reasoning blobs to API gateways, or binding state tokens to authenticated tenant IDs with an HMAC wrapper.
