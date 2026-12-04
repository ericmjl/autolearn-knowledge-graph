---
type: "evergreen"
title: "Agent faithfulness is trace-level: the last turn is judged against the whole history"
created_at: "2026-11-30T10:01:38Z"
updated_at: "2026-11-30T10:01:38Z"
inputs: ["notes-on-faithfulness-evaluator", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does claim-level faithfulness add for agents, not just single-shot QA, where the answer is composed across many tool calls?"]
links: [{"to": "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context", "rel": "extends", "why": "Note A builds on Note B’s claim-level faithfulness approach and adds the agent-specific trace-level unit of evaluation."}]
created: "2026-11-30T10:01:38Z"
date: "2026-11-30"
---
Agent synthesis

Agent faithfulness is trace-level: the last agent turn is judged against the full conversation history, not against a single retrieved context window. A single-shot QA check anchors a response to the documents retrieved for that one turn, but an agent composes its answer across many tool calls, so the thing to check is whether the final claims stay faithful to the prior turns and tool executions that preceded them. The Strands Agents FaithfulnessEvaluator makes that concrete: it evaluates the most recent response against all prior messages and tool executions, scores on a five-level scale (Not At All 0.0, Not Generally 0.25, Neutral/Mixed 0.5, Generally Yes 0.75, Completely Yes 1.0), passes at 0.5, and returns step-by-step reasoning.

The move matters because the failure modes differ by turn. A fabricated claim, a tool result misstated as ground truth, and multi-turn drift are three different bugs, and a holistic 1-to-5 rating cannot tell them apart. The trace-level view also explains why telemetry is a hard prerequisite: without OpenTelemetry capture of every message and tool execution, the judge has nothing to check and returns empty results. A score of 0.5 still passes despite half the claims being fabricated, and a strict judge can mark reasonable inferences as unfaithful, so calibrate the judge against known-fact cases and pair faithfulness with output-quality and tool-parameter evaluators (see: claim-level faithfulness is the actionable check that a grounded model used its context).

The synthesis goes beyond either input: the claim-level faithfulness note tells you a judge must be calibrated and forbidden outside knowledge, and the new source adds that the unit of evaluation for agents is the trace, not the answer. Start with a trace-level faithfulness judge on sampled agent trajectories before trusting any grounded-answer claim, and treat missing traces and the empty-evaluation rate as the canary for a broken harness rather than a broken judge.

## Where it comes from

- [[notes-on-faithfulness-evaluator|Faithfulness evaluator]]

## What this builds on

- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]

## How it relates

- Extends [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]: Note A builds on Note B’s claim-level faithfulness approach and adds the agent-specific trace-level unit of evaluation.

## Entities mentioned

- [[Entities/Concept/agent-faithfulness|Agent faithfulness]] (Concept)
- [[Entities/Concept/fabricated-claim|fabricated claim]] (Concept)
- [[Entities/Concept/multi-turn-drift|multi-turn drift]] (Concept)
- [[Entities/Concept/single-shot-qa-check|single-shot QA check]] (Concept)
- [[Entities/Concept/tool-result-misstated-as-ground-truth|tool result misstated as ground truth]] (Concept)
- [[Entities/Method/trace-level-faithfulness-judge|trace-level faithfulness judge]] (Method)
- [[Entities/Tool/opentelemetry|OpenTelemetry]] (Tool)
- [[Entities/Tool/strands-agents-faithfulnessevaluator|Strands Agents FaithfulnessEvaluator]] (Tool)
- [[Entities/Metric/empty-evaluation-rate|empty-evaluation rate]] (Metric)
- [[Entities/Metric/five-level-scale|five-level scale]] (Metric)
