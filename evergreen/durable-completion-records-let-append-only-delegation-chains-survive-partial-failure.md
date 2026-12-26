---
type: "evergreen"
title: "Durable completion records let append-only delegation chains survive partial failure"
created_at: "2026-12-26T04:10:43Z"
updated_at: "2026-12-26T04:10:43Z"
inputs: ["notes-on-subagent-delegation", "append-only-delegation-records-make-the-full-agent-chain-auditable"]
provenance_urls: ["https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation", "https://datatracker.ietf.org/doc/draft-kuehlewind-audit-architecture/01/", "https://arxiv.org/html/2611.17041", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does an append-only delegation record chain handle partial failures or out-of-order arrival across subagent hops?"]
---

# Durable completion records let append-only delegation chains survive partial failure

Agent synthesis

The append-only delegation chain is only as auditable as its failure-recovery machinery: records that survive partial failure and out-of-order completion carry the reconstruction property, not the record shape alone.

The append-only chain in [[append-only-delegation-records-make-the-full-agent-chain-auditable|the append-only chain evergreen]] reconstructs the authorization in force at any point from ordered commitments, and each hop writes its own record with a shared trace identifier and a reference to the preceding event. In [[notes-on-subagent-delegation|the Hermes delegation source]], background completions are stored in a durable state.db before publishing to the fresh-turn queue, competing consumers take a durable claim, and a restart after completion but before delivery restores the pending event rather than re-delivering it. Within a batch, results are sorted by task index regardless of completion order, so one hop's late arrival cannot reorder the chain.

The recovery machinery handles partial failure explicitly. A child that stalls past the stale threshold (450s idle, 1200s inside a tool) is interrupted with a 120s grace window; one that unwinds in time delivers partial results through the normal completion path, while one that never returns is force-finalized with a terminal stalled event whose metadata mirrors the sync timeout fields. A child that times out having made zero API calls writes a structured diagnostic with its config snapshot, toolsets, and stack traces for the worker and other live threads, and auto-resume continues stopped children with at most two attempts. The delivery side is deliberately at least once: missing handlers, mismatched routes, or full queues leave a completion pending for retry without consuming the durable delivery-attempt budget, and acceptance is never reported as proof that a model turn completed.

No single input names the whole point. [[append-only-delegation-records-make-the-full-agent-chain-auditable|The append-only chain evergreen]] treats the record as the audit unit and never says how a chain survives a partial failure, while [[notes-on-subagent-delegation|the Hermes delegation source]] names the recovery machinery without treating a chain of commitments as the audit unit. The combination is that the chain records the authorizations, and the durable completion store plus task-index ordering are what let a chain be reconstructed even when one hop fails, stalls, or arrives last.

Before trusting a delegation record as the reconstruction of a run, make the completion event durable before publishing it, re-check results against the task index at the parent boundary, and surface a stalled or failed child as its own record instead of a silent gap.

## Where it comes from

- [[notes-on-subagent-delegation|Subagent Delegation]]

## What this builds on

- [[append-only-delegation-records-make-the-full-agent-chain-auditable|Append-only delegation records make the full agent chain auditable]]
