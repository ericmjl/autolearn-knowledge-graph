---
type: "source-note"
title: "Notes on: Subagent Delegation"
raw: "subagent-delegation"
url: "https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation"
created_at: "2026-12-26T04:04:02Z"
updated_at: "2026-12-26T04:04:02Z"
---

# Notes on: Subagent Delegation

- Source: [[subagent-delegation]]
- Link: <https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation>

## What it says

The Hermes Agent delegation docs specify how parent agents spawn background subagents with isolated context and how results, failures, and resumability are handled. Children start with a fresh conversation whose only context is the goal and context fields the parent passes, plus any workspace project files. Completion is delivered through an at-least-once durable path: background completions are stored in state.db before publishing, competing consumers use a durable claim, and a crash after completion but before delivery restores the pending event. Failures are explicit: timeouts and stalls are detected by a progress-based heartbeat monitor (450s idle, 1200s while inside a tool), the child is interrupted with a 120s grace window, and an unwinding child delivers partial results while a non-returning child is force-finalized with a terminal stalled event. Results within a unit are sorted by task index regardless of completion order, and parallel results re-enter only between the parent's turns. Optional structured output rejects invalid answers with one bounded correction turn, but a contract miss does not discard the child's work. Opt-in auto-resume continues stopped background children with at most two attempts, re-resolving the child's route and refusing duplicate goals.

## Claims drawn from this source

- **Subagents start with isolated context.** Each child gets a fresh conversation with zero knowledge of the parent's history; the context and goal arrive as the subagent's first user message, context first, and the system prompt carries nothing task-specific, so identical prompt prefixes can be shared via prompt cache.
- **Completion delivery is at-least-once and durable.** Background completion events are stored in state.db before publishing to the fresh-turn queue; competing consumers use a durable claim, and a Hermes restart after completion but before delivery restores the pending event and routes it through the same ownership checks. Pending and delivered records are bounded and agent-local; this does not resume child execution after a crash.
- **Failures are explicit, never silent.** A subagent that fails (non-retryable provider error, timeout, crash, or no usable output) returns status failed, error, or timeout with reduced error text; CLI prints a one-line reason, gateway platforms deliver the same line as a chat notice, and the parent's tool-result entry carries the full error text.
- **Stall detection uses a progress-based monitor, not a wall-clock stopwatch.** The monitor samples API-call count, current tool, and last-activity timestamp; children with advancing signals are never touched; a child frozen past the stale threshold (450s idle, 1200s while inside a tool) is interrupted with a 120s grace window, and one that never returns is force-finalized with a terminal stalled event whose metadata mirrors the sync timeout fields.
- **Results are ordered by task index regardless of completion order.** Within a unit, results are sorted by task index to match input order regardless of completion order, with TASK i/N labels index the whole call; dependent tasks must be dispatched sequentially, with the second dispatched after the first returns.
- **Structured output uses one bounded correction turn.** Each task can carry an optional output_schema; on validation failure the parent sends exactly one bounded correction turn carrying the validation errors verbatim with the schema appended again; a contract miss does not discard the child's work, and the result keeps status completed with schema_valid false and the raw final text.
- **Auto-resume is opt-in and bounded.** With delegation.auto_resume enabled the gateway continues stopped background children through the same claim and continue path; at most 2 automatic attempts per child, each counted before it runs, and a child that resumes is told to never repeat a tool call whose result it cannot establish.
- **A zero-call timeout writes a structured diagnostic.** If a subagent times out having made zero API calls, delegate_task writes a structured diagnostic to ~/.hermes/logs/subagent-timeout-<subagent_id>-<timestamp>.log containing the config snapshot, toolsets, prompt and schema sizes, activity summary, and stack traces for the worker and other live threads.
