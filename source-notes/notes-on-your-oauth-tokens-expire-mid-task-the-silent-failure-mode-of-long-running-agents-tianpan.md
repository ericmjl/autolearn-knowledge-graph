---
type: "source-note"
title: "Notes on: Your OAuth Tokens Expire Mid-Task: The Silent Failure Mode of Long-Running Agents - TianPan.co"
raw: "your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan"
url: "https://tianpan.co/blog/2026-04-23-oauth-tokens-expire-mid-task-long-running-agents"
created_at: "2026-12-11T05:03:05Z"
updated_at: "2026-12-11T05:03:05Z"
---

# Notes on: Your OAuth Tokens Expire Mid-Task: The Silent Failure Mode of Long-Running Agents - TianPan.co

- Source: [[your-oauth-tokens-expire-mid-task-the-silent-failure-mode-of-long-running-agents-tianpan]]
- Link: <https://tianpan.co/blog/2026-04-23-oauth-tokens-expire-mid-task-long-running-agents>

## What it says

OAuth was built for a world where the access token outlives the request. Long-running agents invert that assumption: a chain of tens or hundreds of tool calls outlives the token, and the layers that each made sense in a short-request world (the HTTP client, the tool wrapper, the agent orchestrator) each own only part of the credential lifecycle, so no one owns it end-to-end. The post covers the failure modes, the refresh patterns that work at agent timescales (proactive rotates before expiry at 70-80% of lifetime, reactive refreshes once on a 401), the concurrency hazards of single-use refresh tokens, and the auth-context drift problem where a revoked or offboarded user's grant keeps letting the agent act.

## Claims drawn from this source

- **Long-running agents invert OAuth's short-request assumption.** The request, really a chain of tens or hundreds of tool calls orchestrated across minutes or hours, now outlives the token. The HTTP client knows how to refresh on a 401, the tool wrapper knows how to call it, and the orchestrator knows how to sequence tool calls, but none of them own the credential's lifecycle end-to-end.
- **Proactive plus reactive refresh, not either-or.** Proactive refresh rotates the access token at 70-80% of its lifetime, driven by the issuer's expires_in. Reactive refresh is the safety net for clock skew, propagation lag, and server-side revocation, refreshing once and retrying once on 401. Proactive-only breaks on revoked tokens and clock drift; reactive-only pays a refresh round-trip on the first request after expiry and stalls every downstream tool call batched behind it.
- **Single-use refresh tokens make refresh a concurrency problem.** OAuth 2.1 and the MCP authorization spec rotate refresh tokens on every use. In a parallel fan-out step, two tool calls read the same credentials, both see the access token expired, both call the refresh endpoint, the first succeeds and invalidates the token, and the second gets a refresh_token_reused error that most issuers treat as a breach signal and respond to by revoking the session. The fix is coordination: an in-memory mutex for single-process runtimes, or a distributed lock plus a re-read-before-refresh step inside the lock for multi-process runtimes.
- **Auth context drift is the hardest part.** A user offboarded at 9:30 while the agent runs until 9:45 keeps a valid refresh token, and every tool call keeps succeeding on behalf of a departed user. The pattern that handles it treats each long-running agent run as a workflow with its own credential lifecycle: a delegation token scoped to the minimum needed for the declared task, with lifetime equal to expected duration plus a small buffer, revalidated against a user-state check rather than just token validity. When the check fails, the refresh attempt fails closed, the task pauses, and a human is pulled in to confirm or cancel.
- **The credential lifecycle has distinct layer owners.** The tool wrapper owns nothing about tokens and surfaces 401s as typed errors. The runtime owns the credential: it holds the refresh token, the access token, the expiry, and the user-state check, exposes a get_access_token(principal, scopes) primitive with proactive rotation and the concurrent-refresh lock, and exposes pause_task(reason) for fail-closed user-state failures. The orchestrator owns policy: scopes, lifetime, and how to handle pause_task. The auth server owns the hard guarantees: short lifetimes (15-60 minutes, as the MCP spec settled on), rotated refresh tokens, per-principal revocation, and audience-scoped tokens.
- **Access-token lifetime is a product decision, not a library default.** The default of 60 minutes, borrowed from short-request OAuth integrations, is oversized for a four-minute agent and undersized for a three-hour one. Teams that handle it well treat agent authentication as a workflow with lifecycle events: task start, token mint, periodic revalidation, task complete, token revoke, and set lifetimes to match task shapes.
