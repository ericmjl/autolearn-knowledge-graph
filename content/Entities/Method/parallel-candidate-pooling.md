---
title: "Parallel candidate pooling"
---

A method that samples a parallel group of candidate harnesses from one seed prompt, scores them on the same task batch, and contrasts the best and worst to rewrite proposal prompts, giving credit isolation without a critic.

**Type:** Method  
**Also called:** Parallel two-candidate pooling  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]] — "Parallel candidate pooling gives credit isolation without a critic."

## Relations

- improves on [[Entities/Method/sequential-search|Sequential search]] — "Parallel two-candidate pooling beats sequential search and cuts rejected gate rounds by 64%." ([[Source Notes/notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
