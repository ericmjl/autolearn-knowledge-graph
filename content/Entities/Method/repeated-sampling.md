---
title: "repeated sampling"
---

**Type:** Method  
**Also called:** repeat sampling  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "it beats both repeated sampling and standard MCTS past 2^6 generation budget"
- [[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]] — "the new source names the operational fix (repeat sampling, person-gated losses, stability gating, missing results kept out of scoring)"
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "Unstable runs need repeated sampling before a flip is real."

## Relations

- part of [[Entities/Concept/operational-fix|operational fix]] — "the new source names the operational fix (repeat sampling, person-gated losses, stability gating, missing results kept out of scoring)" ([[Evergreen Notes/eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]])
- depended on by [[Entities/Concept/flip|flip]] — "Unstable runs need repeated sampling before a flip is real." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- improved on by [[Entities/Method/ab-mcts|AB-MCTS]] — "AB-MCTS reads an external score at every node and uses Thompson sampling to decide GEN versus refine, and it beats both repeated sampling and standard MCTS past 2^6 generation budget" ([[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
