---
title: "Gold-set drift"
---

Gold-set drift is a failure mode where labeled reference cases rot while the eval harness stays pinned, signaled by label flip rate, Jensen-Shannon divergence, and kappa decay; two of three trips makes the next bake-off uninterpretable.

**Type:** Concept  
**Also called:** Gold set drift  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model|Gold-set drift signals re-baseline the eval itself, not just the model]] — "Gold-set drift signals re-baseline the eval itself, not just the model"
- [[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]] — "Gold set drift has three measurable signals."

## Relations

- contrasts with [[Entities/Concept/harness-drift|Harness drift]] — "Gold set drift differs from harness drift." ([[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]])
- measured by [[Entities/Metric/jensen-shannon-divergence|Jensen-Shannon divergence]] — "Gold set drift has three measurable signals. Label flip rate on a blind relabel 30 days later (under 8 percent healthy), Jensen-Shannon divergence between gold intents and 14 days of production intents (under 0.4 healthy)" ([[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]])
- measured by [[Entities/Metric/label-flip-rate|Label flip rate]] — "Gold set drift has three measurable signals. Label flip rate on a blind relabel 30 days later (under 8 percent healthy)" ([[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
