---
title: "variance root-cause tree"
---

A variance root-cause tree is a method for decomposing flaky judge-score variance into branches for candidate data, judge execution, rubric and prompt, parsing, orchestration, and decision policy, with a trace field and isolation experiment at each leaf.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci|Notes on: Debugging Flaky LLM-as-a-Judge Scores in CI]] — "A variance root-cause tree with trace fields and isolation experiments beats a single generic root cause."
- [[Evergreen Notes/quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers|Quarantine and attribution turn flaky judge scores into named failure layers]] — "builds a variance root-cause tree across candidate data, judge execution, rubric and prompt, parsing, orchestration, and decision policy."

## Relations

- improves on [[Entities/Concept/single-generic-root-cause|single generic root cause]] — "A variance root-cause tree with trace fields and isolation experiments beats a single generic root cause." ([[Source Notes/notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci|Notes on: Debugging Flaky LLM-as-a-Judge Scores in CI]])
- part of [[Entities/Method/stabilization-recipe|stabilization recipe]] — "The stabilization recipe freezes the failing CI evidence first, then builds a variance root-cause tree, runs a controlled repeat matrix" ([[Source Notes/notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci|Notes on: Debugging Flaky LLM-as-a-Judge Scores in CI]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
