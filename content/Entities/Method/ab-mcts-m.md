---
title: "AB-MCTS-M"
---

AB-MCTS-M is an adaptive-branching tree-search variant that uses a mixed-effects model with a random intercept per generated-then-refined group, converging faster on limited budgets.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]] — "while AB-MCTS-M (a mixed-effects model per generated-and-refined group) converges faster on limited budgets"
- [[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]] — "AB-MCTS-M uses a mixed-effects model with a random intercept per generated-then-refined group"

## Relations

- evaluated on [[Entities/Dataset/mle-bench|MLE-Bench]] — "On three MLE-Bench competitions, AB-MCTS-A (Gaussian) beats repeated sampling at larger budgets; AB-MCTS-M converges faster for limited budgets and scores competitively." ([[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]])
- contrasts with [[Entities/Method/ab-mcts-a|AB-MCTS-A]] — "The AB-MCTS-A variant (aggregating refinements under a CONT node, Beta prior for bounded scores) wins at larger budgets, while AB-MCTS-M (a mixed-effects model per generated-and-refined group) converges faster on limited budgets." ([[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]])
- contrasts with [[Entities/Method/ab-mcts-a|AB-MCTS-A]] — "AB-MCTS-A is stronger at larger budgets while AB-MCTS-M converges faster early." ([[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
