---
title: "harness evolution"
---

Harness evolution is the process of optimizing the harness itself, its tools, feedback, memory, recovery logic and code, using dense execution traces with held-out evaluation kept outside the loop.

**Type:** Concept  
**Also called:** harness-evolution  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/a-fixed-verifier-goes-stale-as-the-harness-evolves|A fixed verifier goes stale as the harness evolves]] — "a harness-evolution system must gate two surfaces before the loop starts"
- [[Evergreen Notes/evolved-harnesses-transfer-to-compact-agents-when-the-state-they-encode-is-frozen-not|Evolved harnesses transfer to compact agents when the state they encode is frozen, not just the model]] — "Harness evolution produces gains that survive distillation and planner swaps"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "Harness evolution adapts on dense execution traces, not on a correctness oracle in the loop"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "Harness evolution turns the harness into the thing being optimized"
- [[Evergreen Notes/held-out-evaluation-gates-harness-evolution-layered-checks-only-guide-it|Held-out evaluation gates harness evolution, layered checks only guide it]] — "Held-out evaluation gates harness evolution, layered checks only guide it"
- [[Source Notes/notes-on-co-evolving-harnesses-and-models-on-policy-correction-helps-weaker-models-catch-up-where|Notes on: Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails]] — "Harness evolution lifts the weaker model from 29.2% to 78.0% mean test success."

## Relations

- contrasts with [[Entities/Concept/held-out-oracle|held-out oracle]] — "Harness evolution adapts on dense execution traces, not on a correctness oracle in the loop: proposers and judges reason over traces and execution-derived proxies, while the held-out oracle stays outside as a post-selection gate." ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- contrasts with [[Entities/Method/parallel-sampling|Parallel Sampling]] — "automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1 without unit tests against Parallel Sampling's 72.3" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- contrasts with [[Entities/Method/sequential-refinement|Sequential Refinement]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1 without unit tests against Parallel Sampling's 72.3, and 69.7 with tests against 82.0, with Sequential Refinement still leading pass@5 at 87.1 against 79.0)." ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- depends on [[Entities/Concept/held-out-evaluation|held-out evaluation]] — "Held-out evaluation gates harness evolution, layered checks only guide it" ([[Evergreen Notes/held-out-evaluation-gates-harness-evolution-layered-checks-only-guide-it|Held-out evaluation gates harness evolution, layered checks only guide it]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- measured by [[Entities/Concept/pass-1|pass@1]] — "automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- measured by [[Entities/Metric/pass-5|pass@5]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1 without unit tests against Parallel Sampling's 72.3, and 69.7 with tests against 82.0, with Sequential Refinement still leading pass@5 at 87.1 against 79.0)." ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
