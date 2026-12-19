---
type: "evergreen"
title: "Delegation breaks the single-chain action baseline"
created_at: "2026-12-19T06:11:25Z"
updated_at: "2026-12-19T06:11:25Z"
inputs: ["notes-on-autonomous-action-runtime-management-aarm-a-system-specification-for-securing-ai-driven", "runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses", "focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation"]
provenance_urls: ["https://arxiv.org/html/2602.09433", "https://www.armosec.io/blog/detecting-intent-drift-in-ai-agents-with-runtime-behavioral-data/", "https://arxiv.org/abs/2601.04170", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://arxiv.org/html/2505.24201v1"]
refutation_status: "untested"
answers_questions: ["Does runtime action-chain correlation hold when many agents fire in a single user request, or does multi-agent orchestration break the single-chain baseline?"]
---

# Delegation breaks the single-chain action baseline

Agent synthesis

Delegation breaks the single-chain baseline that runtime action-chain correlation assumes. As agents pass work to agents, one user request dissolves into action chains distributed across orchestration contexts, and the receiving agent cannot see the compromise or drift of the agent that delegated to it (see: [[runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses|single-chain correlation as the unit of detection]]).

In [[notes-on-autonomous-action-runtime-management-aarm-a-system-specification-for-securing-ai-driven|the AARM source]], a compromised agent A can invoke agent B with instructions that read as legitimate inside B's context while serving the attacker's goals. Cross-agent context tracking lets the downstream agent be scored against the original user request rather than the delegating agent's instructions. Transitive trust limits and blast-radius containment stop a single compromised agent from escalating privileges across a delegation chain, but full mitigation depends on distributed tracing standards and federated receipt verification that remain under active research.

[[runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses|The runtime action-chain evergreen]] treats the action chain as the unit of detection and anchors profiles to deployment identity, which holds for one agent in one session. [[focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|The multi-agent graphs evergreen]] makes the same point from the interaction side: drift emerges from the interaction of agents, not from any single agent's behavior. Together, the two inputs say that under delegation the unit of detection is the full delegation graph, not the per-agent chain, and that the current mitigation floor is partial.

Keep the original request and the accumulated intent chain explicit across every hop of a delegation. Score each receiving agent against the original user request and not against the delegating agent's instructions. Bound every hop with transitive trust limits and blast-radius containment, and treat the gap until distributed tracing and federated receipts ship as the risk that last-hop policy decisions cannot close alone.

## Where it comes from

- [[notes-on-autonomous-action-runtime-management-aarm-a-system-specification-for-securing-ai-driven|Autonomous Action Runtime Management (AARM): A System Specification for Securing AI-Driven Actions at Runtime]]

## What this builds on

- [[runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses|Runtime action-chain correlation catches intent drift per-event scoring misses]]
- [[focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]]
