---
type: "evergreen"
title: "Append-only delegation records make the full agent chain auditable"
created_at: "2026-12-06T04:05:00Z"
updated_at: "2026-12-06T04:05:00Z"
inputs: ["notes-on-an-architecture-for-auditing-agent-delegation-and-interactions", "claim-ledger-auditing-extends-across-agents-through-the-subagent-report"]
provenance_urls: ["https://datatracker.ietf.org/doc/draft-kuehlewind-audit-architecture/01/", "https://arxiv.org/html/2611.17041", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does the claim-ledger pattern extend to cascading delegation, where agents spawn agents that spawn subagents?"]
created: "2026-12-06T04:05:00Z"
date: "2026-12-06"
---
Agent synthesis

The delegation chain from user through agent through subagent to tool or service is auditable as an append-only chain of commitments: every hop writes its own delegation record, and no actor can reorder or remove its predecessors.

The mechanism is distributed record generation. The user records the intent (prompt, approval, signed grant), the agent records the delegation and the action taken at the boundary, and the service records the execution, each with a shared trace identifier, a reference to the preceding event, and the delegation chain carried in a propagated audit context. A subagent receives downscoped authorization, binds the chain on its outbound calls, and appends its own record without touching the records of its ancestors. Because correlation emerges from consistent use of the shared identifiers rather than from a centralized component, the chain is fragment-resistant: no single node has to be trusted with the whole trail, and a downstream service can attribute the call correctly by re-binding to the chain.

The claim-ledger evergreen makes the same move one level up: the subagent report is one atomic unit of commitment that the main agent reuses, so auditing must cross the delegation boundary rather than stop at the span. The new source adds the chain-level machinery that claim-ledger auditing lacks. A subagent is positional, not categorical; it receives a downscoped authorization and re-binds the chain, so the claim ledger can follow the report past the immediate parent into the cascading hops where agents spawn agents that spawn subagents. The new source also covers the state side: authorization is a time-evolving state, and the ordered sequence of authorization transition records reconstructs the authorization in force at any point in a run, which is the missing edge between the claim ledger and the delegated chain (see: claim-ledger auditing beats span scoring on subtle, spread errors).

To audit a cascading chain, design the run so that every delegation appends a record, the audit context carries the trace identifier and the delegation chain across every hop, and the authorization in force at any point can be reconstructed from the ordered transition records. Keep the subagent's outbound calls re-bound so the chain stays attributable, and store the records with an append-only audit store rather than a shared log.

## Where it comes from

- [[notes-on-an-architecture-for-auditing-agent-delegation-and-interactions|An Architecture for Auditing Agent Delegation and Interactions]]

## What this builds on

- [[claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]]

## Entities mentioned

- [[Entities/Concept/audit-context|audit context]] (Concept)
- [[Entities/Concept/authorization-transition-records|authorization transition records]] (Concept)
- [[Entities/Concept/claim-ledger|claim-ledger]] (Concept)
- [[Entities/Concept/delegation-chain|delegation chain]] (Concept)
- [[Entities/Concept/downscoped-authorization|downscoped authorization]] (Concept)
- [[Entities/Concept/shared-trace-identifier|shared trace identifier]] (Concept)
- [[Entities/Method/distributed-record-generation|distributed record generation]] (Method)
- [[Entities/Tool/append-only-audit-store|append-only audit store]] (Tool)
