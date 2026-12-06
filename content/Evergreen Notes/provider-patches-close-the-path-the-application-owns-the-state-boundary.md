---
type: "evergreen"
title: "Provider patches close the path, the application owns the state boundary"
created_at: "2026-12-04T12:05:31Z"
updated_at: "2026-12-04T12:05:31Z"
inputs: ["notes-on-openai-compaction-smuggling-reasoning-trace-exposure-fix-status-and-agent-security", "vendor-reasoning-trace-fixes-leave-the-weakness-class-open"]
provenance_urls: ["https://aicybr.com/blog/openai-compaction-smuggling-reasoning-trace-disclosure-security", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["What fixes do providers deploy for replayable encrypted reasoning blocks, and how do they interact with client-side redaction?"]
created: "2026-12-04T12:05:31Z"
date: "2026-12-04"
---
Agent synthesis

Provider patches close the demonstrated path, but the application owns the state boundary. OpenAI's August 2026 fix tied reasoning blocks to their originating model, which stopped the cross-model replay in the Stolen Thoughts attack. The reported October 23 fix for compaction smuggling confirmed a class-level vulnerability and closed a demonstrated route, but it addresses server-side extraction, not the semantics of the state transformation. The new source makes the split explicit: the vendor controls encrypted reasoning, compaction internals and output filtering, while the application controls who starts a session, which prior state it loads, which tools it exposes and where results are written. Opaque reasoning and compaction items are session-scoped execution state, not session-local private memory, and they must stay bound to the right user, tenant, session and workflow across resume, import, export, fallback and compaction.

The mechanism is structural. Compaction reads decrypted reasoning and emits new opaque state, so any control living only on the reasoning surface misses the transformation. The August fix blocked reasoning replay but not the in-band read that compaction performs. The reported attack grew a 405-token reasoning item to 612 tokens in the compaction, with false starts and self-corrections intact, which is why echoed traces make far better distillation data than final answers. Server-side fixes ship without patch identifiers, affected-version matrices or configuration switches, so a patch notice is not proof of closure. Teams verify by retesting the weakness class with their own tooling and treating every encrypted compaction item as portable ciphertext (see: encrypted reasoning traces replay as trusted state across sessions).

The earlier source documents the mechanism of the fix-bypass: point fixes on the surface keep losing, and every new feature on the reasoning surface, compaction, session portability, model switching after compaction, is a fresh channel to the same asset. The new source adds the operational side: persisted checkpoints with complete provider response objects, cross-model fallback reuse, session-sharing clones, test fixtures built from real transcripts, observability systems uploading full requests and responses, and support bundles carrying encrypted reasoning fields. Each path needs an owner, a retention period, authorized readers, approved receiving models and a deletion mechanism. Zero Data Retention changes storage, not the boundary: a stateless compaction path still hands back encrypted continuity items, and an application that saves and redistributes opaque state still needs its own user and tenant boundaries.

The synthesis is a two-layer control. The vendor protects model-internal confidentiality; the application classifies opaque state as session-scoped execution state, enforces tenant and session binding before provider calls, fails closed on missing identity or route, redacts opaque fields from exports and logs, and re-runs safe boundary checks after provider changes, SDK upgrades and orchestration edits. Do not grant a compacted context permission to exceed the approved scope of the task. Keep synthetic fixtures separate from production traces, and audit by observable behavior: rejected access, missing sensitive fields and authorization decisions.

## Where it comes from

- [[notes-on-openai-compaction-smuggling-reasoning-trace-exposure-fix-status-and-agent-security|OpenAI Compaction Smuggling: Reasoning-Trace Exposure, Fix Status and Agent Security]]

## What this builds on

- [[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]]

## Entities mentioned

- [[Entities/Concept/compaction-smuggling|compaction-smuggling]] (Concept)
- [[Entities/Concept/decrypted-reasoning|decrypted reasoning]] (Concept)
- [[Entities/Concept/opaque-state|opaque state]] (Concept)
- [[Entities/Concept/session-local-private-memory|session-local private memory]] (Concept)
- [[Entities/Concept/session-scoped-execution-state|session-scoped execution state]] (Concept)
- [[Entities/Concept/stolen-thoughts-attack|Stolen Thoughts attack]] (Concept)
- [[Entities/Concept/two-layer-control|two-layer control]] (Concept)
- [[Entities/Concept/zero-data-retention|Zero Data Retention]] (Concept)
- [[Entities/Method/august-2026-fix|August 2026 fix]] (Method)
- [[Entities/Method/compaction|Compaction]] (Method)
- [[Entities/Method/cross-model-replay|Cross-model replay]] (Method)
- [[Entities/Organization/openai|OpenAI]] (Organization)
