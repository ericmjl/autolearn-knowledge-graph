---
title: "false negatives"
---

False negatives are misses where work that should pass is marked as failed or an error is not detected; they dominate grader gaps and can be cut by hard-max aggregation.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-how-public-evals-work-and-fail-and-what-should-change|Notes on: How Public Evals Work and Fail, and What Should Change]] — "**False negatives dominate grader gaps.**"
- [[Source Notes/notes-on-inspect-cyber|Notes on: Inspect Cyber]] — "produce false negatives"
- [[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]] — "cuts long-context false negatives to 1.7%"

## Relations

- measures [[Entities/Method/multimax|MultiMax]] — "MultiMax replaces the softmax average with a per-head hard max and cuts long-context false negatives to 1.7%" ([[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
