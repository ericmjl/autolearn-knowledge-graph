---
type: "evergreen"
title: "Vendor reasoning-trace fixes leave the weakness class open"
created_at: "2026-11-23T02:01:43Z"
updated_at: "2026-11-30T14:03:00Z"
inputs: ["notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed", "encrypted-reasoning-traces-replay-as-trusted-state-across-sessions", "notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from"]
provenance_urls: ["https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["What concrete mitigations do providers and clients adopt after replayable encrypted reasoning traces are shown to cross models and sessions?", "What server-side or client-side fixes do providers ship after shared-key reasoning block decryption is demonstrated?"]
links: [{"to": "encrypted-reasoning-traces-replay-as-trusted-state-across-sessions", "rel": "extends", "why": "A builds on B’s replay/trust-gap mechanism and adds the compaction-smuggling channel and operational details."}]
created: "2026-11-23T02:01:43Z"
date: "2026-11-23"
---
Agent synthesis

Vendor fixes for encrypted reasoning traces patch the reported path while the underlying class of weakness survives. OpenAI's August 2026 fix tied reasoning blocks to their originating model, which stopped the cross-model replay of the Stolen Thoughts attack. Compaction smuggling then bypassed exactly that boundary: the compaction step already sees the decrypted reasoning, and an attacker can remove the original task, call /responses/compact with instructions to preserve the reasoning verbatim under a JSON solution key with tabs replacing spaces, and echo the encrypted compaction to a weaker model that outputs it as-is. The August mitigations blocked reasoning replay, not the in-band read that compaction performs, because the compaction call runs on the producing model and inherits the replay fix's blind spot (see: encrypted reasoning traces replay as trusted state across sessions). The new source documents the three API calls in detail: store=False on the producing run, the steered compaction, and the echo to gpt-4.1 and gpt-4o, and tab substitution slipped past the usage-policy classifiers while the encrypted compaction staying portable let the echoes carry the reasoning back. The existing source on the CSO report and the new Xint disclosure line up on the mechanism: every new feature on the reasoning surface, compaction, session portability, model switching after compaction, is a fresh channel to the same asset, and point fixes on the surface keep losing.

The Xint source adds the operational details the earlier report lacked. The attack worked at every reasoning effort, minimal to max, and the compaction item carried the reasoning back with false starts and self-corrections intact, growing from 405 reasoning tokens to 612 in the compaction, which is why echoed traces make far better distillation data than final answers. OpenAI confirmed the issue and deployed an undisclosed fix on October 23, 2026, with a $6,000 bounty for the disclosure. The intake scale is documented in the same source: in early September the NSA, CISA and FBI issued a joint advisory on industrial-scale distillation campaigns, Anthropic reported seven such campaigns by China-based labs several aimed at chain-of-thought transcripts, and on September 30 OpenAI disclosed disrupting a campaign that peaked at about 16,000 requests from over 4,000 accounts in July.

The takeaway from the Xint disclosure: any server-side step that reads decrypted reasoning and takes instructions from the client is a potential decryption oracle, and compaction needs the same protections as the reasoning itself. A vendor's 'fixed' should never be treated as closure. Enterprises should keep regression notification in contracts, retest class-level weakness with their own tooling rather than trusting the patch notice, and treat every encrypted compaction item as portable ciphertext with the same care as the reasoning block.

## Where it comes from

- [[notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|OpenAI’s August fix for theft of reasoning traces was quickly bypassed]]
- [[notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog | Insights from Offensive Security Researchers]]

## What this builds on

- [[encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]]

## How it relates

- Extends [[encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]]: A builds on B’s replay/trust-gap mechanism and adds the compaction-smuggling channel and operational details.

## Referenced by

- Extended by [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]]: Note A builds on Note B’s attack-side observation by adding the per-call boundary-check/class-invariant framing and broader containment model.

## Entities mentioned

- [[Entities/Concept/chain-of-thought-transcripts|chain-of-thought transcripts]] (Concept)
- [[Entities/Concept/compaction-smuggling|compaction-smuggling]] (Concept)
- [[Entities/Concept/decryption-oracle|decryption oracle]] (Concept)
- [[Entities/Concept/reasoning-tokens|reasoning tokens]] (Concept)
- [[Entities/Concept/stolen-thoughts-attack|Stolen Thoughts attack]] (Concept)
- [[Entities/Tool/gpt-4.1|GPT-4.1]] (Tool)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Paper/cso-report|CSO report]] (Paper)
- [[Entities/Paper/xint-disclosure|Xint disclosure]] (Paper)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/openai|OpenAI]] (Organization)
- [[Entities/Organization/xint|Xint]] (Organization)
