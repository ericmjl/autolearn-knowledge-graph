---
type: "evergreen"
title: "Replay scales by recording nondeterminism and causal order"
created_at: "2026-12-26T16:11:46Z"
updated_at: "2026-12-26T16:11:46Z"
inputs: ["notes-on-deterministic-replay-for-nondeterministic-ai-agents", "deterministic-replay-of-stored-traces-keeps-unstructured-dialogue-auditable"]
provenance_urls: ["https://stanleycyang.com/writing/deterministic-replay-ai-agents", "https://www.freecodecamp.org/news/ai-agent-engineers-guide-60-patterns-for-building-autonomous-systems-book/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How does deterministic replay of stored traces scale when agents develop opaque dialects over extended horizons?"]
---

# Replay scales by recording nondeterminism and causal order

Agent synthesis

Offline replay scales by recording every source of observable nondeterminism and the causal order of concurrent branches, not by re-calling the model or the tools. According to [[notes-on-deterministic-replay-for-nondeterministic-ai-agents|the replay source]], replay re-executes orchestration against recorded model responses, tool results, clock reads, random draws, approvals, and initial state, so the same observable decisions can be inspected without repeating external effects. The bundle carries fingerprints of the code revision, model, prompt, tool schemas, policy, and decoding, an initial-state digest, and typed events for clock, randomness, model, tool, approval, and effect outcomes.

In [[deterministic-replay-of-stored-traces-keeps-unstructured-dialogue-auditable|the stored-trace evergreen]], the coordination stays natural-language and free-form while the record underneath stays structured, queryable, and replayable; [[notes-on-deterministic-replay-for-nondeterministic-ai-agents|the replay source]] hardens that record into an event stream with config fingerprints and a typed event log, so a session filters by retry counts and an incident replays from the recorded environment with the model never called (see: [[deterministic-replay-of-stored-traces-keeps-unstructured-dialogue-auditable|stored traces keep unstructured dialogue auditable]]).

At each model or tool request the runner compares the current normalized request to the recorded one and reports the first divergent event: expected and actual request digests, a redacted structured diff, current and recorded code and config fingerprints, and the preceding event ids. Concurrent branches carry a branch identifier and causal parents, and replay follows dependency order rather than accidental wall-clock interleaving, with tie-breaking decisions recorded when first-result-wins logic decides the winner. A continue-after-divergence path may help exploration, but the resulting run is labeled non-canonical because later recorded responses may no longer be valid. OpenTelemetry treats prompt and tool-result content as opt-in, and replay capture deserves the same caution.

Long-running durable agents grow event histories, and immutable segmented logs with snapshots keep the replay verifiable only while enough history remains to verify snapshot provenance. The bundle concentrates prompts, retrieved documents, tool results, approvals, and potentially secrets, so it is treated as sensitive production data: minimum content, redacted or tokenized secrets, encrypted payloads, tenant isolation, signed segments, and expiry. A recorded path proves the harness and the orchestration logic, not that a changed model will behave the same, so fresh live trials stay a separate evaluation. Instrument replay before a second agent arrives: a typed event bundle, divergence reports at the first boundary, causal order for branches, segmented history with snapshot provenance, and fresh live trials kept separate from the recorded path.

## Where it comes from

- [[notes-on-deterministic-replay-for-nondeterministic-ai-agents|Deterministic Replay for Nondeterministic AI Agents]]

## What this builds on

- [[deterministic-replay-of-stored-traces-keeps-unstructured-dialogue-auditable|Deterministic replay of stored traces keeps unstructured dialogue auditable]]
