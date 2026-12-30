---
type: "evergreen"
title: "Signed provenance carries an origin assertion across the gateway boundary"
created_at: "2026-12-30T21:05:27Z"
updated_at: "2026-12-30T21:05:27Z"
inputs: ["notes-on-signed-provenance-for-mcp-tool-results-the-envelope-and-the-consumer-that-acts", "decode-time-provenance-binding-contains-what-text-channel-taint-cannot"]
provenance_urls: ["https://purplehootie.com/posts/mcp-signed-trust-envelope/", "https://arxiv.org/html/2610.31974", "https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does decode-time provenance binding hold up when the untrusted payload decodes through a chain of MCP tools, and what is the cost of recomputing lineage at every critical tool?"]
---

# Signed provenance carries an origin assertion across the gateway boundary

Agent synthesis

A signed envelope turns an origin assertion into a portable artifact that an independent consumer can verify after a handoff, which is the one thing a local taint floor cannot carry across a trust boundary. In [[notes-on-signed-provenance-for-mcp-tool-results-the-envelope-and-the-consumer-that-acts|the signed-envelope source]], the signed input binds content, label, nonce, server_id, result_id and tool_name over JCS-canonicalized JSON, and a consumer that holds only the result, a pinned anchor, its own call context and a policy re-verifies the signature and changes its action.

The decode-time binding in [[decode-time-provenance-binding-contains-what-text-channel-taint-cannot|the decode-time binding note]] solves the same problem inside one gateway: a lineage store recomputed at every critical tool blocks the 24-adaptive-payload attacks outright, while keyword and regex scanners leak on 62.5% each. The envelope and the binding answer the same question at different depths. The binding is strong and local, recompute-at-call-time, but the state it recomputes lives inside the gateway and dies with the process boundary. The envelope is weaker per call but portable: it carries the origin claim through a relay, an audit read, or a second gateway, where there is no live authenticated channel and no registry to consult. Cost lands in three places: per-call verification with a pinned sub-CA and a 600-second freshness window, a replay cache, and an independent consumer that has to be written and wired, because stock MCP clients ignore or strip _meta in transit.

The two controls are complementary, not interchangeable, and both ship off by default. The taint floor in [[notes-on-signed-provenance-for-mcp-tool-results-the-envelope-and-the-consumer-that-acts|the signed-envelope source]] detects but does not block in its shipped notify mode, so a poisoned steer still reaches the tool; the envelope's consumer is the layer that turns a verdict into a refusal, and on every tested bad or unverifiable result it withholds the poisoned bytes from the model. In [[decode-time-provenance-binding-contains-what-text-channel-taint-cannot|the decode-time binding note]], the binding catches an orchestrator that attaches a forged Trusted label from a benign value; the envelope catches the same class of relay attack by binding the label itself to the content and call identity, so a tampered hint or lifted envelope fails the signature. The signature proves provenance, not truth: it does not show that the labeler is honest, that the content contains no adversarial instruction, or that a later action was causally derived from the result, and governance still decides whether the assertion deserves belief.

Use both layers where the boundary is real: lineage recomputation inside the gateway for the local case, the signed envelope for every hop where the origin assertion must survive a process, host, or relay that the consumer does not trust. Verify against the consumer's own call context, not the envelope's hint, and write the cannot-prove list with the same prominence as the capability list.

## Where it comes from

- [[notes-on-signed-provenance-for-mcp-tool-results-the-envelope-and-the-consumer-that-acts|Signed provenance for MCP tool results: the envelope, and the consumer that acts]]

## What this builds on

- [[decode-time-provenance-binding-contains-what-text-channel-taint-cannot|Decode-time provenance binding contains what text-channel taint cannot]]
