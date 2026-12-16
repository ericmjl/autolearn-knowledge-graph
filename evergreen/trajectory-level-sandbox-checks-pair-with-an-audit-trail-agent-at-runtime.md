---
type: "evergreen"
title: "Trajectory-level sandbox checks pair with an audit-trail agent at runtime"
created_at: "2026-12-16T10:13:45Z"
updated_at: "2026-12-16T10:13:45Z"
inputs: ["notes-on-norm-governed-multi-agent-decision-making-in-simulator-coupled-environments-the", "constraint-drift-not-final-output-is-what-sandbox-tests-must-catch"]
provenance_urls: ["https://arxiv.org/html/2512.09939", "https://arxiv.org/html/2605.10481v1", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does lineage-based holdout integrity (per-slice status) get combined with trustworthy sandbox trajectory-level governance, and who owns the audit record?"]
---

# Trajectory-level sandbox checks pair with an audit-trail agent at runtime

Agent synthesis

Trajectory-level sandbox checks leave the runtime still blind: the final output can look safe while the trajectory underneath has already leaked authority, drifted past a constraint, or produced an unrecorded step. The fix has two halves. At the eval boundary, the tests should govern transitions rather than the final answer ([[constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|the sandbox note]]). At runtime, the enforcement layer comes from [[notes-on-norm-governed-multi-agent-decision-making-in-simulator-coupled-environments-the|the R-CMASP source]]: a typed message protocol (State, Proposal, Critique, Constraint) carries every lifecycle decision between role-specialized agents, a Governance Agent checks cross-agent consistency and flags contradictions, and unresolved violations escalate to a Human Oversight Agent rather than terminating silently.

The ownership of the audit record is left unresolved by [[constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|the sandbox note]]. A dedicated Audit Trail Agent keeps a tamper-evident log of messages, decisions, and constraint applications, giving ex-post audit a per-transition record instead of an aggregated outcome. Removing the Governance and Human Oversight agents raises clause-interpretation error from 0.10 to 0.16 and human-intervention frequency from 0.18 to 0.27, which is the same transition-level drift the sandbox tests catch, seen at the agent runtime.

The numbers back the mechanism. Across 500 treaties, the governed multi-agent system converged in 6.8 message rounds compared with 11.2 internal reasoning steps for a monolithic baseline, cut pricing variance by about 37% relative to a rule-based pipeline, improved capital efficiency by about 12%, and cut clause-interpretation error by roughly 28% relative to a single-agent LLM (0.10 vs 0.14). The proposal-critique-constraint loop is the unit where a constraint violation becomes visible before the final output is written.

Treat the sandbox and the runtime audit trail as one system: the sandbox checks transitions offline, the Audit Trail Agent records them live, the Governance Agent enforces the norm, and the Human Oversight Agent owns escalation. That pairing makes the audit record the artifact that ties the eval-time claim to the deployed trajectory, and it is the concrete shape a transition-level sandbox test needs at production time.

## Where it comes from

- [[notes-on-norm-governed-multi-agent-decision-making-in-simulator-coupled-environments-the|Norm-Governed Multi-Agent Decision-Making in Simulator-Coupled Environments: The Reinsurance Constrained Multi-Agent Simulation Process (R–CMASP)]]

## What this builds on

- [[constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]]
