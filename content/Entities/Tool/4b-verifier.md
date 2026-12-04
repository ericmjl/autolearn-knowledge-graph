---
title: "4B verifier"
---

A 4B verifier is a small model trained on human-labeled first-mistake annotations that selects among candidate trajectories at test time.

**Type:** Tool  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges"

## Relations

- depends on [[Entities/Dataset/human-labeled-first-mistake-annotations|human-labeled first-mistake annotations]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2% and SWE-Bench Verified from 75.6% to 78.0%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- improves on [[Entities/Tool/frontier-judge|Frontier judge]] — "Frontier judges cannot locate the first mistake, with no model exceeding roughly a third exact match (7.2% to 26.8% on software engineering, 22.7% to 32.3% on computer use), and every judge is biased toward over- or under-flagging at the detection level. A small 4B verifier trained on human-labeled first-mistake annotations beats those judges" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
