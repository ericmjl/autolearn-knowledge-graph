---
type: "source-note"
title: "Notes on: The Silent Failure Problem in Agentic AI: Why Your Success Metrics Are Hiding Broken Tool Calls"
raw: "the-silent-failure-problem-in-agentic-ai-why-your-success-metrics-are-hiding-broken-tool"
url: "https://www.bigyan.dev/blog/silent-failure-agentic-ai-success-metrics/"
created_at: "2026-12-15T09:02:59Z"
updated_at: "2026-12-15T09:02:59Z"
---

# Notes on: The Silent Failure Problem in Agentic AI: Why Your Success Metrics Are Hiding Broken Tool Calls

- Source: [[the-silent-failure-problem-in-agentic-ai-why-your-success-metrics-are-hiding-broken-tool]]
- Link: <https://www.bigyan.dev/blog/silent-failure-agentic-ai-success-metrics/>

## What it says

The author of this post traces how production agents fail quietly: a generative model inside the control loop improvises its way past rejected tool calls, empty results, and half-finished work instead of halting, so aggregate success metrics stay green while the system fails constantly. The fix is to instrument the trajectory rather than the endpoints: log every tool call, separate task completion from grounded success, and make consequential actions fail closed.

## Claims drawn from this source

- **Agents fail open, not closed.** Traditional components fail loudly with exceptions and 503s, but an agent's default behavior in the face of failure is to keep going and produce something, because the model's training objective is to produce a plausible continuation no matter what happened.
- **Aggregate success rate is anticorrelated with the truth.** Boundary metrics (request in, response out) treat the trajectory as a black box, and a run with eight tool calls, three rejections, and hallucinated recovery looks identical at the boundary to a fully successful run.
- **Silent failures form a taxonomy.** The swallowed rejection, the empty-result hallucination, the partial completion, and the compensating retry storm are the four named shapes.
- **Silent failure gets worse as models improve.** A weak model shows visibly broken output; a strong model produces beautifully coherent output built on swallowed errors, so improvisation gets more convincing as capability rises.
- **Completion and success must be tracked separately.** Task completion only means the agent stopped and emitted a response; success means the response was grounded in successful tool calls, and the gap between the two is the silent-failure rate.
- **Consequential actions must fail closed.** For tool calls with real side effects, the system rather than the model must decide what happens on failure, wrapping consequential actions in idempotency and explicit failure semantics.
- **Alert on shape, not just volume.** A sudden shift in tool-call outcomes (more empties, more rejections, more retries per task) is a leading indicator of degradation that fires before the completion rate ever moves.
