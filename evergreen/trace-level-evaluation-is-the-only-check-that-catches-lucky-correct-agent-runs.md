---
type: "evergreen"
title: "Trace-level evaluation is the only check that catches lucky-correct agent runs"
created_at: "2026-12-07T10:05:33Z"
updated_at: "2026-12-07T10:05:33Z"
inputs: ["notes-on-llm-evaluation-framework-trajectories-vs-outputs", "agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When does trace-level faithfulness evaluation diverge from claim-level evaluation, and which should a team trust for long agent trajectories?"]
---

# Trace-level evaluation is the only check that catches lucky-correct agent runs

Agent synthesis

Trace-level evaluation is the only check that sees a correct final answer hiding broken reasoning. An agent runs dozens of tool calls, retrievals, and reasoning steps before it answers, and scoring only the response leaves those steps invisible. In [[notes-on-llm-evaluation-framework-trajectories-vs-outputs|the trajectory-evaluation source]], the failure mode is concrete: a hallucinated tool call, an irrelevant retrieval, or a skipped verification step can all produce the right final answer. In [[agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history|the trace-level faithfulness note]], the same move appears one level down, judging the last turn against the whole history because a fabricated prior turn composes into a plausible final answer.

The two levels catch different things. In [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|the claim-level faithfulness note]], the check asks whether each sentence is supported by the retrieved context, and it localizes one unsupported clause inside an otherwise correct answer. Trajectory evaluation asks whether the right tools were selected, whether the right documents were retrieved at the right step, and whether the conversation achieved the user's goal across all turns. In [[notes-on-llm-evaluation-framework-trajectories-vs-outputs|the trajectory-evaluation source]], the divergence condition is named: trajectory checks pay off when step order or selection matters, when correct outputs can mask broken reasoning, or when a regulated domain requires an audit trail, while output-only checks suffice for single-turn apps, deterministic paths, and early prototypes.

Both levels share one judge problem. In [[notes-on-llm-evaluation-framework-trajectories-vs-outputs|the trajectory-evaluation source]], LLM-as-a-judge needs structured rubrics, multiple judge passes with aggregate scores, calibration against human-labeled examples, and consistency monitoring to catch drift. In [[agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history|the trace-level faithfulness note]], the same failure appears from the trace side: a 0.5 faithfulness score still passes despite half the claims being fabricated, and missing traces leave the judge blind. The synthesis is layered: trajectory evaluation gates the whole run, claim-level checks gate the prose, and production monitoring feeds the failures back into a regression dataset.

Add trajectory evaluation once the workflow stabilizes, starting with the critical steps whose order matters, and keep claim-level judges calibrated per domain. Run both on sampled production traces: step-level metrics catch tool-call failures and reasoning errors, thread-level outcomes show whether the conversation achieved its goal, and anomalous traces flow into annotation queues as new regression tests. (see: [[agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history|agent faithfulness is trace-level]])

## Where it comes from

- [[notes-on-llm-evaluation-framework-trajectories-vs-outputs|LLM Evaluation Framework: Trajectories vs. Outputs]]

## What this builds on

- [[agent-faithfulness-is-trace-level-the-last-turn-is-judged-against-the-whole-history|Agent faithfulness is trace-level: the last turn is judged against the whole history]]
- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]
