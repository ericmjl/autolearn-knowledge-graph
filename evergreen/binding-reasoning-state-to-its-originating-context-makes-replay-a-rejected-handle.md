---
type: "evergreen"
title: "Binding reasoning state to its originating context makes replay a rejected handle"
created_at: "2026-12-21T10:08:54Z"
updated_at: "2026-12-21T10:08:54Z"
inputs: ["notes-on-mirror-reflections", "application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path", "context-binding-closes-replay-not-the-evidence-gap"]
provenance_urls: ["https://mirrorsecurity.io/reflections/reasoning-replay/", "https://www.volanea.com/blog/encrypted-reasoning-trace-security", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://www.remio.ai/post/anthropic-openai-and-google-confront-stealing-ai-reasoning-traces-despite-encryp", "https://nsfocusglobal.com/ai-security-incident-case-encrypted-reasoning-blocks-of-proprietary-llms-can-be-stolen-via-cross-model-replay/"]
refutation_status: "untested"
answers_questions: ["What does context binding for encrypted reasoning traces look like in practice, and how do applications implement it across the retrieval paths the providers don't own?"]
---

# Binding reasoning state to its originating context makes replay a rejected handle

Agent synthesis

Binding a reasoning handle to its originating user, session, and exact model turns a replayable artifact into a rejected handle before another model runs, and the work lives in the retention branches around the handle, not only at the inference hop. According to [[notes-on-mirror-reflections|the Mirror source]], a valid opaque reasoning artifact can be replayed in another context without breaking its encryption, and the raw provider state stays inside the protected endpoint, never entering application state, logs, or cross-session payloads. The handle it emits is safe to retain because it carries no reusable raw reasoning state, and a changed binding invalidates the handle before another provider request is made.

In [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|the application-side controls note]], the application-side checklist covers retention, telemetry exclusion, tenant boundaries, and input validation; Mirror adds the refusal side: one request branches into inference, safety review, caches, stateful APIs, grounding, files, vector stores, and external tools, and each of those is a separate retention boundary. ZDR limits logs, storage, and secondary use but does not state that the remote model evaluated ciphertext, so the binding must hold at every retention edge, not only at the inference hop. Providers such as AWS, Azure, OpenAI and Anthropic expose eligibility, configuration, and storage controls around conventional inference; local encryption, ciphertext compute, encrypted egress, and local answer release are the boundary the application adds. The replay control closes the replay path but not the evidence gap (see: [[context-binding-closes-replay-not-the-evidence-gap|context binding closes replay, not the evidence gap]]).

Treat the binding as a per-branch control: fail closed on mismatch at every retention edge, keep the handle opaque, and make the per-branch verification evidence available to someone other than the provider that ships the fix.

## Where it comes from

- [[notes-on-mirror-reflections|Mirror Reflections]]

## What this builds on

- [[application-side-controls-keep-replayable-reasoning-traces-from-escaping-their-data-path|Application-side controls keep replayable reasoning traces from escaping their data path]]
- [[context-binding-closes-replay-not-the-evidence-gap|Context binding closes replay, not the evidence gap]]
