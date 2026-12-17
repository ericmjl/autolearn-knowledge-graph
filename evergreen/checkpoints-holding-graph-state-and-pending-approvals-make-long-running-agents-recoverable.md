---
type: "evergreen"
title: "Checkpoints holding graph state and pending approvals make long-running agents recoverable"
created_at: "2026-12-17T09:14:52Z"
updated_at: "2026-12-17T09:14:52Z"
inputs: ["notes-on-long-running-ai-agents-reliability-recovery-and-oversight-intuitionlabs", "reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket"]
provenance_urls: ["https://intuitionlabs.ai/articles/long-running-ai-agents-reliability", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does checkpoint-decomposition look like in practice for long-horizon agents: which checkpoints verify, who verifies them, and how does pass^k get reported per duration bucket in a release gate?"]
---

# Checkpoints holding graph state and pending approvals make long-running agents recoverable

Agent synthesis

Checkpoints holding both graph state and pending approval state are what make long-running agents recoverable, and the per-bucket pass^k profile shows where that durability pays off. In [[notes-on-long-running-ai-agents-reliability-recovery-and-oversight-intuitionlabs|the IntuitionLabs source]], recovery converges on durable, replayable state: LangGraph persists a thread's graph state as checkpoints but an in-memory saver loses it on restart, LangChain's production runtime writes a checkpoint to PostgreSQL after each super-step keyed by a persistent thread identifier, and Microsoft's framework keeps pending approval requests inside the same checkpoint used for crash recovery, so a restored workflow re-emits the request that interrupted it. The same mechanics reject retry-from-the-failure-point in favor of abort, salvage, and restart from a known-good checkpoint, with a cleanly aborted run and partial results treated as a first-class outcome.

[[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|The per-bucket pass^k note]] quantifies why checkpoint payoff is uneven: pass@1 falls from 76.3% at short horizons to 52.1% at very-long, with software engineering collapsing (GDS 0.90 to 0.44) while document processing stays nearly flat (0.74 to 0.71), so checkpoint effort and the release gate should both target the buckets where decay is steepest (see: [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|pass^k must be reported per duration bucket]]). In [[notes-on-long-running-ai-agents-reliability-recovery-and-oversight-intuitionlabs|the IntuitionLabs source]], human-in-the-loop sits inside the checkpoint: Anthropic telemetry across ~1M sampled tool calls found 73% with a human in the loop in some form and only 0.8% of actions irreversible, 87% for minimal-complexity tasks versus 67% for high-complexity, and the Autonomy Index counts the steps completed without intervention, so a pending approval preserved through a crash is an expected edge case, not an orphaned task. Log every tool call to an append-only event store, checkpoint after each substantive unit of work, and gate the release on the very-long per-bucket pass^k number.

## Where it comes from

- [[notes-on-long-running-ai-agents-reliability-recovery-and-oversight-intuitionlabs|Long-Running AI Agents: Reliability, Recovery and Oversight | IntuitionLabs]]

## What this builds on

- [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]]
