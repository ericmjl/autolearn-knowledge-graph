---
type: "source-note"
title: "Notes on: AI Agent Audit Log Integrity: Is Append-Only Enough? — Fullmakt"
raw: "ai-agent-audit-log-integrity-is-append-only-enough-fullmakt"
url: "https://fullmakt.ai/blog/ai-agent-audit-log-integrity-append-only"
created_at: "2026-12-28T09:01:57Z"
updated_at: "2026-12-28T09:01:57Z"
---

# Notes on: AI Agent Audit Log Integrity: Is Append-Only Enough? — Fullmakt

- Source: [[ai-agent-audit-log-integrity-is-append-only-enough-fullmakt]]
- Link: <https://fullmakt.ai/blog/ai-agent-audit-log-integrity-append-only>

## What it says

The Fullmakt article asks whether append-only logging is enough for AI agent audit trails. An agent audit log must record the acting principal and the human it acted for, the tool called with its method and upstream host, a hash of the arguments, the credential references and approvals involved, and what came back (status, latency, errors). The article lists four ways such logs quietly fail (side-door calls that skip the gateway, lossy async pipelines, mutable storage, and no link between decision and action) and six design rules (log at the choke point, never drop on backpressure, separate writer from editor, ship a copy to immutable storage, record the authority, alert on the log itself). It notes that Fullmakt itself records entries append-only by application convention, without a cryptographic hash chain, and that tamper-evidence needs restricted database roles plus an export to write-once storage.

## Claims drawn from this source

- **An agent audit log answers five questions: who acted, what was called, with what input, with what authority, and what came back.** For each agent action the record carries the agent principal and the human it acted for, the tool name, method and upstream host, ideally a SHA-256 hash of the canonical arguments, the credential references and the approval or signed request that authorised the call, and the upstream status, latency and any error.
- **Append-only by application convention is not tamper-proof.** Anyone with write access to the table, including the application's own database role, can edit or delete history, so append-only is a convention, not a guarantee.
- **Agent audit trails fail in four ways.** Side-door calls that skip the gateway, lossy async pipelines that drop rows under load or during shutdown, mutable storage, and no link between the decision and the action so a log of a call cannot prove the call was authorised.
- **Log at the one choke point every agent call must take.** Put the audit write on the path every agent call passes through so completeness does not depend on each agent behaving; Fullmakt brokers every MCP or A2A call through the broker and reports side-door calls through a side-channel endpoint, flagged as externally reported.
- **Buffered writes must fall back to synchronous writes.** Queue capacity never drops a row: when the queue is full or the host is shutting down, the broker writes synchronously and drains the queue before stop. Audit is best-effort on write failure, so failed writes are logged and monitored rather than silently swallowed.
- **The log stores hashes and references, never payloads or secrets.** Arguments are stored as a canonical SHA-256 hash and credentials as references, so the log is useful without becoming a second place secrets can leak.
- **The writer must not be able to rewrite entries.** The service that appends entries should not be able to rewrite them, enforced in database permissions rather than convention, with entries exported to write-once object storage or a SIEM that the application cannot modify.
- **The log should alert on itself.** Declarative alert rules run against recent entries for spikes, denied calls and unusual hosts, notifying by webhook, and Fullmakt also exposes a live audit timeline and summary for review.
