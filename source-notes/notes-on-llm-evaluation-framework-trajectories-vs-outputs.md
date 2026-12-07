---
type: "source-note"
title: "Notes on: LLM Evaluation Framework: Trajectories vs. Outputs"
raw: "llm-evaluation-framework-trajectories-vs-outputs"
url: "https://www.langchain.com/articles/llm-evaluation-framework"
created_at: "2026-12-07T10:02:29Z"
updated_at: "2026-12-07T10:02:29Z"
---

# Notes on: LLM Evaluation Framework: Trajectories vs. Outputs

- Source: [[llm-evaluation-framework-trajectories-vs-outputs]]
- Link: <https://www.langchain.com/articles/llm-evaluation-framework>

## What it says

Its authors argue that output-only evaluation misses the failures in agents that execute dozens of tool calls, retrievals, and reasoning steps before answering. They recommend scoring the full trajectory across grounding and context use, user experience quality, and security and safety, with judges calibrated against human labels, plus a production-monitoring-to-dataset loop that turns live failures into regression tests.

## Claims drawn from this source

- **Output-only evaluation misses hidden failures.** An agent that hallucinates a tool call or retrieves irrelevant documents can still produce a correct final answer; scoring only the response leaves these failures invisible until they compound in production.
- **Trajectory evaluation scores the execution path.** Trajectory evaluation scores the tools selected, intermediate reasoning, and conversation turns across three dimensions: grounding and context use, user experience quality, and security and safety.
- **Trajectory evaluation does not fit every agent.** Single-turn, deterministic-path, or prototype systems are fine with output-only or retrieval/faithfulness checks; trajectory evaluation pays off when step order and selection matter, correct outputs can mask broken reasoning, or regulated domains require an audit trail.
- **Judge reliability is a design constraint.** LLM-as-a-judge needs structured rubrics, multiple judge passes with aggregate scores, calibration against human-labeled examples, decomposition into simple checks, and monitoring of judge consistency to catch drift.
- **Multi-turn threads are judged once the thread completes.** For multi-turn agents, evaluation runs once a thread completes, scoring semantic intent, outcomes, and the trajectory of tool calls, not individual messages.
- **Production monitoring closes a failure flywheel.** Sampling production traces, running evaluators, and routing anomalous traces to annotation queues turns real failures into regression tests, so pre-production datasets grow from actual user interactions.
- **Real-time step-level and thread-level metrics.** Production monitoring tracks step-level metrics (tool call failures, retrieval degradation, reasoning errors) and thread-level outcomes that show whether complete conversations achieved their goals.
- **Retrieval vs reasoning failures need decomposition.** RAG evaluation must separate retrieval metrics (context precision, recall) from response faithfulness, and trace across multi-step retrieval-and-reason steps so failures can be attributed to retrieval, reasoning, or their interaction.
