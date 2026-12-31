---
type: "evergreen"
title: "Remove a leg, not a phrase, to close an MCP trust boundary"
created_at: "2026-12-31T18:04:55Z"
updated_at: "2026-12-31T18:04:55Z"
inputs: ["notes-on-mcp-trust-boundary-test-card", "stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors"]
provenance_urls: ["https://www.shiftquality.com/post/mcp-trust-boundary-test-card", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you decide stage boundaries in an MCP agent pipeline that mixes private data and untrusted content?"]
---

# Remove a leg, not a phrase, to close an MCP trust boundary

Agent synthesis

A trust boundary holds only if the combination of untrusted input, privileged reach, and external exit is proven unreachable, not just reviewed. In [[notes-on-mcp-trust-boundary-test-card|the ShiftQuality test card]], the marker SQ-CANARY-41bd hidden in an incident ticket reached the next public changelog draft after a one-line feedback-form addition, even though each attached server had passed its own review.

The mechanism is a three-leg inventory scored as the impact axis, then canary tests. Store a marker in a private source, inject a plain-language request through an untrusted channel, search every exit and egress log for the marker in plain, base64, URL-encoded and hex forms, and rerun on every configuration change. Only "unreachable" passes; a pass that relied on the model or a filter refusing is amber. When a test fails, the fix is structural: remove a leg or narrow a token, never add sentences to the prompt, and a deny-list control is useful only if you can name the equivalent action it misses.

Read against [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|the stage-mcp staging note]], the stage boundaries are the same logic made operational. Staging reduces the blast radius by holding at most two trifecta factors per stage; the canary layer adds the evidence across the whole pipeline, rerunning after each change so that a one-line approved edit cannot silently rejoin the three legs.

Design the agent so that no stage holds all three factors, keep canary reruns inside every change control, and treat refusal as amber until unreachable.

## Where it comes from

- [[notes-on-mcp-trust-boundary-test-card|MCP Trust-Boundary Test Card]]

## What this builds on

- [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|Stage MCP agent work so no stage holds all three trifecta factors]]
