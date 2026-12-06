---
type: "source-note"
title: "Notes on: An Architecture for Auditing Agent Delegation and Interactions"
raw: "an-architecture-for-auditing-agent-delegation-and-interactions"
url: "https://datatracker.ietf.org/doc/draft-kuehlewind-audit-architecture/01/"
created_at: "2026-12-06T04:02:56Z"
updated_at: "2026-12-06T04:02:56Z"
created: "2026-12-06T04:02:56Z"
date: "2026-12-06"
---
- Archived full text: [[an-architecture-for-auditing-agent-delegation-and-interactions|Full archived text, with credits]]
- Link: <https://datatracker.ietf.org/doc/draft-kuehlewind-audit-architecture/01/>

## What it says

This Internet-Draft by Mirja Kühlewind and Henk Birkholz proposes an architecture for auditing agent-driven interactions on the Internet. Agents delegate tasks and authority across administrative and trust domains, so auditability requires linking intent, delegation, authorization, and execution into verifiable records. The design uses distributed audit record generation, propagated audit context, optional attestation, and transparency logging so an auditor can reconstruct the full chain from user intent to execution.

## Claims drawn from this source

- **Two classes of interaction must both be auditable.** Agents participate in user-facing interactions (prompts, approvals, human-in-the-loop confirmations) and system-facing interactions (API calls, tool invocations, delegation to other agents or services), and effective auditing links user intent to resulting system actions across protocol and administrative boundaries.
- **Records are generated distributively, not by a central observer.** Each principal acting role (user, agent, service or tool) records its own behavior: Interaction Records from users, Action and Delegation Records from agents, and Service Records from external services or tools.
- **Audit context propagates across protocol interactions.** A shared audit context carries identifiers such as a trace identifier, a reference to the preceding event, identity of the acting entity and the entity on whose behalf the action is performed, the delegation chain, and the current authorization state. Correlation emerges from consistent use of shared identifiers, not from a centralized component.
- **Four record types cover the interaction.** Interaction Records capture user-facing events (prompts, model responses, approvals, refusals); Action Records capture system-facing events at the boundary where the action took effect; Delegation Records capture the assignment of authority (delegator, delegatee, scope, constraints); Authorization Transition Records capture grants, step-up approvals, scope narrowing, revocation, and expiry.
- **The delegation chain is append-only and re-bound at each hop.** Across the chain from User through Agent through Sub-Agent to Tool or Service, the delegation record set remains append-only, so no actor removes or reorders prior actors. A Sub-Agent receives downscoped authorization and re-binds the chain on outbound calls so downstream services can attribute the call correctly and trace back to the parent.
- **Authorization is a time-evolving state, reconstructed from the ordered record sequence.** Authorization evolves during execution through agent decisions, sub-agent delegation, and human interaction. The ordered sequence of Authorization Transition Records of a run reconstructs the authorization in force at any point within that run.
- **Attestation and transparency answer different questions.** Attestation (RATS) answers whether a record is authentic and verifiable. Transparency (SCITT) answers whether a record existed as claimed; once a Transparency Log issues a receipt, the record's existence and content at registration time can no longer be denied.
- **The agent itself is the auditable object and is not trusted.** The Auditor is not required to trust the Agent: the architecture is designed precisely for the case where the Agent's internal behavior is the subject of scrutiny, with the Auditing Service and Audit Store logically distinct from the Agent it records.

## Entities mentioned

- [[Entities/Concept/auditability|auditability]] (Concept)
- [[Entities/Concept/delegation-chain|delegation chain]] (Concept)
- [[Entities/Method/distributed-audit-record-generation|distributed audit record generation]] (Method)
- [[Entities/Method/propagated-audit-context|propagated audit context]] (Method)
- [[Entities/Method/transparency-logging|transparency logging]] (Method)
- [[Entities/Tool/rats|RATS]] (Tool)
- [[Entities/Tool/scitt|SCITT]] (Tool)
- [[Entities/Paper/internet-draft|Internet-Draft]] (Paper)
- [[Entities/Person/henk-birkholz|Henk Birkholz]] (Person)
- [[Entities/Person/mirja-kühlewind|Mirja Kühlewind]] (Person)
