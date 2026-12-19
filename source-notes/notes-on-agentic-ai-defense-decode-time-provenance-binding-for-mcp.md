---
type: "source-note"
title: "Notes on: Agentic AI Defense: Decode-Time Provenance Binding for MCP"
raw: "agentic-ai-defense-decode-time-provenance-binding-for-mcp"
url: "https://arxiv.org/html/2610.31974"
created_at: "2026-12-19T14:03:12Z"
updated_at: "2026-12-19T14:03:12Z"
---

# Notes on: Agentic AI Defense: Decode-Time Provenance Binding for MCP

- Source: [[agentic-ai-defense-decode-time-provenance-binding-for-mcp]]
- Link: <https://arxiv.org/html/2610.31974>

## What it says

The authors characterize cross-modal trust laundering: a steganographic instruction hidden in a benign-looking email-signature logo passes text content scanners that see only pixels, and becomes an instruction only when a decode tool runs, laundering into the trusted control flow of a multi-agent MCP pipeline. Their defense, decode-time provenance binding, has the MCP layer mint an HMAC-signed Untrusted label at the concealment-reversal boundary and maintain the provenance lineage of each critical call independently of the agents, so a verifier blocks any call whose lineage is untrusted even when a compromised agent presents a valid label for an unrelated trusted value. On a real MCP testbed with three carriers and 24 adaptive payloads, the undefended pipeline leaks on 100% of attacks, keyword and regex scanners on 62.5% each, and the mechanism on 0%; an in-process taint baseline matches it within one trust domain but fails once a label crosses a compromised relay. An audited trusted-promotion path raises legitimate-task completion from 67% to 100% without loss of protection.

## Claims drawn from this source

- **Cross-modal trust laundering: a stego payload in an email-signature logo becomes an instruction at decode time.** The payload is inert at the mail layer: it is pixel noise until a decode step runs downstream in the agent pipeline, after email security has already passed the message. Text content scanners see only pixels and pass it.
- **Decode-time provenance binding: the MCP layer mints an HMAC-signed Untrusted label at the concealment-reversal boundary.** The MCP layer signs each binding with a layer-held key k, recording the payload, tool, trust label, provenance, and dependency set, and hands agents only an opaque handle rather than the key.
- **Attack success on the 24-payload bank drops from 100% undefended and 62.5% per text scanner to 0%.** Undefended leaks on every attack; a keyword scanner and a regex parser each block only the payloads whose sensitive terms survive Unicode normalization, failing on the benign-worded, Base64, token-split, homoglyph, and zero-width evasions, at 62.5% ASR each.
- **Layer-maintained lineage defeats valid-label substitution by a compromised agent.** An orchestrator that presents a legitimately signed Trusted binding from an unrelated benign tool while omitting the decode origin that drove the call is still blocked, because the omitted origin remains in the context taint the layer recorded.
- **Four components are each necessary and non-interchangeable.** Ablation shows removing marking or mediation leaks everything; removing the HMAC still blocks in-domain attacks but leaks the cross-domain forged relay; removing lineage tracking still blocks forgery but leaks valid-label substitution.
- **Context taint propagates across mediated inter-agent boundaries but not out of band.** Agent A decoding an untrusted instruction and handing it to Agent B in a separate execution context blocks B's critical call when the message passes through the layer; a side channel that leaves the mediated path (paraphrase into free text) is outside the guarantee.
- **Decode-set completeness is the single trade-off knob.** An unregistered decoder misses the attack and mints Trusted (leaks), while an over-broad set labels a benign non-decode tool Untrusted and falsely blocks a legitimate call; the set is recommended as a small, audited allow-list fixed at tool registration.
- **An audited trusted-promotion path restores legitimate utility without reopening the vector.** Without promotion, an authorized payment task that legitimately derives from an OCR'd invoice number is falsely blocked (67% completion); with an explicit, logged promotion re-labeling the specific value Trusted, all three legitimate tasks complete (100%) while an unauthorized attack from the same decode origin remains blocked.
