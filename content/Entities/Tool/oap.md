---
title: "OAP"
---

OAP is an open specification and reference implementation that intercepts tool calls synchronously in a before_tool_call hook, evaluates them against declarative policy against a signed passport, and produces a cryptographically signed audit record.

**Type:** Tool  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]] — "It presents the Open Agent Passport (OAP), an open specification and reference implementation that intercepts tool calls synchronously in a before_tool_call hook"

## Relations

- evaluated on [[Entities/Dataset/vault-adversarial-testbed|Vault adversarial testbed]] — "In the Vault adversarial testbed (4,437 authorization decisions, 1,151 sessions, $5,000 bounty), social engineering succeeded against the model 74.6% of the time under a permissive policy; under a restrictive OAP policy, a comparable attacker population achieved 0% success across 879 attempts." ([[Source Notes/notes-on-before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]])
- improved on by [[Entities/Tool/oap-v1.1-draft|OAP v1.1 draft]] — "the OAP v1.1 draft adds sliding-window policy packs that maintain per-agent aggregate state to detect this" ([[Source Notes/notes-on-before-the-tool-call-deterministic-pre-action-authorization-for-autonomous-ai-agents|Notes on: Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
