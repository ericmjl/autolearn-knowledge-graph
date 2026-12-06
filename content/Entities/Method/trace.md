---
title: "TRACE"
---

TRACE is a multi-turn agentic reinforcement-learning method that treats each thought-action-observation turn as a semantically distinct node and allocates rollout budget to prompt roots and turn-level prefixes under a mixed-reward contrast principle.

**Type:** Method  
**Also called:** traces  
**Mentioned in:** 10 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "TRACE extends the same principle to the multi-turn setting"
- [[Evergreen Notes/agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]] — "collect four streams instead of one (traces, metrics, logs and evaluations)"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "TTHE evolves a population of candidate harnesses on each unlabeled batch, with three proposer roles (conservative repair, exploratory, adversarial) and a judge that selects on traces plus proxies"
- [[Source Notes/notes-on-agent-observability-patterns-for-production-ai-agents-mlflow|Notes on: Agent Observability Patterns for Production AI Agents \| MLflow]] — "with traces and metrics but no evaluation"
- [[Source Notes/notes-on-benchmarking-reward-hack-detection-in-code-environments-via-contrastive-analysis|Notes on: Benchmarking Reward Hack Detection in Code Environments via Contrastive Analysis]] — "TRACE (Testing Reward Anomalies in Code Environments), an ICML 2026 benchmark from Deshpande, Kannappan, and Qian, introduces a 54-category taxonomy of reward exploits across 517 synthetically curated, human-verified trajectories for code-based RL."
- [[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]] — "TRACE targets multi-turn agentic reinforcement learning"
- [[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]] — "The strongest judges lose 10.7 to 15.9 accuracy points on MALT and TRACE, the two multi-turn tool-use trajectory sources."
- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "emit a trace on every request"
- [[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]] — "a failure becomes a trace, the trace becomes a test case"
- [[Evergreen Notes/reward-hack-detection-benchmarks-change-the-number-you-trust|Reward-hack detection benchmarks change the number you trust]] — "On TRACE, the best frontier model reaches 63% detection in a contrastive anomaly-detection setting"

## Relations

- evaluated on [[Entities/Dataset/function-calling|Function Calling]] — "Across Mathematical Reasoning, Multi-Hop QA, and Function Calling, TRACE improves accuracy at equal sampling cost" ([[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]])
- evaluated on [[Entities/Dataset/mathematical-reasoning|Mathematical Reasoning]] — "Across Mathematical Reasoning, Multi-Hop QA, and Function Calling, TRACE improves accuracy at equal sampling cost" ([[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]])
- evaluated on [[Entities/Dataset/multi-hop-qa|Multi-Hop QA]] — "TRACE reports +2.8 points on Qwen3-14B Multi-Hop QA" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- evaluated on [[Entities/Dataset/multi-hop-qa|Multi-Hop QA]] — "Across Mathematical Reasoning, Multi-Hop QA, and Function Calling, TRACE improves accuracy at equal sampling cost" ([[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]])
- improves on [[Entities/Method/ab-mcts|AB-MCTS]] — "TRACE adds a prefix-level refinement that AB-MCTS does not have" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improves on [[Entities/Method/competitive-baselines|competitive baselines]] — "TRACE improves accuracy at equal sampling cost, e.g. +2.8 points on Qwen3-14B Multi-Hop QA over competitive baselines" ([[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "Across Mathematical Reasoning, Multi-Hop QA, and Function Calling, TRACE improves accuracy at equal sampling cost" ([[Source Notes/notes-on-paper-page-trace-a-unified-rollout-budget-allocation-framework-for-efficient-agentic|Notes on: Paper page - TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning]])
- part of [[Entities/Concept/four-telemetry-streams|four telemetry streams]] — "collect four telemetry streams (traces, metrics, logs, evaluations) rather than one" ([[Source Notes/notes-on-agent-observability-patterns-for-production-ai-agents-mlflow|Notes on: Agent Observability Patterns for Production AI Agents \| MLflow]])
- depended on by [[Entities/Dataset/golden-dataset|Golden dataset]] — "a failure becomes a trace, the trace becomes a test case, the test case joins a curated golden dataset" ([[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
