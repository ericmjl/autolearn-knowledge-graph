---
type: "source-note"
title: "Notes on: Deterministic Replay for Nondeterministic AI Agents"
raw: "deterministic-replay-for-nondeterministic-ai-agents"
url: "https://stanleycyang.com/writing/deterministic-replay-ai-agents"
created_at: "2026-12-26T16:03:34Z"
updated_at: "2026-12-26T16:03:34Z"
---

# Notes on: Deterministic Replay for Nondeterministic AI Agents

- Source: [[deterministic-replay-for-nondeterministic-ai-agents]]
- Link: <https://stanleycyang.com/writing/deterministic-replay-ai-agents>

## What it says

The article separates three replay modes: inspection, offline replay, and live re-execution, and shows how to record everything an orchestrator depends on so an offline replay can reproduce the run without repeating external effects. Its central claim is that replay should re-execute orchestration against recorded model responses, tool results, clock reads, random draws, approvals, and initial state, not re-call a live model or a live tool.

## Claims drawn from this source

- **Replay is inspection, not live re-execution.** The article defines re-executing orchestration against recorded model responses, tool results, time, randomness, approvals, and initial state so the same observable decisions can be inspected without repeating external effects.
- **Three replay modes answer different questions.** Teams often call all of these replay, but they answer different questions; only the middle mode should promise deterministic behavior, and only within a specified event contract.
- **A replay bundle needs more than the prompt.** The bundle carries format version, run id, start time, config fingerprints for code revision, model, prompt digest, tool schema digest, policy digest, and decoding, an initial state digest, and a list of typed events (clock, random, model, tool, approval, effect).
- **Temperature zero is not a replay mechanism.** Provider infrastructure, model aliases, safety layers, and request handling can change; recording the response is the reliable boundary.
- **Offline replay must run without production credentials.** Construct the offline runner without network credentials, production DNS access, writable mounts, or real message queues, and stop with a divergence rather than improvising on an unrecorded effect.
- **Divergence is detected at the first boundary.** At each model or tool request, compare the current normalized request to the recorded request and report the first divergent event sequence, expected and actual digests, a redacted structured diff, and current and recorded code/config fingerprints.
- **Concurrency needs causal ordering, not wall-clock order.** Assign each event a branch identifier and causal parents, replay dependency order, and record tie-breaking decisions made by first-result-wins logic.
- **Recorded responses are not proof that a changed model will behave similarly.** After reproducing a failure, identify the minimal causal slice, replace personal and proprietary content, create an isolated fixture, and encode the expected outcome and forbidden effects, then run the recorded path to verify the harness and separate fresh trials to test the fix.
