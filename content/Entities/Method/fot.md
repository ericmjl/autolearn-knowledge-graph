---
title: "FoT"
---

FoT is a reasoning method that grows a forest of parallel reasoning trees rather than deepening one tree, using sparse activation, dynamic self-correction and consensus-guided expert decision.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]] — "This refines the FoT finding that diversity of reasoning trees beats deeper search in one tree."
- [[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]] — "FoT (Huawei Noah's Ark Lab) does not claim that adding more ToT leaf nodes helps"

## Relations

- contrasts with [[Entities/Method/ab-mcts|AB-MCTS]] — "FoT buys diversity by growing the forest with sparsely activated subtrees and consensus-guided expert decision; AB-MCTS buys it node by node by making the branching factor an adaptive posterior, never a constant." ([[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]])
- contrasts with [[Entities/Concept/fixed-branching-factor|fixed branching factor]] — "Both reject the same fixed branching factor: FoT by activating only the trees that produce valid outputs, AB-MCTS by letting each node choose GEN versus refine." ([[Evergreen Notes/adaptive-width-beats-fixed-depth-once-the-test-time-budget-grows|Adaptive width beats fixed depth once the test-time budget grows]])
- proposed by [[Entities/Organization/huawei-noah-s-ark-lab|Huawei Noah's Ark Lab]] — "FoT (Huawei Noah's Ark Lab) does not claim that adding more ToT leaf nodes helps" ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
