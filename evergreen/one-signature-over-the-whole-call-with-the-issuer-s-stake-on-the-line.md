---
type: "evergreen"
title: "One signature over the whole call, with the issuer's stake on the line"
created_at: "2027-01-02T04:09:08Z"
updated_at: "2027-01-02T04:09:08Z"
inputs: ["notes-on-github-enchanter-ai-mimir-verifiable-provenance-for-mcp-tool-call-results-signed", "signed-provenance-carries-an-origin-assertion-across-the-gateway-boundary"]
provenance_urls: ["https://github.com/enchanter-ai/mimir", "https://purplehootie.com/posts/mcp-signed-trust-envelope/", "https://arxiv.org/html/2610.31974", "https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does the signed-provenance envelope buy a consumer across a trust boundary that decode-time lineage binding inside the gateway cannot, and where does the two-layer design break?"]
---

# One signature over the whole call, with the issuer's stake on the line

Agent synthesis

One Ed25519 signature over the whole tool-call context, signing tool_id, tool_version, invoked_at, invoked_by, request_digest, result_digest and sources[] under RFC 8785 JCS canonicalization, is the core design. A fraud proof on a registered envelope routes to EigenLayer slashing and reduces the issuer's restaked allocation.

Three failures motivated the work: the citation that wasn't there, the swappable list of sources, and no economic cost to lying. In [[notes-on-github-enchanter-ai-mimir-verifiable-provenance-for-mcp-tool-call-results-signed|the mimir source]], those three came from a finance team whose Claude Code agent quoted earnings paragraphs a junior analyst could not find, a server that returned a signed result with a source list it had not read, and an agent-to-agent payment that left the worst-case for a lying issuer reputational. Existing standards each sign only part of a call: JWT signs the claims, COSE signs the header and payload, ERC-8004 signs the agent identity, and EAS signs an attestation without binding it to the call that produced it. The whole tuple gets one seal instead.

A σ-bound scoring oracle gates the DEPLOY verdict, not a single number. Five axes, clarity, specificity, faithfulness, safety and structure, plus eight SAT assertions, with σ below 0.75, overall ≥ 9.0, every axis ≥ 7.0 and 8/8 assertions; the threshold was calibrated against a 50-case labeled set (27 known-good, 23 known-bad) for 100% precision at recall 0.20. The issuer signs unconditionally today and sources[] stays a placeholder, so the receipt ships ahead of the gate. The adversarial suite proves the whole tuple binding: 14 destructive tampers must REJECT and the one canonical-whitespace variant must ACCEPT, 15/15 across the Go, Rust and TypeScript verifiers. The same portability problem gets stronger with an on-chain anchor (see: [[signed-provenance-carries-an-origin-assertion-across-the-gateway-boundary|signed provenance carries an origin assertion across the gateway boundary]]).

The three validation levels add what a local decode-time binding cannot: syntactically well-formed, cryptographically valid and trust-anchored, the last via a DPoP ClientIdentityProof that proves which client actually invoked the tool. A Sepolia-live registry anchors envelope digests and routes accepted fraud proofs to a real EigenLayer v2 AllocationManager.slash call, proven with 4/4 SlashingParams assertions reading back from on-chain state. The signature proves provenance, not truth; it does not show that the labeler is honest, that the content contains no adversarial instruction, or that a later action was causally derived from the result. Demand the on-chain anchor for high-stakes calls and treat the σ flag as advisory until the signing path consumes it.

## Where it comes from

- [[notes-on-github-enchanter-ai-mimir-verifiable-provenance-for-mcp-tool-call-results-signed|GitHub - enchanter-ai/mimir: Verifiable provenance for MCP tool-call results — signed envelopes + σ-bound quality scoring + on-chain anchoring with EigenLayer slashing. Live on Sepolia.]]

## What this builds on

- [[signed-provenance-carries-an-origin-assertion-across-the-gateway-boundary|Signed provenance carries an origin assertion across the gateway boundary]]
