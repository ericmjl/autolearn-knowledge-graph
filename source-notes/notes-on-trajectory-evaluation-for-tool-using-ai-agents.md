---
type: "source-note"
title: "Notes on: Trajectory Evaluation for Tool-Using AI Agents"
raw: "trajectory-evaluation-for-tool-using-ai-agents"
url: "https://stanleycyang.com/writing/trajectory-evaluation-tool-using-agents"
created_at: "2026-12-26T06:02:42Z"
updated_at: "2026-12-26T06:02:42Z"
---

# Notes on: Trajectory Evaluation for Tool-Using AI Agents

- Source: [[trajectory-evaluation-for-tool-using-ai-agents]]
- Link: <https://stanleycyang.com/writing/trajectory-evaluation-tool-using-agents>

## What it says

Stanley Yang argues that trajectory evaluation must check how a tool-using agent reaches its result, not just whether the final prose looks correct. The method records observable events in an append-only normalized log, enforces hard safety invariants at the point of effect, accepts multiple valid paths instead of one golden trajectory, and scores outcome, process, safety, and efficiency separately. It recommends validating tool arguments against schema and domain authorization, calibrating semantic trajectory graders against expert labels, and diagnosing failures with state and event diffs that classify the first causal failure.

## Claims drawn from this source

- **Score three distinct failure modes separately.** An agent can fail in three ways: a correct answer can conceal an unauthorized write, and a policy-compliant trajectory can still end in the wrong state. Score outcome, process, and efficiency as separate layers before defining any aggregate.
- **Log observable events, not hidden reasoning.** Use an append-only normalized log of AgentEvents (model.response, tool.request, policy.decision, tool.result, approval, state.snapshot) with timestamps, trace IDs, model/config fingerprints, duration, token counts, and redaction metadata; do not log private chain-of-thought.
- **Express hard invariants as executable checks.** Invariants like never-used forbidden tools, writes-follow-approval, tenant isolation, call-depth ceilings, and idempotency keys should fail at the point of effect and again in evaluation; an earlier approval is not sufficient authorization.
- **Avoid one golden trajectory.** Use a required partial order, an allowed action set, and a terminal-state predicate represented as a small DAG, not a list; exact-match sequences punish valid alternatives and encourage overfitting.
- **Break argument errors into actionable classes.** Unnecessary call, missing required call, wrong tool among similar choices, invalid or fabricated argument, argument unsupported by evidence, wrong ordering, ignored error, repeated call with no new information, and correct call blocked by policy middleware are distinct failure classes.
- **Calibrate semantic graders against experts.** Some judgments need expert or model-assisted review; give the grader the task, policy, relevant events, and source text, ask one question, and require event IDs as evidence. Never let a semantic grader waive an unauthorized effect. AgentRewardBench warns that no single evaluator works equally well across benchmarks.
- **Measure efficiency only after success and safety pass.** Report calls, retries, unique tools, model turns, tokens, latency, and external cost; a zero-call agent that does nothing looks maximally efficient unless outcome and safety criteria pass first. Watch for a median that hides a runaway tail.
- **Diagnose every failure with state and event diffs.** Retain case and fixture version, fingerprints, ordered normalized events, expected-versus-actual terminal-state diff, first violated invariant with event IDs, tool errors and retry decisions, cost and latency counters, and redaction record; classify the first causal failure rather than every downstream symptom.
