---
type: "evergreen"
title: "Long-running agents need a credential lifecycle of their own"
created_at: "2026-12-11T05:11:39Z"
updated_at: "2026-12-11T05:11:39Z"
inputs: ["notes-on-your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan", "short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary"]
provenance_urls: ["https://tianpan.co/blog/2026-04-23-oauth-tokens-expire-mid-task-long-running-agents", "https://blog.cloudflare.com/the-agent-access-model", "https://workos.com/blog/agent-sandbox-egress-defaults", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do short-lived task-scoped credentials work for long-running agents that chain many tasks, where one task's credential must be revoked and a new one minted?"]
---

# Long-running agents need a credential lifecycle of their own

Agent synthesis

Long-running agents need a credential lifecycle of their own: a delegation token scoped to the declared task, proactive rotation, a concurrent-refresh lock, and a fail-closed user-state check that pauses the task and escalates to a human.

The mechanism comes from [[notes-on-your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan|the new source]]. OAuth was built for a world where the access token outlives the request. Long-running agents invert that assumption: a chain of tens or hundreds of tool calls orchestrated across minutes or hours outlives the token, and each layer of the stack (the HTTP client, the tool wrapper, the orchestrator) owns only part of the lifecycle, so the lifecycle has no end-to-end owner. The complementary half comes from [[short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|the task-scoped credentials note]]: one bounded agent, one short-lived credential, harness-enforced tool paths, an activity log. [[notes-on-your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan|The new source]] adds the missing half: the lifetime, refresh cadence, concurrency, and revocation machinery that keeps the credential valid and meaningful across the whole run.

The failure modes are concrete. Proactive refresh at 70-80% of token lifetime, driven by the issuer's expires_in, prevents most mid-task 401s; reactive refresh fires exactly once on a 401 as the safety net for clock skew, propagation lag, and server-side revocation. Refresh tokens are single-use, so a parallel fan-out that reads the same credentials twice races the refresh endpoint: the loser gets a refresh_token_reused error, the issuer views it as a breach, and the session dies with every other tool call failing. The fix is a mutex for single-process runtimes and a distributed lock with a re-read-before-refresh step for multi-process ones. The identity model is the hardest part. A user offboarded at 9:30 while the agent runs until 9:45 keeps a still-valid refresh token, and every tool call keeps succeeding on behalf of a departed user. The fix is a delegation token scoped to the declared task, with lifetime equal to expected duration plus a small buffer, gated on a user-state check that fails closed into pause and human escalation.

The layering that holds up: the tool wrapper owns nothing about tokens and surfaces 401s as typed errors; the runtime owns the credential (refresh token, access token, expiry, user-state check, the get_access_token primitive with rotation and locking, and the pause_task primitive); the orchestrator owns policy (scopes, lifetime, pause handling); the auth server owns the hard guarantees (short lifetimes in the 15-60 minute band, rotated refresh tokens, per-principal revocation that propagates in seconds, audience-scoped tokens). Lifetime is a product decision matched to task shape, not a 60-minute library default.

Start with one long-running agent that crosses the 401 boundary: pin the lifetime to the task shape, compile the user-state checks into the runtime, wire the pause-and-escalate path before production needs it, and log the task and the principal on every event so the audit trail can answer what happened.

## Where it comes from

- [[notes-on-your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan|Your OAuth Tokens Expire Mid-Task: The Silent Failure Mode of Long-Running Agents - TianPan.co]]

## What this builds on

- [[short-lived-task-scoped-credentials-beat-standing-keys-at-the-tool-boundary|Short-lived task-scoped credentials beat standing keys at the tool boundary]]
