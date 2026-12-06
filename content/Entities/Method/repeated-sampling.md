---
title: "repeated sampling"
---

Repeated sampling is a technique that runs an evaluation or case multiple times and aggregates the results, used to stabilize unstable runs and make a flip or decision more reliable.

**Type:** Method  
**Also called:** repeat sampling  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "it beats both repeated sampling and standard MCTS past 2^6 generation budget"
- [[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]] — "the new source names the operational fix (repeat sampling, person-gated losses, stability gating, missing results kept out of scoring)"
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "Unstable runs need repeated sampling before a flip is real."
- [[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]] — "AB-MCTS beats repeated sampling and standard MCTS."
- [[Evergreen Notes/repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]] — "It already demands repeat sampling, person-gated losses, and stability gating."

## Relations

- part of [[Entities/Concept/operational-fix|operational fix]] — "the new source names the operational fix (repeat sampling, person-gated losses, stability gating, missing results kept out of scoring)" ([[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]])
- depended on by [[Entities/Concept/flip|flip]] — "Unstable runs need repeated sampling before a flip is real." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- depended on by [[Entities/Concept/gate-design|gate design]] — "Together they show that grader design and gate design are the same discipline: both hide the mismatch between the metric and the decision until repeat sampling, pairing, slice-level accounting, and honest refusal to conclude are in place." ([[Evergreen Notes/repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]])
- depended on by [[Entities/Concept/grader-design|grader design]] — "Together they show that grader design and gate design are the same discipline: both hide the mismatch between the metric and the decision until repeat sampling, pairing, slice-level accounting, and honest refusal to conclude are in place." ([[Evergreen Notes/repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]])
- improved on by [[Entities/Method/ab-mcts|AB-MCTS]] — "AB-MCTS reads an external score at every node and uses Thompson sampling to decide GEN versus refine, and it beats both repeated sampling and standard MCTS past 2^6 generation budget" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improved on by [[Entities/Method/ab-mcts|AB-MCTS]] — "AB-MCTS beats repeated sampling and standard MCTS." ([[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]])
- improved on by [[Entities/Method/ab-mcts-a|AB-MCTS-A]] — "On three MLE-Bench competitions, AB-MCTS-A (Gaussian) beats repeated sampling at larger budgets" ([[Source Notes/notes-on-wider-or-deeper-scaling-llm-inference-time-compute-with-adaptive-branching-tree-search|Notes on: Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
