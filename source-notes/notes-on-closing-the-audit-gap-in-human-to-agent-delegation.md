---
type: "source-note"
title: "Notes on: Closing the Audit Gap in Human-to-Agent Delegation"
raw: "closing-the-audit-gap-in-human-to-agent-delegation"
url: "https://auth0.com/blog/closing-audit-gap-human-to-agent-delegation/"
created_at: "2026-12-22T21:02:25Z"
updated_at: "2026-12-22T21:02:25Z"
---

# Notes on: Closing the Audit Gap in Human-to-Agent Delegation

- Source: [[closing-the-audit-gap-in-human-to-agent-delegation]]
- Link: <https://auth0.com/blog/closing-audit-gap-human-to-agent-delegation/>

## What it says

Auth0 describes the audit gap that opens when an agent acts on behalf of a user: indirect execution makes a delegated action look like plain user access, because the human who initiated the intent and the agent that executed the call may not share a runtime, IP, device, or system. Its fix is to capture who initiated it, how delegation occurred, what permission was used, and what approvals happened, via identity-layer logs, a token vault, and CIBA approval checkpoints. The article gives a concrete workflow: capture identity-layer events in tenant logs, centralize provider tokens in Token Vault, add explicit CIBA approvals for sensitive actions, stream logs to a SIEM or data platform, and propagate a stable correlation ID (agent run ID, job ID, workflow ID) end to end.

## Claims drawn from this source

- **Indirect execution erases attribution in raw logs.** When an agent acts on behalf of a user, the human initiator and the agent executor may not share a runtime, IP, device, or system, so a high-privilege action in logs can look like normal user access even when carried out indirectly by an agent.
- **Token Vault centralizes provider credentials.** Auth0 stores provider access and refresh tokens in Token Vault instead of long-lived tokens in the agent backend, so the agent retrieves a token at run time and calls the provider API without storing credentials in its own database; it also narrows where token issuance, refresh, and retrieval can occur.
- **Token Vault enables end-to-end reconstruction.** With Token Vault in the middle, an incident investigator can correlate the user's original connection, the scopes granted, the token access or refresh event, the agent run ID, and the downstream file or API access, including across different providers like Google Drive and Salesforce.
- **CIBA adds explicit human approval checkpoints.** CIBA (Client-Initiated Backchannel Authentication) lets an agent initiate an authorization request without the user in the same browser session; the user receives a push notification, and the agent receives a token only if approved, with denied or expired requests returning an error.
- **Approvals should be reserved for meaningful accountability.** Not every agent action needs a human checkpoint: reading a calendar may be low risk, while exporting customer data, sending money, modifying permissions, deleting files, or publishing content may require explicit approval.
- **A stable correlation ID ties approval to execution.** Attach a stable ID (agent run ID, job ID, or workflow ID) to the CIBA initiation and propagate it through internal logs so that 'approval granted' can be tied to 'action executed'; the sequence request initiated > pending > approved/denied/expired is a first-class monitoring signal.
- **Log streams push identity-layer events into analysis platforms.** Log streams forward Auth0 events to a SIEM or data platform, where they can be correlated with application traces and downstream provider audit logs to answer who authorized the action, which agent executed it, how access was obtained, and whether a human approved it.
