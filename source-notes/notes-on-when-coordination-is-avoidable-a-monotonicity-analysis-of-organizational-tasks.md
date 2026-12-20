---
type: "source-note"
title: "Notes on: When Coordination Is Avoidable: A Monotonicity Analysis of Organizational Tasks"
raw: "when-coordination-is-avoidable-a-monotonicity-analysis-of-organizational-tasks"
url: "https://arxiv.org/html/2602.18673"
created_at: "2026-12-20T05:02:30Z"
updated_at: "2026-12-20T05:02:30Z"
---

# Notes on: When Coordination Is Avoidable: A Monotonicity Analysis of Organizational Tasks

- Source: [[when-coordination-is-avoidable-a-monotonicity-analysis-of-organizational-tasks]]
- Link: <https://arxiv.org/html/2602.18673>

## What it says

The paper maps Thompson's task interdependence taxonomy onto distributed-systems monotonicity (CALM) to answer when multi-agent coordination is needed for correctness rather than convention. Pooled and sequential tasks are monotonic (the sequential case under causal ordering); reciprocal tasks depend on feedback type, where additive feedback preserves monotonicity and retractive feedback breaks it. Applied to 65 APQC workflows and 13,417 O*NET tasks, 74% and 42% respectively come out monotonic, implying up to 24-57% of coordination spending is unnecessary under a regime that coordinates everything uniformly.

## Claims drawn from this source

- **Pooled interdependence maps to monotone specifications.** The Bridge Theorem (Theorem 1a) shows pooled tasks aggregate independent contributions via a join-semilattice, so sub-task monotonicity guarantees that aggregate output only grows.
- **Sequential interdependence is monotone under causal ordering.** Theorem 1b: composition of non-retractive functions is non-retractive, so causal delivery suffices for correctness.
- **Reciprocal tasks are not settled by structure alone.** Reciprocal interdependence maps to monotone only when feedback merely adds information; feedback that retracts or constrains previously admissible outcomes makes the specification non-monotone and requires coordination.
- **Additive feedback preserves monotonicity in sequential tasks with loops.** Per the Feedback Boundary (Proposition 1), feedback that refines without retracting prior output (e.g. tightening a bound from at-least-5 to at-least-6) leaves the specification monotone; revision or replacement makes it non-monotone.
- **74% of APQC enterprise workflows are monotonic.** Of 65 Levels 2-3 APQC processes (2-5 agents), 48 are monotonic (73.8%), 39 fully coordination-free and 9 ordering-only; 17 require full coordination, and all 17 involve allocation of shared finite resources such as budget, headcount, capacity, or inventory.
- **42% of O*NET occupational tasks are monotonic.** A calibrated LLM classifier (kappa >= 0.88) labels 5,564 of 13,417 O*NET 29.1 core task statements (41.5%, 95% CI [40.6, 42.3]) monotonic across 22 SOC major groups.
- **Coordination tax is 24-57% under uniform coordination.** Using the Equation 1 upper bound T = (1-f)(c-1)/c with simulation overhead ratios c = 2.3-4.4x gives T ~ 42-57% for APQC (f = 0.26) and T ~ 24-32% for O*NET (f = 0.58).
- **Controlled simulations confirm the boundary.** Across GPT-4.1 mini, Claude Haiku 4.5, and Claude Sonnet 4.5, monotonic and ordering-only tasks reach near-ceiling validity with no coordination, while non-monotonic tasks drop to 0% without it; coordinated runs cost 2.3-4.4x more tokens.
