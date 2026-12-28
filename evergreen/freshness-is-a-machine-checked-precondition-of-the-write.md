---
type: "evergreen"
title: "Freshness is a machine-checked precondition of the write"
created_at: "2026-12-28T19:05:22Z"
updated_at: "2026-12-28T19:05:22Z"
inputs: ["notes-on-how-to-stop-an-ai-agent-from-acting-on-stale-data", "lineage-validity-not-state-freshness-authorizes-an-action"]
provenance_urls: ["https://allainews.net/how-to-stop-an-ai-agent-from-acting-on-stale-data/", "https://arxiv.org/html/2609.03340v1", "https://en.wikipedia.org/wiki/Agent", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How should a goal-directed agent treat external-source staleness: does the loop re-read the source every step, or only when it looks stale, and what signal detects staleness?"]
---

# Freshness is a machine-checked precondition of the write

Agent synthesis

Freshness is a machine-checked precondition of the write, not of the step. An agent may reason over cached context for speed, but a consequential action is gated on evidence the model cannot override. In [[notes-on-how-to-stop-an-ai-agent-from-acting-on-stale-data|the stale-data guide]], freshness is attached to the action being authorized: a customer-support agent can summarize a policy page indexed yesterday, but a payment agent should not refund an order based on a cached status when the order system can be queried live.

The mechanism is an evidence contract that deterministic code evaluates before the action runs. Every decision-relevant fact carries a source identifier, retrieved_at time, source_updated_at time when available, version or ETag, effective_from and effective_to dates, and an authority class, never a single fresh Boolean. Freshness windows attach to the action rather than the agent: a customer name may be safe to reuse for hours, inventory needs minute-level checks, and a fraud score needs seconds. Before an irreversible write, the agent re-fetches the current state, compares it against the planning state, and rejects or recomputes on mismatch, using optimistic concurrency, a current_version check, or a canonical hash.

The signal that detects staleness is the source-to-index lag, not the time since the agent read the index. A source that changed at 12:00, a connector that fetched at 12:03, an index that completed at 12:07, and an agent that retrieved at 12:08 leaves a visible one-minute retrieval age with an eight-minute lag behind it. Measure source_updated_at values, sync-job health, and effective dates, and monitor the lag, not only the retrieval timestamp. In [[lineage-validity-not-state-freshness-authorizes-an-action|the lineage-validity note]], the action boundary re-reads the declared dependency set at execution time and fails closed on incomplete validation; In [[notes-on-how-to-stop-an-ai-agent-from-acting-on-stale-data|the stale-data guide]], the evidence-side reasons require the boundary to run that check as a freshness precondition, not only as a lineage check.

The two halves agree: the loop stays fast because it reasons over read-time context, and the write stays honest because the boundary re-reads the system of record. Where the check runs is architecture; what the check costs is latency, so selective refresh for high-impact reads and aggressive caching for stable data is the right split. Keep the cache, gate the write, and treat a failed freshness check as a failed precondition, not a best-effort attempt. (see: [[lineage-validity-not-state-freshness-authorizes-an-action|action boundary check]])

## Where it comes from

- [[notes-on-how-to-stop-an-ai-agent-from-acting-on-stale-data|How to Stop an AI Agent From Acting on Stale Data]]

## What this builds on

- [[lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]]
