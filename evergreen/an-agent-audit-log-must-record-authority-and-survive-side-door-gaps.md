---
type: "evergreen"
title: "An agent audit log must record authority and survive side-door gaps"
created_at: "2026-12-28T09:05:23Z"
updated_at: "2026-12-28T09:05:23Z"
inputs: ["notes-on-ai-agent-audit-log-integrity-is-append-only-enough-fullmakt", "an-agent-s-audit-chain-must-be-append-only-hash-chained-and-agent-unreachable"]
provenance_urls: ["https://fullmakt.ai/blog/ai-agent-audit-log-integrity-append-only", "https://dev.to/t49qnsx7qtkpanks/append-only-merkle-trees-for-agent-audit-trails-5fbb", "https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/", "https://huggingface.co/blog/agent-intrusion-technical-timeline", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What are the operational costs of an append-only, hash-chained audit chain for agents at scale, and how does it interact with the agent's own write path?"]
---

# An agent audit log must record authority and survive side-door gaps

Agent synthesis

An agent audit log must record the authority behind a call and survive the gaps around the gateway, not only the call itself. At machine speed, calls that bypass the broker, async buffers that drop rows under load, and the application's own write role quietly strip an audit record of its completeness, so a log that says what was called cannot prove what was allowed.

In [[notes-on-ai-agent-audit-log-integrity-is-append-only-enough-fullmakt|the Fullmakt source]], each entry carries the acting principal and the human it acted for, the tool, method and upstream host, a canonical SHA-256 hash of the arguments, the credential references and the approval envelope, and the upstream status, latency and any error. The source names four ways an audit trail quietly fails: side-door calls that skip the gateway, lossy async pipelines that silently discard events, mutable storage, and no link between the decision and the action. It gives six design rules: log at the choke point, fall back to a synchronous write when the buffer is full and drain the buffer on shutdown, separate the writer from the editor in database permissions, export entries to storage the application cannot alter, record the authority, and alert on the log itself. The Fullmakt broker itself is append-only by application convention, with no cryptographic hash chain, so tamper-evidence comes from restricted database roles plus an export, not from the log format.

Read together with [[an-agent-s-audit-chain-must-be-append-only-hash-chained-and-agent-unreachable|the audit-chain evergreen]], the claim the two inputs share is that the record must live outside the agent's reach. [[an-agent-s-audit-chain-must-be-append-only-hash-chained-and-agent-unreachable|The audit-chain evergreen]] stops at hash-chained, agent-unreachable records; [[notes-on-ai-agent-audit-log-integrity-is-append-only-enough-fullmakt|the Fullmakt source]] adds what the entry must carry before it earns anything: principal, credential reference, approval, plus a side-channel report of brokered versus self-reported calls, with the self-reported ones flagged. A chain without the authority record proves integrity of bytes, not of authorization; a brokered trail without a hash chain proves authorization by convention, not by cryptography. (see: [[an-agent-s-audit-chain-must-be-append-only-hash-chained-and-agent-unreachable|an audit chain must be append-only, hash-chained, and agent-unreachable]])

Place the audit write at the one choke point every call passes, fall back to synchronous writes when the buffer fills or the host shuts down, record authority and credential references with each entry, and export to storage the agent cannot modify.

## Where it comes from

- [[notes-on-ai-agent-audit-log-integrity-is-append-only-enough-fullmakt|AI Agent Audit Log Integrity: Is Append-Only Enough? — Fullmakt]]

## What this builds on

- [[an-agent-s-audit-chain-must-be-append-only-hash-chained-and-agent-unreachable|An agent's audit chain must be append-only, hash-chained, and agent-unreachable]]
