---
title: "AB-MCTS"
---

AB-MCTS is a search method that reads an external score at each node, models it with a Bayesian posterior, and uses Thompson sampling to choose between generating a new candidate and refining an existing one.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "AB-MCTS reads an external score at every node and uses Thompson sampling to decide GEN versus refine"
- [[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]] — "AB-MCTS reads an external score at every node, models the score distribution with a Bayesian posterior, and uses Thompson Sampling to decide whether to go wider (generate a new candidate) or go deeper (refine an existing one)."

## Relations

- contrasts with [[Entities/Concept/fixed-branching-factor|fixed branching factor]] — "AB-MCTS buys it node by node by making the branching factor an adaptive posterior, never a constant. Both reject the same fixed branching factor: FoT by activating only the trees that produce valid outputs, AB-MCTS by letting each node choose GEN versus refine." ([[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]])
- evaluated on [[Entities/Dataset/code-contest|Code Contest]] — "AB-MCTS wins on Code Contest and MLE-Bench past 2^6 generation budgets" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- evaluated on [[Entities/Dataset/mle-bench|MLE-Bench]] — "AB-MCTS wins on Code Contest and MLE-Bench past 2^6 generation budgets" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improves on [[Entities/Method/mcts|MCTS]] — "AB-MCTS reads an external score at every node and uses Thompson sampling to decide GEN versus refine, and it beats both repeated sampling and standard MCTS past 2^6 generation budget" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- improves on [[Entities/Method/repeated-sampling|repeated sampling]] — "AB-MCTS reads an external score at every node and uses Thompson sampling to decide GEN versus refine, and it beats both repeated sampling and standard MCTS past 2^6 generation budget" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])
- contrasts with [[Entities/Method/fot|FoT]] — "FoT buys diversity by growing the forest with sparsely activated subtrees and consensus-guided expert decision; AB-MCTS buys it node by node by making the branching factor an adaptive posterior, never a constant." ([[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]])
- improved on by [[Entities/Method/trace|TRACE]] — "TRACE adds a prefix-level refinement that AB-MCTS does not have" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
