---
type: "evergreen"
title: "Authority records, not traces, decide what stays per-agent at delegation boundaries"
created_at: "2027-01-01T20:04:36Z"
updated_at: "2027-01-01T20:04:36Z"
inputs: ["notes-on-multi-agent-observability-a-guide-to-interaction-level-visibility", "interim-monitoring-across-delegation-hops-rests-on-trace-continuity-and-per-agent"]
provenance_urls: ["https://www.band.ai/guides/multi-agent-observability", "https://blog.sentry.io/scaling-observability-for-multi-agent-ai-systems/", "https://arxiv.org/html/2602.09433", "https://www.armosec.io/blog/detecting-intent-drift-in-ai-agents-with-runtime-behavioral-data/", "https://arxiv.org/abs/2601.04170", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://arxiv.org/html/2505.24201v1"]
refutation_status: "untested"
answers_questions: ["How does trace continuity across delegation hops interact with per-agent cost attribution, and what does the bootstrap effect mean for deciding when to roll up versus keep per-agent spans?"]
---

# Authority records, not traces, decide what stays per-agent at delegation boundaries

Agent synthesis

Trace continuity and per-agent spans answer what happened, but neither answers who authorized it, and that gap decides what stays per-agent at a delegation boundary. In [[notes-on-multi-agent-observability-a-guide-to-interaction-level-visibility|the interaction-layer source]], the W3C traceparent header carries only trace and parent identifiers, so a trace can show that dispatch ran because fault detection called it while never showing whether dispatch was permitted to book a truck roll. Authority and causality are separate facts, with only one in the trace.

The authority record is the missing layer. Per [[notes-on-multi-agent-observability-a-guide-to-interaction-level-visibility|the interaction-layer source]], every delegation edge needs the delegating agent, the receiving agent, the granted scope, the constraint and expiry, and the origin of the authority. Context degrades by omission, one hop dropping what the next needed; authority degrades by inheritance, each hop passing down a grant broader than the work in front of it. A region scope inherited from an approval for a different ring is valid but stale, and every call returns 200, which is exactly the wrong-exchange failure a per-agent latency rollup cannot see.

The sampling rule for the roll-up decision: sample the LLM call layer when volume forces it, keep every delegation record and authority grant, and retain interaction records longer than trace retention, because a sampler discards the rare path that caused the incident and a thirty-day window misses scopes that keep working on tasks granted for a different ring. In [[interim-monitoring-across-delegation-hops-rests-on-trace-continuity-and-per-agent|the interim-monitoring note]], trace continuity is fixed by attributing latency, token usage, model version, and output signal to each agent individually instead of rolling it up to the orchestrator. The interaction layer adds the half a per-agent rollup cannot survive, per-hop authority inheritance, so a receiving agent needs the same chain identity plus the grant per hop, not a per-hop score. Keep the delegation record granular even when the LLM span is sampled, keep the interaction record tied to the task identifier across the four layers, and retain it past the trace retention window.

## Where it comes from

- [[notes-on-multi-agent-observability-a-guide-to-interaction-level-visibility|Multi-Agent Observability: A Guide to Interaction-Level Visibility]]

## What this builds on

- [[interim-monitoring-across-delegation-hops-rests-on-trace-continuity-and-per-agent|Interim monitoring across delegation hops rests on trace continuity and per-agent attribution]]
