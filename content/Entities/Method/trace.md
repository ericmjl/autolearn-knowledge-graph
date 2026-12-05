---
title: "TRACE"
---

TRACE is a method that allocates budget across multi-turn agentic rollouts, modeling each thought-action-observation step as a semantically distinct node; the name is also used for an ICML 2026 benchmark of reward-hack detection in code-based RL.

**Type:** Method  
**Also called:** traces  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "TRACE extends the same principle to the multi-turn setting"
- [[Evergreen Notes/agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]] — "collect four streams instead of one (traces, metrics, logs and evaluations)"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "TTHE evolves a population of candidate harnesses on each unlabeled batch, with three proposer roles (conservative repair, exploratory, adversarial) and a judge that selects on traces plus proxies"
- [[Source Notes/notes-on-agent-observability-patterns-for-production-ai-agents-mlflow|Notes on: Agent Observability Patterns for Production AI Agents \| MLflow]] — "with traces and metrics but no evaluation"
- [[Source Notes/notes-on-benchmarking-reward-hack-detection-in-code-environments-via-contrastive-analysis|Notes on: Benchmarking Reward Hack Detection in Code Environments via Contrastive Analysis]] — "TRACE (Testing Reward Anomalies in Code Environments), an ICML 2026 benchmark from Deshpande, Kannappan, and Qian, introduces a 54-category taxonomy of reward exploits across 517 synthetically curated, human-verified trajectories for code-based RL."

## Relations

- evaluated on [[Entities/Dataset/multi-hop-qa|Multi-Hop QA]] — "TRACE reports +2.8 points on Qwen3-14B Multi-Hop QA" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improves on [[Entities/Method/ab-mcts|AB-MCTS]] — "TRACE adds a prefix-level refinement that AB-MCTS does not have" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- part of [[Entities/Concept/four-telemetry-streams|four telemetry streams]] — "collect four telemetry streams (traces, metrics, logs, evaluations) rather than one" ([[Source Notes/notes-on-agent-observability-patterns-for-production-ai-agents-mlflow|Notes on: Agent Observability Patterns for Production AI Agents \| MLflow]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
