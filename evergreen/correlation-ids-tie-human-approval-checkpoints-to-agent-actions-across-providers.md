---
type: "evergreen"
title: "Correlation IDs tie human approval checkpoints to agent actions across providers"
created_at: "2026-12-22T21:10:37Z"
updated_at: "2026-12-22T21:10:37Z"
inputs: ["notes-on-closing-the-audit-gap-in-human-to-agent-delegation", "append-only-delegation-records-make-the-full-agent-chain-auditable"]
provenance_urls: ["https://auth0.com/blog/closing-audit-gap-human-to-agent-delegation/", "https://datatracker.ietf.org/doc/draft-kuehlewind-audit-architecture/01/", "https://arxiv.org/html/2611.17041", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does the delegation audit context propagate across human approval gates and external services that are not under the agent's control?"]
---

# Correlation IDs tie human approval checkpoints to agent actions across providers

Agent synthesis

A human approval in a delegated chain happens in different systems than the execution, and only a correlation ID ties the two together. The human who authorized an action often never shares a runtime, IP, or system with the agent that runs it. That split hides delegated authority unless the approval event, the token retrieval, and the provider call all carry the same identifier.

[[notes-on-closing-the-audit-gap-in-human-to-agent-delegation|The Auth0 source]] makes the approval side loggable. Token Vault centralizes provider tokens in the identity layer so retrieval, refresh, and scope changes become observable events. The agent retrieves the token at run time instead of storing long-lived credentials, and an incident investigator can reconstruct the user's original connection, the scopes granted, the agent run ID, and the downstream access across providers like Google Drive and Salesforce. CIBA creates the approval checkpoint itself: the agent sends a backchannel request, the user sees a push notification, and the agent receives a token only after approval.

In [[append-only-delegation-records-make-the-full-agent-chain-auditable|the append-only delegation evergreen]], every hop writes a delegation record and correlation emerges from shared identifiers rather than a central component. [[notes-on-closing-the-audit-gap-in-human-to-agent-delegation|The Auth0 source]] adds the missing edge at the human boundary: a stable ID (agent run ID, job ID, or workflow ID) attached to the CIBA initiation and propagated through internal logs, so approval granted ties to action executed, and the sequence request initiated > pending > approved/denied/expired becomes a first-class monitoring signal. Logs stream to a SIEM or data platform and correlate with application traces and downstream provider audit logs, letting an incident investigator answer who authorized the action, which agent executed it, and whether a human approved it.

One discipline decides where the human checkpoint sits. Reads of low-risk calendar data may proceed under existing scope; exports of customer data, money movement, permission changes, file deletion, or publishing content warrant explicit CIBA approval. The mechanism is accountability where it matters, not approval for every workflow. The two halves, the chain of delegation records and the identity-layer checkpoint, only close together: propagate the same correlation ID across agent dispatch, identity events, and provider calls, and reserve the human checkpoint for actions where the approval carries its own weight.

## Where it comes from

- [[notes-on-closing-the-audit-gap-in-human-to-agent-delegation|Closing the Audit Gap in Human-to-Agent Delegation]]

## What this builds on

- [[append-only-delegation-records-make-the-full-agent-chain-auditable|Append-only delegation records make the full agent chain auditable]]
