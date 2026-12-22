---
type: "source-note"
title: "Notes on: append-only merkle trees for agent audit trails"
raw: "append-only-merkle-trees-for-agent-audit-trails"
url: "https://dev.to/t49qnsx7qtkpanks/append-only-merkle-trees-for-agent-audit-trails-5fbb"
created_at: "2026-12-22T17:05:58Z"
updated_at: "2026-12-22T17:05:58Z"
---

# Notes on: append-only merkle trees for agent audit trails

- Source: [[append-only-merkle-trees-for-agent-audit-trails]]
- Link: <https://dev.to/t49qnsx7qtkpanks/append-only-merkle-trees-for-agent-audit-trails-5fbb>

## What it says

A short blog post on why an agent's audit log must live somewhere the agent cannot touch: if the agent can rewrite its own record, the record proves nothing. The post describes merkleaudit and a related mnemopay implementation for agent payments, where an agent proposes a transaction through fiscalgate, fiscalgate approves or rejects it on policy, and both the proposal and the decision land in an append-only, hash-chained merkle tree that the agent never writes to. Tampering breaks the chain, and the primitive - append-only, agent-unreachable, hash-chained - directly underpins the EU AI Act Article 12 requirement for automatic recording over the system lifetime.

## Claims drawn from this source

- **An agent that can modify its own audit log makes the log worthless.** The key insight in the post: if the agent can modify its own audit log, the log is worthless.
- **Transactions enter the chain through a policy gate, never from the agent directly.** In merkleaudit, the agent proposes a transaction through fiscalgate; fiscalgate approves or rejects based on policy; both the proposal and the decision get written to the merkle chain.
- **Each chain entry carries a hash of the previous entry.** The merkle chain records the proposal and the decision, with each entry including a hash of the previous entry.
- **The agent never gets write access to the chain.** The mechanism stores the tree in a place the agent itself cannot reach; the agent never gets write access to the chain.
- **Verifying the full chain defeats tampering.** If someone claims the agent did something it did not do - or did not do something it did - you can produce the full chain and verify every hash; tampering breaks the chain.
- **EU AI Act Article 12 makes automatic recording auditable end-to-end.** Article 12 requires automatic recording over the lifetime of the system; if the agent can edit the log, you cannot prove compliance.
- **Cryptographic proofs close the forge-edit-truncate window.** nono's implementation uses cryptographic proofs to verify the record was not forged, edited, or truncated; mnemopay provides the same guarantee, layered on agent payments.
