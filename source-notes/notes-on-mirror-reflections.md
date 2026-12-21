---
type: "source-note"
title: "Notes on: Mirror Reflections"
raw: "mirror-reflections"
url: "https://mirrorsecurity.io/reflections/reasoning-replay/"
created_at: "2026-12-21T10:02:33Z"
updated_at: "2026-12-21T10:02:33Z"
---

# Notes on: Mirror Reflections

- Source: [[mirror-reflections]]
- Link: <https://mirrorsecurity.io/reflections/reasoning-replay/>

## What it says

A response to Stealing Reasoning Traces from Proprietary LLM APIs: the paper shows that an opaque reasoning artifact can be replayed in another context without breaking its encryption. Mirror makes that state non-portable by binding it to its original user, session, and model. The raw provider state stays inside the protected endpoint and never enters application state, logs, or cross-session payloads. A changed binding invalidates the handle before another provider request is made. ZDR is valuable but is not a complete boundary, because conventional inference still receives usable plaintext; Mirror adds cryptographic boundaries before selected workloads reach remote infrastructure, with local encryption, ciphertext compute, encrypted egress, and local answer release. The dataflow and matrix views trace one input through product eligibility, agent inference, and every retention branch (safety review, caches, stateful APIs, grounding, files, vector stores, external tools), and the matrix verifies each claim against the same primary-source dataset. Providers such as AWS, Azure, OpenAI and Anthropic expose eligibility, configuration, and storage controls around conventional inference but do not state that the remote model evaluated ciphertext. The resulting handle is safe to retain because it carries no reusable raw reasoning state.

## Claims drawn from this source

- **A valid opaque reasoning artifact can be replayed in another context without breaking its encryption.** The paper shows that a valid opaque reasoning artifact can be replayed in another context without breaking its encryption.
- **Mirror binds the handle to the original user, session, and model.** Mirror makes the state non-portable by binding it to its original user, session, and model; the test copies that handle into another session and asks Mirror to continue.
- **A changed binding invalidates the handle before another provider request.** The handle is safe to retain because it carries no reusable raw reasoning state. A changed binding invalidates the handle before another provider request is made.
- **The raw provider state never leaves the protected endpoint.** The raw reasoning block remains inside the protected endpoint. It does not enter ordinary application state, logs, or cross-session payloads.
- **ZDR is not a complete boundary for conventional inference.** Zero Data Retention limits logs, storage, and secondary use after processing. It is not a complete security boundary because conventional inference still receives usable plaintext.
- **Mirror adds cryptographic boundaries before remote inference.** Mirror does not replace provider ZDR. It adds cryptographic boundaries before selected workloads reach remote infrastructure, then keeps residual-data controls as defense in depth: local encryption, ciphertext compute on supported models, encrypted egress, and local answer release.
- **Retention branches each create a separate boundary.** The flow map shows uncovered runtime, state, safety, and tool boundaries. Safety review, caches, stateful APIs, grounding, files, vector stores, and external tools can each create a separate retention boundary.
- **Providers govern storage and access, not ciphertext compute.** AWS can deny incompatible models through IAM. Azure exposes its content-logging state. OpenAI and Anthropic expose organization-level eligibility and configuration. They govern training, storage, access, and deletion around conventional inference. They do not state that the remote model evaluated ciphertext.
- **Reasoning blocks can carry sensitive values invisible in the final answer.** Reasoning blocks in shared logs can contain sensitive values that never appeared in the final answer. Recovered traces can bypass anti-distillation controls and expose proprietary reasoning behavior. Hidden reasoning can retain unsafe information that the visible response correctly withheld. An opaque block can carry instructions that application reviewers and logging systems cannot inspect.
