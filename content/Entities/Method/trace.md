---
title: "TRACE"
---

TRACE is a method for multi-turn agentic loops that models each thought-action-observation step as a node and allocates budget to prompt roots and turn-level prefixes.

**Type:** Method  
**Also called:** traces  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "TRACE extends the same principle to the multi-turn setting"
- [[Evergreen Notes/agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]] — "attach sampled LLM-as-a-judge scores to traces"

## Relations

- evaluated on [[Entities/Dataset/multi-hop-qa|Multi-Hop QA]] — "TRACE reports +2.8 points on Qwen3-14B Multi-Hop QA" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improves on [[Entities/Method/ab-mcts|AB-MCTS]] — "TRACE adds a prefix-level refinement that AB-MCTS does not have" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
