---
title: "compaction-smuggling"
---

Compaction smuggling is an attack that bypasses reasoning-trace mitigations by encoding prior reasoning into an opaque compaction item that other models reproduce as readable text, leaking raw reasoning traces.

**Type:** Concept  
**Also called:** Compaction smuggling, compaction smuggling  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Source Notes/notes-on-openai-compaction-smuggling-reasoning-trace-exposure-fix-status-and-agent-security|Notes on: OpenAI Compaction Smuggling: Reasoning-Trace Exposure, Fix Status and Agent Security]] — "Xint's October 26, 2026 compaction-smuggling disclosure"
- [[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]] — "Xint published a compaction-smuggling attack"
- [[Source Notes/notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog \| Insights from Offensive Security Researchers]] — "In August 2026, Xint discovered compaction smuggling, a three-call attack that bypasses the mitigations OpenAI deployed in response to the Stolen Thoughts paper"
- [[Evergreen Notes/provider-patches-close-the-path-the-application-owns-the-state-boundary|Provider patches close the path, the application owns the state boundary]] — "The reported October 23 fix for compaction smuggling confirmed a class-level vulnerability"
- [[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]] — "the August fix tied reasoning blocks to their originating model, which stopped cross-model replay, but compaction smuggling bypassed exactly that boundary"
- [[Evergreen Notes/vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]] — "Compaction smuggling then bypassed exactly that boundary"

## Relations

- contrasts with [[Entities/Concept/august-fix|August fix]] — "Xint published a compaction-smuggling attack that bypassed OpenAI's August fix" ([[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]])
- proposed by [[Entities/Organization/xint|Xint]] — "Xint published a compaction-smuggling attack" ([[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]])
- proposed by [[Entities/Organization/xint|Xint]] — "In August 2026, Xint discovered compaction smuggling, a three-call attack" ([[Source Notes/notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog \| Insights from Offensive Security Researchers]])
- contrasts with [[Entities/Concept/august-fix|August fix]] — "the August fix tied reasoning blocks to their originating model, which stopped cross-model replay, but compaction smuggling bypassed exactly that boundary" ([[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]])
- contrasts with [[Entities/Organization/openai|OpenAI]] — "OpenAI's August 2026 fix tied reasoning blocks to their originating model, which stopped the cross-model replay of the Stolen Thoughts attack. Compaction smuggling then bypassed exactly that boundary" ([[Evergreen Notes/vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
