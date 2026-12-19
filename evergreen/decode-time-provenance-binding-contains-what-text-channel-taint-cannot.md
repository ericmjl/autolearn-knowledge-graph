---
type: "evergreen"
title: "Decode-time provenance binding contains what text-channel taint cannot"
created_at: "2026-12-19T14:11:36Z"
updated_at: "2026-12-19T14:11:36Z"
inputs: ["notes-on-agentic-ai-defense-decode-time-provenance-binding-for-mcp", "taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages"]
provenance_urls: ["https://arxiv.org/html/2610.31974", "https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does a monotonic taint flag still hold when external content bypasses the single ingest entry point through nested tool outputs, memory retrieval, or a summary passed across stage handoffs?"]
---

# Decode-time provenance binding contains what text-channel taint cannot

Agent synthesis

Text-channel taint minted at ingestion cannot see the payload that decodes into instructions later. According to [[notes-on-agentic-ai-defense-decode-time-provenance-binding-for-mcp|the decode-time binding source]], a steganographic instruction hidden in an email-signature logo passes text scanners that see only pixels, and becomes an instruction only when an OCR or extractor runs, laundering into the trusted control flow of a multi-agent MCP pipeline.

Decode-time provenance binding mints an HMAC-signed Untrusted label at the concealment-reversal boundary, and the MCP layer keeps the provenance lineage itself: a binding store and a per-context taint set, never exposed to the agents. At a critical tool the verifier recomputes the lineage from that record and blocks any call whose transitive lineage carries an untrusted decode origin, even when the agent presents a legitimately signed Trusted binding that belongs to an unrelated benign value.

On a real MCP testbed with three carriers and 24 adaptive payloads, the undefended pipeline leaks on 100% of attacks, a keyword scanner and a regex parser on 62.5% each, and the mechanism on 0%. A compromised orchestrator that attaches a genuine Trusted binding from a benign read while omitting the decode origin that drove the call is blocked anyway, because the omitted origin still sits in the context taint the layer recorded. In [[taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|the taint and capability-gate evergreen]], a stage that reads untrusted content cannot quietly launder its summary into the credential stage, and the flag plus gate re-verify that handoff; the decode-time binding closes the channel the flag cannot see, and it is the only layer in the pair that survives a compromised relay carrying a forged label.

The two controls are complementary: staging shrinks what each stage must hold, a monotonic flag re-checks what crosses the boundary, and decode-time binding contains what bypasses the ingest. What neither layer covers is the same: influence that leaves the mediated path entirely, an agent paraphrasing decoded text into free output on a side channel, which is outside the guarantee by construction. Register every concealment-reversing tool in the decode set at tool-registration time, keep the set a small audited allow-list, maintain the context taint set inside the layer, and treat a decode-time label as containment rather than detection.

## Where it comes from

- [[notes-on-agentic-ai-defense-decode-time-provenance-binding-for-mcp|Agentic AI Defense: Decode-Time Provenance Binding for MCP]]

## What this builds on

- [[taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]]
