---
title: "Terminal-Bench 2.0"
---

Terminal-Bench 2.0 is a benchmark used to measure agent success and held-out pass rates.

**Type:** Dataset  
**Also called:** Terminal-Bench 2.1, Terminal-Bench-2  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "lifts Terminal-Bench 2.0 success from 81.8% to 90.2%"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "improves held-out pass rates on Terminal-Bench-2"

## Relations

- used to evaluate [[Entities/Tool/4b-verifier|4B verifier]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- used to evaluate [[Entities/Concept/harness-evolution|harness evolution]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- used to evaluate [[Entities/Method/self-harness|Self-Harness]] — "Self-Harness learns model-specific harness instructions that target different weaknesses of different base models and improves held-out pass rates on Terminal-Bench-2" ([[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
